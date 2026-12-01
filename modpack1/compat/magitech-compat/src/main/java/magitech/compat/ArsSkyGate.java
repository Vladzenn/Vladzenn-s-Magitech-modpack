package magitech.compat;

import java.lang.reflect.Field;

/**
 * Ars Nouveau paints a sky texture for its Sky Weave blocks every frame: the whole sky, the clouds and the rain again,
 * into an offscreen target, at the start of the world render. With Create: Sky that also meant a second full cloud pass
 * per frame, drawn into the main framebuffer before the terrain existed, so its cloud depth then cut the real clouds.
 *
 * <ul>
 *   <li>Only paint the sky texture while a Sky Weave block was drawn in the last second (and always until the
 *       texture exists, because Ars's sky render type reads it unconditionally).</li>
 *   <li>Inside that pass, Create: Sky stays out of it (vanilla clouds are drawn into the sky texture instead).</li>
 * </ul>
 */
public final class ArsSkyGate {
    private static final long KEEP_NANOS = 1_000_000_000L;
    /** When a Sky Weave block was last rendered (System.nanoTime). */
    public static volatile long lastSkyBlock = Long.MIN_VALUE / 2;
    /** True while Ars Nouveau's sky texture pass runs. */
    public static boolean inPass;
    private static Field skyTarget;
    private static boolean broken;

    private ArsSkyGate() {
    }

    public static void skyBlockRendered() {
        lastSkyBlock = System.nanoTime();
    }

    /** Whether Ars Nouveau's sky texture pass can be skipped this time. */
    public static boolean skip() {
        String flags = CreateSkyPatches.debugOverride;
        if (flags != null && flags.contains("noarsgate")) {
            return false;
        }
        if (System.nanoTime() - lastSkyBlock < KEEP_NANOS) {
            return false;
        }
        return targetExists();
    }

    private static boolean targetExists() {
        if (broken) {
            return false;
        }
        try {
            if (skyTarget == null) {
                skyTarget = Class.forName("com.hollingsworth.arsnouveau.client.ClientInfo").getField("skyRenderTarget");
            }
            return skyTarget.get(null) != null;
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            broken = true;   // can't tell: let Ars render as usual
            return false;
        }
    }
}
