package magitech.compat.mixin.othermods;

import magitech.compat.PunchyBlacklistCache;
import net.minecraft.world.item.ItemStack;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

/** Remembers Punchy's item-blacklist answer per item. See {@link PunchyBlacklistCache}. */
@Pseudo
@Mixin(targets = "punchy.config.PunchyConfig", remap = false)
public abstract class PunchyBlacklistMixin {
    @Inject(method = "findBlacklistMatch", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private static void magitech_compat$cached(ItemStack stack, CallbackInfoReturnable<String> cir) {
        Object cached = PunchyBlacklistCache.get(stack);
        if (cached != PunchyBlacklistCache.MISS) {
            cir.setReturnValue((String) cached);
        }
    }

    @Inject(method = "findBlacklistMatch", at = @At("RETURN"), remap = false, require = 0)
    private static void magitech_compat$remember(ItemStack stack, CallbackInfoReturnable<String> cir) {
        PunchyBlacklistCache.put(stack, cir.getReturnValue());
    }
}
