package magitech.compat.mixin.createsky;

import magitech.compat.CreateSkyPatches;
import net.minecraft.server.packs.resources.ResourceManager;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/**
 * Create: Sky reads every cloud shader file (and each {@code #include}) through {@code GlProgram.read}; patching its
 * return value lets {@link CreateSkyPatches} adjust the GLSL without shipping Create: Sky's own files.
 * Applied only when Create: Sky is installed (see {@link CreateSkyMixinPlugin}).
 */
@Pseudo
@Mixin(targets = "com.createsky.client.gl.GlProgram", remap = false)
public abstract class CreateSkyGlProgramMixin {
    @Inject(method = "read(Lnet/minecraft/server/packs/resources/ResourceManager;Ljava/lang/String;)Ljava/lang/String;",
            at = @At("RETURN"), cancellable = true, remap = false)
    private static void magitech_compat$patchCreateSky(ResourceManager resources, String name, CallbackInfoReturnable<String> cir) {
        cir.setReturnValue(CreateSkyPatches.patch(name, cir.getReturnValue()));
    }
}
