#!/bin/bash
# Builds Magitech Compat with the plain JDK (no Gradle): compiles against the game's own jars from the launcher's
# libraries folder, runs a quick self-test of the shader-source fix, and writes the jar into modpack1/overrides/mods.
#   bash build.sh
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
JDK="$(ls -d "/c/Program Files/Eclipse Adoptium/"jdk-21* | head -1)/bin"
LIB="/y/.minecraft/libraries"
CP="$LIB/net/minecraft/client/1.21.1-20240808.144430/client-1.21.1-20240808.144430-srg.jar"
CP="$CP;$LIB/net/neoforged/fancymodloader/loader/4.0.45/loader-4.0.45.jar"
CP="$CP;$LIB/net/fabricmc/sponge-mixin/0.16.4+mixin.0.8.7/sponge-mixin-0.16.4+mixin.0.8.7.jar"
CP="$CP;$LIB/org/slf4j/slf4j-api/2.0.9/slf4j-api-2.0.9.jar"
CP="$CP;$LIB/org/ow2/asm/asm-tree/9.7.1/asm-tree-9.7.1.jar;$LIB/org/ow2/asm/asm/9.7.1/asm-9.7.1.jar"
CP="$CP;/y/.minecraft/libraries/org/joml/joml/1.10.9/joml-1.10.9.jar"
CP="$CP;/r/modpack projects/modpack1/curseforge/createsky-0.1.2.jar"   # compile-only: the Create: Sky mixins
CP="$CP;$LIB/org/lwjgl/lwjgl/3.3.3/lwjgl-3.3.3.jar;$LIB/org/lwjgl/lwjgl-opengl/3.3.3/lwjgl-opengl-3.3.3.jar"   # GL calls in the QA depth probe
CP="$CP;$LIB/net/neoforged/neoforge/21.1.267/neoforge-21.1.267-universal.jar;$LIB/net/neoforged/bus/8.0.5/bus-8.0.5.jar;$LIB/net/neoforged/mergetool/2.0.0/mergetool-2.0.0-api.jar"   # render-stage event (Mellow depth capture)
QA="/r/modpack projects/modpack1/exports/portals-0.1.23/qa/mods"   # compile-only jars for the 1.0.5 perf patches (QA instance = the pack's mods)
CP="$CP;$QA/SubtleEffects-neoforge-1.21.1-1.15.3.jar;$QA/kubejs-neoforge-2101.7.2-build.381.jar;$LIB/it/unimi/dsi/fastutil/8.5.15/fastutil-8.5.15.jar"
CP="$(echo "$CP" | tr ';' '
' | while read -r e; do cygpath -m "$e"; done | paste -sd ';')"
VERSION=1.0.6
OUT="$HERE/../../overrides/mods/magitech-compat-$VERSION.jar"
BUILD="$HERE/build"
rm -rf "$BUILD"; mkdir -p "$BUILD/classes" "$BUILD/test"

find "$HERE/src/main/java" -name '*.java' | while read -r f; do printf '"%s"
' "$(cygpath -m "$f")"; done > "$BUILD/sources.txt"
"$JDK/javac" --release 21 -nowarn -proc:none -cp "$CP" -d "$(cygpath -m "$BUILD/classes")" @"$(cygpath -m "$BUILD/sources.txt")"

