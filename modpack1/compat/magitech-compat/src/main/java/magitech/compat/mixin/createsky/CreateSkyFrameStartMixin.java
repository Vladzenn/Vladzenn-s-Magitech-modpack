package magitech.compat.mixin.createsky;

import net.minecraft.client.renderer.LevelRenderer;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Frame-start bookkeeping in {@code LevelRenderer.renderLevel}. */
@Mixin(value = LevelRenderer.class, priority = 500)
public abstract class CreateSkyFrameStartMixin {
    /** Safety: Ars Nouveau's sky pass can never leave Create: Sky switched off past the start of a frame. */
    @Inject(method = "renderLevel", at = @At("HEAD"), remap = false, require = 0)
    private void magitech_compat$frameStart(CallbackInfo ci) {
        magitech.compat.ArsSkyGate.inPass = false;
    }
}
