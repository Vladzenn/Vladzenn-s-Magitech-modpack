# Modpack 1: brief

Phase 0 of `Creation guide/modpack-guide.md`. Answers come from the owner; Claude fills in only what the owner says.

## Pitch

One sentence.

- A colony builder with magitech and a lot of exploration (owner, 2026-11-24).

## Gameplay loop

What the player does in hour 1, hour 10 and hour 50, and what the end goal is.

- Not detailed yet. Pillars: grow a colony (MineColonies, MCA Reborn), magitech (Create + Aeronautics, Ars Nouveau, Iron's Spells), explore a big world (paraglider, airships, extra dimensions).
- Approved 2026-11-24 (owner):
  - **End access:** End Remastered: 16 custom eyes found across the world.
  - **Finale:** Wither Storm isn't on 1.21.1; the finale will be a big boss (Cataclysm, The Day of the Beast) or a scripted KubeJS event (pick later).
  - **Exploration feeds the colony:** postponed.
  - **Roles:** storage: Sophisticated for the player, MineColonies warehouse for the colony, Create for factories (Ars storage lectern optional); labour: colonists work, Create moves things, Ars does magic utility.
  - **Economy:** Numismatics coins; earn through Delivery Required airship contracts; spend on waystone costs, rare goods, colony upgrades.
  - **Airships vs waystones:** waystones rare, costly, none across dimensions; big cargo goes by airship; Automated Logistics routes between colony and outposts.
  - **Dimension order:** Overworld → Nether → Aether → Sift → End (Nullscape) → finale.

## Core mods

The non-negotiables.

- MineColonies + addons + StyleColonies (CurseForge-only, manual download)
- MCA Reborn
- Create + Create Aeronautics + many of its addons
- Ars Nouveau, Iron's Spells 'n Spellbooks, and compat between Create, Ars and Iron's
- Wanted if possible: Immersive Portals, The Aether, "the Sift" (see `research-core.md` for the rule check)
- Optional: Farmer's Delight + addons and compats

## Difficulty

Vanilla, slightly harder or hard, and which systems (temperature/thirst, mob strength, hunger, death penalty).

## Progression

Whether parts of the game are gated, and by what.

## Players

Solo, LAN, or a friends server.

- **Solo** (owner, 2026-11-24). No multiplayer-only mods (Lootr, voice chat); client/server checks are low priority.
- The owner records gameplay: recording tools and pre-generation matter.

## World

Vanilla terrain or terrain mods, new dimensions, structure density.

- **Terrain:** semi-realistic terrain generation (owner, 2026-11-24). Options compared in `research-worldgen.md`; pick pending.
- **Seasons:** preferably yes (owner, 2026-11-24).
- **Day/night:** days twice as long as vanilla (20 min), nights stay vanilla length (10 min) (owner, 2026-11-24).

## Storage and inventory

Backpacks (which mod), and the storage approach (chests, Sophisticated Storage, Create logistics, AE2/RS).

- Sophisticated Backpacks + Sophisticated Storage (owner, 2026-11-24).
- Exploration gear: a paraglider (best-made, great animations); straw bed and spear backports (owner, 2026-11-24).

## Taste

Must-have QoL, banned mods, minimap or not, recipe viewer (the starter ships EMI).

## Extras

Shaders, Distant Horizons (in the starter by default).

- Best-looking rain and weather possible, from the reference packs or the owner's cool-mods list (owner, 2026-11-24).
- Seasons: leaning Ecliptic Seasons; switch only if the pack has to go Fabric (owner, 2026-11-24).

---

## Platform decision

Phase 1: Minecraft version and loader, with the Modrinth check behind it (date checked) and any flagged core mods.

- **Minecraft:** 1.21.1
- **Loader:** NeoForge (proposed, checked 2026-11-24)
- **Why:** Create 6.0.10, Create Aeronautics 1.3.3, Ars Nouveau 5.13.5 and Iron's Spells 3.16.4 have release builds for NeoForge 1.21.1 and none for Fabric; MineColonies is Forge/NeoForge only; MCA Reborn has both. Aeronautics tops out at 1.21.1. Ecliptic Seasons (NeoForge-only) fits.
- **Flags:** MineColonies and its libraries and StyleColonies are CurseForge-only (manual jars). The Aether: no update in 14 months, needs beta-only owo-lib. Immersive Portals: stale official port, community forks on CF only.

**Checkpoint A:** treated as approved 2026-11-24 (the owner continued with NeoForge-only picks); confirm.

**Checkpoint B (ledger):** approved 2026-11-25 (owner: "let's finalize", after the audit). Build 0.1.0 = `exports/Modpack-1-0.1.0.mrpack`: 273 Modrinth files + 8 CurseForge jars + 2 KubeJS scripts. **Next: Phase 5 boot test**, then write the planned configs (see `audit.md`).

## Decisions (options → pick)

One entry per decision point: the job, the options compared, the owner's pick and the reason.

| Date | Job | Options | Pick | Reason |
|---|---|---|---|---|
| 2026-11-24 | Terrain + biomes | Larion + WWOO · Tectonic + Terralith · Lithosphere + Nature's Spirit (see `research-worldgen.md`) | Lithosphere + Nature's Spirit (built from 0.1.0) | |
| 2026-11-26 | Terrain + biomes (re-decision) | Current + Better Trees · current + NS larger-oaks toggle · WWOO replacing NS's 12 vanilla-biome packs · **Lithosphere + WWOO, Nature's Spirit removed** · replacing Lithosphere | **Lithosphere + WWOO 2.6.7** (owner), new world | Owner wanted taller, more realistic forests with room to walk and found NS "too much clutter". WWOO rewrites the 53 vanilla biomes (75 tree types, undergrowth, transitions; vanilla blocks only) and ships Lithosphere compatibility; Lithosphere's terrain and 512 build height stay. Lost with NS: its 67 biomes, ~17 woods and plants, and the NS-only add-ons Farmer's Cutting: NS, VB Compat and VB Mob Variants Compat. Better Trees not added (WWOO uses its own trees). Needs Cristel Lib |
| 2026-11-24 | Seasons | Serene Seasons · Ecliptic Seasons (NeoForge only) · Fabric Seasons (Fabric only, stale) | leaning Ecliptic | Handles NS biomes and DH by itself; revisit only if the pack goes Fabric |
| 2026-11-24 | Paraglider | Paragliders · Reliable Gliders · Create: Ornithopter Glider · Gliders (see `research-core.md`) | **Paragliders + Create: Ornithopter Glider** | Different mechanics: BotW paraglider for early game, Create-built ornithopter for later |
| 2026-11-24 | Weather/storms | Particle Rain base + clouds/fog/sound layers; storm overhaul: none · ProtoManly's Weather · Weather Storms & Tornadoes | **Approved stack, no storm overhaul** | ProtoManly's Weather also declares Immersive Portals incompatible |
| 2026-11-24 | The Sift | Skip · Mielon's The Sift 2.0 (fan dimension); vanilla backport blocked (unreleased) | **Mielon's The Sift 2.0** | Owner's one exception to the no-unreleased rule |
| 2026-11-24 | Immersive Portals | Skip · try last as an experiment | **Wanted**; Immersive Portals CE was the proposed candidate | |
| 2026-11-26 | Immersive Portals fork (re-decision) | CE 6.1.3.1 · Revamped 2.10.2 (formerly Immersive Portals Aeronautics) · none for now | **Revamped 2.10.2** (owner) | CE passed portals and walking but lost ship blocks and hung the rider on "Loading terrain" crossing into the Nether; Revamped passed 41/41 checks (ship + rider + cargo + Create motor, both ways). Depends on Sable 2.0.6 for straddling crossings: keep Sable pinned with it |
| 2026-11-26 | Revamped physics library (re-decision) | Revamped's own physics library (ships straddle portals) · `-Dip_aeronautics.stockPhysics=true` (Sable's library; ships jump through a portal in one step) | **Keep Revamped's library** (owner) | Measured: Revamped's library roughly doubles Sable's physics-step time, which made Tree Physics falls stutter more in 0.1.23 (107 vs 33 ticks over 100 ms across 10 trees). Owner: ships teleporting instead of sliding through is a dealbreaker. Reduce the cost elsewhere (datapack and config tuning) instead |
| 2026-11-24 | Nether | Amplified Nether + biome mod + structures | **Approved**: Amplified Nether + Nether Descent (provisional over Luminous) + YUNG's Better Nether Fortresses | |
| 2026-11-24 | End | Nullscape (+ YUNG's End Island + MES) · Stellarity · The Beyond | **Nullscape + YUNG's Better End Island + MES** | Stable, airship-scale terrain, no gear bloat |
| 2026-11-24 | Vanity | VanitySlots · Transmog | **VanitySlots** (boot-test) | Owner's request; Transmog is the fallback |
| 2026-11-24 | Scope | lean · kitchen sink | **Kitchen sink** (2 rounds added, see `research-core.md` round 4) | Owner request |
| 2026-11-24 | Wildlife | Naturalist · Alex's Mobs Continued | **Alex's Mobs Continued** (+ Alex's Caves Continued) | Owner asked; more danger |
| 2026-11-24 | Difficulty | Improved Mobs · Apotheosis · Cold Sweat · graves · magic tuning | **Hard + Improved Mobs + GraveStone (+ Sable patch) + magic power cap** | Recommended combo; temperature skipped (no Ecliptic support) |
| 2026-11-24 | Series finale | Wither Storm (not on 1.21.1) · alternatives | Alternatives approved; exact boss later | |
| 2026-11-24 | MCA AI chat | MCA free server · Google AI Studio key | **MCA's free server** (recommended setup) | No key needed; Gemini key possible later, pasted by the owner into `mca.json` |
| 2026-11-24 | Xaero's | minimap + world map · world map only | **Both**, minimap configured small with a hide key | Waystone waypoints; recording |
| 2026-11-24 | Wildlife (re-weighed) | Naturalist · Alex's Mobs Continued | **Alex's Mobs Continued** (+ Delight compat, Sweety's Items RP) | More content and danger, shares CodxLib with Alex's Caves; Naturalist is the realistic, official, lighter option |
| 2026-11-24 | Fish | Unusual Fish · Hybrid Aquatic | **Both** | Different styles (fictional vs real); tune spawn weights if oceans feel crowded |
| 2026-11-24 | Human-like colonists | MCA x MineColonies Integration · MCA Colony Integration (both CF) | **MCA x MineColonies Integration** (manual jar) | Colonists get MCA models, genetics, dialogue; the other one converts villagers back and forth and lists data-loss issues |
| 2026-11-24 | Iron's Spells | keep · drop (+ ~12 dependents) | **Dropped** (owner: simplicity) | Ars is the one magic system; more Ars addons instead (Ars Controle, Ars Unification, Ars Elemental via CF) |
| 2026-11-24 | Dinosaurs | Archie's Dinosaurs · Jurassic Reborn · none | **none** (Claude's recommendation) | Alex's Caves' Primordial Caves already has dinosaurs |
| 2026-11-24 | Shaders / sky look | Complementary (off) · Visual Effects+ instead of Atmospherics + Better Clouds | **Keep Atmospherics + Better Clouds**; Complementary stays installed, off by default | VE+ recolours foliage, likely fighting Ecliptic; DH doesn't need shaders |
| 2026-11-24 | Space | none · Ad Astra · Northstar Redux · Create Cosmonautics | **Create Cosmonautics** + Expansion, Warp Drive, Deep Air | Owner: looks most proper; Ad Astra doesn't flow with Create. Beta only; post-End chapter |
| 2026-11-26 | Space revisit | Create Cosmonautics · Northstar Redux | **Northstar Redux 0.6.6 + Northstar Structures 1.1.0** | Owner preferred the simpler Northstar stack for a fresh world. Ships travel between dimensions through portals only (Immersive Portals Revamped); flying Aeronautics ships out of the atmosphere into Northstar space was declined by the owner. |
| 2026-11-25 | Schematics | Litematica (Fabric only) · Forgematica (NeoForge port) | **Forgematica** | Owner wants createmod.com schematics; Create's Schematicannon also loads them |
| 2026-11-24 | Mob overhauls | Creeper / Enderman / Golem Overhaul, Critters and Companions, Ribbits | **All five** (+ Ribbits: Croaks) | Owner's checks; no overlaps found |
| 2026-11-24 | Structures | YUNG's set · When Dungeons Arise · Explorify · MVS | YUNG's set in; WDA pending (opinion: skip) | |
| 2026-11-24 | LOD | Distant Horizons · Voxy (via Roxy) | **Distant Horizons** (Voxy fallback rejected) | Voxy has no 1.21.1 build; Roxy is a beta translation layer |
| 2026-11-25 | Replay recording | Flashback via Sinytra Connector | **Flashback**, with Forgified Fabric API and Flashback NeoForge Fixed | Owner approved the per-pack Connector exception for gameplay B-roll and Aeronautics replays |
| 2026-11-24 | Pregen | Genesis · Chunky | Genesis | Pre-generates before entering the world, so no time passes |
| 2026-11-24 | Waystones | as-is · balanced config | Balanced config (Phase 6) | No village hopping; costs; airship waystones via Waystones: Sable |
| 2026-11-25 | Improved Mobs scaling | Default (×6 health / ×4 damage at difficulty 250, ~83 h) · Moderate (×3.5 / ×2.5) · Gentle (×2.5 / ×1.75) | **Moderate**, bosses included | Bosses grow with the player without becoming walls; MineColonies raiders excluded (raids already scale with the colony), no chest stealing or block-entity breaking, guards ×1.5 health |
| 2026-11-24 | Combat | Better Combat + addons | Better Combat, Combat Roll, Malfu animations, BC Particle, EMF compat | Owner request |
| 2026-11-24 | Day length | Better Days (day 20 min, night 10 min) | pending | Only maintained 1.21.1 mod that sets day and night separately |
