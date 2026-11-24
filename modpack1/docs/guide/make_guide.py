"""Builds the Modpack 1 early-game guide: HTML -> PDF (headless Edge).

Run:  python -I make_guide.py
Recipes were read from each mod's own source (1.21.1 branches) on 2026-11-24; see ../../audit.md.
"""
import html, subprocess, sys, tomllib
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
OUT_HTML = HERE / "early-game-guide.html"
OUT_PDF = HERE.parent / "Modpack1-Early-Game-Guide.pdf"
EDGE = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
VERSION = tomllib.loads((HERE.parent.parent / "pack.toml").read_text(encoding="utf-8"))["version"]

# ---------------------------------------------------------------- item tiles: key -> (label, background, text colour)
T = {
    "": ("", "#1f2430", "#1f2430"),
    "stick": ("Stick", "#a7794a", "#fff"), "plank": ("Planks", "#c4995e", "#2b1d0e"),
    "leather": ("Leather", "#8b5a2b", "#fff"), "string": ("String", "#ece7dc", "#333"),
    "chest": ("Chest", "#a8722f", "#fff"), "boat": ("Boat", "#9c6b3c", "#fff"),
    "hay": ("Hay Bale", "#d9b648", "#3a2c05"), "cobble": ("Cobble-stone", "#8a8f98", "#fff"),
    "door": ("Wooden Door", "#9a6a3a", "#fff"), "buildtool": ("Build Tool", "#e0a526", "#2b1d0e"),
    "book": ("Book", "#7a4a2c", "#fff"), "lapis": ("Lapis", "#2f5fb3", "#fff"),
    "aslab": ("Archwood Slab", "#7d4fa0", "#fff"), "alog": ("Archwood Log", "#5e3a7a", "#fff"),
    "aplank": ("Archwood Planks", "#9467b8", "#fff"), "gnug": ("Gold Nugget", "#f0cf6b", "#3a2c05"),
    "gold": ("Gold Ingot", "#e2b33c", "#3a2c05"), "glass": ("Glass", "#bfe3ee", "#20424d"),
    "sgem": ("Source Gem", "#c86fd8", "#fff"), "wheat": ("Wheat", "#d8c35a", "#3a2c05"),
    "ishovel": ("Iron Shovel", "#c9ced6", "#222"), "ipick": ("Iron Pickaxe", "#c9ced6", "#222"),
    "iaxe": ("Iron Axe", "#c9ced6", "#222"), "isword": ("Iron Sword", "#c9ced6", "#222"),
    "andesite": ("Andesite", "#9da39a", "#222"), "inug": ("Iron Nugget", "#dfe3e8", "#222"),
    "alloy": ("Andesite Alloy", "#8f9a82", "#fff"), "shaft": ("Shaft", "#7c8a74", "#fff"),
    "casing": ("Andesite Casing", "#6f7d66", "#fff"), "iblock": ("Iron Block", "#b9bec6", "#222"),
    "gplate": ("Gold Sheet", "#e8c24f", "#3a2c05"), "cog": ("Cogwheel", "#8a6d45", "#fff"),
    "wool": ("Wool", "#f4f4f4", "#333"), "iplate": ("Iron Sheet", "#d3d8de", "#222"),
    "coalb": ("Block of Coal", "#2b2b2b", "#fff"), "redstone": ("Red-stone", "#c0392b", "#fff"),
    "lever": ("Lever", "#8d8d8d", "#fff"), "lcog": ("Large Cogwheel", "#7a5d38", "#fff"),
    "wslab": ("Wooden Slab", "#c4995e", "#2b1d0e"), "bcasing": ("Brass Casing", "#c9a227", "#3a2c05"),
    "slog": ("Stripped Log", "#d2a86e", "#2b1d0e"),
}


def tile(k, big=False):
    label, bg, fg = T[k]
    cls = "tile big" if big else "tile"
    empty = " empty" if k == "" else ""
    return f'<div class="{cls}{empty}" style="background:{bg};color:{fg}">{html.escape(label)}</div>'


def recipe(title, grid, out, count=1, note="", shapeless=False, mod=""):
    rows = len(grid)
    cells = "".join(tile(k) for row in grid for k in row)
    cols = len(grid[0])
    badge = '<span class="badge">shapeless</span>' if shapeless else ""
    modtag = f'<span class="mod">{html.escape(mod)}</span>' if mod else ""
    cnt = f'<div class="count">×{count}</div>' if count > 1 else ""
    return f"""
<div class="recipe">
  <div class="rtitle">{html.escape(title)} {badge}{modtag}</div>
  <div class="rbody">
    <div class="grid" style="grid-template-columns:repeat({cols},42px);grid-template-rows:repeat({rows},42px)">{cells}</div>
    <div class="arrow">➜</div>
    <div class="outwrap">{tile(out, big=True)}{cnt}</div>
  </div>
  {f'<div class="rnote">{note}</div>' if note else ''}
</div>"""


