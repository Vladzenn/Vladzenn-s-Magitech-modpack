package magitech.compat;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.List;
import java.util.HashMap;
import java.util.Locale;
import java.util.Map;
import java.util.Set;

import net.neoforged.fml.loading.FMLPaths;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;

/**
 * Text patches for Create: Sky's cloud shaders, applied as Create: Sky reads each GLSL file from its resources
 * ({@code GlProgram.read}). Only our own snippets live here: every patch names a short anchor line in the original
 * file and what to put in its place, and is skipped (with a log line) when the anchor is missing, so a Create: Sky
 * update degrades to "unpatched" instead of breaking its shaders.
 *
 * <p>QA only: {@code magitech_compat/createsky-debug.txt} in the game folder can hold comma-separated debug flags
 * ({@code passes, nodh, noshafts, noshadow, depthalways}); they are read every time Create: Sky reloads its
 * programs, so a test script can switch them and call {@code SkyRenderer.reload} without restarting.</p>
 */
public final class CreateSkyPatches {
    private static final Logger LOG = LoggerFactory.getLogger("Magitech Compat");

    record Patch(String file, String anchor, String replacement, String why) {
    }

    private CreateSkyPatches() {
    }

    /** Mellow grade defaults; a QA script can override each with "name=value" tokens. */
    static final Map<String, String> GRADE = Map.of(
            "sat", "0.40",        // keep 40% of the cloud colour's saturation (Create: Sky's shader-pack tint is cyan)
            "exposure", "0.86",   // Mellow's image sits lower than Create: Sky's full-white tops
            "shoulder", "0.12",   // soft roll-off so lit tops don't clip
            "haze", "1.35",       // distance haze toward the horizon colour, x Create: Sky's own amount (1.6 looked ghostly)
            "soft", "24.0");      // blocks over which a cloud fades out where it meets terrain (soft contact, like mist)

    static final String HALF_DECLARATION = "half-resolution near clouds (declaration)";
    static final String HALF_LOOKUP = "half-resolution near clouds (lookup behind the near layer)";
    static final String HALF_COMPOSITE_WHY = "half-resolution near clouds (upsampling composite)";

    /** Create: Sky 0.1.2's near-layer composite, as shipped. */
    static final String NEAR_COMPOSITE = String.join("\n",
            "out vec4 fragColor;",
            "",
            "void main() {",
            "    ivec2 px = ivec2(gl_FragCoord.xy);",
            "    float depth = texelFetch(uNearDepth, px, 0).r;",
            "    if (depth > 1.5) {",
            "        discard;",
            "    }",
            "    gl_FragDepth = depth;",
            "    fragColor = texelFetch(uNearColor, px, 0);",
            "}");

    /** The composite for a near layer at 1/uMagitechNearScale of the screen size (the shipped one at scale 1). */
    static final String HALF_COMPOSITE = String.join("\n",
            "out vec4 fragColor;",
            "",
            "// Magitech Compat: the near layer can be traced at half resolution. Upsample it: bilinear colour (premultiplied,",
            "// so cloud edges fade softly), the nearest cloud depth of the four texels, and a full-resolution test against the",
            "// scene depth so clouds passing behind terrain keep a sharp edge.",
            "uniform float uMagitechNearScale;",
            "uniform sampler2D uMagitechSceneDepth;",
            "uniform int uMagitechDepthTest;",
            "",
            "void main() {",
            "    if (!(uMagitechNearScale < 0.99)) {",
            "        ivec2 px = ivec2(gl_FragCoord.xy);",
            "        float depth = texelFetch(uNearDepth, px, 0).r;",
            "        if (depth > 1.5) {",
            "            discard;",
            "        }",
            "        gl_FragDepth = depth;",
            "        fragColor = texelFetch(uNearColor, px, 0);",
            "        return;",
            "    }",
            "    ivec2 last = textureSize(uNearDepth, 0) - 1;",
            "    vec2 src = gl_FragCoord.xy * uMagitechNearScale - 0.5;",
            "    vec2 cell = floor(src);",
            "    vec2 f = src - cell;",
            "    ivec2 p0 = clamp(ivec2(cell), ivec2(0), last);",
            "    ivec2 p1 = clamp(ivec2(cell) + 1, ivec2(0), last);",
            "    ivec2 p10 = ivec2(p1.x, p0.y);",
            "    ivec2 p01 = ivec2(p0.x, p1.y);",
            "    float depth = min(min(texelFetch(uNearDepth, p0, 0).r, texelFetch(uNearDepth, p10, 0).r),",
            "                      min(texelFetch(uNearDepth, p01, 0).r, texelFetch(uNearDepth, p1, 0).r));",
            "    if (depth > 1.5) {",
            "        discard;",
            "    }",
            "    if (uMagitechDepthTest == 1 && depth > texelFetch(uMagitechSceneDepth, ivec2(gl_FragCoord.xy), 0).r) {",
            "        discard;",
            "    }",
            "    vec4 c = mix(mix(texelFetch(uNearColor, p0, 0), texelFetch(uNearColor, p10, 0), f.x),",
            "                 mix(texelFetch(uNearColor, p01, 0), texelFetch(uNearColor, p1, 0), f.x), f.y);",
            "    if (!(c.a > 0.001)) {",
            "        discard;",
            "    }",
            "    gl_FragDepth = depth;",
            "    fragColor = c;",
            "}");

