package magitech.compat;

import java.lang.reflect.Method;
import java.util.List;
import java.util.Optional;
import java.util.function.BiPredicate;
import java.util.function.Supplier;

import net.minecraft.core.BlockPos;
import net.minecraft.core.particles.ParticleOptions;
import net.minecraft.resources.ResourceKey;
import net.minecraft.resources.ResourceLocation;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.LightLayer;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.levelgen.Heightmap;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Subtle Effects 1.15.3's {@code BiomeEffectsManager.tick} runs for every random block of the ambient pass (~1,300 a
 * tick). For each block it checks the block shape and fluid, looks up the biome, reads every effect's biome list from
 * its config, and only then rolls the effect's spawn chance (fractions of a percent). That was 2.2% of render-thread time
 * (QA 2026-11-29). This does the same steps in a cheaper order: roll every effect's chance first (chances read from the
 * config once a tick), and only when a roll passes do the shape, fluid and biome checks, then exactly the original's
 * height, rain, sky-light and condition checks and particle. Each effect still appears with the same probability, in
 * the same places, in the same order; only which random numbers are drawn differs. Any reflection problem switches this
 * off and Subtle Effects' own code runs.
 */
public final class SubtleBiomeEffectsFast {
    private static final class Opt {
        final Object chanceField;
        final Object biomesField;
        final int maxHeight;
        final BiPredicate<Level, BlockPos> conditions;
        final Supplier<?> particle;
        double chance;

        Opt(Object chanceField, Object biomesField, int maxHeight, BiPredicate<Level, BlockPos> conditions, Supplier<?> particle) {
            this.chanceField = chanceField;
            this.biomesField = biomesField;
            this.maxHeight = maxHeight;
            this.conditions = conditions;
            this.particle = particle;
        }
    }

    private static final Logger LOG = LoggerFactory.getLogger("Magitech Compat");
    private static volatile boolean broken;
    private static Method getValue;
    private static List<?> source;
    private static Opt[] opts;
    private static long chanceTick = Long.MIN_VALUE;
    private static Level chanceLevel;

    private SubtleBiomeEffectsFast() {
    }

    /** Runs the biome-effects tick; returns false to let Subtle Effects' own code run instead. */
    public static boolean tick(List<?> registered, Level level, BlockPos pos, BlockState state, RandomSource random) {
        if (!PerfPatches.enabled || broken || registered == null) {
            return false;
        }
        Opt[] o = options(registered);
        if (o == null || o.length > 64) {
            return false;
        }
        int n = o.length;
        long now = level.getGameTime();
        if (now != chanceTick || level != chanceLevel) {
            if (!refreshChances(o)) {
                return false;
            }
            chanceTick = now;
            chanceLevel = level;
        }
        long pass = 0;
        for (int i = 0; i < n; i++) {
            if (random.nextDouble() * 100.0 < o[i].chance) {
                pass |= 1L << i;
            }
        }
        if (pass == 0) {
            return true;
        }
        if (state.isCollisionShapeFullBlock(level, pos) || !level.getFluidState(pos).isEmpty()) {
            return true;
        }
        Optional<ResourceLocation> biome = level.getBiome(pos).unwrapKey().map(ResourceKey::location);
        if (biome.isEmpty()) {
            return true;
        }
        for (int i = 0; i < n; i++) {
            if ((pass & (1L << i)) == 0) {
                continue;
            }
            Opt op = o[i];
            Object biomes;
            try {
                biomes = getValue.invoke(op.biomesField);
            } catch (ReflectiveOperationException | RuntimeException e) {
                broken = true;
                return true;
            }
            if (!(biomes instanceof List<?> list) || !list.contains(biome.get())) {
                continue;
            }
            boolean raining = level.isRaining();
            BlockPos top = level.getHeightmapPos(Heightmap.Types.MOTION_BLOCKING, pos);
            int topY = top.getY();
            int y = pos.getY();
            if (y < topY) {
                Optional<ResourceLocation> topBiome = level.getBiome(top).unwrapKey().map(ResourceKey::location);
                if (topBiome.isPresent() && topBiome.get().equals(biome.get())
                        && (level.getBrightness(LightLayer.SKY, pos) < 7 || raining)) {
                    return true;
                }
            } else if (raining || y > topY + op.maxHeight) {
                return true;
            }
            if (op.conditions.test(level, pos)) {
                level.addParticle((ParticleOptions) op.particle.get(), pos.getX() + random.nextDouble(), y + random.nextDouble(),
                        pos.getZ() + random.nextDouble(), 0.0, 0.0, 0.0);
            }
        }
        return true;
    }

    private static boolean refreshChances(Opt[] o) {
        try {
            for (Opt op : o) {
                op.chance = ((Number) getValue.invoke(op.chanceField)).floatValue();
            }
            return true;
        } catch (ReflectiveOperationException | RuntimeException e) {
            broken = true;
            return false;
        }
    }

    @SuppressWarnings("unchecked")
    private static Opt[] options(List<?> registered) {
        if (registered == source && opts != null && opts.length == registered.size()) {
            return opts;
        }
        try {
            if (getValue == null) {
                getValue = Class.forName("me.fzzyhmstrs.fzzy_config.validation.ValidatedField").getMethod("get");
            }
            Opt[] out = new Opt[registered.size()];
            for (int i = 0; i < out.length; i++) {
                Object r = registered.get(i);
                Class<?> c = r.getClass();
                out[i] = new Opt(accessor(c, "chance").invoke(r), accessor(c, "biomesConfig").invoke(r),
                        (Integer) accessor(c, "maxHeight").invoke(r),
                        (BiPredicate<Level, BlockPos>) accessor(c, "conditions").invoke(r),
                        (Supplier<?>) accessor(c, "particleOptions").invoke(r));
            }
            source = registered;
            opts = out;
            return out;
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            LOG.warn("Subtle Effects biome-effects speed-up off: {}", e.toString());
            broken = true;
            return null;
        }
    }

    private static Method accessor(Class<?> c, String name) throws NoSuchMethodException {
        Method m = c.getDeclaredMethod(name);
        m.setAccessible(true);
        return m;
    }
}
