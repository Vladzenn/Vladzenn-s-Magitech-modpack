package magitech.compat.mixin.othermods;

import magitech.compat.PerfPatches;
import net.minecraft.client.multiplayer.ClientLevel;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Marks the ambient-block pass ({@code ClientLevel.animateTick}) so {@link AmbientCameraFluidMixin} can reuse its answer. */
@Mixin(ClientLevel.class)
public abstract class AmbientPassMixin {
    @Inject(method = "animateTick", at = @At("HEAD"), remap = false, require = 0)
    private void magitech_compat$beginAmbientPass(int posX, int posY, int posZ, CallbackInfo ci) {
        PerfPatches.beginAmbientPass();
    }

    @Inject(method = "animateTick", at = @At("RETURN"), remap = false, require = 0)
    private void magitech_compat$endAmbientPass(int posX, int posY, int posZ, CallbackInfo ci) {
        PerfPatches.endAmbientPass();
    }
}