    /** Patches that always apply (the fixes), with the grade values to use. */
    static List<Patch> fixes(Map<String, String> params) {
        String sat = params.getOrDefault("sat", GRADE.get("sat"));
        String exposure = params.getOrDefault("exposure", GRADE.get("exposure"));
        String shoulder = params.getOrDefault("shoulder", GRADE.get("shoulder"));
        String haze = params.getOrDefault("haze", GRADE.get("haze"));
        String soft = params.getOrDefault("soft", GRADE.get("soft"));
        String contact = String.join("\n",
                "    // Magitech Compat: soft contact. Create: Sky's voxels stop hard at the terrain, so where a cloud touches a",
                "    // hill or a forest canopy it turns into slabs cut by leaves and ridgelines. Fade it out over the last",
                "    // blocks before the ground behind it instead, the way real cloud thins into mist against a slope.",
                "    if (hitT > 0.0 && sceneDist < 1.0e19 && " + soft + " > 0.0) {",
                "        float magitechSoft = " + soft + " + 0.02 * hitT * uBlockSize;",
                "        acc *= smoothstep(0.0, magitechSoft, sceneDist - hitT * uBlockSize);",
                "    }",
                "    if (!(acc.a >= 0.003) || !(acc.r + acc.g + acc.b >= 0.0)) {");
        String grade = String.join("\n",
                "#include \"dh.glsl\"",
                "// Magitech Compat: over a shader pack Create: Sky draws after the pack's own colour grade, so match it here",
                "uniform int uMagitechShaders;",
                "vec4 magitechGrade(vec4 acc) {",
                "    if (uMagitechShaders != 1 || !(acc.a > 0.0)) return acc;",
                "    vec3 c = acc.rgb / acc.a;",
                "    float l = dot(c, vec3(0.2126, 0.7152, 0.0722));",
                "    c = mix(vec3(l), c, " + sat + ") * " + exposure + ";",
                "    c = c * (1.0 + " + shoulder + ") / (1.0 + " + shoulder + " * c);",
                "    return vec4(c * acc.a, acc.a);",
                "}",
                "float magitechHaze(float h) { return uMagitechShaders == 1 ? min(1.0, h * " + haze + ") : h; }");
        return List.of(
                new Patch("cloud_march.glsl", "uniform vec2 uScreenSize;", "uniform vec2 uScreenSize;\nuniform float uMagitechNearScale;",
                        HALF_DECLARATION),
                new Patch("cloud_march.glsl", "        ivec2 px = ivec2(gl_FragCoord.xy);",
                        "        ivec2 px = ivec2(gl_FragCoord.xy * uMagitechNearScale);", HALF_LOOKUP),
                new Patch("near_layer.fsh", NEAR_COMPOSITE, HALF_COMPOSITE, HALF_COMPOSITE_WHY),
                new Patch("cloud_march.glsl", "    if (!(acc.a >= 0.003) || !(acc.r + acc.g + acc.b >= 0.0)) {", contact,
                        "soft contact with terrain"),
                new Patch("cloud_march.glsl", "#include \"dh.glsl\"", grade, "Mellow colour grade (declarations)"),
                new Patch("cloud_march.glsl", "col = mix(col, uFogColor, (1.0 - exp(-dist / uHazeDistance)) * uHazeMax);",
                        "col = mix(col, uFogColor, magitechHaze((1.0 - exp(-dist / uHazeDistance)) * uHazeMax));",
                        "stronger distance haze over a shader pack"),
                new Patch("cloud_march.glsl", "    fragColor = acc;\n}", "    acc = magitechGrade(acc);\n    fragColor = acc;\n}",
                        "Mellow colour grade (applied)"));
    }

