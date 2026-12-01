package magitech.compat.mixin.othermods;

import dev.latvian.mods.kubejs.client.highlight.HighlightRenderer;
import magitech.compat.PerfPatches;
import net.minecraft.client.Minecraft;
import net.neoforged.neoforge.client.event.RenderLevelStageEvent;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.Pseudo;
import org.spongepowered.asm.mixin.Unique;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfo;

/**
 * KubeJS clears both highlight buffers and runs its highlight pass every frame (~0.9% of the render thread) even when
 * nothing is highlighted. Skip that while the highlight key isn't in use and nothing is highlighted; the first frame
 * that has something to show clears the buffers as before.
 */
@Pseudo
@Mixin(targets = "dev.latvian.mods.kubejs.client.highlight.HighlightRenderer", remap = false)
public abstract class KubeJSHighlightIdleMixin {
    @Unique
    private boolean magitech_compat$idle() {
        HighlightRenderer self = (HighlightRenderer) (Object) this;
        return PerfPatches.enabled && self.mode == HighlightRenderer.Mode.NONE && self.hoveredSlots.isEmpty()
                && self.highlightedEntities.isEmpty() && self.highlightedBlocks.isEmpty();
    }

    @Inject(method = "clearBuffers", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private void magitech_compat$skipIdleClear(Minecraft mc, CallbackInfo ci) {
        if (magitech_compat$idle()) {
            ci.cancel();
        }
    }

    @Inject(method = "renderAfterLevel", at = @At("HEAD"), cancellable = true, remap = false, require = 0)
    private void magitech_compat$skipIdlePass(Minecraft mc, RenderLevelStageEvent event, CallbackInfo ci) {
        if (magitech_compat$idle()) {
            ci.cancel();
        }
    }
}
