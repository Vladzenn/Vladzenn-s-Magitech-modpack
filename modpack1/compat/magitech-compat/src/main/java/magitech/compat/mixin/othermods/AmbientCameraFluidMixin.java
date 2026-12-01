package magitech.compat.mixin.othermods;

import magitech.compat.PerfPatches;
import net.minecraft.client.Camera;
import net.minecraft.world.level.material.FogType;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * Atmospherics asks whether the camera is underwater for every random block of the ambient pass. The camera can't move
 * during that pass, so the first answer is reused until the pass ends; outside it nothing changes. See {@link PerfPatches}.
 */
@Mixin(Camera.class)
public abstract class AmbientCameraFluidMixin {
    @Inject(method = "getFluidInCamera", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private void magitech_compat$cachedFluid(CallbackInfoReturnable<FogType> cir) {
        Object fog = PerfPatches.cachedFog(this);
        if (fog != null) {
            cir.setReturnValue((FogType) fog);
        }
    }

    @Inject(method = "getFluidInCamera", at = @At("RETURN"), remap = false, require = 0)
    private void magitech_compat$rememberFluid(CallbackInfoReturnable<FogType> cir) {
        PerfPatches.rememberFog(this, cir.getReturnValue());
    }
}