    static List<Patch> fixes() {
        return fixes(Map.of());
    }

    private static volatile Object irisApi;
    private static volatile java.lang.reflect.Method irisInUse;
    private static volatile boolean irisMissing;

    /** Whether Iris has a shader pack on (false without Iris). Reflection, so Iris isn't a compile dependency. */
    public static boolean shaderPackInUse() {
        if (irisMissing) {
            return false;
        }
        try {
            if (irisInUse == null) {
                Class<?> api = Class.forName("net.irisshaders.iris.api.v0.IrisApi");
                irisApi = api.getMethod("getInstance").invoke(null);
                irisInUse = api.getMethod("isShaderPackInUse");
            }
            return (Boolean) irisInUse.invoke(irisApi);
        } catch (ReflectiveOperationException | RuntimeException | LinkageError e) {
            irisMissing = true;
            return false;
        }
    }

    /** QA debug patches, selected by flag. */
    static List<Patch> debug(Set<String> flags) {
        List<Patch> out = new ArrayList<>();
        if (flags.contains("passes")) {
            out.add(new Patch("cloud_march.glsl", "    fragColor = acc;\n}",
                    "#ifdef NEAR_LAYER\n    acc.rgb = vec3(1.0, 0.15, 0.15) * acc.a;\n#else\n    acc.rgb = vec3(0.15, 1.0, 0.15) * acc.a;\n#endif\n    fragColor = acc;\n}",
                    "debug: near layer red, main pass green"));
        }
        if (flags.contains("nodh")) {
            out.add(new Patch("dh.glsl", "return uDhActive == 1 ? texture(uDhStable, uv).xy : vec2(0.0);",
                    "return vec2(0.0);", "debug: ignore Distant Horizons depth"));
        }
        if (flags.contains("noshafts")) {
            out.add(new Patch("shafts.fsh", "void main() {",
                    "void main() {\n    fragColor = vec4(0.0, 0.0, 0.0, 1.0);\n    if (uSteps >= 0) return;", "debug: no light shafts, haze or rain veil"));
        }
        if (flags.contains("noshadow")) {
            out.add(new Patch("ground_shadow.fsh", "void main() {",
                    "void main() {\n    fragColor = vec4(1.0);\n    if (uCloudBase > -1.0e9) return;", "debug: no cloud shadows on the ground"));
        }
        if (flags.contains("depthalways")) {
            out.add(new Patch("cloud_march.glsl", "if (uWriteDepthAlways == 1 || acc.a > 0.3) {",
                    "if (true) {", "debug: clouds always write their own depth"));
        }
        if (flags.contains("depthviz")) {
            // Paint the near layer with the raw scene depth the trace samples: red = depth, green = 1 where depth < 1.
            out.add(new Patch("cloud_march.glsl", "    vec2 dhHere = dhStable(uv);",
                    "    vec2 dhHere = dhStable(uv);\n"
                            + "#ifdef NEAR_LAYER\n"
                            + "    fragColor = vec4(depth, depth < 1.0 ? 1.0 : 0.0, 0.0, 1.0);\n"
                            + "    nearDepth = 0.0;\n"
                            + "    return;\n"
                            + "#endif",
                    "debug: raw depth visualisation"));
        }
        if (flags.contains("distviz")) {
            // Paint the near layer with the distances Create: Sky works from: red = distance to terrain from the scene
            // depth (/1024 blocks), green = Distant Horizons distance (/1024), blue = DH weight. Opaque, in front of everything.
            out.add(new Patch("cloud_march.glsl", "    vec2 dhHere = dhStable(uv);",
                    "    vec2 dhHere = dhStable(uv);\n"
                            + "#ifdef NEAR_LAYER\n"
                            + "    fragColor = vec4(clamp(sceneDist / 1024.0, 0.0, 1.0), clamp(dhHere.y / 1024.0, 0.0, 1.0), clamp(dhHere.x, 0.0, 1.0), 1.0);\n"
                            + "    nearDepth = 0.0;\n"
                            + "    return;\n"
                            + "#endif",
                    "debug: distance visualisation"));
        }
        return out;
    }

