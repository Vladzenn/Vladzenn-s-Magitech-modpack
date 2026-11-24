"""Install the branding art into the pack as a FancyMenu title screen + Drippy early-loading screen.

  python -I "modpack1/branding/tools/install_menu.py"

Reads branding/art/ (Codex's output) and branding/templates/ (default configs captured from a real launch, plus
Cobbleverse's FancyMenu 3.10 layout as the block template). Writes into modpack1/overrides/config/:
  fancymenu/assets/magitech/      logo, emblem, icons, 200x20 button textures, left shade, splashes.txt
  fancymenu/slideshows/magitech/  the four menu backgrounds, cross-fading
  fancymenu/customization/magitech_title.txt   the title-screen layout
  fancymenu/options.txt, fancymenu/customizablemenus.txt
  drippyloadingscreen/options.txt (NeoForge early loading window: background, logo, window title)
Safe to rerun: it rebuilds those files from scratch (new random element IDs each time).
"""
import re, shutil, tomllib, uuid, time
from pathlib import Path
from PIL import Image

HERE = Path(__file__).resolve().parent
BRAND = HERE.parent
PACK = BRAND.parent
ART, TPL = BRAND / "art", BRAND / "templates"
CFG = PACK / "overrides" / "config"
FM, DRIPPY = CFG / "fancymenu", CFG / "drippyloadingscreen"
ASSETS = FM / "assets" / "magitech"
LOCAL = "[source:local]/config/fancymenu/assets/magitech/"
TITLE = "Vladzenn’s Magitech"   # typographic apostrophe: these config files quote values with '

pack = tomllib.loads((PACK / "pack.toml").read_text(encoding="utf-8"))
VERSION = pack["version"]

SPLASHES = """Now with 100% more brass!
Mind the propellers!
Gears turn, glyphs glow.
Colonists not included. Actually, included.
Source gems taste like lightning.
The airship is fine. Probably.
Pack your straw bed!
Twenty-minute days!
Don't feed the Ribbits after dark.
Built from cubes and questionable physics.
A waterwheel a day keeps the darkness away.
Magitech, not magic tech!
Mind the Wither... wait, wrong pack.
Ask the townsfolk, they know things.
More mountains than strictly necessary!
Every gear has a story.
Seasons change, so should your crops.
Spell circles are not landing pads.
Brass polished daily!
Now on 1.21.1!
Look up. Look way up.
Rotational force is a lifestyle.
Bring a lantern.
Vladzenn approves!"""


def ident():
    return f"{uuid.uuid4()}-{int(time.time() * 1000)}"


def blocks(text):
    out, cur = [], None
    for line in text.splitlines():
        m = re.match(r"^([A-Za-z_\-]+) \{$", line)
        if cur is None and m:
            cur = [m.group(1), [line]]
        elif cur is not None:
            cur[1].append(line)
            if line == "}":
                out.append(cur)
                cur = None
    return out


def find(bl, name, **kv):
    for n, lines in bl:
        if n == name and all(any(l.strip() == f"{k} = {v}" for l in lines) for k, v in kv.items()):
            return list(lines)
    raise SystemExit(f"template block {name} {kv} not found")


