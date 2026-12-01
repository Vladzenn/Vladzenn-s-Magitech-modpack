package magitech.compat.mixin.othermods;

import magitech.compat.PerfPatches;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Owner's choice (2026-11-29): with a shader pack on, skip Polytone's post chains and its depth copy. In this pack only
 * Sunbathing uses them (godrays, lens flare, shadows, depth of field); under Mellow its warm glow on Create: Sky's clouds
 * near the sun cost about 7% FPS, mostly GPU time. With shaders off nothing changes and Sunbathing works as before.
 */
@Pseudo
@Mixin(targets = "net.mehvahdjukaar.polytone.content.shaders.post.PostChainsManager", remap = false)
public abstract class PolytonePostSkipMixin {
    @Inject(method = "renderAfterMainPostEffect", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private void magitech_compat$skipChainsUnderShaders(float partialTicks, CallbackInfo ci) {
        if (PerfPatches.enabled && PerfPatches.shaderPackInUse()) {
            ci.cancel();
        }
    }

    @Inject(method = "captureLevelDepthSnapshot", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private void magitech_compat$skipDepthUnderShaders(CallbackInfo ci) {
        if (PerfPatches.enabled && PerfPatches.shaderPackInUse()) {
            ci.cancel();
        }
    }
}
