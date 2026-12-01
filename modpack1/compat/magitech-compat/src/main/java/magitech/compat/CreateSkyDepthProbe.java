package magitech.compat;

import java.lang.reflect.Field;
import java.lang.reflect.Method;

import com.mojang.blaze3d.pipeline.RenderTarget;
import org.lwjgl.opengl.GL11;
import org.lwjgl.opengl.GL30;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * QA only (debug flag {@code depthprobe}): checks the depth Create: Sky works from. Once a second it logs the centre
 * depth of the real depth buffer and of Create: Sky's copy (with the GL error right after the copy and both formats),
 * and, with a shader pack on, the centre depth of Iris's own depth texture and of Distant Horizons' depth texture.
 * Raw GL with every binding it touches restored, so Minecraft's cached GL state stays right. Does nothing without the flag.
 */
public final class CreateSkyDepthProbe {
    private static final Logger LOG = LoggerFactory.getLogger("Magitech Compat");
    private static long lastCopy;
    private static long lastShader;
    private static int readFbo;

    private CreateSkyDepthProbe() {
    }

    private static boolean on() {
        String flags = CreateSkyPatches.debugOverride;
        return flags != null && flags.contains("depthprobe");
    }

    public static void beforeCopy() {
        if (on()) {
            while (GL11.glGetError() != 0) {
                // drop older errors so the next read belongs to the copy
            }
        }
    }

    public static void afterCopy(RenderTarget copy, RenderTarget main) {
        if (!on() || copy == null || main == null) {
            return;
        }
        long now = System.currentTimeMillis();
        if (now - lastCopy < 1000) {
            return;
        }
        lastCopy = now;
        int err = GL11.glGetError();
        int cx = main.width / 2;
        int cy = main.height / 2;
        float mainD = readFboDepth(main.frameBufferId, cx, cy);
        float copyD = readFboDepth(copy.frameBufferId, Math.min(cx, copy.width - 1), Math.min(cy, copy.height - 1));
        LOG.info("DEPTHPROBE copy: glError=0x{} | main {}x{} fmt=0x{} centre={} | copy {}x{} fmt=0x{} centre={}",
                Integer.toHexString(err), main.width, main.height, Integer.toHexString(texFormat(main.getDepthTextureId())),
                mainD, copy.width, copy.height, Integer.toHexString(texFormat(copy.getDepthTextureId())), copyD);
    }

    public static void shaderFrame() {
        if (!on()) {
            return;
        }
        long now = System.currentTimeMillis();
        if (now - lastShader < 1000) {
            return;
        }
        lastShader = now;
        RenderTarget main = net.minecraft.client.Minecraft.getInstance().getMainRenderTarget();
        int cx = main.width / 2;
        int cy = main.height / 2;
        float mainD = readFboDepth(main.frameBufferId, cx, cy);
        int irisTex = irisDepthTexture();
        float irisD = irisTex > 0 ? readTextureDepth(irisTex, cx, cy) : Float.NaN;
        int noTrans = irisDepthCopy("getDepthTextureNoTranslucents");
        int noHand = irisDepthCopy("getDepthTextureNoHand");
        LOG.info("DEPTHPROBE iris copies: noTranslucents tex={} centre={} | noHand tex={} centre={}", noTrans,
                noTrans > 0 ? readTextureDepth(noTrans, cx, cy) : Float.NaN, noHand, noHand > 0 ? readTextureDepth(noHand, cx, cy) : Float.NaN);
        dhDistances(cx, cy);
        String dh = "n/a";
        try {
            Class<?> c = Class.forName("com.createsky.client.compat.DistantHorizons");
            Method view = c.getDeclaredMethod("view");
            view.setAccessible(true);
            Object v = view.invoke(null);
            if (v != null) {
                int tex = field(v, "depthTexture");
                boolean active = bool(v, "active");
                boolean reverse = bool(v, "reverseZ");
                boolean zeroToOne = bool(v, "zeroToOne");
                float d = tex > 0 ? readTextureDepth(tex, cx, cy) : Float.NaN;
                dh = "active=" + active + " reverseZ=" + reverse + " zeroToOne=" + zeroToOne + " tex=" + tex + " fmt=0x"
                        + Integer.toHexString(tex > 0 ? texFormat(tex) : 0) + " centre=" + d;
            }
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            dh = "unavailable: " + e;
        }
        LOG.info("DEPTHPROBE shader frame: main centre={} | iris depthtex tex={} fmt=0x{} centre={} | DH {}", mainD, irisTex,
                Integer.toHexString(irisTex > 0 ? texFormat(irisTex) : 0), irisD, dh);
    }

