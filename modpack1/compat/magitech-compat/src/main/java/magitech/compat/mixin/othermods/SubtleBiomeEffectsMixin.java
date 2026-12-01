package magitech.compat.mixin.othermods;

import java.util.List;

import magitech.compat.SubtleBiomeEffectsFast;
import net.minecraft.core.BlockPos;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import org.spongepowered.asm.mixin.Final;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Shadow;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/** Subtle Effects' biome effects: same odds, cheaper order. See {@link SubtleBiomeEffectsFast}. */
@Pseudo
@Mixin(targets = "einstein.subtle_effects.ticking.BiomeEffectsManager", remap = false)
public abstract class SubtleBiomeEffectsMixin {
    @Shadow(remap = false)
    @Final
    private static List<?> REGISTERED;

    @Inject(method = "tick", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private static void magitech_compat$rollFirst(Level level, BlockPos pos, BlockState state, RandomSource random, CallbackInfo ci) {
        if (SubtleBiomeEffectsFast.tick(REGISTERED, level, pos, state, random)) {
            ci.cancel();
        }
    }
}