def checklist(items):
    return "<ul class='check'>" + "".join(f"<li><span class='box'></span><span class='txt'>{i}</span></li>" for i in items) + "</ul>"


def callout(kind, title, body):
    return f'<div class="callout {kind}"><div class="ctitle">{title}</div><div>{body}</div></div>'


# ---------------------------------------------------------------- visuals (inline SVG)
STAGES = [("1", "Survive", "Days 1–2", "#c0662f"), ("2", "Settle", "Days 2–5", "#c99a2e"),
          ("3", "Magic", "Week 1", "#8e57b8"), ("4", "Machines", "Weeks 1–2", "#5f7f6a"),
          ("5", "First flight", "Week 2", "#3f8fb8"), ("6", "Midgame", "Week 3+", "#2f5f8f")]


def roadmap_svg():
    w, h = 760, 150
    parts = [f'<svg viewBox="0 0 {w} {h}" class="roadmap" xmlns="http://www.w3.org/2000/svg">',
             f'<line x1="40" y1="60" x2="{w-40}" y2="60" stroke="#c8b98f" stroke-width="6" stroke-linecap="round"/>']
    step = (w - 80) / (len(STAGES) - 1)
    for i, (n, name, when, col) in enumerate(STAGES):
        x = 40 + i * step
        parts += [f'<circle cx="{x}" cy="60" r="24" fill="{col}" stroke="#fffaf0" stroke-width="4"/>',
                  f'<text x="{x}" y="67" text-anchor="middle" font-size="20" font-weight="700" fill="#fff">{n}</text>',
                  f'<text x="{x}" y="108" text-anchor="middle" font-size="15" font-weight="700" fill="#2a2a2a">{name}</text>',
                  f'<text x="{x}" y="128" text-anchor="middle" font-size="12" fill="#6b6150">{when}</text>']
    parts.append("</svg>")
    return "".join(parts)


def loop_svg():
    return """<svg viewBox="0 0 560 300" class="loop" xmlns="http://www.w3.org/2000/svg">
<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#6b6150"/></marker></defs>
<circle cx="280" cy="70" r="62" fill="#c99a2e"/><text x="280" y="64" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">COLONY</text>
<text x="280" y="84" text-anchor="middle" font-size="11" fill="#fff">MineColonies · MCA</text>
<circle cx="110" cy="220" r="62" fill="#5f7f6a"/><text x="110" y="214" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">MAGITECH</text>
<text x="110" y="234" text-anchor="middle" font-size="11" fill="#fff">Create · Airships · Ars</text>
<circle cx="450" cy="220" r="62" fill="#3f8fb8"/><text x="450" y="214" text-anchor="middle" font-size="17" font-weight="700" fill="#fff">EXPLORATION</text>
<text x="450" y="234" text-anchor="middle" font-size="11" fill="#fff">Dimensions · Bosses · Loot</text>
<path d="M225,105 Q160,130 150,160" stroke="#6b6150" stroke-width="3" fill="none" marker-end="url(#ah)"/>
<text x="150" y="122" font-size="11" fill="#4a4438">workers, food, ore</text>
<path d="M175,235 Q280,275 385,235" stroke="#6b6150" stroke-width="3" fill="none" marker-end="url(#ah)"/>
<text x="232" y="282" font-size="11" fill="#4a4438">airships, gear, spells</text>
<path d="M410,165 Q390,120 335,105" stroke="#6b6150" stroke-width="3" fill="none" marker-end="url(#ah)"/>
<text x="378" y="122" font-size="11" fill="#4a4438">rare loot, materials</text>
</svg>"""


def threat_svg():
    rows = [("Early", "#7aa35b", "Biome-specific undead and spiders, creeper variants, Alex's Mobs predators, Fangs 'n Claws, nights"),
            ("Early–mid", "#c99a2e", "Alex's Caves biomes, Ribbit Croaks raids, colony raids as the town grows, Hedge's Bestiary, Myths & Legends"),
            ("Mid", "#c0662f", "Hostile Skies patrols, Mowzie's Mobs bosses, Legendary Monsters, Aquamirae ice maze, Nether, Aether bosses"),
            ("Late", "#a33b3b", "L_Ender's Cataclysm, Qliphoth Awakening, the Sift's Monarch, Wither, Ender Dragon"),
            ("Finale", "#5b2d6e", "The Day of the Beast (candidate) or a scripted finale")]
    y = 10; out = ['<svg viewBox="0 0 760 300" class="threat" xmlns="http://www.w3.org/2000/svg">']
    for i, (tier, col, text) in enumerate(rows):
        width = 160 + i * 40
        out += [f'<rect x="10" y="{y}" width="{width}" height="46" rx="8" fill="{col}"/>',
                f'<text x="24" y="{y+29}" font-size="16" font-weight="700" fill="#fff">{tier}</text>',
                f'<foreignObject x="{width+24}" y="{y+2}" width="{720-width}" height="46"><div xmlns="http://www.w3.org/1999/xhtml" class="tt">{html.escape(text)}</div></foreignObject>']
        y += 56
    out.append("</svg>")
    return "".join(out)


