# Art brief: "Vladzenn's Magitech" menu and branding set

You are making the image set for a personal Minecraft modpack called **Vladzenn's Magitech** (Minecraft 1.21.1, NeoForge). The images become its title screen, loading screen, window icon and buttons, through the FancyMenu and Drippy Loading Screen mods. Another agent will wire them in, so what matters here is exact filenames, sizes and transparency.

## Where to write

- Final files: `R:\modpack projects\modpack1\branding\art\`
- Untouched generator outputs: `R:\modpack projects\modpack1\branding\art\raw\`
- Any helper scripts: `R:\modpack projects\modpack1\branding\tools\`
- Don't create, edit or delete anything outside `R:\modpack projects\modpack1\branding\`.

## The pack, so the art fits

A colony builder with magitech and a lot of exploration. The player grows a village colony of human townsfolk, builds brass-and-copper machines (gears, shafts, waterwheels, windmills, pipes), flies **airships** with canvas balloons, brass frames and propellers, and uses arcane magic: violet and teal glowing glyphs, floating spell circles, glowing gem crystals. Worlds: tall cinematic mountains and river valleys, seasons, a sky dimension of floating islands, a bleak End frontier, space later on.

## Style bible (applies to every image)

- **World look:** cinematic voxel art, like a high-end shaderpack screenshot of a blocky, Minecraft-like world. Everything is built from 1-metre cubes with crisp 16×16-pixel-style textures, under soft volumetric light, light fog, gentle depth of field and warm bloom on light sources. It must not look painterly, photoreal or low-poly.
- **Palette:** brass `#C9A227`, copper `#B87333`, dark walnut wood `#3B2A1E`, arcane violet `#7B3FBF`, arcane teal `#2EC4B6`, and sky colours from dawn gold to dusk blue. Brass and copper carry the warmth; violet and teal appear only as magical light.
- **Always avoid:** text or lettering anywhere except the logo; UI elements; watermarks or signatures; any real game's logo (no Minecraft or Mojang logo); recognisable existing mod mascots or characters; close-up faces. Small, distant townsfolk are fine.
- **One family:** all images should look like stills from the same trailer, with matching light and texture scale.

## Files to make

| File | Size (px) | Background | Used for |
|---|---|---|---|
| `menu_bg_1.png` … `menu_bg_4.png` | 2560×1440 | opaque | Title-screen slideshow (cross-fades every ~10 s) |
| `loading_bg.png` | 2560×1440 | opaque | Loading screen behind the progress bar |
| `logo.png` | 2048×640 | **transparent** | Title wordmark, top-left of the menu |
| `emblem.png` | 1024×1024 | **transparent** | Loading-screen emblem; source for the icons |
| `icon_512.png`, `icon_32.png`, `icon_16.png` | 512², 32², 16² | **transparent** | Launcher and window icons |
| `button_normal.png`, `button_hover.png`, `button_inactive.png` | 400×40 each | **transparent** corners allowed | Menu buttons (9-slice, see below). Optional: skip if they don't come out clean |
| `preview.png` | any | opaque | Contact sheet of everything above, for the owner to review |
| `manifest.md` | | | One line per file: name, final size, and the exact generation prompt used |

### Menu backgrounds (`menu_bg_1` to `menu_bg_4`)

Composition rule for all four: the **left 40 % stays calm and fairly dark** (sky, distant haze, shadowed terrain), because the logo and a column of buttons sit there. Put the focal point centre-right. Use a 16:9 landscape framing with a horizon around the lower third to middle.

1. **Colony at golden hour.** A hillside village of half-timbered townhouses and a stone church tower, with a brass waterwheel turning on a river and a wooden windmill. Above them, a brass-framed airship with a striped canvas balloon is moored to a tall wooden docking tower. Low sun from the right, long shadows, warm haze in the valley.
2. **Airship over a sea of clouds.** A larger airship at dusk cruises above a cloud layer, its lanterns lit and propellers spinning. Far off on the right, blocky floating islands with waterfalls pouring off them. Deep blue sky fading to gold at the horizon.
3. **The magitech workshop.** An interior of stone and dark wood. Big brass cogwheels and shafts run across the ceiling, copper pipes and a small furnace glow orange, and at centre-right an arcane apparatus floats: a violet-and-teal glowing spell circle of glyphs above a pedestal of crystals. Dust in the light beams. Keep the left side shadowed.
4. **Night expedition.** On a mountain ledge, a small camp with a lantern and a straw bedroll looks across a valley of cinematic peaks under a starry sky with a faint violet-teal aurora. The distant colony's lights twinkle in the valley, and an airship silhouette with lit lanterns crosses the sky on the right.

