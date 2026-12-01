package magitech.compat;

import java.lang.reflect.Method;

import com.mojang.blaze3d.pipeline.RenderTarget;

/**
 * Immersive Portals switches the game's main framebuffer to a depth+stencil buffer (it needs stencil to draw portals).
 * Create: Sky copies the scene depth with a framebuffer blit into a plain depth buffer, and OpenGL refuses a depth blit
 * between different formats: the copy stays empty, so with shaders off every cloud thought the terrain was right at
 * the camera's eye. Give each copy the same buffer format as the target it copies, through Immersive Portals' own switch
 * (so both buffers are made by the same code). Reflection only; does nothing without Immersive Portals.
 */
public final class DepthCopies {
    private static Method getStencil;
    private static Method setStencil;
    private static boolean missing;

    private DepthCopies() {
    }

    /** Before {@code copy.copyDepthFrom(main)}: make the copy's depth buffer format match the main target's. */
    public static void matchFormat(RenderTarget copy, RenderTarget main) {
        if (missing || copy == null || main == null) {
            return;
        }
        String flags = CreateSkyPatches.debugOverride;
        if (flags != null && flags.contains("noipfix")) {
            return;
        }
        try {
            if (getStencil == null) {
                Class<?> duck = Class.forName("qouteall.imm_ptl.core.ducks.IEFrameBuffer");
                setStencil = duck.getMethod("ip_setIsStencilBufferEnabledAndReload", boolean.class);
                getStencil = duck.getMethod("ip_getIsStencilBufferEnabled");
            }
            boolean want = (Boolean) getStencil.invoke(main);
            if ((Boolean) getStencil.invoke(copy) != want) {
                setStencil.invoke(copy, want);   // resizes (recreates) the copy's buffers in the new format
            }
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            missing = true;
        }
    }
}