# Self-test: a Mellow-like source missing the function gets it; a source that defines it is left alone.
cat > "$BUILD/test/SelfTest.java" <<'JAVA'
package magitech.compat;
public class SelfTest {
    static void check(boolean ok, String what) { if (!ok) throw new AssertionError(what); }
    public static void main(String[] a) throws Exception {
        String head = "#version 330 core\nin vec4 iris_Color;\n" + ShaderSourceFixes.CLFIXES_DEFINE + "\n";
        // 1) no definition at all -> pass-through definition right after the define
        String none = head + "void main() {\n    vec4 c = iris_Color;\n}\n";
        String f1 = ShaderSourceFixes.completeClfixesShade(none);
        check(f1.contains(ShaderSourceFixes.PASS_THROUGH) && f1.indexOf(ShaderSourceFixes.PASS_THROUGH) > f1.indexOf(ShaderSourceFixes.CLFIXES_DEFINE), "pass-through after define");
        // 2) defined after use (the Mellow case) -> prototype copied from the header, no pass-through
        String after = head + "void main() {\n    vec4 c = iris_Color;\n}\nvec4 clfixes_shade(vec4 color) {\n    return color * 0.8;\n}\n";
        String f2 = ShaderSourceFixes.completeClfixesShade(after);
        check(f2.contains("vec4 clfixes_shade(vec4 color); // Magitech Compat") && !f2.contains(ShaderSourceFixes.PASS_THROUGH), "prototype for late definition");
        check(f2.indexOf("vec4 clfixes_shade(vec4 color);") < f2.indexOf("void main()"), "prototype before main");
        // 3) defined before the define -> untouched
        String before = "#version 330 core\nvec4 clfixes_shade(vec4 color) { return color; }\nin vec4 iris_Color;\n" + ShaderSourceFixes.CLFIXES_DEFINE + "\nvoid main() {}\n";
        check(ShaderSourceFixes.completeClfixesShade(before) == before, "touched a source declared before the define");
        // 4) unrelated source -> untouched, also through the stream path
        String plain = "#version 330 core\nvoid main() {}\n";
        check(ShaderSourceFixes.completeClfixesShade(plain) == plain, "touched an unrelated source");
        java.io.InputStream s = ShaderSourceFixes.completeClfixesShade(new java.io.ByteArrayInputStream(plain.getBytes("UTF-8")));
        check(new String(s.readAllBytes(), "UTF-8").equals(plain), "stream changed an unrelated source");
        // 5) Create: Sky patches: anchors present -> replaced; unknown file or missing anchor -> unchanged
        String march = String.join(System.lineSeparator().substring(0, 0) + (char) 10, "uniform int uWriteDepthAlways;", "void main() {",
                "    if (uWriteDepthAlways == 1 || acc.a > 0.3) {", "    }", "    fragColor = acc;", "}", "");
        String graded = march; for (CreateSkyPatches.Patch p : CreateSkyPatches.fixes()) graded = graded.replace(p.anchor(), p.replacement());
        check(CreateSkyPatches.patch("cloud_march.glsl", march).equals(graded) && graded.contains("acc = magitechGrade(acc);"), "grade patch applies through patch()");
        String dbg = march;
        for (CreateSkyPatches.Patch p : CreateSkyPatches.debug(java.util.Set.of("passes", "depthalways"))) dbg = dbg.replace(p.anchor(), p.replacement());
        check(dbg.contains("vec3(1.0, 0.15, 0.15)") && dbg.contains("if (true) {"), "debug patches apply");
        check(CreateSkyPatches.patch("unknown.fsh", plain) == plain, "touched an unknown Create: Sky file");
        // 6) Create: Sky's real shaders (from its jar on the classpath): every fix's anchor is there, so all of them go in,
        //    and the half-resolution near layer switches on only because its three patches did
        java.util.Map<String, String> real = new java.util.HashMap<>();
        for (String f : new String[]{"cloud_march.glsl", "near_layer.fsh"}) {
            try (java.io.InputStream in = SelfTest.class.getClassLoader().getResourceAsStream("assets/createsky/shaders/clouds/" + f)) {
                check(in != null, "Create: Sky shader " + f + " not found");
                real.put(f, new String(in.readAllBytes(), "UTF-8"));
            }
        }
        for (CreateSkyPatches.Patch p : CreateSkyPatches.fixes()) {
            check(real.get(p.file()).replace("\r\n", "\n").contains(p.anchor()), "anchor missing in Create: Sky's " + p.file() + ": " + p.why());
        }
        CreateSkyHalfRes.marchPatched = false; CreateSkyHalfRes.compositePatched = false;
        String m = CreateSkyPatches.patch("cloud_march.glsl", real.get("cloud_march.glsl"));
        String n = CreateSkyPatches.patch("near_layer.fsh", real.get("near_layer.fsh"));
        check(CreateSkyHalfRes.marchPatched && CreateSkyHalfRes.compositePatched, "half-resolution patches not all applied");
        check(m.contains("gl_FragCoord.xy * uMagitechNearScale") && m.contains("uniform float uMagitechNearScale;"), "march half-res patch");
        check(n.contains("textureSize(uNearDepth, 0)") && n.contains("uniform sampler2D uMagitechSceneDepth;"), "composite half-res patch");
        check(CreateSkyHalfRes.wanted(), "half resolution not wanted with the patches in");
        CreateSkyPatches.patch("near_layer.fsh", "#version 150\nvoid main() {}\n");
        check(!CreateSkyHalfRes.wanted(), "half resolution still on after the composite patch failed");
        System.out.println("self-test passed");
    }
}
JAVA
"$JDK/javac" --release 21 -nowarn -proc:none -cp "$CP;$(cygpath -m "$BUILD/classes")" -d "$(cygpath -m "$BUILD/test")" "$(cygpath -m "$BUILD/test/SelfTest.java")"
"$JDK/java" -cp "$CP;$(cygpath -m "$BUILD/classes");$(cygpath -m "$BUILD/test")" magitech.compat.SelfTest

# Every mixin class must be listed in its mixin config (an unlisted one silently never applies)
for cfg in "$HERE"/src/main/resources/*.mixins.json; do
    pkg="$(python -I -c "import json,sys; print(json.load(open(sys.argv[1]))['package'])" "$cfg")"
    dir="$BUILD/classes/$(echo "$pkg" | tr . /)"
    for cls in "$dir"/*Mixin.class; do
        [ -f "$cls" ] || continue
        name="$(basename "$cls" .class)"
        grep -q "\"$name\"" "$cfg" || { echo "mixin $name is not listed in $(basename "$cfg")"; exit 1; }
    done
done

cp -r "$HERE/src/main/resources/." "$BUILD/classes/"
printf 'Automatic-Module-Name: magitech_compat\nImplementation-Version: %s\n' "$VERSION" > "$BUILD/manifest.txt"
mkdir -p "$(dirname "$OUT")"
rm -f "$OUT"
(cd "$BUILD/classes" && "$JDK/jar" --create --file "$(cygpath -m "$OUT")" --manifest "$(cygpath -m "$BUILD/manifest.txt")" .)
"$JDK/jar" --list --file "$(cygpath -m "$OUT")"
sha256sum "$OUT"
