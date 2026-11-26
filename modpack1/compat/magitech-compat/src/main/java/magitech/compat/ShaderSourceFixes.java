package magitech.compat;

import java.io.ByteArrayInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Contraption Lights Fixes (bundled in Contraption Lights) rewrites Iris terrain shaders so Sable sub-levels get
 * directional face shading. It replaces {@code in vec4 iris_Color;} with the same line plus
 * {@code #define iris_Color clfixes_shade(iris_Color)} and adds a {@code clfixes_shade} function elsewhere in the source.
 * With some shader packs (Mellow 3.5) that function is not declared before the code that uses it, so the program fails
 * with {@code undefined variable "clfixes_shade"} and Iris switches shaders off.
 *
 * <p>When the define is present this makes sure {@code clfixes_shade} is declared right after it:</p>
 * <ul>
 *   <li>if the source defines the function after its first use, a forward declaration copied from that definition's own
 *       header is added after the define (legal GLSL; the shading works as Contraption Lights intended);</li>
 *   <li>if the source has no definition at all, a pass-through definition is added instead (the shader compiles and
 *       behaves as if the face-shading tweak were off).</li>
 * </ul>
 * <p>Sources without the define, or that already declare the function before use, pass through byte for byte.
 * With {@code -Dmagitech.compat.dumpShaders=true} every source that mentions clfixes_shade is written to
 * {@code magitech_compat_dumps/} in the game folder (QA only).</p>
 */
public final class ShaderSourceFixes {
    private static final Logger LOG = LoggerFactory.getLogger("Magitech Compat");
    static final String CLFIXES_DEFINE = "#define iris_Color clfixes_shade(iris_Color)";
    static final String PASS_THROUGH = "vec4 clfixes_shade(vec4 magitech_color) { return magitech_color; } // Magitech Compat: Contraption Lights Fixes left this undefined";
    /** A definition or prototype header: return type, name, parameter list. */
    private static final Pattern CLFIXES_HEADER = Pattern.compile("\\b(\\w+)\\s+clfixes_shade\\s*\\(([^;{)]*)\\)\\s*([{;])");
    private static final boolean DUMP = Boolean.getBoolean("magitech.compat.dumpShaders");
    private static int changed;
    private static int dumped;

    private ShaderSourceFixes() {
    }

    /** Returns the shader source with clfixes_shade declared right after the define, or the source unchanged. */
    static String completeClfixesShade(String source) {
        int define = source.indexOf(CLFIXES_DEFINE);
        if (define < 0) {
            return source;
        }
        int lineEnd = source.indexOf('\n', define);
        int insertAt = lineEnd < 0 ? source.length() : lineEnd + 1;
        String prefix = lineEnd < 0 ? source + "\n" : source.substring(0, insertAt);
        String rest = lineEnd < 0 ? "" : source.substring(insertAt);

        Matcher header = CLFIXES_HEADER.matcher(source);
        String definitionReturn = null;
        String definitionParams = null;
        while (header.find()) {
            if (header.start() < define) {
                return source; // declared (prototype or definition) before the define: already fine
            }
            if ("{".equals(header.group(3)) && definitionReturn == null) {
                definitionReturn = header.group(1);
                definitionParams = header.group(2).trim();
            }
        }
        if (definitionReturn == null) {
            return prefix + PASS_THROUGH + "\n" + rest;
        }
        String prototype = definitionReturn + " clfixes_shade(" + definitionParams + "); // Magitech Compat: declared before first use";
        return prefix + prototype + "\n" + rest;
    }

    /** Stream version used by the mixin on {@code Program.compileShaderInternal}. */
    public static InputStream completeClfixesShade(InputStream in) throws IOException {
        if (in == null) {
            return null;
        }
        byte[] bytes = in.readAllBytes();
        String source = new String(bytes, StandardCharsets.UTF_8);
        if (DUMP && source.contains("clfixes_shade")) {
            dump(source);
        }
        String fixed = completeClfixesShade(source);
        if (fixed == source) {
            return new ByteArrayInputStream(bytes);
        }
        changed++;
        LOG.info("Declared clfixes_shade before its first use in a shader patched by Contraption Lights Fixes ({} so far): {}", changed,
                fixed.contains(PASS_THROUGH) ? "pass-through definition added" : "forward declaration added");
        return new ByteArrayInputStream(fixed.getBytes(StandardCharsets.UTF_8));
    }

    private static void dump(String source) {
        try {
            Path dir = Path.of("magitech_compat_dumps");
            Files.createDirectories(dir);
            Path file = dir.resolve("shader_" + (++dumped) + ".glsl");
            Files.writeString(file, source, StandardCharsets.UTF_8);
            int define = source.indexOf(CLFIXES_DEFINE);
            Matcher header = CLFIXES_HEADER.matcher(source);
            String where = header.find() ? "header at " + header.start() + " (" + header.group(3) + ")" : "no header";
            LOG.info("Dumped {} ({} chars): define at {}, {}", file, source.length(), define, where);
        } catch (IOException e) {
            LOG.warn("Could not dump a shader source", e);
        }
    }
}
