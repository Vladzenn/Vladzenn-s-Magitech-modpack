package magitech.compat.mixin;

import java.io.IOException;
import java.io.InputStream;

import com.mojang.blaze3d.shaders.Program;
import magitech.compat.ShaderSourceFixes;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.ModifyVariable;

/**
 * Contraption Lights Fixes edits the shader source in {@code Program.compileShader} (a ModifyArg on the call to
 * {@code compileShaderInternal}). Hooking the start of {@code compileShaderInternal} therefore always sees its final
 * text, whatever the mixin order.
 */
@Mixin(Program.class)
public abstract class ProgramMixin {
    @ModifyVariable(method = "compileShaderInternal", at = @At("HEAD"), argsOnly = true)
    private static InputStream magitech_compat$completeClfixesShade(InputStream shaderData) throws IOException {
        return ShaderSourceFixes.completeClfixesShade(shaderData);
    }
}