EYES = [("Old Eye", "Desert pyramids"), ("Nether Eye", "Nether fortresses"), ("Cold Eye", "Igloos"),
        ("Rogue Eye", "Jungle pyramids"), ("Black Eye", "Buried treasure chests"), ("Magical Eye", "Dropped by Evokers"),
        ("Lost Eye", "Mineshafts"), ("Corrupted Eye", "Pillager outposts"), ("Wither Eye", "Dropped by the Wither"),
        ("Guardian Eye", "Elder Guardians"), ("Witch Eye", "Crafted from a witch pupil"), ("Cursed Eye", "Bastion treasure chests"),
        ("Exotic Eye", "Crafted from aquatic items"), ("Evil Eye", "Bought from a master cleric"),
        ("Undead Eye", "Crafted from an Undead Soul"), ("Cryptic Eye", "Rare, while enchanting")]

# ---------------------------------------------------------------- pages
P = []

P.append(f"""
<section class="page cover">
  <div class="kicker">Vladzenn's Magitech {VERSION} · NeoForge 1.21.1 · Hard</div>
  <h1>Early-Game Field Guide</h1>
  <div class="sub">Colony · Magitech · Exploration: from your first night to your first airship</div>
  {roadmap_svg()}
  <div class="two">
    <div>
      <h3>How to use this guide</h3>
      <p>Each stage is a short checklist in the order you'll want things, with the crafting recipes drawn out. Tick the boxes as you go. Recipes in this guide were read from the mods' own code for this exact version; for everything else, the game itself is your wiki:</p>
      <ul class="keys">
        <li><b>R</b> on any item: how it's made (EMI). <b>U</b>: what it's used in.</li>
        <li><b>Hold W</b> over a Create or Aeronautics item: Ponder, an animated how-to.</li>
        <li><b>Worn Notebook</b> (Ars Nouveau) and the MineColonies guide explain their mods in-game.</li>
        <li>Look at a block: <b>Jade</b> shows what it is and what it's doing.</li>
      </ul>
    </div>
    <div>
      <h3>The loop</h3>
      {loop_svg()}
    </div>
  </div>
  <div class="foot">Recipe diagrams are based on the 1.21.1 mod sources. The in-game EMI recipe viewer shows the recipes in your installed build.</div>
</section>""")

P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#555"><span>0</span>Before you press Play</div>
  <div class="two">
    <div>
      <h3>Creating the world</h3>
      {checklist([
        "Difficulty: <b>Hard</b> (the pack is balanced around it).",
        "Press <b>GENESIS</b> on the Create New World screen: a live biome and structure map of your seed.",
        "Pick a spawn near a <b>river or lake</b> (water wheels), a <b>forest</b> and, ideally, a <b>village</b> (MCA humans to trade with and recruit).",
        "Genesis pre-generation is optional. You can enter directly and generate terrain as you travel.",
        "Enter the world. Let Distant Horizons finish building distant terrain before you record, or switch its distant generation off while recording.",
      ])}
    </div>
    <div>
      <h3>Know your controls</h3>
      {checklist([
        "<b>Shift</b> sprints, <b>Ctrl</b> sneaks (your usual setup).",
        "<b>M</b> opens Xaero's world map; the minimap has a hide key for recording <i>(planned)</i>.",
        "<b>F1</b> hides the HUD cleanly (Better F1); Freecam for cinematic shots.",
        "Lost a keybind? Controls → search bar (Controlling) also shows conflicts.",
      ])}
      {callout("info", "Seasonal daylight", "Ecliptic Seasons adjusts day length over the year. Check the seasonal calendar and stock food before winter.")}
    </div>
  </div>
  {callout("warn", "Death isn't free", "When you die, your items stay in a <b>grave</b> where you fell (GraveStone, also works on airships). Go back for them, and don't die twice on the way.")}