### Loading background (`loading_bg.png`)

Dark and quiet, because a progress bar and the emblem sit on top. Use a near-black walnut-to-deep-violet gradient. Across it runs a faint brass engineering blueprint: gear outlines, airship cross-sections and arcane circles in thin, low-contrast lines (about 10–15 % visible). Keep the centre third the darkest and emptiest. No text.

### Logo (`logo.png`)

The wordmark **Vladzenn's Magitech**. Spelling, capitals and the straight apostrophe must be exactly that.
- Two lines: a smaller **VLADZENN'S** above a large **MAGITECH**, left-aligned.
- The letters are thick and slightly blocky, made of polished brass with copper edges and fine engraved detail. Thin violet-teal arcane light glows through hairline cracks or engraved runes inside the letters.
- A small emblem (a brass gear ring with a glowing glyph) sits to the left of the text, matching `emblem.png`.
- Add a subtle dark drop shadow so it reads on both bright and dark backgrounds.
- The background is fully transparent, with the artwork cropped tight and about 3 % padding, centred vertically in the 2048×640 canvas.
- **Check the text.** Open the result and read it letter by letter. If any letter is wrong, missing or doubled, regenerate. Don't fix lettering by hand-editing pixels.

### Emblem and icons

- `emblem.png`: a round badge. Outside is a brass gear ring; inside is a deep-violet disc carrying a glowing teal arcane glyph, crossed by a tiny airship silhouette. Bold shapes, a transparent background, and no text.
- `icon_512.png`: the emblem simplified for small sizes, with thicker outlines, fewer gear teeth and higher contrast.
- `icon_32.png` and `icon_16.png`: downscale `icon_512.png` with Lanczos, then make sure each still reads as "gear ring + glowing centre" at 100 % zoom. At 16 px, cut detail to a ring and a bright centre if needed. Hard alpha edges are fine.

### Buttons (optional)

These are nine-slice textures, so the game stretches the middle and keeps a **6 px border** on every side unchanged.
- `button_normal.png`: a dark walnut panel with a 6 px brass trim border. The centre is a flat, evenly coloured wood grain, with no ornaments in the middle 388×28 px area.
- `button_hover.png`: the same panel, but the trim is brighter brass with a faint teal inner glow on the border.
- `button_inactive.png`: the same panel desaturated and darkened by 40 %.
- Exactly 400×40 each. All three must line up pixel-for-pixel, differing only in colour.

## How to work

1. Generate with your image tool at its largest landscape size for backgrounds, and square for the emblem and icon. Ask for a transparent background wherever the table says so.
2. Save each untouched result to `art\raw\` with a descriptive name.
3. Post-process with Python and Pillow (install it if missing). Use your own scripts in `branding\tools\`, and keep the results deterministic.
   - **Backgrounds:** centre-crop to exactly 16:9, then resize to 2560×1440 with Lanczos. If the crop cuts the subject badly, shift the crop window rather than squash the image.
   - **Transparency:** if the tool can't output real alpha, generate on a flat `#00FF00` background and key it out. Remove green spill from the edges and check for leftover fringes at 200 % zoom.
   - Save every final as 8-bit RGBA PNG for transparent files and RGB PNG for opaque ones, under about 8 MB each.
4. Write `branding\tools\verify.py`. It checks that every final file exists with the exact size and mode above and that the transparent files really contain alpha, then prints a table. Run it and fix anything that fails.
5. Build `preview.png`: a contact sheet showing each final image on a mid-grey background, with the file name in small text under each (the only place text is allowed).
6. Write `manifest.md`.

## Done when

`verify.py` passes and `preview.png` and `manifest.md` exist. Then reply with the `verify.py` table and a one-line description of each image. Mention any file you skipped or aren't happy with.
