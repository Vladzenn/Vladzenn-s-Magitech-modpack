# Modpack 1: worldgen, seasons and day-length options

Research for a decision point (the owner picks). Owner's goal (2026-11-24): **semi-realistic terrain, preferably with seasons; days twice as long, nights vanilla length.**

All version data is from the Modrinth API, checked **2026-11-24**, for Minecraft 1.21.1. The loader isn't decided yet, so both are listed.

## How these mods fit together

Worldgen mods do one of two jobs, and a set is one of each:

- **Terrain shaper** (the shape of the land: continents, mountains, rivers, caves). **Pick one only.** Two shapers overwrite each other's density functions or noise settings.
  - Larion, Tectonic, Lithosphere.
- **Biome layer** (what grows on the land).
  - WWOO (reworks vanilla biomes, vanilla blocks only), Terralith (~95 new biomes, vanilla blocks only, also adds some terrain types), Nature's Spirit (new biomes **plus new blocks and items**: woods, plants).

| Shaper ↓ / Biomes → | WWOO | Terralith | Nature's Spirit |
|---|---|---|---|
| **Larion** | ✅ author-recommended pair (prefers the WWOO **datapack**; see cons) | ❌ Larion's author lists Terralith as incompatible | ✅ biome-only mods are compatible, per Larion's author |
| **Tectonic** | ? likely (WWOO says "good compat with other worldgen mods"), not confirmed | ✅ built-in (Tectonic ships Terratonic) | ✅ listed by Tectonic |
| **Lithosphere** | ✅ recommended by a DH+Iris pack author (Feb 2026), not by Lithosphere itself | ? not stated (both touch overworld noise; avoid) | ✅ listed by Lithosphere |

## The three requested pairs

| | A. Larion + WWOO | B. Tectonic + Terralith | C. Lithosphere + Nature's Spirit |
|---|---|---|---|
| **Look** | "Epic fantasy", dreamlike vistas at huge scale; WWOO makes vanilla biomes realistic | Continent-scale land, mountain ranges near the build limit, ~95 biomes from realistic (Yellowstone, Yosemite Cliffs) to light fantasy (Amethyst Rainforest, Moonlight Grove, sky islands) | Cinematic, smoother terrain: continents, deep oceans, gradual coasts, karst, river valleys, big lakes, larger biomes; NS biomes are real-world inspired |
| **Realism** | Terrain: fantasy. Biomes: realistic | Semi-realistic, with some fantasy biomes (sky islands can be turned off in `terralith.json`) | Closest to "semi-realistic" |
| **Intensity** | Extreme (world height −128 to 512) | Strong | Moderate–strong |
| **New items** | None (vanilla blocks) | None (vanilla blocks) | Yes: NS woods, plants, blocks (client + server) |
| **1.21.1 builds** | Larion 4.3.0 (NF 3 + Fabric 21 releases); WWOO 2.6.7 both (needs Cristel Lib) | Tectonic 3.0.28 both (2026-09-11); Terralith 2.6.2 both (2026-06-09); both need Lithostitched | Lithosphere 1.9 both (2026-11-10); NS 2.3.2 NF (2026-10-25) / 2.2.6 Fabric (2026-10-15); both need Lithostitched |
| **Maintenance** | ⚠ **Larion last updated 2025-03-17 (20 months): stale.** WWOO's 1.21.1 build is from 2026-05 | ✅ Tectonic lists 1.21.1 as a supported version (project updated 2026-11-07); Terralith updated 2026-09 | ✅ both updated in the last month |
| **Popularity** | Larion 179k dl / 764 follows; WWOO 2.2M / 1.5k | Terralith 25M / 9.2k; Tectonic 18M / 7.6k. **Cobbleverse (favoured) uses Terralith** | Lithosphere 1.3M / 1.7k (high follow ratio = momentum); NS 10.9M / 1.9k |
| **Distant Horizons** | Larion's author recommends DH + pre-generating | Widely used with DH ("always works", DH+Iris pack) | Lithosphere recommends DH/Voxy |
| **Vanilla Backport worldgen** | No compat addon; test pale garden etc. or turn VB worldgen off | **VB Compat** (`vb-compat` 2.3, both loaders) adds VB leaf litter, wildflowers, fallen trees to Terralith biomes | **VB Compat** covers Nature's Spirit |
| **Seasons extras** | – | Fabric Seasons: Terralith Compat (2023, stale) | Fabric Seasons: NS Compat (2025) |
| **Performance** | Heaviest: Larion's author says it "slows worldgen a lot" and recommends C2ME/Noisium; taller world | Moderate; tall mountains cost some worldgen time | Moderate; Lithosphere recommends C2ME |
| **Risks** | Larion's author says use the WWOO **datapack**, not the mod (load-order issues), and mountains can be "chopped off" at Y=320 by WWOO's dimension file. Our builder can't ship datapacks yet. | Few. Most tested combination | NS adds items to unify with other content mods later; Lithosphere breaks any other overworld-noise datapack |

