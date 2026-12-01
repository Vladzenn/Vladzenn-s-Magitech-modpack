package magitech.compat.mixin.createsky;

import com.createsky.client.gl.Gl;
import com.createsky.client.gl.GlProgram;
import com.mojang.blaze3d.pipeline.RenderTarget;
import com.mojang.blaze3d.platform.GlStateManager;
import com.mojang.blaze3d.systems.RenderSystem;
import magitech.compat.CreateSkyPatches;
import org.joml.Matrix4f;
import org.joml.Vector3f;
import org.lwjgl.opengl.GL11;
import org.lwjgl.opengl.GL15;
import org.lwjgl.opengl.GL32;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * With a shader pack on, Create: Sky samples the pack's sky colour so its clouds match it ({@code ShaderSky.measure}): a
 * tiny render pass, then a pixel read into a buffer. It issued the read in the same frame as the pass, so the CPU waited
 * for the GPU to finish the whole frame first: 3.2% of render-thread time in QA (2026-11-28), and with the earlier 4/s
 * throttle still a hitch four times a second. Pipelined instead, never waiting: draw the probe, read it once a GPU fence
 * says the probe is finished, collect it once a second fence says the copy is done. Sky colour is sampled four times a
 * second, as before. QA flag {@code syncprobe} restores Create: Sky's own code.
 */
@Pseudo
@Mixin(targets = "com.createsky.client.ShaderSky", remap = false)
public abstract class CreateSkyAsyncProbeMixin {
    @Unique private static final int PIXEL_PACK_BUFFER = 0x88EB;
    @Unique private static final int STREAM_READ = 0x88E1;
    @Unique private static final long INTERVAL_NANOS = 250_000_000L;

    @Shadow @Final Vector3f sky;
    @Shadow @Final Vector3f horizon;
    @Shadow boolean skySeen;
    @Shadow boolean horizonSeen;
    @Shadow @Final private float[] read;
    @Shadow @Final private Matrix4f invViewProj;
    @Shadow private int tex;
    @Shadow private int fbo;
    @Shadow private int pbo;
    @Shadow private long fence;

    @Shadow
    private boolean blend(Vector3f into, boolean seen, int at) {
        throw new AssertionError();
    }

    @Unique private int magitech_compat$state;      // 0 idle, 1 probe drawn, 2 read issued
    @Unique private long magitech_compat$drawFence;
    @Unique private long magitech_compat$lastStart;

    @Inject(method = "measure", at = @At("HEAD"), cancellable = true, remap = false)
    private void magitech_compat$pipelined(GlProgram probe, RenderTarget main, Matrix4f view, Matrix4f projection, CallbackInfo ci) {
        String flags = CreateSkyPatches.debugOverride;
        if (flags != null && flags.contains("syncprobe")) {
            return;
        }
        ci.cancel();
        if (magitech_compat$state == 2) {
            if (magitech_compat$done(fence)) {
                GL32.glDeleteSync(fence);
                fence = 0L;
                GL15.glBindBuffer(PIXEL_PACK_BUFFER, pbo);
                GL15.glGetBufferSubData(PIXEL_PACK_BUFFER, 0L, read);
                GL15.glBindBuffer(PIXEL_PACK_BUFFER, 0);
                skySeen = blend(sky, skySeen, 0);
                horizonSeen = blend(horizon, horizonSeen, 4);
                magitech_compat$state = 0;
            }
            return;
        }
        if (magitech_compat$state == 1) {
            if (magitech_compat$done(magitech_compat$drawFence)) {
                GL32.glDeleteSync(magitech_compat$drawFence);
                magitech_compat$drawFence = 0L;
                GlStateManager._glBindFramebuffer(GL32.GL_FRAMEBUFFER, fbo);
                GL11.glPixelStorei(GL11.GL_PACK_ROW_LENGTH, 0);
                GL11.glPixelStorei(GL11.GL_PACK_SKIP_ROWS, 0);
                GL11.glPixelStorei(GL11.GL_PACK_SKIP_PIXELS, 0);
                GL15.glBindBuffer(PIXEL_PACK_BUFFER, pbo);
                GL11.glReadPixels(0, 0, 2, 1, GL11.GL_RGBA, GL11.GL_FLOAT, 0L);   // the probe is finished: no wait
                GL15.glBindBuffer(PIXEL_PACK_BUFFER, 0);
                fence = GL32.glFenceSync(GL32.GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
                main.bindWrite(false);
                magitech_compat$state = 2;
            }
            return;
        }
        long now = System.nanoTime();
        if (now - magitech_compat$lastStart < INTERVAL_NANOS) {
            return;
        }
        magitech_compat$lastStart = now;
        if (tex == 0) {
            tex = Gl.texture2D(0x8814 /* RGBA32F */, GL11.GL_RGBA, GL11.GL_FLOAT, 2, 1, false, 0x812F /* CLAMP_TO_EDGE */);
            fbo = Gl.framebuffer(tex);
            pbo = GL15.glGenBuffers();
            GL15.glBindBuffer(PIXEL_PACK_BUFFER, pbo);
            GL15.glBufferData(PIXEL_PACK_BUFFER, read.length * 4L, STREAM_READ);
            GL15.glBindBuffer(PIXEL_PACK_BUFFER, 0);
        }
        GlStateManager._glBindFramebuffer(GL32.GL_FRAMEBUFFER, fbo);
        GlStateManager._viewport(0, 0, 2, 1);
        RenderSystem.disableBlend();
        RenderSystem.disableDepthTest();
        RenderSystem.depthMask(false);
        probe.use();
        Gl.bind2D(0, main.getColorTextureId());
        Gl.bind2D(1, main.getDepthTextureId());
        probe.set("uColor", 0);
        probe.set("uDepth", 1);
        probe.set("uInvViewProj", invViewProj.set(projection).mul(view).invert());
        Gl.drawFullscreen();
        magitech_compat$drawFence = GL32.glFenceSync(GL32.GL_SYNC_GPU_COMMANDS_COMPLETE, 0);
        Gl.bind2D(1, 0);
        Gl.bind2D(0, 0);
        main.bindWrite(false);
        magitech_compat$state = 1;
    }

    /** True once the fence has signalled (never waits). */
    @Unique
    private static boolean magitech_compat$done(long sync) {
        if (sync == 0L) {
            return true;
        }
        int status = GL32.glClientWaitSync(sync, 0, 0L);
        return status == GL32.GL_ALREADY_SIGNALED || status == GL32.GL_CONDITION_SATISFIED;
    }

    @Inject(method = "reset", at = @At("HEAD"), remap = false, require = 0)
    private void magitech_compat$reset(CallbackInfo ci) {
        magitech_compat$lastStart = 0L;   // sample again right away after a world change
    }
}