    /** QA only: when set (e.g. from a test script), used instead of the debug file. */
    public static volatile String debugOverride;

    static Set<String> debugFlags() {
        Set<String> flags = new HashSet<>();
        String override = debugOverride;
        if (override != null) {
            for (String f : override.split("[,\\s]+")) {
                if (!f.isBlank()) {
                    flags.add(f.trim().toLowerCase(Locale.ROOT));
                }
            }
            return flags;
        }
        try {
            Path file = FMLPaths.GAMEDIR.get().resolve("magitech_compat").resolve("createsky-debug.txt");
            if (Files.isRegularFile(file)) {
                for (String f : Files.readString(file, StandardCharsets.UTF_8).split("[,\\s]+")) {
                    if (!f.isBlank()) {
                        flags.add(f.trim().toLowerCase(Locale.ROOT));
                    }
                }
            }
        } catch (IOException | RuntimeException | LinkageError e) {   // LinkageError: outside the game (self-test)
            LOG.warn("Couldn't read the Create: Sky debug flags", e);
        }
        return flags;
    }

    /** Returns the patched source of one Create: Sky shader file (by its file name), or the source unchanged. */
    public static String patch(String name, String source) {
        if (source == null || name == null) {
            return source;
        }
        String file = name.substring(name.lastIndexOf('/') + 1);
        Set<String> flags = new HashSet<>();
        Map<String, String> params = new HashMap<>();
        for (String f : debugFlags()) {
            int eq = f.indexOf('=');
            if (eq > 0 && f.substring(eq + 1).matches("-?[0-9]+(\\.[0-9]+)?")) {
                params.put(f.substring(0, eq), f.substring(eq + 1).contains(".") ? f.substring(eq + 1) : f.substring(eq + 1) + ".0");
            } else if (eq < 0) {
                flags.add(f);
            }
        }
        List<Patch> patches = new ArrayList<>(flags.contains("nofix") ? List.of() : fixes(params));
        if (!flags.isEmpty()) {
            patches.addAll(debug(flags));
        }
        String out = source.replace("\r\n", "\n");
        boolean changed = false;
        Set<String> applied = new HashSet<>();
        for (Patch p : patches) {
            if (!p.file().equals(file)) {
                continue;
            }
            int at = out.indexOf(p.anchor());
            if (at < 0) {
                LOG.warn("Create: Sky shader {} changed; skipped the patch '{}'", file, p.why());
                continue;
            }
            out = out.substring(0, at) + p.replacement() + out.substring(at + p.anchor().length());
            changed = true;
            applied.add(p.why());
            LOG.info("Create: Sky shader {}: {}", file, p.why());
        }
        // Half-resolution near clouds need all three shader patches; without them the near layer stays full size.
        if (file.equals("cloud_march.glsl")) {
            CreateSkyHalfRes.marchPatched = applied.contains(HALF_DECLARATION) && applied.contains(HALF_LOOKUP);
        } else if (file.equals("near_layer.fsh")) {
            CreateSkyHalfRes.compositePatched = applied.contains(HALF_COMPOSITE_WHY);
        }
        return changed ? out : source;
    }
}
