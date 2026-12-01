package magitech.compat.mixin.createsky;

import com.createsky.client.gl.GlProgram;
import magitech.compat.CreateSkyPatches;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * Every Create: Sky pass starts with {@code GlProgram.use()}. Right after it, tell the (patched) cloud shaders whether a
 * shader pack is on, so the Mellow colour grade only applies over a shader pack's image, and how the near layer is scaled
 * (half-resolution near clouds). Programs without a uniform get location -1, which OpenGL ignores.
 */
@Pseudo
@Mixin(value = GlProgram.class, remap = false)
public abstract class CreateSkyProgramUseMixin {
    @Inject(method = "use()V", at = @At("RETURN"), remap = false)
    private void magitech_compat$shaderFlag(CallbackInfo ci) {
        GlProgram self = (GlProgram) (Object) this;
        self.set("uMagitechShaders", CreateSkyPatches.shaderPackInUse() ? 1 : 0);
        self.set("uMagitechNearScale", magitech.compat.CreateSkyHalfRes.scale());   // half-resolution near layer lookups
        magitech.compat.CreateSkyHalfRes.currentProgram = self;
    }
}