</section>""")

# output tiles (big tiles show the crafted item)
T.update({"strawbed": ("Straw Bed", "#d9b648", "#3a2c05"), "backpack": ("Backpack", "#8b5a2b", "#fff"),
          "paraglider": ("Paraglider", "#6aa3c8", "#fff"), "camp": ("Supply Camp", "#a8722f", "#fff"),
          "ship": ("Supply Ship", "#9c6b3c", "#fff"), "townhall": ("Town Hall", "#c99a2e", "#2b1d0e"),
          "builderhut": ("Builder's Hut", "#b98a3a", "#fff"), "notebook": ("Worn Notebook", "#5d4a8a", "#fff"),
          "scribes": ("Scribe's Table", "#7d4fa0", "#fff"), "imbue": ("Imbuement Chamber", "#9467b8", "#fff"),
          "jar": ("Source Jar", "#bfe3ee", "#20424d"), "agro": ("Agronomic Sourcelink", "#8bb35a", "#fff"),
          "novice": ("Novice Spell Book", "#4a6fb3", "#fff"), "water_wheel": ("Water Wheel", "#a7794a", "#fff"),
          "press": ("Mechanical Press", "#6f7d66", "#fff"), "wrench": ("Wrench", "#e2b33c", "#3a2c05"),
          "envelope": ("Hot Air Envelope", "#f4f4f4", "#333"), "burner": ("Hot Air Burner", "#d35400", "#fff"),
          "assembler": ("Physics Assembler", "#5f7f6a", "#fff"), "wheel": ("Steering Wheel", "#7a5d38", "#fff"),
          "pbearing": ("Propeller Bearing", "#c9a227", "#3a2c05")})


def stage1():
    return f"""
<section class="page">
  <div class="stagehead" style="--c:#c0662f"><span>1</span>Survive · days 1–2</div>
  {checklist([
    "Wood → crafting table → wooden then stone tools. Keep some cobblestone for the Build Tool.",
    "Food first: berries, animals, fish (Autofish helps). Farmer's Delight adds cooking for better meals.",
    "Build a lit shelter before the first night. Later, <b>Improved Mobs</b> can break wooden doors and fence gates while chasing you.",
    "<b>Straw beds</b> skip the night without moving your spawn: carry a few when exploring.",
    "<b>Backpack</b> as soon as you have leather: extra inventory, upgradeable later.",
    "<b>Paraglider</b>: glide off cliffs (Lithosphere has big ones). It runs on a stamina wheel.",
  ])}
  <div class="recipes">
    {recipe("Straw Bed", [["hay","hay","hay"]], "strawbed", 4, "Consumed when you wake up; doesn't set your spawn; breaks safely in the Nether/End.", mod="Straw Bed Backport")}
    {recipe("Backpack", [["string","leather","string"],["string","chest","string"],["leather","leather","leather"]], "backpack", 1, "Upgrade later through the metal tiers (EMI shows each step).", mod="Sophisticated Backpacks")}
    {recipe("Paraglider", [["stick","leather","stick"],["leather","stick","leather"],["stick","","stick"]], "paraglider", 1, "Use it in mid-air. Fires and campfires below you make <b>updrafts</b>.", mod="Paragliders")}
  </div>
  {callout("tip", "Grow your stamina and hearts", "<b>Spirit Orbs</b> hide in ruins, temples and treasure. Bring <b>4 orbs</b> to a <b>Goddess Statue</b> (found around villages) for a <b>Heart Container</b> or a <b>Stamina Vessel</b>.")}
</section>"""


P.append(stage1())

P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#c99a2e"><span>2</span>Settle · days 2–5</div>
  <div class="two">
    <div>
      {checklist([
        "Find a village: MCA turns villagers into people. Talk, trade, make friends; marriage and families come later.",
        "Craft a <b>Build Tool</b> (MineColonies' building wand).",
        "Craft a <b>Supply Camp</b> (on land) or a <b>Supply Ship</b> (on water) and place it on flat ground near your chosen colony site.",
        "Craft and place the <b>Town Hall</b>: this founds the colony and your first citizens arrive.",
        "Place the <b>Builder's Hut</b> and give the builder materials: <b>every other building goes through the builder</b>.",
        "Next huts, roughly: housing → farmer / fisher (food) → forester → miner → <b>guard tower</b> before raids start.",
      ])}
      {callout("info", "Your colonists are human", "With <b>MCA x MineColonies Integration</b> (manual jar) colonists use MCA's human models and genetics, you can talk to them, and their children go to school.")}
    </div>
    <div class="recipes col">
      {recipe("Build Tool", [["","","cobble"],["","stick",""],["stick","",""]], "buildtool", 1, "Any stone-crafting material works (cobblestone, blackstone …).", mod="Structurize")}
      {recipe("Supply Camp", [["","",""],["chest","","chest"],["chest","chest","chest"]], "camp", 1, "Same shape with 5 <b>boats</b> makes a <b>Supply Ship</b> for coastal starts.", mod="MineColonies")}
    </div>
  </div>
  <div class="recipes">
    {recipe("Town Hall", [["plank","buildtool","plank"],["plank","buildtool","plank"],["plank","plank","plank"]], "townhall", 1, "Two Build Tools + 7 planks.", mod="MineColonies")}
    {recipe("Builder's Hut", [["plank","buildtool","plank"],["plank","door","plank"],["plank","plank","plank"]], "builderhut", 1, "Other huts follow the same idea: check EMI (R).", mod="MineColonies")}
  </div>
</section>""")

