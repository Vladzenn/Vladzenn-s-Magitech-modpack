package magitech.compat;

import java.lang.reflect.Array;
import java.lang.reflect.Field;
import java.lang.reflect.Method;
import java.util.Locale;

/**
 * QA helper: Create: Sky ships a GPU timer per render pass ({@code SkyProfile}) but nothing in the mod switches it on or
 * reads it. This turns it on and reports the average GPU time per pass since the last report. Reflection only, so it
 * does nothing (and costs nothing) unless a test script calls it, and Create: Sky stays an optional dependency.
 */
public final class CreateSkyProfiler {
    private static final String[] PARTS = {"depthCopy", "refreshNear", "refreshFar", "refreshHorizon", "surface+dh",
            "drawHorizon", "drawFar", "drawNear", "after", "nearLayer"};

    private CreateSkyProfiler() {
    }

    private static Class<?> profile() throws ClassNotFoundException {
        return Class.forName("com.createsky.client.SkyProfile");
    }

    /** Switches Create: Sky's pass timers on or off. Returns false if Create: Sky isn't there. */
    public static boolean enable(boolean on) {
        try {
            Field f = profile().getDeclaredField("enabled");
            f.setAccessible(true);
            f.setBoolean(null, on);
            return true;
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            return false;
        }
    }

    /** "name=ms ..." for every pass that ran since the last call, plus Create: Sky's CPU time in ms (then reset). */
    public static String report() {
        try {
            Class<?> c = profile();
            Field timersField = c.getDeclaredField("timers");
            timersField.setAccessible(true);
            Object timers = timersField.get(null);
            StringBuilder out = new StringBuilder();
            double total = 0.0;
            for (int i = 0; i < Array.getLength(timers) && i < PARTS.length; i++) {
                Object t = Array.get(timers, i);
                if (t == null) {
                    continue;
                }
                Method avg = t.getClass().getMethod("takeAverage");
                double ms = (Double) avg.invoke(t);
                total += ms;
                out.append(PARTS[i]).append('=').append(String.format(Locale.ROOT, "%.2f", ms)).append(' ');
            }
            Field cpu = c.getDeclaredField("cpuNanos");
            cpu.setAccessible(true);
            long nanos = cpu.getLong(null);
            cpu.setLong(null, 0L);
            out.append(String.format(Locale.ROOT, "gpuTotal=%.2f cpuTotalMs=%.1f", total, nanos / 1.0e6));
            return out.toString();
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            return "unavailable: " + e;
        }
    }
}