## Seasons (both loaders matter)

| | Serene Seasons | Ecliptic Seasons | Fabric Seasons |
|---|---|---|---|
| What | Season colours, winter snow in temperate biomes, crop seasons (configurable) | 24 "solar terms", gradual snow build-up and melt, seasonal weather, **changes daylight length through the year** | Season colours and snow |
| 1.21.1 | 10.1.0.9 both loaders (2026-09-05); every 1.21.1 build is tagged **beta** (Glitchfiend tags all its builds beta); needs GlitchCore | **NeoForge only** on 1.21.1 (0.15.6 beta, 2026-11-24; 47 release builds); the Fabric rewrite has no 1.21.1 | **Fabric only**, 2.4.2-BETA from 2024-10-06: ⚠ stale |
| Popularity | 7.8M / 2.9k | 401k / 235 | 10M / 1.9k |
| DH | Fabric bridge: Serene Seasons X Distant Horizons 1.0.3 (keeps LOD colours in sync). **No NeoForge bridge found**, so distant LODs may keep old season colours there | Claims built-in DH, Sodium and Iris support | – |
| Shaders | Complementary + Euphoria Patches (Fresh & Smooth, Cobbleverse) lists it as fully supported | Claims Iris support | Euphoria lists Fabric Seasons: Extras |
| Day length | Doesn't change it | Changes it itself, so it would fight Better Days: turn one off | – |

## Day length: Better Days

- `betterdays` 1.21.1-3.3.6.3, **release** builds for NeoForge and Fabric (2026-04-24), project updated 2026-09-28, 5.7M downloads. It continues Hourglass (Hourglass and Time Control have no 1.21.1 builds).
- It sets day and night speed **independently**. Config `config/betterdays-common.toml`: `speedMethod = "MINUTES"`, `daySpeedMinutes = 20.0`, `nightSpeedMinutes = 10.0` (vanilla is 10 + 10).
- It lists Serene Seasons, Fabric Seasons and Ecliptic Seasons as compatible. Its `SEASON` mode varies the day length by season and latitude, but that also changes night length, so it doesn't match the brief.
- Side effects: it replaces vanilla sleep with time speeding up while you're in bed (can be turned off); incompatible with Steve's Realistic Sleep and Immersive Snow (the latter only when a seasons mod is present).
- Test items: season length vs the longer day (seasons count days, and a day now lasts 30 real minutes).
- Smaller alternatives: OpticManager (needs CreativeCore), Day Length (9k dl). No reason to prefer them.

## If we pick C: Lithosphere + Nature's Spirit (checked 2026-11-24)

**Lithosphere 1.9 (2026-11-10)** is a big update: mountains redone, (strato)volcanoes, a **rain shadow** effect (dry land behind mountains), biome placement reworked, structures no longer buried; needs Lithostitched 1.8+. It's two weeks old, so pin 1.8.2 if it misbehaves. It's a datapack shipped as a mod (one jar for many versions), with no config.

**Nature's Spirit** (1.21.1 branch on GitHub): 105 biome files, a per-biome on/off config (`biome.has_*`), `datapack.vanilla_trees_toggle` (off) and `datapack.mountain_biomes_toggle` (on: it reworks vanilla mountain biomes). It tags its biomes with common `c:` tags (is_hot, is_dry, is_snowy...) and Cobblemon tags, but ships **no Serene Seasons tags**.

### Support mods

