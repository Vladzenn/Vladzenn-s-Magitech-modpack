package magitech.compat;

import java.lang.invoke.MethodHandle;
import java.lang.invoke.MethodHandles;
import java.lang.invoke.MethodType;

/**
 * Switches and shared state for the render-thread savings in Magitech Compat 1.0.5 and 1.0.6 (QA profile of Magitech 0.1.31,
 * 2026-11-29, `modpack1/exports/perf-0.1.31`). The first three keep what the player sees the same:
 * <ul>
 * <li>Camera fluid during the ambient-block pass: Atmospherics asks {@code Camera.getFluidInCamera()} for every random
 * block of {@code ClientLevel.animateTick} (~1,300 times a tick; 4.9% of the render thread in QA); the camera does not move
 * during that pass, so the first answer is reused until the pass ends.</li>
 * <li>Subtle Effects' biome effects: see {@link SubtleBiomeEffectsFast}.</li>
 * <li>KubeJS clears and draws its highlight buffers only while something is highlighted.</li>
 * <li>1.0.6, owner's choice: Polytone's post chains (Sunbathing's godrays, lens flare, shadows, depth of field) are skipped
 * while an Iris shader pack is on. This one does change the look under Mellow (no warm glow on clouds near the sun) and
 * buys about 7% FPS there; with shaders off Sunbathing works as before.</li>
 * </ul>
 * {@link #enabled} turns them all off at once, for in-game A/B tests ({@code -Dmagitech.compat.noPerf=true} at launch).
 */
public final class PerfPatches {
    public static volatile boolean enabled = !Boolean.getBoolean("magitech.compat.noPerf");

    private PerfPatches() {
    }

    // ------------------------------------------------------------------ camera fluid during the ambient-block pass
    private static Thread ambientThread;
    private static Object ambientCamera;
    private static Object ambientFog;

    public static void beginAmbientPass() {
        ambientCamera = null;
        ambientFog = null;
        ambientThread = enabled ? Thread.currentThread() : null;
    }

    public static void endAmbientPass() {
        ambientThread = null;
        ambientCamera = null;
        ambientFog = null;
    }

    /** The fog type already worked out for this camera in the current ambient pass, or null. */
    public static Object cachedFog(Object camera) {
        return ambientThread == Thread.currentThread() && ambientCamera == camera ? ambientFog : null;
    }

    public static void rememberFog(Object camera, Object fog) {
        if (ambientThread == Thread.currentThread() && fog != null) {
            ambientCamera = camera;
            ambientFog = fog;
        }
    }

    // ------------------------------------------------------------------ Iris shader pack in use (for Polytone)
    private static MethodHandle irisInUse;
    private static boolean irisLooked;

    /** True while an Iris shader pack is rendering; false without Iris or if its API can't be reached. */
    public static boolean shaderPackInUse() {
        if (!irisLooked) {
            irisLooked = true;
            try {
                Class<?> api = Class.forName("net.irisshaders.iris.api.v0.IrisApi");
                Object instance = api.getMethod("getInstance").invoke(null);
                irisInUse = MethodHandles.publicLookup().findVirtual(api, "isShaderPackInUse", MethodType.methodType(boolean.class))
                        .bindTo(instance);
            } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
                irisInUse = null;
            }
        }
        if (irisInUse == null) {
            return false;
        }
        try {
            return (boolean) irisInUse.invokeExact();
        } catch (Throwable t) {
            irisInUse = null;
            return false;
        }
    }
}
