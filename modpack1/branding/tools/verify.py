from pathlib import Path
from struct import unpack

from PIL import Image, ImageChops


ART = Path(__file__).resolve().parent.parent / "art"
MAX_BYTES = 8_000_000
SPECS = {
    **{f"menu_bg_{index}.png": ((2560, 1440), "RGB") for index in range(1, 5)},
    "loading_bg.png": ((2560, 1440), "RGB"),
    "logo.png": ((2048, 640), "RGBA"),
    "emblem.png": ((1024, 1024), "RGBA"),
    **{f"icon_{size}.png": ((size, size), "RGBA") for size in (512, 32, 16)},
    **{f"button_{state}.png": ((400, 40), "RGBA")
       for state in ("normal", "hover", "inactive")},
    "preview.png": (None, "RGB"),
}


def verify_png(name, expected_size, expected_mode, button_alpha):
    path = ART / name
    try:
        byte_count = path.stat().st_size
        with path.open("rb") as source:
            header = source.read(29)
        with Image.open(path) as image:
            image.verify()
        with Image.open(path) as image:
            image.load()
            size = f"{image.width}x{image.height}"
            mode = image.mode
            issues = []
            if image.format != "PNG" or len(header) < 29 or header[24] != 8:
                issues.append("expected 8-bit PNG")
            elif unpack(">I", header[8:12])[0] != 13 or header[12:16] != b"IHDR":
                issues.append("invalid PNG header")
            if expected_size and image.size != expected_size:
                issues.append(f"expected {expected_size[0]}x{expected_size[1]}")
            if mode != expected_mode:
                issues.append(f"expected {expected_mode}")
            if byte_count > MAX_BYTES:
                issues.append("over 8 MB")

            alpha_status = "opaque"
            if mode == "RGBA":
                alpha = image.getchannel("A")
                minimum, maximum = alpha.getextrema()
                alpha_status = f"{minimum}-{maximum}"
                if (minimum, maximum) != (0, 255):
                    issues.append("requires transparent and opaque pixels")
                if name == "button_normal.png":
                    button_alpha = alpha
                elif name.startswith("button_") and button_alpha is not None:
                    if alpha.size != button_alpha.size or ImageChops.difference(alpha, button_alpha).getbbox():
                        issues.append("alpha alignment differs from normal")
            elif "transparency" in image.info:
                issues.append("unexpected transparency")

            result = "PASS" if not issues else "FAIL (" + ", ".join(issues) + ")"
            return (size, mode, alpha_status, f"{byte_count / 1024:,.1f}", result), button_alpha
    except (OSError, ValueError, SyntaxError) as error:
        reason = "missing" if isinstance(error, FileNotFoundError) else "unreadable PNG"
        return ("-", "-", "-", "-", f"FAIL ({reason})"), button_alpha


def main():
    rows = [("File", "Size (px)", "Mode", "Alpha", "KiB", "Result")]
    button_alpha = None
    for name, (size, mode) in SPECS.items():
        row, button_alpha = verify_png(name, size, mode, button_alpha)
        rows.append((name, *row))

    try:
        manifest = (ART / "manifest.md").read_text(encoding="utf-8")
        missing = [name for name in SPECS if f"| `{name}` |" not in manifest]
        result = "PASS" if not missing else "FAIL (missing file entries)"
    except (OSError, UnicodeError):
        result = "FAIL (missing or unreadable)"
    rows.append(("manifest.md", "-", "-", "-", "-", result))

    widths = [max(map(len, column)) for column in zip(*rows)]
    for index, row in enumerate(rows):
        print(" | ".join(value.ljust(width) for value, width in zip(row, widths)).rstrip())
        if index == 0:
            print("-+-".join("-" * width for width in widths))
    return int(any(row[-1] != "PASS" for row in rows[1:]))


if __name__ == "__main__":
    raise SystemExit(main())
