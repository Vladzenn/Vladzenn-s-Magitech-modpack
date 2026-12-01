package magitech.compat.mixin.createsky;

import com.mojang.blaze3d.pipeline.RenderTarget;
import com.mojang.blaze3d.pipeline.TextureTarget;
import magitech.compat.DepthCopies;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Redirect;

/**
 * Every scene-depth copy Create: Sky makes (for the clouds, and for the cloud shadows and light shafts) goes through
 * {@code SkyRenderer.copyDepth}. Match the copy's buffer format to the main framebuffer first, so the copy works when
 * Immersive Portals has given the main framebuffer a stencil buffer. See {@link DepthCopies}.
 */
@Pseudo
@Mixin(targets = "com.createsky.client.SkyRenderer", remap = false)
public abstract class CreateSkyDepthFormatMixin {
    @Redirect(method = "copyDepth", at = @At(value = "INVOKE",
            target = "Lcom/mojang/blaze3d/pipeline/TextureTarget;copyDepthFrom(Lcom/mojang/blaze3d/pipeline/RenderTarget;)V"),
            remap = false, require = 0)
    private static void magitech_compat$matchedCopy(TextureTarget copy, RenderTarget main) {
        DepthCopies.matchFormat(copy, main);
        copy.copyDepthFrom(main);
    }
}
