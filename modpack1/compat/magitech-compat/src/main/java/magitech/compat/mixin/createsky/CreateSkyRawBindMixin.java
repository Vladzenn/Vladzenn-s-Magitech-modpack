package magitech.compat.mixin.createsky;

import magitech.compat.CreateSkyPatches;
import org.lwjgl.opengl.GL11;
import org.lwjgl.opengl.GL13;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * QA only (debug flag {@code rawbind}): right before each cloud volume is drawn, bind the scene depth to texture unit 2
 * with raw GL, bypassing Minecraft's cached texture state. If this fixes the trace's depth, another mod left the cache
 * out of step with the real binding.
 */
@Pseudo
@Mixin(targets = "com.createsky.client.SkyRenderer", remap = false)
public abstract class CreateSkyRawBindMixin {
    @Inject(method = "drawVolume", at = @At(value = "INVOKE", target = "Lcom/createsky/client/gl/Gl;drawFullscreen()V"), remap = false, require = 0)
    private static void magitech_compat$rawBind(@org.spongepowered.asm.mixin.injection.Coerce Object v, @org.spongepowered.asm.mixin.injection.Coerce Object p,
                                                @org.spongepowered.asm.mixin.injection.Coerce Object s, @org.spongepowered.asm.mixin.injection.Coerce Object target,
                                                int sceneDepth, boolean fabulous, float fadeInStart, float fadeInEnd, float nearFade, boolean behindNear,
                                                CallbackInfo ci) {
        String flags = CreateSkyPatches.debugOverride;
        if (flags != null && flags.contains("texprobe")) {
            magitech_compat$texProbe(sceneDepth);
        }
        if (flags != null && flags.contains("depthdump") && !behindNear && !flags.equals(magitech_compat$dumped)) {
            magitech_compat$dumped = flags;   // once per scene (each scene sets its own flags)
            com.mojang.blaze3d.pipeline.RenderTarget main = net.minecraft.client.Minecraft.getInstance().getMainRenderTarget();
            String tag = flags.replaceAll("[^a-z0-9]+", "_");
            magitech.compat.CreateSkyDepthProbe.dump(sceneDepth, main.width, main.height, "dd_" + tag + "_traced");
            magitech.compat.CreateSkyDepthProbe.dump(main.getDepthTextureId(), main.width, main.height, "dd_" + tag + "_main");
        }
        if (flags == null || !flags.contains("rawbind")) {
            return;
        }
        int prevUnit = GL11.glGetInteger(GL13.GL_ACTIVE_TEXTURE);
        GL13.glActiveTexture(GL13.GL_TEXTURE2);
        GL11.glBindTexture(GL11.GL_TEXTURE_2D, sceneDepth);
        if (flags.contains("nocompare")) {
            GL11.glTexParameteri(GL11.GL_TEXTURE_2D, org.lwjgl.opengl.GL14.GL_TEXTURE_COMPARE_MODE, GL11.GL_NONE);
        }
        GL13.glActiveTexture(prevUnit);
    }

    @org.spongepowered.asm.mixin.Unique
    private static long magitech_compat$lastProbe;

    @org.spongepowered.asm.mixin.Unique
    private static String magitech_compat$dumped;

    /** QA: the object attached as depth (or depth-stencil) to a framebuffer, as "type:name". */
    @org.spongepowered.asm.mixin.Unique
    private static String magitech_compat$depthAttachment(int fbo) {
        int prev = GL11.glGetInteger(org.lwjgl.opengl.GL30.GL_READ_FRAMEBUFFER_BINDING);
        org.lwjgl.opengl.GL30.glBindFramebuffer(org.lwjgl.opengl.GL30.GL_READ_FRAMEBUFFER, fbo);
        StringBuilder out = new StringBuilder();
        for (int attach : new int[]{org.lwjgl.opengl.GL30.GL_DEPTH_ATTACHMENT, org.lwjgl.opengl.GL30.GL_DEPTH_STENCIL_ATTACHMENT}) {
            int type = org.lwjgl.opengl.GL30.glGetFramebufferAttachmentParameteri(org.lwjgl.opengl.GL30.GL_READ_FRAMEBUFFER, attach,
                    org.lwjgl.opengl.GL30.GL_FRAMEBUFFER_ATTACHMENT_OBJECT_TYPE);
            int name = type == GL11.GL_NONE ? 0 : org.lwjgl.opengl.GL30.glGetFramebufferAttachmentParameteri(org.lwjgl.opengl.GL30.GL_READ_FRAMEBUFFER,
                    attach, org.lwjgl.opengl.GL30.GL_FRAMEBUFFER_ATTACHMENT_OBJECT_NAME);
            out.append(attach == org.lwjgl.opengl.GL30.GL_DEPTH_ATTACHMENT ? "depth=" : " depthStencil=").append(Integer.toHexString(type)).append(':').append(name);
        }
        org.lwjgl.opengl.GL30.glBindFramebuffer(org.lwjgl.opengl.GL30.GL_READ_FRAMEBUFFER, prev);
        return out.toString();
    }

