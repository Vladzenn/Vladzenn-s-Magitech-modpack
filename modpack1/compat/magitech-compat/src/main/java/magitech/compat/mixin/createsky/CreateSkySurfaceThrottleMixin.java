package magitech.compat.mixin.createsky;

import magitech.compat.CreateSkyPatches;
import net.minecraft.client.multiplayer.ClientLevel;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Create: Sky re-scans ten chunks of terrain into a height map every frame. Only the cloud shadows on the ground and the
 * light shafts read it, and those are only drawn with shaders off. With a shader pack on, skip the scan; with shaders off,
 * run it every fourth frame (terrain changes slowly; a whole 32x32-chunk area still refreshes every few seconds).
 */
@Pseudo
@Mixin(targets = "com.createsky.client.SurfaceMap", remap = false)
public abstract class CreateSkySurfaceThrottleMixin {
    @Unique
    private int magitech_compat$frame;

    @Inject(method = "update", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private void magitech_compat$throttle(ClientLevel level, double camX, double camZ, CallbackInfo ci) {
        String flags = CreateSkyPatches.debugOverride;
        if (flags != null && flags.contains("nosurfacethrottle")) {
            return;
        }
        if (CreateSkyPatches.shaderPackInUse() || (magitech_compat$frame++ & 3) != 0) {
            ci.cancel();
        }
    }
}
