package magitech.compat.mixin.createsky;

import com.mojang.blaze3d.pipeline.TextureTarget;
import magitech.compat.CreateSkyIris;
import magitech.compat.CreateSkyPatches;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/**
 * Under a shader pack, Create: Sky's clouds measure the distance to the terrain from a copy of the game's depth buffer,
 * which holds no scene depth under Iris (QA 2026-11-28: copying it at the end of the world render fed Create: Sky's own
 * cloud depth from the previous frame back in and shredded the clouds). If the shader pack makes Iris keep a
 * pre-translucent depth copy, hand that to the cloud trace; otherwise (Mellow) Create: Sky's own copy stays, as stock.
 * Shaders off: unchanged.
 */
@Pseudo
@Mixin(targets = "com.createsky.client.SkyRenderer", remap = false)
public abstract class CreateSkyDepthSourceMixin {
    @Redirect(method = "drawClouds", at = @At(value = "INVOKE", target = "Lcom/mojang/blaze3d/pipeline/TextureTarget;getDepthTextureId()I"),
            remap = false, require = 0)
    private static int magitech_compat$sceneDepth(TextureTarget copy) {
        int own = copy.getDepthTextureId();
        String flags = CreateSkyPatches.debugOverride;
        if (flags != null && flags.contains("noirisdepth")) {
            return own;
        }
        if (CreateSkyPatches.shaderPackInUse()) {
            int iris = CreateSkyIris.sceneDepthTexture();
            if (iris > 0) {
                return iris;
            }
        }
        return own;
    }
}