    /** QA: log what the cloud shader really samples as uDepth: unit, binding and the texture's sampling state. */
    @org.spongepowered.asm.mixin.Unique
    private static void magitech_compat$texProbe(int sceneDepth) {
        long now = System.currentTimeMillis();
        if (now - magitech_compat$lastProbe < 1000) {
            return;
        }
        magitech_compat$lastProbe = now;
        int program = GL11.glGetInteger(org.lwjgl.opengl.GL20.GL_CURRENT_PROGRAM);
        int loc = org.lwjgl.opengl.GL20.glGetUniformLocation(program, "uDepth");
        int unitValue = loc >= 0 ? org.lwjgl.opengl.GL20.glGetUniformi(program, loc) : -1;
        int prevUnit = GL11.glGetInteger(GL13.GL_ACTIVE_TEXTURE);
        GL13.glActiveTexture(GL13.GL_TEXTURE0 + Math.max(unitValue, 0));
        int bound = GL11.glGetInteger(GL11.GL_TEXTURE_BINDING_2D);
        int compare = GL11.glGetTexParameteri(GL11.GL_TEXTURE_2D, org.lwjgl.opengl.GL14.GL_TEXTURE_COMPARE_MODE);
        int minF = GL11.glGetTexParameteri(GL11.GL_TEXTURE_2D, GL11.GL_TEXTURE_MIN_FILTER);
        int base = GL11.glGetTexParameteri(GL11.GL_TEXTURE_2D, org.lwjgl.opengl.GL12.GL_TEXTURE_BASE_LEVEL);
        int max = GL11.glGetTexParameteri(GL11.GL_TEXTURE_2D, org.lwjgl.opengl.GL12.GL_TEXTURE_MAX_LEVEL);
        int fmt = GL11.glGetTexLevelParameteri(GL11.GL_TEXTURE_2D, 0, GL11.GL_TEXTURE_INTERNAL_FORMAT);
        int w = GL11.glGetTexLevelParameteri(GL11.GL_TEXTURE_2D, 0, GL11.GL_TEXTURE_WIDTH);
        int dsMode = GL11.glGetTexParameteri(GL11.GL_TEXTURE_2D, org.lwjgl.opengl.GL43.GL_DEPTH_STENCIL_TEXTURE_MODE);
        int sampler = GL11.glGetInteger(org.lwjgl.opengl.GL33.GL_SAMPLER_BINDING);
        GL13.glActiveTexture(prevUnit);
        com.mojang.blaze3d.pipeline.RenderTarget main = net.minecraft.client.Minecraft.getInstance().getMainRenderTarget();
        int prevTex = GL11.glGetInteger(GL11.GL_TEXTURE_BINDING_2D);
        float sampledCentre = magitech.compat.CreateSkyDepthProbe.readTextureDepth(sceneDepth, main.width / 2, main.height / 2);
        float mainCentre = magitech.compat.CreateSkyDepthProbe.readTextureDepth(main.getDepthTextureId(), main.width / 2, main.height / 2);
        int mainFmt = magitech.compat.CreateSkyDepthProbe.texFormat(main.getDepthTextureId());
        GL11.glBindTexture(GL11.GL_TEXTURE_2D, prevTex);
        float[] range = new float[2];
        GL11.glGetFloatv(GL11.GL_DEPTH_RANGE, range);
        org.slf4j.LoggerFactory.getLogger("Magitech Compat").info(
                "TEXSTATE depthRange={},{} clearDepth={} clipDepthMode=0x{} depthFunc=0x{} depthMask={} drawFbo={} mainFbo={} mainDepthAttachment={} halfRes={} near={}x{}",
                range[0], range[1], GL11.glGetFloat(GL11.GL_DEPTH_CLEAR_VALUE), Integer.toHexString(GL11.glGetInteger(0x935D)),
                Integer.toHexString(GL11.glGetInteger(GL11.GL_DEPTH_FUNC)), GL11.glGetBoolean(GL11.GL_DEPTH_WRITEMASK),
                GL11.glGetInteger(org.lwjgl.opengl.GL30.GL_DRAW_FRAMEBUFFER_BINDING), main.frameBufferId, magitech_compat$depthAttachment(main.frameBufferId),
                magitech.compat.CreateSkyHalfRes.activeThisFrame, magitech.compat.CreateSkyHalfRes.nearWidth, magitech.compat.CreateSkyHalfRes.nearHeight);
        org.slf4j.LoggerFactory.getLogger("Magitech Compat").info(
                "TEXPROBE program={} uDepth loc={} unit={} | sceneDepth arg={} bound on that unit={} | compare=0x{} minFilter=0x{} base={} max={} fmt=0x{} width={} depthStencilMode=0x{} samplerObject={} | sampled centre={} | main tex={} fmt=0x{} centre={}",
                program, loc, unitValue, sceneDepth, bound, Integer.toHexString(compare), Integer.toHexString(minF), base, max,
                Integer.toHexString(fmt), w, Integer.toHexString(dsMode), sampler, sampledCentre, main.getDepthTextureId(),
                Integer.toHexString(mainFmt), mainCentre);
    }
}