    /** Distance to DH terrain at the centre, rebuilt with Create: Sky's matrix and with Iris's DH projection. */
    private static void dhDistances(int cx, int cy) {
        try {
            Class<?> c = Class.forName("com.createsky.client.compat.DistantHorizons");
            Method viewM = c.getDeclaredMethod("view");
            viewM.setAccessible(true);
            Object v = viewM.invoke(null);
            if (v == null || !bool(v, "active")) {
                return;
            }
            int tex = field(v, "depthTexture");
            float d = readTextureDepth(tex, cx, cy);
            boolean zeroToOne = bool(v, "zeroToOne");
            float z = zeroToOne ? d : d * 2.0F - 1.0F;
            Field invF = v.getClass().getDeclaredField("invViewProj");
            invF.setAccessible(true);
            org.joml.Matrix4f csInv = (org.joml.Matrix4f) invF.get(v);
            org.joml.Vector4f p1 = csInv.transform(new org.joml.Vector4f(0.0F, 0.0F, z, 1.0F));
            float csDist = new org.joml.Vector3f(p1.x / p1.w, p1.y / p1.w, p1.z / p1.w).length();
            float irisDist = Float.NaN;
            try {
                Class<?> dhc = Class.forName("net.irisshaders.iris.compat.dh.DHCompat");
                org.joml.Matrix4f proj = (org.joml.Matrix4f) dhc.getMethod("getProjection").invoke(null);
                Class<?> bridge = Class.forName("com.createsky.client.compat.DhBridge");
                Field mvF = bridge.getDeclaredField("modelView");
                mvF.setAccessible(true);
                org.joml.Matrix4f mv = (org.joml.Matrix4f) mvF.get(null);
                org.joml.Matrix4f inv = new org.joml.Matrix4f(proj).mul(mv).invert();
                org.joml.Vector4f p2 = inv.transform(new org.joml.Vector4f(0.0F, 0.0F, z, 1.0F));
                irisDist = new org.joml.Vector3f(p2.x / p2.w, p2.y / p2.w, p2.z / p2.w).length();
                LOG.info("DEPTHPROBE DH distance at centre: depth={} createSkyMatrix={} irisDhProjection={} | iris near={} far={}", d, csDist, irisDist,
                        dhc.getMethod("getNearPlane").invoke(null), dhc.getMethod("getFarPlane").invoke(null));
            } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
                LOG.info("DEPTHPROBE DH distance at centre: depth={} createSkyMatrix={} irisDhProjection=unavailable ({})", d, csDist, e.toString());
            }
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            LOG.info("DEPTHPROBE DH distance: unavailable ({})", e.toString());
        }
    }

    public static int irisDepthCopy(String getter) {
        try {
            Class<?> iris = Class.forName("net.irisshaders.iris.Iris");
            Object manager = iris.getMethod("getPipelineManager").invoke(null);
            Object pipeline = manager.getClass().getMethod("getPipelineNullable").invoke(manager);
            if (pipeline == null) {
                return 0;
            }
            Field rt = null;
            for (Class<?> k = pipeline.getClass(); k != null && rt == null; k = k.getSuperclass()) {
                try {
                    rt = k.getDeclaredField("renderTargets");
                } catch (NoSuchFieldException ignored) {
                    // superclass
                }
            }
            if (rt == null) {
                return 0;
            }
            rt.setAccessible(true);
            Object targets = rt.get(pipeline);
            Object depth = targets.getClass().getMethod(getter).invoke(targets);
            return depth == null ? 0 : (Integer) depth.getClass().getMethod("getTextureId").invoke(depth);
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            return 0;
        }
    }

    private static int field(Object o, String name) throws ReflectiveOperationException {
        Field f = o.getClass().getDeclaredField(name);
        f.setAccessible(true);
        return f.getInt(o);
    }

    private static boolean bool(Object o, String name) throws ReflectiveOperationException {
        Field f = o.getClass().getDeclaredField(name);
        f.setAccessible(true);
        return f.getBoolean(o);
    }

    /** Iris's main depth texture (depthtex0) of the active pipeline, or 0. Reflection into Iris internals. */
    public static int irisDepthTexture() {
        try {
            Class<?> iris = Class.forName("net.irisshaders.iris.Iris");
            Object manager = iris.getMethod("getPipelineManager").invoke(null);
            Object pipeline = manager.getClass().getMethod("getPipelineNullable").invoke(manager);
            if (pipeline == null) {
                return 0;
            }
            Field rt = null;
            for (Class<?> k = pipeline.getClass(); k != null && rt == null; k = k.getSuperclass()) {
                try {
                    rt = k.getDeclaredField("renderTargets");
                } catch (NoSuchFieldException ignored) {
                    // try the superclass
                }
            }
            if (rt == null) {
                return 0;
            }
            rt.setAccessible(true);
            Object targets = rt.get(pipeline);
            Object depth = targets.getClass().getMethod("getDepthTexture").invoke(targets);
            if (depth instanceof Integer i) {
                return i;
            }
            return (Integer) depth.getClass().getMethod("getTextureId").invoke(depth);
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            return 0;
        }
    }

    private static float readFboDepth(int fbo, int x, int y) {
        int prev = GL11.glGetInteger(GL30.GL_READ_FRAMEBUFFER_BINDING);
        GL30.glBindFramebuffer(GL30.GL_READ_FRAMEBUFFER, fbo);
        float[] v = {Float.NaN};
        GL11.glReadPixels(x, y, 1, 1, GL11.GL_DEPTH_COMPONENT, GL11.GL_FLOAT, v);
        GL30.glBindFramebuffer(GL30.GL_READ_FRAMEBUFFER, prev);
        return v[0];
    }

    /** QA: the whole depth texture as floats (row 0 = bottom), or null. */
    public static float[] readAll(int tex, int w, int h) {
        int prev = GL11.glGetInteger(GL30.GL_READ_FRAMEBUFFER_BINDING);
        int prevPack = GL11.glGetInteger(org.lwjgl.opengl.GL21.GL_PIXEL_PACK_BUFFER_BINDING);
        if (readFbo == 0) {
            readFbo = GL30.glGenFramebuffers();
        }
        GL30.glBindFramebuffer(GL30.GL_READ_FRAMEBUFFER, readFbo);
        org.lwjgl.opengl.GL15.glBindBuffer(org.lwjgl.opengl.GL21.GL_PIXEL_PACK_BUFFER, 0);
        int fmt = texFormat(tex);
        boolean stencil = fmt == GL30.GL_DEPTH24_STENCIL8 || fmt == GL30.GL_DEPTH32F_STENCIL8;
        int attach = stencil ? GL30.GL_DEPTH_STENCIL_ATTACHMENT : GL30.GL_DEPTH_ATTACHMENT;
        GL30.glFramebufferTexture2D(GL30.GL_READ_FRAMEBUFFER, attach, GL11.GL_TEXTURE_2D, tex, 0);
        float[] out = null;
        if (GL30.glCheckFramebufferStatus(GL30.GL_READ_FRAMEBUFFER) == GL30.GL_FRAMEBUFFER_COMPLETE) {
            out = new float[w * h];
            GL11.glReadPixels(0, 0, w, h, GL11.GL_DEPTH_COMPONENT, GL11.GL_FLOAT, out);
        }
        GL30.glFramebufferTexture2D(GL30.GL_READ_FRAMEBUFFER, attach, GL11.GL_TEXTURE_2D, 0, 0);
        GL30.glBindFramebuffer(GL30.GL_READ_FRAMEBUFFER, prev);
        org.lwjgl.opengl.GL15.glBindBuffer(org.lwjgl.opengl.GL21.GL_PIXEL_PACK_BUFFER, prevPack);
        return out;
    }

    /** QA: share of pixels that are exactly 0, exactly 1, and in between (with the smallest in-between value). */
    public static String stats(int tex, int w, int h) {
        float[] d = readAll(tex, w, h);
        if (d == null) {
            return "unreadable";
        }
        int zero = 0;
        int one = 0;
        int mid = 0;
        float min = 2.0F;
        for (float v : d) {
            if (v <= 0.0F) {
                zero++;
            } else if (v >= 1.0F) {
                one++;
            } else {
                mid++;
                min = Math.min(min, v);
            }
        }
        float n = d.length / 100.0F;
        return String.format(java.util.Locale.ROOT, "zero=%.1f%% one=%.1f%% between=%.1f%% minBetween=%.6f", zero / n, one / n, mid / n, mid > 0 ? min : Float.NaN);
    }

    /** QA: write a depth texture as a greyscale PGM (half size, top row first): 0 black, 1 white, terrain grey. */
    public static void dump(int tex, int w, int h, String name) {
        float[] d = readAll(tex, w, h);
        if (d == null) {
            return;
        }
        int ow = w / 2;
        int oh = h / 2;
        byte[] px = new byte[ow * oh];
        for (int y = 0; y < oh; y++) {
            for (int x = 0; x < ow; x++) {
                float v = d[(h - 1 - y * 2) * w + x * 2];
                int g = v <= 0.0F ? 0 : v >= 1.0F ? 255 : 20 + (int) (210.0 * Math.min(1.0, Math.log10(1.0 / (1.0 - v)) / 6.0));
                px[y * ow + x] = (byte) g;
            }
        }
        java.nio.file.Path out = net.minecraft.client.Minecraft.getInstance().gameDirectory.toPath().resolve("screenshots").resolve(name + ".pgm");
        try (java.io.OutputStream o = java.nio.file.Files.newOutputStream(out)) {
            o.write(("P5\n" + ow + " " + oh + "\n255\n").getBytes(java.nio.charset.StandardCharsets.US_ASCII));
            o.write(px);
            LOG.info("DEPTHDUMP {} tex={} {}", name, tex, stats(tex, w, h));
        } catch (java.io.IOException e) {
            LOG.warn("DEPTHDUMP {} failed", name, e);
        }
    }

    public static float readTextureDepth(int tex, int x, int y) {
        int prev = GL11.glGetInteger(GL30.GL_READ_FRAMEBUFFER_BINDING);
        if (readFbo == 0) {
            readFbo = GL30.glGenFramebuffers();
        }
        GL30.glBindFramebuffer(GL30.GL_READ_FRAMEBUFFER, readFbo);
        int fmt = texFormat(tex);
        boolean stencil = fmt == GL30.GL_DEPTH24_STENCIL8 || fmt == GL30.GL_DEPTH32F_STENCIL8;
        int attach = stencil ? GL30.GL_DEPTH_STENCIL_ATTACHMENT : GL30.GL_DEPTH_ATTACHMENT;
        GL30.glFramebufferTexture2D(GL30.GL_READ_FRAMEBUFFER, attach, GL11.GL_TEXTURE_2D, tex, 0);
        float[] v = {Float.NaN};
        if (GL30.glCheckFramebufferStatus(GL30.GL_READ_FRAMEBUFFER) == GL30.GL_FRAMEBUFFER_COMPLETE) {
            GL11.glReadPixels(x, y, 1, 1, GL11.GL_DEPTH_COMPONENT, GL11.GL_FLOAT, v);
        }
        GL30.glFramebufferTexture2D(GL30.GL_READ_FRAMEBUFFER, attach, GL11.GL_TEXTURE_2D, 0, 0);
        GL30.glBindFramebuffer(GL30.GL_READ_FRAMEBUFFER, prev);
        return v[0];
    }

    public static int texFormat(int tex) {
        int prev = GL11.glGetInteger(GL11.GL_TEXTURE_BINDING_2D);
        GL11.glBindTexture(GL11.GL_TEXTURE_2D, tex);
        int f = GL11.glGetTexLevelParameteri(GL11.GL_TEXTURE_2D, 0, GL11.GL_TEXTURE_INTERNAL_FORMAT);
        GL11.glBindTexture(GL11.GL_TEXTURE_2D, prev);
        return f;
    }
}
