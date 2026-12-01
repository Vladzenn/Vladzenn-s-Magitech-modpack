package magitech.compat.mixin.createsky;

import com.mojang.blaze3d.pipeline.RenderTarget;
import magitech.compat.CreateSkyDepthProbe;
import net.minecraft.client.renderer.LevelRenderer;
import net.minecraft.client.Camera;
import com.mojang.blaze3d.pipeline.TextureTarget;
import org.joml.Matrix4f;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** QA only: the {@code depthprobe} debug flag's hooks (see {@link CreateSkyDepthProbe}); no effect without the flag. */
@Pseudo
@Mixin(targets = "com.createsky.client.SkyRenderer", remap = false)
public abstract class CreateSkyDepthProbeMixin {
    @Inject(method = "copyDepth", at = @At("HEAD"), remap = false, require = 0)
    private static void magitech_compat$beforeCopy(TextureTarget copy, RenderTarget main, CallbackInfoReturnable<TextureTarget> cir) {
        CreateSkyDepthProbe.beforeCopy();
    }

    @Inject(method = "copyDepth", at = @At("RETURN"), remap = false, require = 0)
    private static void magitech_compat$afterCopy(TextureTarget copy, RenderTarget main, CallbackInfoReturnable<TextureTarget> cir) {
        CreateSkyDepthProbe.afterCopy(cir.getReturnValue(), main);
    }

    @Inject(method = "afterShaderPack", at = @At("HEAD"), remap = false, require = 0)
    private static void magitech_compat$shaderFrame(LevelRenderer levelRenderer, float partialTick, Camera camera, Matrix4f view,
                                                    Matrix4f projection, CallbackInfo ci) {
        CreateSkyDepthProbe.shaderFrame();
    }
}