P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#8e57b8"><span>3</span>Magic · week 1</div>
  <div class="two">
    <div>
      {checklist([
        "Craft the <b>Worn Notebook</b>: Ars Nouveau's in-game guide. Read it.",
        "Find <b>Archwood</b>: magic trees with coloured leaves (red, blue, green, purple). Nature's Compass helps if there's an archwood biome in its list.",
        "Build a <b>Scribe's Table</b> (learn glyphs) and an <b>Imbuement Chamber</b>.",
        "Put <b>lapis or amethyst</b> in the Imbuement Chamber with Source nearby → <b>Source Gems</b>.",
        "Make Source: a <b>Source Jar</b> plus a <b>Sourcelink</b> (the Agronomic one feeds on growing crops: put it by your farm).",
        "Craft the <b>Novice Spell Book</b> and start with simple utility spells (light, break, harvest).",
        "<b>Ars Elemental</b> (manual jar) adds elemental schools, foci and armor for flashier magic later.",
      ])}
    </div>
    <div class="recipes col">
      {recipe("Worn Notebook", [["book","lapis"]], "notebook", 1, "", shapeless=True, mod="Ars Nouveau")}
      {recipe("Novice Spell Book", [["book","ishovel","ipick"],["iaxe","isword",""]], "novice", 1, "Book + one iron shovel, pickaxe, axe and sword.", shapeless=True, mod="Ars Nouveau")}
    </div>
  </div>
  <div class="recipes">
    {recipe("Scribe's Table", [["aslab","aslab","aslab"],["gnug","","gnug"],["alog","","alog"]], "scribes", 1, "", mod="Ars Nouveau")}
    {recipe("Imbuement Chamber", [["aplank","gold","aplank"],["aplank","","aplank"],["aplank","gold","aplank"]], "imbue", 1, "", mod="Ars Nouveau")}
    {recipe("Source Jar", [["aslab","aslab","aslab"],["glass","","glass"],["aslab","aslab","aslab"]], "jar", 1, "", mod="Ars Nouveau")}
    {recipe("Agronomic Sourcelink", [["","sgem",""],["gold","wheat","gold"],["","sgem",""]], "agro", 1, "Other sourcelinks feed on mobs, food or fire.", mod="Ars Nouveau")}
  </div>
</section>""")

P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#5f7f6a"><span>4</span>Machines · weeks 1–2</div>
  <div class="two">
    <div>
      {checklist([
        "Mine <b>andesite</b> and get <b>iron nuggets</b> (or zinc nuggets: zinc ore is Create's own).",
        "Craft <b>Andesite Alloy</b>: the backbone of early Create.",
        "Make <b>shafts</b> and <b>cogwheels</b>, then a <b>water wheel</b> on a river for free power.",
        "Right-click a <b>stripped log</b> with andesite alloy → <b>Andesite Casing</b>.",
        "Build a <b>Mechanical Press</b> under a Depot or belt: it turns ingots into <b>sheets</b>, which airships need.",
        "Craft a <b>Wrench</b> to rotate and pick up machines.",
      ])}
      <div class="chain"><span>Water Wheel</span>➜<span>Shaft</span>➜<span>Cogwheel</span>➜<span>Mechanical Press</span>➜<span>Iron Sheets</span></div>
      {callout("tip", "Ponder everything", "Hover any Create item and <b>hold W</b>: an animated scene shows how to place and power it.")}
    </div>
    <div class="recipes col">
      {recipe("Andesite Alloy", [["inug","andesite"],["andesite","inug"]], "alloy", 1, "Zinc nuggets work too.", mod="Create")}
      {recipe("Shaft", [["alloy"],["alloy"]], "shaft", 8, "", mod="Create")}
    </div>
  </div>
  <div class="recipes">
    {recipe("Cogwheel", [["shaft","plank"]], "cog", 1, "", shapeless=True, mod="Create")}
    {recipe("Water Wheel", [["plank","plank","plank"],["plank","shaft","plank"],["plank","plank","plank"]], "water_wheel", 1, "", mod="Create")}
    {recipe("Mechanical Press", [["shaft"],["casing"],["iblock"]], "press", 1, "Casing = andesite alloy applied to a stripped log.", mod="Create")}
    {recipe("Wrench", [["gplate","gplate"],["gplate","cog"],["","stick"]], "wrench", 1, "Gold sheets come from the press.", mod="Create")}
  </div>
</section>""")

