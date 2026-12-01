package magitech.compat.mixin.othermods;

import magitech.compat.ArsSkyGate;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Notes when a Sky Weave block is drawn, so Ars Nouveau's sky texture stays live while one is on screen. */
@Pseudo
@Mixin(targets = "com.hollingsworth.arsnouveau.client.renderer.tile.SkyBlockRenderer", remap = false)
public abstract class ArsSkyBlockMixin {
    @Inject(method = "render", at = @At("HEAD"), remap = false, require = 0)
    private void magitech_compat$seen(CallbackInfo ci) {
        ArsSkyGate.skyBlockRendered();
    }
}
