package magitech.compat;

import java.lang.reflect.Field;
import java.util.concurrent.ConcurrentHashMap;

import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import net.neoforged.fml.loading.LoadingModList;

/**
 * Punchy checks the held items against its item blacklist several times every frame, lower-casing and pattern-matching
 * every blacklist entry each time (about 1.2% of render-thread time in QA, 2026-11-28). The answer depends only on the
 * item and the loaded config, so remember it per item. Cleared when Punchy loads a new config, and every few seconds
 * anyway in case a config screen edits the list in place. Off when TaCZ is installed (its guns add per-stack keys).
 */
public final class PunchyBlacklistCache {
    /** Returned by {@link #get} when there is no cached answer. */
    public static final Object MISS = new Object();
    private static final Object NO_MATCH = new Object();
    private static final long MAX_AGE_NANOS = 5_000_000_000L;

    private static final ConcurrentHashMap<Item, Object> CACHE = new ConcurrentHashMap<>();
    private static Field dataField;
    private static Object cachedData;
    private static long clearedAt;
    private static Boolean usable;

    private PunchyBlacklistCache() {
    }

    private static boolean usable() {
        if (usable == null) {
            boolean ok;
            try {
                ok = LoadingModList.get().getModFileById("tacz") == null;
                dataField = Class.forName("punchy.config.PunchyConfig").getDeclaredField("DATA");
                dataField.setAccessible(true);
            } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
                ok = false;
            }
            usable = ok;
        }
        return usable;
    }

    private static boolean fresh() {
        try {
            Object data = dataField.get(null);
            long now = System.nanoTime();
            if (data != cachedData || now - clearedAt > MAX_AGE_NANOS) {
                CACHE.clear();
                cachedData = data;
                clearedAt = now;
            }
            return true;
        } catch (ReflectiveOperationException | RuntimeException e) {
            usable = false;
            return false;
        }
    }

    /** The cached match for this stack's item: a String, null (no match), or {@link #MISS}. */
    public static Object get(ItemStack stack) {
        if (stack == null || stack.isEmpty() || !usable() || !fresh()) {
            return MISS;
        }
        Object v = CACHE.get(stack.getItem());
        return v == null ? MISS : v == NO_MATCH ? null : v;
    }

    public static void put(ItemStack stack, String match) {
        if (stack != null && !stack.isEmpty() && usable()) {
            CACHE.put(stack.getItem(), match == null ? NO_MATCH : match);
        }
    }
}
