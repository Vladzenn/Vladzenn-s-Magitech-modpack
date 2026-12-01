package magitech.compat.mixin.createsky;

import magitech.compat.ArsSkyGate;
import net.minecraft.client.renderer.LevelRenderer;
import org.joml.Matrix4f;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * Create: Sky draws its clouds into the main framebuffer whenever {@code LevelRenderer.renderClouds} runs. Ars Nouveau
 * calls that for its Sky Weave texture at the start of every frame, which made Create: Sky draw all its clouds a second
 * time, before the terrain, and leave cloud depth behind that then cut the real clouds (shaders off). Inside Ars's pass,
 * tell Create: Sky it isn't in charge, so vanilla clouds go into the sky texture instead. See {@link ArsSkyGate}.
 */
@Pseudo
@Mixin(targets = "com.createsky.client.SkyRenderer", remap = false)
public abstract class CreateSkyArsPassMixin {
    @Inject(method = "renderClouds", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private static void magitech_compat$notInArsPass(LevelRenderer levelRenderer, Matrix4f view, Matrix4f projection, float partialTick,
                                                     double camX, double camY, double camZ, CallbackInfoReturnable<Boolean> cir) {
        String flags = magitech.compat.CreateSkyPatches.debugOverride;
        if (ArsSkyGate.inPass && (flags == null || !flags.contains("noarsguard"))) {
            cir.setReturnValue(false);
        }
    }
}
