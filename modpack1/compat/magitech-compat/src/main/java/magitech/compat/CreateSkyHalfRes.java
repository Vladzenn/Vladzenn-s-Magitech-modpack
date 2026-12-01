package magitech.compat;

/**
 * Half-resolution near clouds. Create: Sky traces the nearby cloud volume for every screen pixel into a "near layer"
 * and composites it over the scene; that trace is the largest part of its GPU time (1.5-1.8 ms of ~3.1 ms on a GTX 1660
 * SUPER at 1080p, QA 2026-11-28). Trace it at half width and half height (a quarter of the pixels) and upsample it in
 * the composite: bilinear colour, nearest cloud depth, and a full-resolution depth test against the scene, so the
 * edges where clouds pass behind terrain stay sharp.
 *
 * <p>Only switched on when both shader patches it needs went in (see {@link CreateSkyPatches}); QA flag
 * {@code fullresnear} turns it off.
 */
public final class CreateSkyHalfRes {
    /** Set by {@link CreateSkyPatches#patch} when the shader patches went in on the last shader load. */
    static volatile boolean marchPatched;
    static volatile boolean compositePatched;

    /** Latched once a frame when Create: Sky sizes its near layer, so every pass of that frame agrees. */
    public static boolean activeThisFrame;
    public static int nearWidth;
    public static int nearHeight;
    /** The scene depth texture the cloud trace used this frame (for the composite's depth test). */
    public static int sceneDepth;
    /** The Create: Sky program most recently put in use (a {@code com.createsky.client.gl.GlProgram}). */
    public static Object currentProgram;

    private CreateSkyHalfRes() {
    }

    /** Whether half resolution should be used (patches in, not turned off for QA). */
    public static boolean wanted() {
        if (!marchPatched || !compositePatched) {
            return false;
        }
        String flags = CreateSkyPatches.debugOverride;
        return flags == null || !flags.contains("fullresnear");
    }

    /** Called with the size Create: Sky wants for the near layer; returns the size to use and latches the frame state. */
    public static int width(int full) {
        activeThisFrame = wanted();
        nearWidth = activeThisFrame ? (full + 1) / 2 : full;
        return nearWidth;
    }

    public static int height(int full) {
        nearHeight = activeThisFrame ? (full + 1) / 2 : full;
        return nearHeight;
    }

    /** Near-layer texels per screen pixel, for the shaders. */
    public static float scale() {
        return activeThisFrame ? 0.5F : 1.0F;
    }
}