P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#3f8fb8"><span>5</span>First flight · week 2</div>
  <div class="two">
    <div>
      {checklist([
        "Your first craft is a <b>hot-air balloon</b>: no brass needed.",
        "Make <b>Hot Air Envelopes</b> (wool + sticks) for the balloon.",
        "Make a <b>Hot Air Burner</b> (iron sheets, a block of coal, andesite alloy, redstone) to heat it.",
        "Build a small gondola, add a <b>Steering Wheel</b>, then place the <b>Physics Assembler</b> and assemble.",
        "Ponder (W) on each part shows how to place it. Start small: one burner under a compact envelope.",
        "Waystones let you hop home, and Waystones: Sable supports a destination <b>on the airship</b>.",
      ])}
      {callout("info", "Two propeller sizes", "Small andesite propellers are available before brass. The large <b>Propeller Bearing</b> needs <b>brass casing</b> and a heated mixer.")}
    </div>
    <div class="recipes col">
      {recipe("Hot Air Envelope", [["wool","stick"],["stick","wool"]], "envelope", 4, "Dye the wool for coloured envelopes.", mod="Aeronautics")}
      {recipe("Hot Air Burner", [["iplate","","iplate"],["iplate","coalb","iplate"],["alloy","redstone","alloy"]], "burner", 1, "", mod="Aeronautics")}
    </div>
  </div>
  <div class="recipes">
    {recipe("Physics Assembler", [["","",""],["","lever",""],["alloy","casing","alloy"]], "assembler", 1, "Turns your build into a flying physics object.", mod="Simulated")}
    {recipe("Steering Wheel", [["lcog"],["casing"],["shaft"]], "wheel", 1, "", mod="Simulated")}
    {recipe("Propeller Bearing", [["wslab"],["iplate"],["bcasing"]], "pbearing", 1, "Midgame: brass casing.", mod="Aeronautics")}
  </div>
</section>""")

eye_rows = "".join(f"<tr><td><span class='box'></span></td><td><b>{n}</b></td><td>{w}</td></tr>" for n, w in EYES)
P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#2f5f8f"><span>6</span>Midgame goals</div>
  <div class="two">
    <div>
      {checklist([
        "<b>Nether</b>. Use an Empty Blaze Burner on a blaze or its spawner. The filled burner heats the mixer for brass.",
        "<b>Aether</b>: a glowstone frame lit with a water bucket. Sky islands, good for airships. Bring the glowstone back from the Nether.",
        "<b>Colony growth</b>: warehouse and couriers, more housing, guard towers. Raids scale with your colony.",
        "<b>Trains</b> (Steam 'n' Rails) and airship routes (Automated Logistics) between colony and outposts.",
        "<b>Hostile Skies</b> adds pillager airship patrols. Keep simulation distance at <b>10 chunks</b> for encounters.",
        "<b>Alex's Caves</b>: six huge, rare cave biomes (magnetic, toxic, primordial with dinosaurs …). Go prepared.",
        "Start the <b>End Remastered</b> eye hunt (right).",
      ])}
      {callout("info", "Later chapters", "The Sift (an Ancient City portal opened with a melody), the End (Nullscape) and space (Cosmonautics) come after the midgame.")}
    </div>
    <div>
      <h3>The 16 End eyes: you need any 12</h3>
      <table class="eyes"><tr><th></th><th>Eye</th><th>Where</th></tr>{eye_rows}</table>
      <p class="small">With 12 eyes, throw them to find the Stronghold and place all 12 in the portal frame.</p>
    </div>
  </div>
</section>""")

P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#a33b3b"><span>!</span>Threats and things to watch out for</div>
  {threat_svg()}
  <div class="two">
    <div>
      {checklist([
        "<b>Smarter mobs</b> (Improved Mobs) grow stronger over time. Walls, lighting, and guards help protect your colony.",
        "<b>Creepers</b> come in biome variants (Creeper Overhaul) with different blasts. Learn the colours.",
        "<b>Endermen</b> have 20+ biome variants; some are aggressive.",
        "<b>Wildlife bites back</b>: Alex's Mobs predators, Fangs 'n Claws enemies, Hedge's Bestiary and Myths & Legends creatures.",
        "<b>Boss structures</b> (Cataclysm, Mowzie's, Legendary Monsters, Qliphoth, Aquamirae): scout them, don't fight them early.",
      ])}
    </div>
    <div>
      {checklist([
        "<b>Winter</b>: crops slow or stop, snow piles up. Stock food and plan colony farms before it arrives.",
        "<b>Ribbit Croaks</b> raid swamp Ribbit villages; <b>colony raids</b> grow with your town.",
        "<b>Alex's Caves</b>: radiation in Toxic Caves, darkness in the Abyssal Chasm, big dinosaurs in Primordial Caves.",
        "<b>Airships</b>: a fall from the sky is still a fall. Keep the paraglider on you.",
        "<b>Graves</b> hold your items after death: go back, and don't get greedy on the run.",
      ])}
    </div>
  </div>
