package magitech.compat;

import java.lang.reflect.Field;
import java.lang.reflect.Method;

import org.joml.Matrix4f;

/**
 * What Create: Sky needs from Iris to place its clouds against the terrain under a shader pack. Reflection only (Iris is
 * an optional dependency). Every lookup is cached and fails soft: on any problem the caller keeps Create: Sky's own value.
 *
 * <ul>
 *   <li>{@link #sceneDepthTexture()}: under Iris the game's own depth buffer is empty when Create: Sky draws (Iris
 *       renders the world into its own targets), so its "distance to the terrain" sees nothing. Iris keeps a copy of the
 *       scene depth taken before translucents; that is the terrain and entities the clouds should sit behind.</li>
 *   <li>{@link #dhProjection()}: under Iris, Distant Horizons is drawn by Iris's own DH programs with Iris's DH
 *       projection, not the projection DH's render event reports. Rebuilding DH distances with the event's matrix gave
 *       0 blocks over land, which cut every cloud in front of the LODs.</li>
 * </ul>
 */
public final class CreateSkyIris {
    private static Method getPipelineManager;
    private static Method getPipelineNullable;
    private static Field renderTargets;
    private static Method dhGetProjection;
    private static boolean broken;

    private CreateSkyIris() {
    }

    /** Iris's pre-translucent scene depth texture, or 0 if unavailable. */
    public static int sceneDepthTexture() {
        if (broken) {
            return 0;
        }
        try {
            if (getPipelineManager == null) {
                Class<?> iris = Class.forName("net.irisshaders.iris.Iris");
                getPipelineManager = iris.getMethod("getPipelineManager");
            }
            Object manager = getPipelineManager.invoke(null);
            if (getPipelineNullable == null) {
                getPipelineNullable = manager.getClass().getMethod("getPipelineNullable");
            }
            Object pipeline = getPipelineNullable.invoke(manager);
            if (pipeline == null) {
                return 0;
            }
            Field rt = renderTargets;
            if (rt == null || !rt.getDeclaringClass().isInstance(pipeline)) {
                rt = null;
                for (Class<?> k = pipeline.getClass(); k != null && rt == null; k = k.getSuperclass()) {
                    try {
                        rt = k.getDeclaredField("renderTargets");
                    } catch (NoSuchFieldException ignored) {
                        // superclass
                    }
                }
                if (rt == null) {
                    return 0;   // not Iris's normal pipeline (vanilla/fixed pipeline): nothing to offer
                }
                rt.setAccessible(true);
                renderTargets = rt;
            }
            Object targets = rt.get(pipeline);
            String getter = "getDepthTextureNoTranslucents";
            String flags = CreateSkyPatches.debugOverride;
            if (flags != null && flags.contains("irisdepth=hand")) {
                getter = "getDepthTextureNoHand";
            }
            Object depth = targets.getClass().getMethod(getter).invoke(targets);
            return depth == null ? 0 : (Integer) depth.getClass().getMethod("getTextureId").invoke(depth);
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            broken = true;
            return 0;
        }
    }

    /** The projection Iris draws Distant Horizons with, or null. */
    public static Matrix4f dhProjection() {
        try {
            if (dhGetProjection == null) {
                dhGetProjection = Class.forName("net.irisshaders.iris.compat.dh.DHCompat").getMethod("getProjection");
            }
            return (Matrix4f) dhGetProjection.invoke(null);
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            return null;
        }
    }
}
