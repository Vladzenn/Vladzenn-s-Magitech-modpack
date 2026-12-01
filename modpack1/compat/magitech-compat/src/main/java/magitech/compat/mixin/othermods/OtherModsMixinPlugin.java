package magitech.compat.mixin.othermods;

import java.util.List;
import java.util.Map;
import java.util.Set;

import net.neoforged.fml.loading.LoadingModList;
import org.objectweb.asm.tree.ClassNode;
import org.spongepowered.asm.mixin.extensibility.IMixinConfigPlugin;
import org.spongepowered.asm.mixin.extensibility.IMixinInfo;

/** Applies each mixin in this package only when the mod it patches is installed (by the mixin's name prefix). */
public final class OtherModsMixinPlugin implements IMixinConfigPlugin {
    private static final Map<String, String> MOD_BY_PREFIX = Map.of(
            "Ars", "ars_nouveau",
            "Punchy", "punchy",
            "Ambient", "atmospherics",
            "Subtle", "subtle_effects",
            "Polytone", "polytone",
            "KubeJS", "kubejs");

    @Override
    public void onLoad(String mixinPackage) {
    }

    @Override
    public String getRefMapperConfig() {
        return null;
    }

    @Override
    public boolean shouldApplyMixin(String targetClassName, String mixinClassName) {
        String simple = mixinClassName.substring(mixinClassName.lastIndexOf('.') + 1);
        for (Map.Entry<String, String> e : MOD_BY_PREFIX.entrySet()) {
            if (simple.startsWith(e.getKey())) {
                return LoadingModList.get().getModFileById(e.getValue()) != null;
            }
        }
        return false;
    }

    @Override
    public void acceptTargets(Set<String> myTargets, Set<String> otherTargets) {
    }

    @Override
    public List<String> getMixins() {
        return null;
    }

    @Override
    public void preApply(String targetClassName, ClassNode targetClass, String mixinClassName, IMixinInfo mixinInfo) {
    }

    @Override
    public void postApply(String targetClassName, ClassNode targetClass, String mixinClassName, IMixinInfo mixinInfo) {
    }
}