</section>""")

P.append(f"""
<section class="page">
  <div class="stagehead" style="--c:#555"><span>i</span>Cheat sheet</div>
  <div class="grid3">
    <div class="card"><h3>Getting around</h3><ol>
      <li>Walking + <b>paraglider</b></li><li><b>Horses</b> (Icy's Better Horses)</li><li><b>Hot-air balloon</b></li>
      <li><b>Propeller airship</b></li><li><b>Ornithopter glider</b> (Create, later)</li><li><b>Waystones</b> (fast travel)</li><li>Space (Cosmonautics, late)</li></ol></div>
    <div class="card"><h3>Where things go</h3><ul>
      <li><b>You</b>: backpack + Sophisticated chests</li><li><b>Colony</b>: MineColonies warehouse</li>
      <li><b>Factory</b>: Create logistics</li><li><b>Magic items</b>: Ars storage</li></ul></div>
    <div class="card"><h3>Look it up</h3><ul>
      <li><b>R / U</b>: recipe / uses (EMI)</li><li><b>Hold W</b>: Ponder (Create, Aeronautics)</li>
      <li><b>Worn Notebook</b>: Ars</li><li><b>Jade</b>: look at a block</li><li><b>Explorer's / Nature's Compass</b>: find structures / biomes</li></ul></div>
  </div>
  <div class="grid3">
    <div class="card"><h3>Food</h3><p>Farmer's Delight meals beat raw food; Hands-On Delight lets you cook in-world. Colony cooks and farmers take over later.</p></div>
    <div class="card"><h3>Fishing</h3><p>Autofish recasts for you. Unusual Fish and Hybrid Aquatic fill rivers and seas with new catches.</p></div>
    <div class="card"><h3>Looks</h3><p>Better Clouds uses the Minecraft Clouds setting. Complementary shaders are installed and off by default. VanitySlots and Simple Hats handle cosmetics.</p></div>
  </div>
  {callout("tip", "Schematics from createmod.com", "Those are Create <b>.nbt</b> schematics. Drop them in the instance's <b>schematics</b> folder, load one at a <b>Schematic Table</b> onto an Empty Schematic, place it, and a <b>Schematicannon</b> builds it from your materials. <b>Forgematica</b> (Litematica for NeoForge) also loads them as a see-through guide for building by hand.")}
  <div class="foot">Generated from <code>modpack1/docs/guide/make_guide.py</code>. Pack: <code>modpack1/pack.toml</code>. Audit: <code>modpack1/audit.md</code>.</div>
</section>""")

CSS = """
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
body { margin: 0; font-family: 'Segoe UI', Arial, sans-serif; color: #2a2a2a; background: #fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.page { width: 210mm; height: 297mm; padding: 14mm 14mm 12mm; page-break-after: always; overflow: hidden; position: relative;
  background: linear-gradient(180deg, #fbf7ee 0%, #f5eedf 100%); }
.cover { background: radial-gradient(circle at 80% 0%, #e8dcc0 0%, #f7f1e3 45%, #efe6d2 100%); }
.kicker { text-transform: uppercase; letter-spacing: .18em; font-size: 11px; color: #8a7a55; font-weight: 700; }
h1 { font-family: Georgia, serif; font-size: 46px; margin: 6px 0 2px; color: #2c3a2f; }
.sub { font-size: 16px; color: #5b5446; margin-bottom: 10px; }
h3 { font-family: Georgia, serif; color: #2c3a2f; margin: 8px 0 6px; font-size: 17px; }
p { font-size: 12.5px; line-height: 1.45; margin: 4px 0 8px; }
.small { font-size: 11px; color: #5b5446; }
.roadmap { width: 100%; height: auto; margin: 6px 0 4px; }
.loop { width: 100%; height: auto; }
.two { display: grid; grid-template-columns: 1.1fr 1fr; gap: 14px; }
.keys { font-size: 12.5px; padding-left: 18px; line-height: 1.6; }
.stagehead { display: flex; align-items: center; gap: 12px; font-family: Georgia, serif; font-size: 27px; color: #2c3a2f;
  border-bottom: 3px solid var(--c); padding-bottom: 6px; margin-bottom: 10px; }
.stagehead span { display: inline-flex; width: 42px; height: 42px; border-radius: 50%; background: var(--c); color: #fff;
  align-items: center; justify-content: center; font-family: 'Segoe UI', sans-serif; font-weight: 800; font-size: 20px; }
.check { list-style: none; padding: 0; margin: 4px 0 8px; }
.check li { display: flex; gap: 8px; align-items: flex-start; font-size: 12.6px; line-height: 1.4; margin: 5px 0; }
.box { flex: 0 0 13px; width: 13px; height: 13px; border: 2px solid #8a7a55; border-radius: 3px; margin-top: 2px; display: inline-block; background: #fffdf7; }
.recipes { display: flex; flex-wrap: wrap; gap: 10px; margin: 6px 0; }
.recipes.col { flex-direction: column; }
.recipe { background: #2a2f3a; border-radius: 10px; padding: 8px 10px; color: #f3efe6; box-shadow: 0 2px 0 rgba(0,0,0,.15); }
.rtitle { font-weight: 700; font-size: 13px; margin-bottom: 6px; display: flex; gap: 6px; align-items: center; }
.badge { font-size: 9px; background: #8e57b8; padding: 1px 6px; border-radius: 8px; font-weight: 600; }
.mod { font-size: 9px; color: #c8b98f; font-weight: 600; margin-left: auto; padding-left: 8px; }
.rbody { display: flex; align-items: center; gap: 8px; }
.grid { display: grid; gap: 3px; background: #1a1e27; padding: 4px; border-radius: 6px; }
.tile { width: 42px; height: 42px; border-radius: 4px; font-size: 8.4px; line-height: 1.05; font-weight: 700; display: flex;
  align-items: center; justify-content: center; text-align: center; padding: 2px; border: 1px solid rgba(255,255,255,.18); }
.tile.empty { border: 1px dashed rgba(255,255,255,.08); }
.tile.big { width: 58px; height: 58px; font-size: 10px; border: 2px solid #c8b98f; }
.arrow { font-size: 20px; color: #c8b98f; }
.outwrap { position: relative; }
.count { position: absolute; right: -4px; bottom: -6px; background: #c99a2e; color: #1a1e27; font-weight: 800; font-size: 11px; border-radius: 8px; padding: 0 5px; }
.rnote { font-size: 10px; color: #d8d1c2; margin-top: 6px; max-width: 250px; line-height: 1.3; }
.callout { border-radius: 10px; padding: 9px 12px; margin: 8px 0; font-size: 12.3px; line-height: 1.42; }
.callout .ctitle { font-weight: 800; margin-bottom: 3px; }
.callout.info { background: #e3eef5; border-left: 5px solid #3f8fb8; }
.callout.warn { background: #f7e3d8; border-left: 5px solid #c0662f; }
.callout.tip { background: #e7f0df; border-left: 5px solid #5f7f6a; }
.chain { display: flex; flex-wrap: wrap; gap: 6px; align-items: center; font-size: 12px; margin: 8px 0; color: #8a7a55; font-weight: 700; }
.chain span { background: #5f7f6a; color: #fff; padding: 4px 8px; border-radius: 6px; }
table.eyes { width: 100%; border-collapse: collapse; font-size: 11.6px; }
table.eyes th { text-align: left; background: #2f5f8f; color: #fff; padding: 4px 6px; }
table.eyes td { padding: 3px 6px; border-bottom: 1px solid #e0d6c0; }
table.eyes tr:nth-child(even) td { background: #f1e9d7; }
.threat { width: 100%; height: auto; margin-bottom: 6px; }
.tt { font-size: 12px; line-height: 1.25; color: #2a2a2a; padding: 4px 6px; }
.grid3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 10px; margin-bottom: 10px; }
.card { background: #fffdf7; border: 1px solid #e0d6c0; border-radius: 10px; padding: 8px 12px; font-size: 12.3px; line-height: 1.45; }
.card ol, .card ul { padding-left: 18px; margin: 4px 0; }
.foot { position: absolute; bottom: 9mm; left: 14mm; right: 14mm; font-size: 9.5px; color: #8a7a55; line-height: 1.35; }
code { font-family: Consolas, monospace; font-size: 9.5px; }
"""

doc = f"<!doctype html><html><head><meta charset='utf-8'><title>Vladzenn's Magitech Early-Game Field Guide</title><style>{CSS}</style></head><body>{''.join(P)}</body></html>"
OUT_HTML.write_text(doc, encoding="utf-8")
print("wrote", OUT_HTML)

if "--no-pdf" not in sys.argv:
    with TemporaryDirectory(prefix=".guide-print-", dir=OUT_PDF.parent) as scratch:
        scratch = Path(scratch)
        pdf = scratch / OUT_PDF.name
        cmd = [EDGE, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
               f"--user-data-dir={scratch / 'edge'}", f"--print-to-pdf={pdf}", OUT_HTML.as_uri()]
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=180)
        if result.returncode or not pdf.is_file() or not pdf.stat().st_size:
            raise SystemExit(f"Edge PDF export failed ({result.returncode})\n{result.stderr[-1200:]}")
        # Stage next to the final file so it inherits the docs folder's Windows ACL.
        ready = OUT_PDF.with_name(f".{OUT_PDF.name}.ready")
        with ready.open("xb") as output:
            output.write(pdf.read_bytes())
        ready.replace(OUT_PDF)
    print("wrote", OUT_PDF)