def fresh(lines):
    """Give every UUID-style ID in a block a new value (consistently within the block)."""
    text = "\n".join(lines)
    for old in set(re.findall(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}-\d+", text)):
        text = text.replace(old, ident())
    return text.split("\n")


def setk(lines, key, value):
    pat = re.compile(rf"^  {re.escape(key)} = ")
    for i, l in enumerate(lines):
        if pat.match(l):
            lines[i] = f"  {key} = {value}"
            return lines
    lines.insert(len(lines) - 1, f"  {key} = {value}")
    return lines


def dropk(lines, key):
    return [l for l in lines if not l.startswith(f"  {key} = ")]


def get(lines, key):
    for l in lines:
        if l.startswith(f"  {key} = "):
            return l.split(" = ", 1)[1]


def place(lines, anchor, x, y, w, h, element=None, **extra):
    for k, v in dict(anchor_point=anchor, x=x, y=y, width=w, height=h, auto_sizing="false",
                     sticky_anchor="false", stay_on_screen="true", **extra).items():
        lines = setk(lines, k, v)
    return setk(lines, "anchor_point_element", element) if element else dropk(lines, "anchor_point_element")


def main():
    for f in ["menu_bg_1.png", "menu_bg_2.png", "menu_bg_3.png", "menu_bg_4.png", "loading_bg.png", "logo.png",
              "emblem.png", "icon_16.png", "icon_32.png", "button_normal.png", "button_hover.png", "button_inactive.png"]:
        if not (ART / f).exists():
            raise SystemExit(f"missing art: {f}")
    for d in (FM, DRIPPY):
        if d.exists():
            shutil.rmtree(d)
    ASSETS.mkdir(parents=True)
    for f in ["logo.png", "emblem.png", "icon_16.png", "icon_32.png", "loading_bg.png", "menu_bg_1.png"]:
        shutil.copy2(ART / f, ASSETS / f)
    # buttons: 400x40 at 6 px border -> 200x20 at 3 px, so 1 texture pixel = 1 GUI unit (crisp, Minecraft-sized trim)
    for f in ["button_normal.png", "button_hover.png", "button_inactive.png"]:
        Image.open(ART / f).convert("RGBA").resize((200, 20), Image.LANCZOS).save(ASSETS / f)
    # soft dark fade down the left edge so the logo and buttons read on every background
    shade = Image.new("RGBA", (512, 4))
    for x in range(512):
        a = int(190 * (1 - x / 511) ** 1.6)
        for y in range(4):
            shade.putpixel((x, y), (8, 6, 12, a))
    shade.save(ASSETS / "shade_left.png")
    (ASSETS / "splashes.txt").write_text(SPLASHES + "\n", encoding="utf-8")

    ss = FM / "slideshows" / "magitech"
    (ss / "images").mkdir(parents=True)
    for i in range(1, 5):
        shutil.copy2(ART / f"menu_bg_{i}.png", ss / "images" / f"{i}.png")
    (ss / "properties.txt").write_text(
        "type = slideshow\n\nslideshow-meta {\n   name = magitech\n   width = 2560\n   height = 1440\n"
        "   x = 0\n   y = 0\n   duration = 10.0\n   fadespeed = 12.0\n   randomize = true\n}", encoding="utf-8")

    bl = blocks((TPL / "cobbleverse_main.reference.txt").read_text(encoding="utf-8"))
    out = []

    meta = find(bl, "layout-meta")
    meta = setk(meta, "identifier", "title_screen")
    meta = setk(meta, "render_custom_elements_behind_vanilla", "true")
    meta = setk(meta, "last_edited_time", str(int(time.time() * 1000)))
    meta = setk(meta, "randommode", "false")
    out.append(fresh(meta))
    out.append(find(bl, "customization", action="backgroundoptions"))

    bg = fresh(find(bl, "menu_background", background_type="image"))
    bg = setk(bg, "image_path", LOCAL + "menu_bg_1.png")
    bg = setk(bg, "fallback_path", LOCAL + "menu_bg_1.png")
    bg = setk(bg, "parallax", "true")
    out.append(bg)
    out.append(find(bl, "scroll_list_customization"))
    out.append(find(bl, "layout_action_executable_blocks"))

    img_t = find(bl, "element", element_type="image")
    slide = fresh(find(bl, "element", element_type="slideshow"))
    slide = setk(slide, "slideshow_name", "magitech")
    out.append(place(slide, "top-left", 0, 0, 480, 270, stretch_x="true", stretch_y="true"))

    shade_el = fresh(list(img_t))
    shade_el = setk(shade_el, "source", LOCAL + "shade_left.png")
    out.append(place(shade_el, "top-left", 0, 0, 340, 270, stretch_x="false", stretch_y="true"))

    logo = fresh(list(img_t))
    logo_id = get(logo, "instance_identifier")
    logo = setk(logo, "source", LOCAL + "logo.png")
    out.append(place(logo, "mid-left", 14, -132, 256, 80, stretch_x="false", stretch_y="false"))

    # splash: at the wordmark's lower-right corner, like vanilla (owner's preference; beside the buttons it ran
    # into the Singleplayer button). The grey icons that crowded it here are gone (Create/Supplementaries buttons off)
    splash = fresh(find(bl, "element", element_type="splash_text"))
    splash = setk(splash, "source_mode", "text_file")
    splash = setk(splash, "source", LOCAL + "splashes.txt")
    out.append(place(splash, "element", 196, 62, 100, 18, element=logo_id))

    # footer, bottom-left, replaces the vanilla branding: pack + version, then live MC / loader / mod count
    text = fresh(find(bl, "element", element_type="text_v2"))
    text = setk(text, "source", f"%#C9A227%**{TITLE}**%#% %#D3D3D3%v{VERSION} dev beta%#%%n%"
                                '%#A0A0A0%Minecraft {"placeholder":"mcversion"} · {"placeholder":"loadername"} '
                                '{"placeholder":"loaderver"} · {"placeholder":"loadedmods"} mods%#%')
    text = setk(text, "interactable", "false")
    out.append(place(text, "bottom-left", 7, -25, 320, 20))

    vb = find(bl, "vanilla_button", instance_identifier="mc_titlescreen_options_button")

    def button(widget, x, y, w, h=20, hidden=False, textured=True):
        b = fresh(list(vb))
        b = setk(b, "instance_identifier", widget)
        b = setk(b, "is_hidden", "true" if hidden else "false")
        if hidden:  # parked at a neutral anchor (no reference to template elements that don't exist here)
            return place(b, "top-left", 0, 0, 20, 20)
        if textured:
            b = setk(b, "backgroundnormal", LOCAL + "button_normal.png")
            b = setk(b, "backgroundhovered", LOCAL + "button_hover.png")
            b = setk(b, "background_texture_inactive", LOCAL + "button_inactive.png")
            b = setk(b, "nine_slice_custom_background", "true")
            b = setk(b, "nine_slice_border_x", "3")
            b = setk(b, "nine_slice_border_y", "3")
        return place(b, "mid-left", x, y, w, h)

    # one left-side group: logo (y -132..-52), five equal buttons every 24, then a utility row
    for i, w in enumerate(["mc_titlescreen_singleplayer_button", "mc_titlescreen_multiplayer_button",
                           "forge_titlescreen_mods_button", "mc_titlescreen_options_button",
                           "mc_titlescreen_quit_button"]):
        out.append(button(w, 22, -34 + 24 * i, 150))
    out.append(button("mc_titlescreen_language_button", 22, 90, 20, textured=False))
    out.append(button("mc_titlescreen_accessibility_button", 46, 90, 20, textured=False))
    copyright_btn = button("title_screen_copyright_button", 0, 0, 0, textured=False)
    out.append(place(copyright_btn, "bottom-right", -203, -15, 196, 10))  # 7 px from the corner, baseline = footer's
    out.append(button("mc_titlescreen_realms_button", 0, 0, 0, hidden=True))
    for w in ("minecraft_logo_widget", "minecraft_splash_widget", "minecraft_realms_notification_icons_widget",
              "minecraft_branding_widget"):
        out.append(button(w, 0, 0, 0, hidden=True))

    (FM / "customization").mkdir(parents=True)
    (FM / "customization" / "magitech_title.txt").write_text(
        "type = fancymenu_layout\n\n" + "\n\n".join("\n".join(b) for b in out) + "\n", encoding="utf-8")

    (FM / "customizablemenus.txt").write_text(
        "type = customizablemenus\n\nnet.minecraft.client.gui.screens.TitleScreen {\n}\n\n"
        "de.keksuccino.drippyloadingscreen.customization.DrippyOverlayScreen {\n}\n", encoding="utf-8")

    def patch_options(src, dst, values):
        text = src.read_text(encoding="utf-8")
        for k, v in values.items():
            text, n = re.subn(rf"^([A-Z]):{re.escape(k)} = '.*';$", lambda m: f"{m.group(1)}:{k} = '{v}';", text, flags=re.M)
            if n != 1:
                raise SystemExit(f"{src.name}: key {k} not found exactly once")
        dst.parent.mkdir(parents=True, exist_ok=True)
        dst.write_text(text, encoding="utf-8")

    # other mods' title-screen buttons: Cumulus (Aether's menu library) adds a menu switcher + world-preview
    # toggles top-right; Create and Supplementaries add config shortcuts that the Mods button already covers
    def patch_toml(src, dst, values):
        text = src.read_text(encoding="utf-8")
        for k, v in values.items():
            text, n = re.subn(rf"^(\s*){re.escape(k)} = .*$", lambda m: f"{m.group(1)}{k} = {v}", text, flags=re.M)
            if n != 1:
                raise SystemExit(f"{src.name}: key {k} not found exactly once")
        dst.write_text(text, encoding="utf-8")

    patch_toml(TPL / "cumulus_menus-client.default.toml", CFG / "cumulus_menus-client.toml", {
        '"Enables menu selection button"': "false", '"Enables toggle world button"': "false",
        '"Enables quick load button"': "false"})
    patch_toml(TPL / "create-client.default.toml", CFG / "create-client.toml", {"mainMenuConfigButtonRow": "0"})
    patch_toml(TPL / "supplementaries-client.default.toml", CFG / "supplementaries-client.toml",
               {"configs_button": "false"})

    patch_options(TPL / "fancymenu-options.default.txt", FM / "options.txt", {
        "show_customization_overlay": "false",  # the editor bar; Ctrl+Alt+C still toggles it
        "modpack_mode": "true", "show_welcome_screen": "false", "show_custom_window_icon": "true",
        "custom_window_icon_16": "/config/fancymenu/assets/magitech/icon_16.png",
        "custom_window_icon_32": "/config/fancymenu/assets/magitech/icon_32.png",
        "custom_window_title": TITLE})
    patch_options(TPL / "drippy-options.default.txt", DRIPPY / "options.txt", {
        "early_loading_window_title": TITLE,
        "early_loading_background_texture_path": "/config/fancymenu/assets/magitech/loading_bg.png",
        "early_loading_background_preserve_aspect_ratio": "true",
        "early_loading_logo_texture_path": "/config/fancymenu/assets/magitech/logo.png",
        "early_loading_logo_width": "480", "early_loading_logo_height": "150",
        "early_loading_logo_position_offset_y": "-70"})
    n = sum(1 for _ in FM.rglob("*") if _.is_file()) + sum(1 for _ in DRIPPY.rglob("*") if _.is_file())
    print(f"installed {n} files for {TITLE} v{VERSION} into {CFG}")


if __name__ == "__main__":
    main()
