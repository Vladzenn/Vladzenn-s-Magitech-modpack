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
CP="$(echo "$CP" | tr ';' '
' | while read -r e; do cygpath -m "$e"; done | paste -sd ';')"
VERSION=1.0.1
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
        System.out.println("self-test passed");
    }
}
JAVA
"$JDK/javac" --release 21 -nowarn -proc:none -cp "$CP;$(cygpath -m "$BUILD/classes")" -d "$(cygpath -m "$BUILD/test")" "$(cygpath -m "$BUILD/test/SelfTest.java")"
"$JDK/java" -cp "$CP;$(cygpath -m "$BUILD/classes");$(cygpath -m "$BUILD/test")" magitech.compat.SelfTest

cp -r "$HERE/src/main/resources/." "$BUILD/classes/"
printf 'Automatic-Module-Name: magitech_compat\nImplementation-Version: %s\n' "$VERSION" > "$BUILD/manifest.txt"
mkdir -p "$(dirname "$OUT")"
rm -f "$OUT"
(cd "$BUILD/classes" && "$JDK/jar" --create --file "$(cygpath -m "$OUT")" --manifest "$(cygpath -m "$BUILD/manifest.txt")" .)
"$JDK/jar" --list --file "$(cygpath -m "$OUT")"
sha256sum "$OUT"
