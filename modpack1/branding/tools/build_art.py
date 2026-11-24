from math import cos, pi, sin
from pathlib import Path
from random import Random

from PIL import Image, ImageChops, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps


ART = Path(__file__).resolve().parent.parent / "art"
RAW = ART / "raw"
LANCZOS = Image.Resampling.LANCZOS
FONT_DIR = Path(r"C:\Windows\Fonts")
BACKGROUNDS = {
    "menu_bg_1": "colony_golden_hour",
    "menu_bg_2": "airship_cloud_sea",
    "menu_bg_3": "magitech_workshop",
    "menu_bg_4": "night_expedition",
    "loading_bg": "walnut_violet_blueprint",
}


def save(image, filename, directory=ART):
    image.save(directory / filename, optimize=True)


def finish_backgrounds():
    for name, raw_name in BACKGROUNDS.items():
        with Image.open(RAW / f"{raw_name}.png") as source:
            # Fit uses a centered 16:9 crop and keeps the original proportions.
            background = ImageOps.fit(source.convert("RGB"), (2560, 1440), LANCZOS)
        save(background, f"{name}.png")


def finish_emblem():
    with Image.open(RAW / "brass_airship_emblem.png") as source:
        badge = source.convert("RGBA")
    # Clear extremely faint specks in the transparent margin and keep the
    # partial coverage of the actual silhouette for smooth compositing.
    badge.putalpha(badge.getchannel("A").point(lambda value: 0 if value < 16 else value))
    badge = badge.crop(badge.getbbox(alpha_only=True))
    badge.thumbnail((944, 944), LANCZOS)
    result = Image.new("RGBA", (1024, 1024))
    result.alpha_composite(badge, ((1024 - badge.width) // 2, (1024 - badge.height) // 2))
    save(result, "emblem.png")
    return result


def gradient(size, stops):
    width, height = size
    image = Image.new("RGB", size)
    draw = ImageDraw.Draw(image)
    for (start, low), (end, high) in zip(stops, stops[1:]):
        top = round(start * (height - 1))
        bottom = round(end * (height - 1))
        for y in range(top, bottom + 1):
            blend = (y - top) / max(1, bottom - top)
            color = tuple(round(a + (b - a) * blend) for a, b in zip(low, high))
            draw.line((0, y, width - 1, y), fill=color)
    return image


def lay(canvas, color, alpha, position=(0, 0)):
    layer = Image.new("RGBA", alpha.size, color) if isinstance(color, tuple) else color.convert("RGBA")
    layer.putalpha(alpha)
    canvas.alpha_composite(layer, position)


def text_mask(text, size):
    font = ImageFont.truetype(FONT_DIR / "bahnschrift.ttf", 480)
    font.set_variation_by_name("Bold")
    left, top, right, bottom = font.getbbox(text)
    mask = Image.new("L", (right - left + 8, bottom - top + 8))
    ImageDraw.Draw(mask).text((4 - left, 4 - top), text, font=font, fill=255)
    return mask.crop(mask.getbbox()).resize(size, LANCZOS)


def shift(mask, x, y):
    moved = Image.new("L", mask.size)
    moved.paste(mask, (x, y))
    return moved


def brass_letters(text, size, seed):
    width, height = size
    margin = 20
    mask = Image.new("L", (width + 2 * margin, height + 2 * margin))
    mask.paste(text_mask(text, size), (margin, margin))
    output = Image.new("RGBA", mask.size)
    edge = mask.filter(ImageFilter.MaxFilter(9))
    lay(output, (34, 16, 13, 255), shift(edge, 7, 12))
    lay(output, (100, 45, 23, 255), shift(edge, 5, 9))
    lay(output, (152, 73, 32, 255), shift(edge, 3, 6))
    lay(output, (184, 115, 51, 255), edge)
    crown = gradient(mask.size, (
        (0.00, (255, 239, 163)),
        (0.23, (244, 206, 108)),
        (0.44, (203, 149, 49)),
        (0.47, (174, 114, 35)),
        (0.63, (233, 185, 72)),
        (0.82, (201, 141, 42)),
        (1.00, (164, 99, 25)),
    ))
    rng = Random(seed)
    grain = Image.new("L", (mask.width // 2, mask.height // 2))
    grain.putdata([rng.randint(109, 147) for _ in range(grain.width * grain.height)])
    crown = ImageChops.soft_light(crown, grain.resize(mask.size, LANCZOS).convert("RGB"))
    lay(output, crown, mask)

    top_edge = ImageChops.subtract(mask, shift(mask, 2, 4)).point(lambda value: value * 3 // 4)
    low_edge = ImageChops.subtract(mask, shift(mask, -3, -5))
    lay(output, (255, 239, 179, 255), top_edge)
    lay(output, (121, 65, 25, 255), low_edge)

    inner = mask.filter(ImageFilter.MinFilter(15))
    trace = Image.new("L", mask.size)
    nodes = Image.new("L", mask.size)
    path = ImageDraw.Draw(trace)
    details = ImageDraw.Draw(nodes)
    for x in range(36, width, max(37, height // 3)):
        y = rng.randint(height // 4, height * 4 // 5) + margin
        run = rng.randint(11, max(13, height // 7))
        elbow = rng.randint(8, max(10, height // 12))
        path.line((x - 5, y, x + run, y, x + run + elbow, y - elbow, x + run + elbow + 10, y - elbow),
                  fill=rng.randint(90, 165), width=2)
        details.rectangle((x - 6, y - 1, x - 3, y + 2), fill=176)
    traces = ImageChops.multiply(trace, inner)
    lay(output, (94, 48, 29, 255), traces)
    lay(output, (234, 166, 89, 255), ImageChops.multiply(shift(trace, 0, 2), inner))
    lay(output, (109, 63, 166, 255), ImageChops.multiply(traces.filter(ImageFilter.GaussianBlur(2)), inner))
    lay(output, (96, 243, 214, 255), ImageChops.multiply(nodes, inner))
    return output, margin


def render_logo(emblem):
    artwork = Image.new("RGBA", (2048, 640))
    badge = emblem.crop(emblem.getbbox(alpha_only=True))
    badge.thumbnail((570, 570), LANCZOS)
    artwork.alpha_composite(badge, (61, (640 - badge.height) // 2))
    # Both lines use the same x-coordinate for the brass letter faces.
    for text, size, y, seed in (
        ("VLADZENN'S", (670, 104), 135, 161),
        ("MAGITECH", (1304, 236), 261, 314),
    ):
        lettering, margin = brass_letters(text, size, seed)
        artwork.alpha_composite(lettering, (676 - margin, y - margin))
    shadow = shift(artwork.getchannel("A"), 3, 8)
    shadow = shadow.filter(ImageFilter.GaussianBlur(8)).point(lambda value: value * 55 // 100)
    logo = Image.new("RGBA", artwork.size)
    lay(logo, (21, 12, 19, 255), shadow)
    logo.alpha_composite(artwork)
    save(logo, "brass_magitech_wordmark.png", RAW)
    save(logo, "logo.png")


def gear_points(center, root, tip):
    points = []
    for tooth in range(6):
        for offset, radius in ((-30, root), (-17, root), (-14, tip), (14, tip), (17, root), (30, root)):
            theta = (tooth * 60 + offset - 90) * pi / 180
            points.append((round(center + radius * cos(theta)), round(center + radius * sin(theta))))
    return points


def render_icon():
    size = (1024, 1024)
    center = 512
    artwork = Image.new("RGBA", size)
    ring = Image.new("L", size)
    ImageDraw.Draw(ring).polygon(gear_points(center, 417, 481), fill=255)
    lay(artwork, (94, 37, 20, 255), ring)
    face = Image.new("L", size)
    ImageDraw.Draw(face).polygon(gear_points(center, 396, 458), fill=255)
    bronze = gradient(size, (
        (0.0, (255, 237, 147)),
        (0.30, (252, 202, 88)),
        (0.54, (204, 137, 37)),
        (0.82, (240, 185, 61)),
        (1.0, (170, 86, 22)),
    ))
    lay(artwork, bronze, face)
    draw = ImageDraw.Draw(artwork)
    draw.ellipse((146, 146, 878, 878), fill=(250, 205, 101))
    draw.ellipse((170, 170, 854, 854), fill=(104, 52, 34))
    draw.ellipse((194, 194, 830, 830), fill=(32, 10, 60))
    draw.ellipse((218, 218, 806, 806), fill=(55, 22, 101))

    light = Image.new("L", size)
    glyph = ImageDraw.Draw(light)
    glyph.line([(512, 260), (755, 512), (512, 764), (269, 512), (512, 260)],
               fill=255, width=45, joint="curve")
    glyph.polygon([(512, 397), (627, 512), (512, 627), (397, 512)], fill=255)
    lay(artwork, (27, 203, 185, 255), light.filter(ImageFilter.GaussianBlur(32)))
    lay(artwork, (46, 228, 205, 255), light)
    ImageDraw.Draw(artwork).polygon([(512, 434), (590, 512), (512, 590), (434, 512)],
                                    fill=(183, 255, 237, 255))
    save(artwork, "six_tooth_launcher_gear.png", RAW)
    launcher = artwork.resize((512, 512), LANCZOS)
    save(launcher, "icon_512.png")
    for edge in (32, 16):
        save(launcher.resize((edge, edge), LANCZOS), f"icon_{edge}.png")


def render_buttons():
    size = (400, 40)
    alpha = Image.new("L", size)
    ImageDraw.Draw(alpha).polygon(
        [(2, 0), (397, 0), (399, 2), (399, 37), (397, 39), (2, 39), (0, 37), (0, 2)],
        fill=255,
    )
    wood = Image.new("RGB", (388, 28))
    grain = ImageDraw.Draw(wood)
    rng = Random(420)
    for y in range(28):
        tone = rng.randint(-4, 4)
        grain.line((0, y, 387, y), fill=(57 + tone, 39 + tone, 28 + tone))
        for _ in range(7):
            x = rng.randrange(388)
            length = rng.randint(13, 62)
            shade = tone + rng.choice((-2, 2, 3))
            grain.line((x, y, min(x + length, 387), y), fill=(57 + shade, 39 + shade, 28 + shade))

    palettes = {
        "normal": [(87, 46, 24), (229, 180, 67), (188, 132, 45),
                   (161, 105, 39), (117, 67, 30), (70, 37, 22)],
        "hover": [(110, 64, 31), (255, 219, 122), (247, 195, 79),
                  (204, 149, 56), (141, 123, 64), (59, 142, 114)],
    }
    panels = {}
    for state, colors in palettes.items():
        panel = Image.new("RGB", size)
        draw = ImageDraw.Draw(panel)
        for inset, color in enumerate(colors):
            draw.rectangle((inset, inset, 399 - inset, 39 - inset), fill=color)
        draw.line((3, 1, 396, 1), fill=colors[1])
        draw.line((3, 38, 396, 38), fill=colors[0])
        panel.paste(wood, (6, 6))
        panels[state] = panel
    desaturated = ImageEnhance.Color(panels["normal"]).enhance(0.55)
    panels["inactive"] = ImageEnhance.Brightness(desaturated).enhance(0.60)
    for state, panel in panels.items():
        panel.putalpha(alpha)
        filename = f"button_{state}.png"
        save(panel, f"{state}_walnut_button.png", RAW)
        save(panel, filename)


def build_preview():
    sheet = Image.new("RGB", (1440, 970), (117, 117, 117))
    draw = ImageDraw.Draw(sheet)
    font = ImageFont.truetype(FONT_DIR / "consola.ttf", 19)
    cards = [
        (name, 24 + index % 3 * 472, 24 + index // 3 * 284, 448, 252)
        for index, name in enumerate([*BACKGROUNDS, "logo"])
    ]
    cards.extend((name, 24 + index * 354, 598, 330, 194)
                 for index, name in enumerate(("emblem", "icon_512", "icon_32", "icon_16")))
    cards.extend((f"button_{state}", 24 + index * 472, 833, 448, 86)
                 for index, state in enumerate(("normal", "hover", "inactive")))
    for name, x, y, width, height in cards:
        draw.rectangle((x, y, x + width - 1, y + height - 1), fill=(101, 101, 101))
        with Image.open(ART / f"{name}.png") as source:
            asset = source.convert("RGBA")
        if name in {"icon_16", "icon_32"}:
            asset = asset.resize((128, 128), Image.Resampling.NEAREST)
        elif asset.width > width or asset.height > height:
            inset = 8 if name == "logo" else 0
            asset.thumbnail((width - 2 * inset, height - 2 * inset), LANCZOS)
        position = (x + (width - asset.width) // 2, y + (height - asset.height) // 2)
        sheet.paste(asset, position, asset.getchannel("A"))
        draw.text((x + width // 2, y + height + 7), f"{name}.png", font=font,
                  fill=(250, 250, 250), anchor="mt")
    save(sheet, "preview.png")


def main():
    finish_backgrounds()
    render_logo(finish_emblem())
    render_icon()
    render_buttons()
    build_preview()


if __name__ == "__main__":
    main()
