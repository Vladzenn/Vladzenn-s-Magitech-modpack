package magitech.compat.mixin.createsky;

import com.createsky.client.gl.GlProgram;
import com.mojang.blaze3d.pipeline.RenderTarget;
import com.mojang.blaze3d.platform.GlStateManager;
import magitech.compat.CreateSkyHalfRes;
import org.lwjgl.opengl.GL13;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Coerce;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.ModifyVariable;
import org.spongepowered.asm.mixin.injection.Redirect;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Half-resolution near clouds (see {@link CreateSkyHalfRes}): a half-size near layer, a half-size viewport and screen size
 * for its trace, and the scene depth handed to the (patched) composite for a full-resolution depth test.
 */
@Pseudo
@Mixin(targets = "com.createsky.client.SkyRenderer", remap = false)
public abstract class CreateSkyHalfResMixin {
    private static final int DEPTH_UNIT = 7;   // not used by the near-layer composite

    @ModifyVariable(method = "ensureNearLayer", at = @At("HEAD"), argsOnly = true, ordinal = 0, remap = false, require = 0)
    private static int magitech_compat$nearWidth(int width) {
        return CreateSkyHalfRes.width(width);
    }

    @ModifyVariable(method = "ensureNearLayer", at = @At("HEAD"), argsOnly = true, ordinal = 1, remap = false, require = 0)
    private static int magitech_compat$nearHeight(int height) {
        return CreateSkyHalfRes.height(height);
    }

    /** The first viewport in drawClouds is the one for the near layer's own framebuffer. */
    @Redirect(method = "drawClouds", at = @At(value = "INVOKE", target = "Lcom/mojang/blaze3d/platform/GlStateManager;_viewport(IIII)V",
            ordinal = 0), remap = false, require = 0)
    private static void magitech_compat$nearViewport(int x, int y, int width, int height) {
        if (CreateSkyHalfRes.activeThisFrame) {
            width = CreateSkyHalfRes.nearWidth;
            height = CreateSkyHalfRes.nearHeight;
        }
        GlStateManager._viewport(x, y, width, height);
    }

    /** The near trace works out its screen position from uScreenSize: give it the near layer's size. */
    @Inject(method = "drawVolume", at = @At(value = "INVOKE", target = "Lcom/createsky/client/gl/Gl;drawFullscreen()V"), remap = false, require = 0)
    private static void magitech_compat$nearScreenSize(@Coerce Object volume, GlProgram p, @Coerce Object settings, RenderTarget target,
                                                       int sceneDepth, boolean fabulous, float fadeInStart, float fadeInEnd, float nearFade,
                                                       boolean behindNear, CallbackInfo ci) {
        CreateSkyHalfRes.sceneDepth = sceneDepth;
        if (!behindNear && CreateSkyHalfRes.activeThisFrame) {
            p.set("uScreenSize", (float) CreateSkyHalfRes.nearWidth, (float) CreateSkyHalfRes.nearHeight);
        }
    }

    /** The only fullscreen draw in drawClouds itself is the near-layer composite. */
    @Inject(method = "drawClouds", at = @At(value = "INVOKE", target = "Lcom/createsky/client/gl/Gl;drawFullscreen()V", ordinal = 0),
            remap = false, require = 0)
    private static void magitech_compat$compositeDepth(CallbackInfo ci) {
        if (!(CreateSkyHalfRes.currentProgram instanceof GlProgram p)) {
            return;
        }
        boolean test = CreateSkyHalfRes.activeThisFrame && CreateSkyHalfRes.sceneDepth > 0;
        if (test) {
            GlStateManager._activeTexture(GL13.GL_TEXTURE0 + DEPTH_UNIT);
            GlStateManager._bindTexture(CreateSkyHalfRes.sceneDepth);
            GlStateManager._activeTexture(GL13.GL_TEXTURE0);
        }
        p.set("uMagitechSceneDepth", DEPTH_UNIT);
        p.set("uMagitechDepthTest", test ? 1 : 0);
    }

    @Inject(method = "drawClouds", at = @At(value = "INVOKE", target = "Lcom/createsky/client/gl/Gl;drawFullscreen()V", ordinal = 0,
            shift = At.Shift.AFTER), remap = false, require = 0)
    private static void magitech_compat$compositeDone(CallbackInfo ci) {
        if (CreateSkyHalfRes.activeThisFrame && CreateSkyHalfRes.sceneDepth > 0) {
            GlStateManager._activeTexture(GL13.GL_TEXTURE0 + DEPTH_UNIT);
            GlStateManager._bindTexture(0);
            GlStateManager._activeTexture(GL13.GL_TEXTURE0);
        }
    }
}
