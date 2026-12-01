package magitech.compat.mixin.othermods;

import magitech.compat.ArsSkyGate;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Ars Nouveau's per-frame sky texture pass: skipped while no Sky Weave block is on screen. See {@link ArsSkyGate}. */
@Pseudo
@Mixin(targets = "com.hollingsworth.arsnouveau.client.SkyTextureHandler", remap = false)
public abstract class ArsSkyTextureMixin {
    @Inject(method = "renderSky", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private static void magitech_compat$gate(CallbackInfo ci) {
        if (ArsSkyGate.skip()) {
            ci.cancel();
            return;
        }
        ArsSkyGate.inPass = true;
    }

    @Inject(method = "renderSky", at = @At("RETURN"), remap = false, require = 0)
    private static void magitech_compat$done(CallbackInfo ci) {
        ArsSkyGate.inPass = false;
    }
}
