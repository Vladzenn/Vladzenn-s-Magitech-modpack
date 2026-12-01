package magitech.compat.mixin.createsky;

import com.createsky.client.compat.DistantHorizons;
import magitech.compat.CreateSkyIris;
import magitech.compat.CreateSkyPatches;
import org.joml.Matrix4f;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Create: Sky rebuilds the distance to Distant Horizons terrain from DH's depth texture and the projection DH reports in
 * its render event. Under a shader pack Iris draws the LODs with its own DH projection, so that matrix doesn't match
 * the depth and the distance came out as 0 blocks over land (every cloud in front of the LODs was cut). With a shader
 * pack on, rebuild the inverse matrix from Iris's DH projection and the same model-view.
 */
@Pseudo
@Mixin(targets = "com.createsky.client.compat.DhBridge", remap = false)
public abstract class CreateSkyDhIrisMixin {
    @Shadow(remap = false)
    @Final
    private static Matrix4f modelView;

    @Inject(method = "fill", at = @At("RETURN"), remap = false, require = 0)
    private static void magitech_compat$irisProjection(DistantHorizons.View view, CallbackInfo ci) {
        if (view == null || !view.active) {
            return;
        }
        String flags = CreateSkyPatches.debugOverride;
        if (flags != null && flags.contains("noirisdh")) {
            return;
        }
        if (!CreateSkyPatches.shaderPackInUse()) {
            return;
        }
        Matrix4f projection = CreateSkyIris.dhProjection();
        if (projection == null) {
            return;
        }
        new Matrix4f(projection).mul(modelView).invert(view.invViewProj);
    }
}