| Mod | 1.21.1 build | Why | Verdict |
|---|---|---|---|
| Lithostitched | 1.8.1, both | Required by both | Added automatically |
| VB Compat (`vb-compat`) | 2.3, both, release | Puts Vanilla Backport's leaf litter, wildflowers and fallen trees into NS biomes | Add |
| Better Days | 3.3.6.3, both, release | 20-min day, 10-min night | Add |
| Seasons mod | see below | | Pick |
| Chunky | 1.4.23, both, release (2025-04; project updated 2026-11) | Pre-generate around spawn: no stutter from heavy worldgen, real terrain under DH | Optional, recommended |
| Improved Village Placement | 1.2.0, both, release (needs Lithostitched) | Villages only on flat ground; Lithosphere's mountains and cliffs | Optional (on the owner's cool-mods list) |
| Snow Under Trees | v1.7, **NeoForge only** | Snow under trees in winter; has a Serene Seasons fix | Only with Serene Seasons on NeoForge |
| NoisiumForked | 2.7.0, both | Lithosphere recommends Noisium | **Don't add**: the starter's Fast Noise declares it incompatible and does the same job |
| C2ME | **alpha** only, both | Lithosphere recommends it | Not now; test later (also commented out in the starter) |
| Farmer's Cutting: NS / Macaw's NS / Every Compat / Dynamic Trees for NS | release builds (DT for NS: NeoForge only) | Make NS woods work with Farmer's Delight, Macaw's, Create and other wood mods | Only if we add those mods |
| Fabric Seasons NS Compat, More Compatibility Variants NS | Fabric only | – | Skip |

Starter mods that already cover the rest: Distant Horizons (Lithosphere recommends it), Fast Noise (worldgen speed).

Config and test items:
- Vanilla Backport worldgen (pale garden, sulfur caves, dappled forest) vs Lithosphere's new terrain: check in a fresh world, turn off what clashes.
- NS: turn off any biome that doesn't fit.
- Shaders: Euphoria Patches rates NS "Partial Support" (some NS plants won't sway).

### Seasons with this set

| | Ecliptic Seasons | Serene Seasons |
|---|---|---|
| Loader | NeoForge only | Both |
| NS biomes | **Automatic**: any biome without an Ecliptic tag is classified by its own rainfall settings (`BiomeClimateManager`, checked in source); icy/snowy via the `c:` tags NS sets | Its tropical and no-season lists name vanilla biomes only. NS's hot biomes (tropical woods, drylands, scorched dunes, arid savanna, xeric plains...) would get temperate seasons unless we add a tag file (KubeJS or a global-datapack mod) |
| Fit with Lithosphere | Seasonal rain and snow by biome climate suits the rain shadow | Simpler: colours, snow, crops |
| Distant Horizons | **Built in** (DH compat code in its source) | Bridge on Fabric only |
| Day length | Own seasonal daylight, `DynamicDaylightDuration = true` by default: **turn off** so Better Days owns the clock | Doesn't touch it |
| Season length | `LastingDaysOfEachTerm = 7`: 42-day seasons, about 21 h of play each with 30-min days. Shorten | Tune in Phase 6 |
| Status | Very active (build today; newest beta, 47 release builds for 1.21.1); 401k downloads | Active; every build tagged beta; 7.8M downloads |

## Sources

- Modrinth API project and version data for every slug above, 2026-11-24.
- Mod descriptions: Larion (compat notes, WWOO advice), Tectonic (Terralith/biome mod compat), Terralith, Lithosphere, WWOO, Better Days README on GitHub (config keys), Ecliptic Seasons, VB Compat.
- Distant Horizons & Iris Shaders modpack description (terrain mod notes, Feb 2026): https://modrinth.com/modpack/yiYYuulE
- Serene Seasons X Distant Horizons: https://modrinth.com/mod/serene-seasons-x-distant-horizons
- GitHub source, read 2026-11-24: Team-Hibiscus/NaturesSpirit (branch 1.21.1: biome list, tags, `NSConfig.java`), Glitchfiend/SereneSeasons (branch 1.21.1: biome tags), TeamTeaMC/Ecliptic-Seasons (branch neoforge-1.21.x: `BiomeClimateManager.java`, `CommonConfig.java`, `compat/distanthorizons`).
- Lithosphere version changelogs on Modrinth (1.8.1 to 1.9).
