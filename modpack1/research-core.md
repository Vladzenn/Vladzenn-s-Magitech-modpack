# Modpack 1: core mods, platform, compat and options

The owner's pitch (2026-11-24): **a colony builder with magitech and a lot of exploration.** All data is from the Modrinth API, checked **2026-11-24**, for Minecraft 1.21.1, unless marked CurseForge (CF) or web.

## Platform (Phase 1)

| Core mod | NeoForge 1.21.1 | Fabric 1.21.1 | Notes |
|---|---|---|---|
| MineColonies (+ Structurize, BlockUI, Domum Ornamentum, MultiPiston) | CF only | – | Modrinth page is stale (1.18.2). Web: a 1.21.1 build dated May 2026. **Manual download** |
| StyleColonies | CF only | – | Not on Modrinth; seen in MineColonies pack changelogs. **Manual download** |
| MCA Reborn | 7.7.36 release (2026-08-16) | same | |
| Create | 6.0.10 release (2026-04-21) | none | |
| Create Aeronautics (needs Create, Sable) | 1.3.3 release (2026-11-20) | none | |
| Ars Nouveau | 5.13.5 release (2026-11-09) | none | |
| Iron's Spells 'n Spellbooks | 3.16.4 release (2026-11-19) | none | |

**Result: NeoForge 1.21.1.** Create, Aeronautics, Ars and Iron's have no Fabric 1.21.1 build, and MineColonies is Forge/NeoForge. Ecliptic Seasons (NeoForge-only) therefore fits.

**CurseForge-only jars** (the builder can't fetch or check them; the owner downloads them into `modpack1/overrides/mods/`): MineColonies, Structurize, BlockUI, Domum Ornamentum, MultiPiston, StyleColonies, plus any CF-only addons picked below.

## Owner rules: backports

| Request | Finding | Verdict |
|---|---|---|
| Spear | Already in the starter: Vanilla Backport 1.2.2 (2026-10-25) has spears + Lunge (and now works with Better Combat) | ✅ nothing to add |
| Straw bed | Added in **26.3 snapshot 3**; 26.3 was **released 2026-09-15** (Modrinth game-version list), and several 26.3 mods build on it. `straw-bed-backport` v1.0.9 (both loaders, release, 2026-10-25, MIT): recipe 3 hay bales → 4 beds (matches the snapshot notes), consumed on use, doesn't set spawn, breaks in Nether/End | ✅ released and vanilla-accurate; small mod (5k dl), boot-test |
| "The Sift" | The vanilla Sift was **announced** (Gamescom Aug 2026, Minecraft Live 2026-09-26) **for 2027**; not in any release | ❌ `sift-backport` (claims to follow announcements) breaks the "no unreleased features" rule |
| Mielon's The Sift 2.0 | Separate fan-made dimension mod (2.0.6, both loaders, release, 2026-11-21, 478k dl): 11 biomes, mobs, the Monarch boss, Siftite (Netherite upgrade), Monarch Elytra; portal via Ancient City + note-block melody. Uses Dungeons II sounds and 26.4-snapshot textures | ⚠ not a backport, but themed on an unreleased feature and will differ from Mojang's version: **owner decides** |
| Cushion | Also new in 26.3 (same snapshot) | Not requested; mention only |

## Magic and tech bridges

| Bridge | Mod | Build | Verdict |
|---|---|---|---|
| Ars ↔ Iron's | **Ars 'n Spells** 3.3.5 (release, 2026-10-02) | NeoForge | **Add.** Mana unification (5 modes), cross-casting both ways (Spell Transcription, Spell Loom puts Ars spells into Iron's books), shared progression, curio/Apotheosis mana stats |
| Ars ↔ Iron's | Iron & Nouveau (web: CF only) | CF | Overlaps Ars 'n Spells (Iron's spells as Ars glyphs). One mod per job: skip unless wanted specifically |
| Ars ↔ Iron's | Mana Unification | Modrinth: **1.20.1 only** | ❌ no 1.21.1 |
| Create ↔ Iron's | **Create: Wizardry** 0.5.1-pre1 (beta; 13 earlier releases, 2026-06) | NeoForge | Add |
| Create ↔ Ars | **Ars Creo** 5.4.0 (release, 2026-05) | NeoForge | Add (Create Ars Nouveau, 15k dl, is the weaker alternative) |
| Ars ↔ Sable | **Ars Sable** 1.3.0 (release, 2026-11-21) | NeoForge | Add |
| Iron's ↔ Sable | **Iron's Sable compat** 1.0.5 (release, 2026-06) | NeoForge | Add ("fixes most crashes") |
| MineColonies ↔ Create | Create: MineColonies Link (web: CF, unofficial) | CF | Optional |
| MineColonies extras | MineColonies Tweaks, MineColonies Compatibility (colonists use modded tools) (CF); Talking Colonists (Modrinth, 2026-11-17) | CF / Modrinth | Optional |
| Storage | **Sophisticated Backpacks** 3.26.23 + **Sophisticated Storage** 1.6.20 (releases, Nov 2026); Create Integration for both (official); Storage in Motion | NeoForge | Add (Create Plus uses Backpacks) |
| Create + shaders | Iris & Oculus Flywheel Compat **or** Colorwheel (never both); Iris Veil Compat 0.4.0 (**alpha**) for Aeronautics under shaders | | Decide when shaders are tested |

## Create Aeronautics addons (all NeoForge 1.21.1)

**Compat and fixes (recommended):**
- `sablecompat` Sable: Physics Compat 1.3.0: mass/physics tags for modded blocks (Create Plus uses it)
- `create-aeronautics-compatability` 1.1.3: fixes mods that don't work with Aeronautics
- `jade-sable-compat` 1.3.0: Jade (starter) on airships
- `create-sable-dynamic-lights` 2.3.1: Sodium Dynamic Lights (starter) on contraptions and airships
- `ssrd` 1.8.8: airships render at long range, with Distant Horizons support (needs Sodium)
- `ars-sable`, `irons-sable-compat` (above)
- Only with the matching mod: `carryon-aeronautics-compat` (Carry On; Create Plus), `waystones-sable` (Waystones; newest is a beta SNAPSHOT)

**Content (pick what fits; most-used first):**
- `create-propulsion-simulated` 1.1.5 (1.1M dl): thrusters and propulsion
- `create-aeroworks` 1.5.0: gyroscope, joystick and control blocks
- `create-aeronautics-transmission-linkage`: vehicle design parts
- `create-aeronautics-gadgets-and-gizmos`: new controls and interactions
- `create-aeronautics-automated-logistics` 0.7.0: airship station networks, automatic docking and routes (fits colony logistics)
- `create-aeronautics-encased-fluid-pipes` (Create Plus)
- `create-aeronautics-climbable-rope`, `create-aeronautics-throwable-rope-connector`: ropes and docking
- `create-hangars` 1.0.0: worldgen hangars to find (exploration)
- `create-deep-seas` 3.4.8 (**beta**): submarines and boats
- `create-aeronautics-physics-gantry`, `linear-bearing`, `aeronautics-dyeable-components`
- Visual: `aeronautics-propeller-blur`, `aero_cam_sync` (camera tilt)
- Skip for now: `sable_beyond` (alpha only), `tree-physics` and `sable-ragdolls` (fun, but physics cost)

## Exploration

### Paragliders (pick one)

| | Paragliders (Tictim) | Reliable Gliders | Create: Ornithopter Glider | Gliders (Suff99) |
|---|---|---|---|---|
| Style | Breath of the Wild paraglider; stamina wheel; updrafts from fire; Heart Containers and Stamina Vessels bought with Spirit Orbs at Goddess Statues (village structures) | Simple balanced glider; durability; first-person view; updrafts by block tag; Curios slot | Da Vinci-style wing set with custom animations and sounds; crafted in Create's Mechanical Crafter | Wood/iron/gold tiers plus upgrades; first- and third-person animations; Create-styled; Curios |
| 1.21.1 NeoForge | 21.1.5 release (2026-03-22) | 2.1.1 release (**today**) | 1.2.1 release (2026-10-19) | 1.1.8 release (2025-08: 15 months) |
| Popularity | 2.96M / 293 | 52k / 114 | 78k / 89 | 1.6M / 768 |
| Fit | Adds a stamina/health progression | Minimal | Magitech progression (Create) | Tiered progression |
| Flags | Stamina system can be turned off | – | – | ⚠ stale on 1.21.1 |

Hang Glider is out: its only 1.21.1 build is from 2024-09.

### Dimensions

- **The Aether** 1.21.1-1.5.10 (NeoForge, 2025-09-28): ⚠ **no update in 14 months**; requires owo-lib, which is **beta-only** on NeoForge (0.12.15.6-beta.1). Deep Aether 1.1.5.1 (2026-03) adds content (needs TerraBlender). Aether Redux has no 1.21.1 build.
- **Immersive Portals:** the official NeoForge port is 6.0.7 (2025-06-18, one release); its own changelog says Iris support isn't complete. Community forks with Sodium/Iris/DH fixes exist on CF only (unverified). The IP x Sable bridge is beta 0.1. ProtoManly's Weather and Better Clouds (Fabric) declare it incompatible. **Highest-risk mod in this list.**
- Deeper and Darker (sculk "Otherside" dimension) overlaps Mielon's Sift: pick at most one.

## Weather and rain

| Layer | Option | 1.21.1 NeoForge | Notes |
|---|---|---|---|
| Rain/snow look | **Particle Rain** (starter) | v4.0.4 release (2026-11-19) | 3 favoured packs; Ecliptic decides where it rains, Particle Rain draws it |
| Clouds | **Better Clouds** | 1.13.11 release (2026-09) | 5.8M / 3.7k; its Fabric build marks Immersive Portals incompatible |
| Clouds | Simple Clouds | 0.7.3 **beta** (2025-08) | Storm clouds with local weather: overlaps Ecliptic's weather |
| Fog/sky | **Atmospherics** | 2.6.5.2 release (2026-09) | Per-biome fog, sky, haze, stars; DH bridge exists (known-issues) |
| Fog | Fog (Fresh & Smooth) | 1.11.0 release (2025-10) | Needs Architectury, YACL, MRU. Same job as Atmospherics: pick one |
| Sound | Sound Physics Remastered (3 refs) | 1.5.2 **beta** | Reverb and occlusion |
| Sound | AmbientSounds (2 refs) | 6.3.11 release | Biome ambience |
| Sound | Cool Rain Reforged | 1.0.2 release | Rain sounds on blocks (Fresh & Smooth uses Cool Rain on Fabric) |
| Storm overhaul | ProtoManly's Weather | 0.17.21 **alpha** | Raymarched storms and tornadoes (on the owner's cool-mods list); runs its own weather; declares conflicts with Serene Seasons, Immersive Portals, DH < 3.3.0, Sodium < 0.8.12; PMShaders for Iris. Not tested with Ecliptic |
| Storm overhaul | Weather Storms & Tornadoes | 2.8.7 release (2026-05) | Also takes over the weather |
| Shaders | Complementary Reimagined (starter, off) + Euphoria Patches | | Wet surfaces and puddles: the biggest rain upgrade, at a GPU cost |

No reported conflict between Ecliptic and Particle Rain, PMWeather or Weather2 was found (web). Ecliptic's MultiMod Patch (CF) covers Pretty Rain.

## Nether, End and structures (suggestions)

**Nether** (one terrain + one biome mod + structures):
- Terrain: Amplified Nether 1.2.16 (Stardust Labs, release 2026-07)
- Biomes: Luminous: Nether 1.3.4 (NeoForge-only, biomes + mobs + blocks, 2026-09); Nether Descent 1.0.14 (Potion Studios, release 2026-11); Pyrellium 0.4.3 (vanilla+, early); Gardens of the Dead 5.0.2 (spooky, 2025-12); Hearths 1.0.5 (small vanilla+ touches, 2025-10)
- Not usable: Incendium (1.21.1 build is a 2024 alpha), BetterNether (no NeoForge 1.21.1)
- Structures: YUNG's Better Nether Fortresses (Create Plus), Formations Nether, MNS (Moog's)

**End** (one terrain/biome mod + structures):
- Stellarity 3.1.0 (release 2026-10, 1.9k follows): fantasy End rehaul with biomes and structures
- Nullscape 1.2.14 (Stardust Labs, 2025-10): surreal terrain only
- The Beyond 1.0.1 (NeoForge-only, release 2026-10, 333 follows, growing fast): biomes, mobs, structures, mechanics
- Not usable: Enderscape (NeoForge 1.21.1 is a 2025 beta), BetterEnd (no NeoForge), Stellarity Lite (alpha)
- Structures: YUNG's Better End Island, MES (Moog's End Structures)

**Overworld structures:** YUNG's suite (vanilla structure redesigns), Explorify (vanilla-friendly, active), MVS (Moog's, 130+), Dungeons and Taverns (9.2k follows; 1.21.1 build 2024-09), When Dungeons Arise (big dungeons, 2025-10), Create: Hangars. Too many structures crowd colony sites; Sparse Structures can thin them.

## Round 3 (2026-11-24): pregen, LOD, Immersive Portals, End, structures, Waystones, combat

### Pre-generation at world creation
- **Genesis - World Previewer & Pregenerator** 2.4.1 (NeoForge release, 2026-11-12): biome and structure map on Create New World, choose spawn, then **pre-generate a radius before entering the world** (progress bar, ETA, pause/resume/cancel; or enter and let it continue behind a HUD). Because the world isn't running yet, no time passes. Also `/genesis pregen` later. Code is partly AI-assisted (disclosed).
- Chunky 1.4.23 is command-only and runs while the world ticks. Genesis covers the job (one mod per job).
- Suggested radius: about 1,500 blocks (≈ 94-chunk radius, ~35k chunks) for early-to-mid game; time it in the boot test. Distant Horizons then builds LODs from those chunks; let DH finish its distant generation before recording, or switch DH's distant generation off while recording.
- Disk: SKlauncher instances live on C: (≈15 GB free). A pregenerated world plus the DH database can take several GB.

### Distant Horizons vs Voxy
- Voxy itself has **no 1.21.1 build**. On NeoForge 1.21.1 it only runs through **Roxy** 0.4.2.1 (beta), a translation layer that loads the Voxy jar made for **1.21.11** and needs Forgified Fabric API (a Connector-style layer). Voxy doesn't generate far terrain itself (Voxygen 2.4.2 and SeedGen 0.3.1 are betas); Ecliptic's Voxy plugin is CF-only; shader support is limited.
- DH 3.3.3 is a native release; Ecliptic has DH support built in; SSRD, Atmospherics and Complementary support DH; DH re-added Immersive Portals compat in 3.1.0.
- **Verdict: keep DH.**

### Immersive Portals: patches and compat
| Piece | What | Where |
|---|---|---|
| **Immersive Portals CE** (NsTut) 6.1.3.1 | Community build for NeoForge 1.21.1; tested Sodium 0.8.12 + Iris 1.8.14-beta.1 (we resolve 0.8.13 + 1.8.14-beta.1), Create 6.0.10 + Flywheel (contraptions stay visible through portals); native Sable moving-sublevel support | CF |
| Sodium/Iris/DH Compat Fork (mizunagames) 6.0.7 | Fixes DH stutter, Sodium 0.8, Iris | CF, fallback if CE has DH trouble |
| Immersive Portals: Make it compatible | Patches for Sodium 0.8, DH ≥2.3, Voxy (beta; DH patch off under shaders) | CF |
| IP x Sable bridge 0.1 | Basic IP + Sable compat | Modrinth beta; **not needed** with CE |
| The Aether 1.5.10 | Native IP support since 1.5.1 | ✅ |
| Distant Horizons 3.3.3 | IP compat re-added in 3.1.0 | ✅ |
| Create: AeroPortals | Airships go through portals | CF, optional |
| ProtoManly's Weather | Declares IP **incompatible** | keep out |
| Better Clouds | Fabric build declares IP incompatible (NeoForge doesn't) | test |
Plan: build and boot without IP, then add CE last and test portals, Aether portal, DH through portals, shaders, an airship near a portal.

### End: pros and cons
| | Nullscape (+ YUNG's Better End Island + MES) | Stellarity | The Beyond |
|---|---|---|---|
| What | Bleak, vast terrain only; End height 384; shattered islands, floating valleys | 23 biomes, varied terrain, 40+ items and Terraria-style weapons, reworked dragon fight (more HP, armor, new attacks), Altar of the Accursed, End cities 5x larger with Illagers | Full terrain, biome, lighting and mob overhaul with lore |
| 1.21.1 | 1.2.14 release (2025-10) | 3.1.0 release (2026-10): **final** v3, author won't update 1.21.1 again | 1.0.1 (2026-10), NeoForge-only, author calls it "very early access" |
| Pros | Stable studio (Stardust Labs, same style as Lithosphere/Terralith); huge islands suit airships; no gear bloat; YUNG's island and Moog's structures add the content | Gives the End a real late game; magic/fantasy fits magitech | Fresh, growing fast |
| Cons | Little new loot by itself | Frozen; **fully incompatible with YUNG's Better End Island**; adds more gear on top of Iron's/Ars/Sift; Stellarity x Nullscape compat is a **datapack** (builder can't ship it yet) | Will change a lot; may break worlds on update |
| Opinion | **Best fit** | Good if you want a boss-and-loot late game | Not yet |

### Structures
- YUNG's set is in the draft (vanilla structure redesigns; builds 2024-10 to 2025-06, mature).
- When Dungeons Arise (2.1.68, 2025-10): huge, ornate, mob-dense; on Lithosphere's terrain they tend to look dropped in, and they compete with colony builds for attention. Opinion: skip it. If more variety is wanted, use one vanilla-friendly add-on such as Explorify (active, 2026-11) and Create: Hangars (already in).

### Waystones balance (config in Phase 6; keys from the 1.21.1 source)
- `worldGen.spawnInVillages = DISABLED` (no village hopping); `chunksBetweenWildWaystones` 25 → ~75 (rare finds).
- `teleports.warpRequirements` supports XP points/levels, **item costs**, cooldowns and refusals, with conditions (`is_interdimensional`, `target_is_global`, `source_is_warp_plate` ...). Defaults: 0.01 XP level per block, 27 levels across dimensions, global waystones free, cap 27. Plan: stronger distance cost, no free global waystones, an item cost (e.g. ender pearl or Ars source), a cooldown; keep warp plates (short-range, player-built) cheap.
- `inventoryButton` off.
- **Waystones: Sable** handles waystones on airships, including teleporting back to an unloaded airship and distance costs from its world position.

### Combat and animations
- Better Combat 2.4.0 (needs playerAnimator **beta**), Combat Roll, Malfu Combat Animation, Better Combat Particle.
- EMF Compat family (same author, Nov 2026): Better Combat, Not Enough Animations, Iron's Spells, Create; they keep Fresh Moves (EMF player model) working with each mod.
- Entity Player Compat 2.2.3 (another author) does the same job for Better Combat and also fixes Paragliders' hanging pose. Fallback if the paraglider pose breaks; don't stack it with EMF Compat: Better Combat without testing.
- Reference-pack animation mods added: 3D Skin Layers, Wavey Capes, Camera Overhaul (the only camera-tilt mod, so no Aeronautics Camera Sync), Fancy World Animations, Swinging Lanterns, Golem Spawn Animation, Elytra Physics, Bedrock Inventory Animations; resource packs Fresh Animations Details/Objects and Fresh Flower Pots.
- Left out: **Fresh Food** (pulls in Sinytra Connector), FA Player Extension (overlaps Fresh Moves), Better Mob Combat (mobs use Better Combat: a difficulty change, ask first).

### Static check of the draft pack.toml (`buildpack.py --check`, 2026-11-24)
- **147 files resolve** for NeoForge 1.21.1 (23 libraries added), **0 errors, 0 declared incompatibilities** among them. Mod jars total ~647 MB.
- Beta builds: Fresh Moves 3.1, Sound Physics Remastered 1.5.2, playerAnimator 2.0.4, owo-lib (Aether), TerraBlender (Deep Aether).
- Create Deep Seas requires `iris-flw-compat`, which settles the Create + shaders bridge (never add Colorwheel).
- Declared conflicts to keep out: Better Days ✗ Immersive Snow, Steve's Realistic Sleep; Fast Noise ✗ NoisiumForked, Moonrise; TMRV ✗ JEI (no JEI: MineColonies' JEI plugin shows in EMI through TMRV); ProtoManly's Weather ✗ Immersive Portals.
- Not checkable by the builder: the CurseForge jars (MineColonies stack, StyleColonies, IP CE). MCA ↔ MineColonies bridges exist on CF (MCA Colony Integration: beta; MCA x MineColonies Integration).
- Test items: Paragliders pose with Fresh Moves; Atmospherics fog on DH LODs; Better Clouds + IP; Ecliptic crop seasons vs MineColonies farmers (they plant out of season: tune crop seasons or use greenhouses); Vanilla Backport worldgen vs Lithosphere.
- Not done: a jar-level scan (declared version ranges, mixin overlaps). It needs the ~647 MB of jars downloaded; ask first.

## Round 4 (2026-11-24): End pick and "kitchen sink" rounds

- End: owner picked **Nullscape + YUNG's Better End Island + MES**.
- **VanitySlots** (`vanity` 2.0.1, NeoForge, 2024-10-01) requires **Accessories** (1.1.0-beta.54, beta only; needs owo-lib beta). Accessories runs as a second accessory system next to Curios (which Ars, Iron's, Artifacts etc. use). Unifying them needs Accessories Compatibility Layer (mixins over Curios, known gaps such as `ICurioSlotExtension`), so it was **not** added. VanitySlots' 1.21.1 build is two years older than the Accessories beta it will run on: **boot-test first**. If it crashes, Transmog (owner's cool-mods list, NeoForge release) does the same job without slots.
- Sources used: reference overview (favoured packs, Create Plus), the owner's cool-mods list, Modrinth compat searches.
- Left out on purpose: Fresh Food and Fresh Flowers & Plants (pull in Sinytra Connector); Visual Effects+ and Polytone (redo fog, sky, clouds and weather particles: Atmospherics, Better Clouds and Particle Rain already do); NetherPortalFix (portal linking clashes with Immersive Portals); Advancement Plaques (Fancy Toasts does the job); Another Furniture (Handcrafted does the job); Relics + Reliquified addons (Artifacts does the job, and they're beta); Comforts (straw bed does the job); Ars Elemental, Too Many Glyphs, Almost Unified (CurseForge only); Every Compat (would add hundreds of wood-variant blocks: suggestion only); Modrinth MineColonies addons (they depend on the CF-only MineColonies, which the builder can't resolve).
- Result of `buildpack.py --check`: **231 files (217 mods, ~830 MB), 0 errors, no declared incompatibilities, no Sinytra Connector.** New beta: Accessories.

### Gaps in the gameplay loop (for the brief)
1. No end goal or progression spine yet; nothing gates Create/Aeronautics/magic/dimensions, so everything can be rushed.
2. Difficulty and death penalty undecided; seasons only bite through crops and snow (no body temperature).
3. Exploration doesn't feed the colony: loot doesn't unlock colony buildings or research.
4. Overlapping systems need clear roles: storage (MineColonies warehouse, Sophisticated, Create logistics, Ars storage lectern) and automation (MineColonies workers, Create, Ars familiars/starbuncles).
5. Economy has pieces (MCA trades, Numismatics, Delivery Required) but no sink or reason to earn.
6. Airships vs Waystones: airship travel needs to stay worthwhile once waystones exist (costs, airship-only cargo).
7. Dimension order undefined (Aether needs glowstone from the Nether; Sift via Ancient City).
8. Power creep: Iron's + Ars + Artifacts + Aether gear + Siftite + Big Cannons.
9. Players (solo/friends) undecided: affects Lootr, voice chat, server checks.

## Round 5 (2026-11-24): owner requests, danger, MCA AI

**Named requests:**
| Request | Result |
|---|---|
| Icy's Better Horses | ✅ 2.1.8 (needs Modonomicon, GeckoLib) |
| Pulse Trims | ✅ 1.0.2 |
| "Hands On" | ✅ assumed Hands-On Delight 1.7.1 (in-world Farmer's Delight cooking; Diegesis beta) |
| Autofish | ✅ XPlus Autofish (release build) |
| Elytra/Chestplate Swapper | ❌ no NeoForge 1.21.1 build → ✅ Elytra Swapper 2.0.0 (same job) |
| Alex's Mobs | ✅ Alex's Mobs Continued 2.3.0 (maintained port; replaces Naturalist) |
| Alex's Caves | ✅ Alex's Caves Continued 1.1.3 (unchanged content, maintained). ⚠ One DH+Iris pack lists Alex's Caves as breaking DH+Iris: shader test |
| Tree physics | none before → ✅ Tree Physics 2.4 (Sable). Test with Nature's Spirit's giant trees |
| End eyes | ✅ End Remastered 6.3.0: 16 eyes from structures, bosses and crafting. YUNG's Better Strongholds says it supports End Remastered; YUNG's redesigned temples/mineshafts use their own chests, so eye loot may need adding there (tuning) |
| Cracker's Wither Storm | ❌ 1.20.1 only on Modrinth and CF; a 1.21.1 "Renovation Update" beta exists only in the devs' doc |
| Caustica | ❌ Fabric 26.2 Vulkan path tracer (DLSS needs RTX); not our version, loader or GPU |
| Not Enough Creepers | ❌ no official 1.21.1 page found → ✅ Creeper Overhaul 4.0.6 |
| Umbrellas | ❌ no NeoForge 1.21.1 build (Fabric/Quilt or newer versions only) |
| Elden Ring Iron's addon | ❌ none found. Closest: CarianStyle 2.5.0 (Elden Ring sorceries/incantations as 113 enchantments; standalone, doesn't touch Ars or Iron's): not added, owner decides |

**Iron's + Ars:** no community progression guide found; packs combine them with a bridge. Ars 'n Spells (in the pack) unifies mana, lets Iron's spell power scale Ars spells, shares school progression, puts Ars spells into Iron's books (Spell Loom) and Iron's scrolls into Ars items (Spell Transcription). Iron's addons register into Iron's spell system, so they reach Ars through the same bridge. Iron & Nouveau (CF) would duplicate the cross-casting.

**Added for danger:** L_Ender's Cataclysm (+ Better Combat compat, Cataclysm Spellbooks), Mowzie's Mobs, Alex's Mobs/Caves Continued, Creeper Overhaul, Legendary Monsters, Dark Doppelganger.

**Difficulty options (owner to pick):**
| Package | Mods | Notes |
|---|---|---|
| Smarter mobs | Improved Mobs 1.16.1 (release, 2026-11) | Mobs break and place blocks, use items, scale |
| Elites and scaling loot | Apotheosis 8.9.0 (Patchouli, Placebo) | Big: also overhauls enchanting; overlaps Enchantment Industry |
| Body temperature | Cold Sweat 2.4.5 | Supports Serene Seasons, **not Ecliptic**, so seasons won't drive it. Tough As Nails: 2024 beta only |
| Death penalty | GraveStone 1.0.40 (+ Gravestone x Sable patch) or Corpse | Items stay where you died, also on airships |
| Magic tuning | config | Ars 'n Spells `spell_power_cap`, mana regen, Iron's spell power |

**MCA Reborn AI chat** (source, branch 1.21.1, `config/mca.json`): `enableVillagerChatAI` (default false), `villagerChatAIEndpoint` (default `https://api.conczin.net/v1/mca/chat`: the MCA author's free server, uses the player name as token, has a conversation limit), `villagerChatAIToken`, `villagerChatAIModel` (default `default`). OpenAI-compatible with `Authorization: Bearer`. Google AI Studio works through `https://generativelanguage.googleapis.com/v1beta/openai/chat/completions` with a current Gemini model name from AI Studio. The key never goes into the pack's overrides (it would end up in the .mrpack); the owner pastes it into the instance's `mca.json`.

**Configs, compats, recipes written so far:** none. Only `pack.toml`. The starter's own overrides (Default Options, borderless config, Iris off) come with it. Planned after the first boot creates the files: Better Days, Ecliptic (daylight off, season length, crop seasons), Waystones balance, Vanilla Backport worldgen toggles, Xaero's minimap, MCA AI, End Remastered eye loot in YUNG's chests.

**Dropped so far:** Naturalist (overlaps Alex's Mobs), Fresh Food (Connector), Visual Effects+ and Polytone (overlap the weather/fog stack).

**Check result:** 263 files (249 mods, ~1.1 GB), 0 errors, no Connector, no declared incompatibilities hit. New betas: Diegesis (Hands-On Delight).

## Round 6 (2026-11-24)

- **Alex's Caves vs our worldgen:** uncertain. It builds its caves from surface rules; with TerraBlender installed (we have it via Deep Aether and Nether Descent) a reported bug leaves the caves as plain stone. The fix mod is Fabric 26.x only. Lithosphere also replaces the overworld noise settings. Boot test: fresh world, `/locate biome alexscaves:magnetic_caves`, visit it, and check the log for "Added 0 ... surface rule types via terrablender". Drop it if the cave is plain stone. Plus the DH + Iris report.
- **Naturalist vs Alex's Mobs Continued:**
  | | Naturalist 2.0.7 | Alex's Mobs Continued 2.3.0 |
  |---|---|---|
  | Who | Original author, 11.8M dl / 4.3k follows | Community continuation (CodxLib), 379k / 251 |
  | Content | Real-world animals, vanilla style, light | ~90 real and fantastical creatures, many dangerous, lots of drops and gear |
  | 1.21.1 addons | Naturallith (Terralith only), Animal Pens (needs that mod) | Alex's Mobs Continued Delight (Farmer's Delight), Sweety's Items RP; most classic addons are 1.20.1 only |
  | Fit | Realism, Nature's Spirit look | Danger, magitech fantasy; same team and library as Alex's Caves Continued |
  Verdict: Alex's Mobs Continued (kept). Not both: they overlap on bears, crocodiles/alligators, elephants, snakes.
- **Unusual Fish** 1.1.13 added (fictional fish; GeckoLib). Overlaps Hybrid Aquatic only loosely (real-world sea life).
- **Human-like villagers:** MCA already turns villagers into humans; MineColonies citizens are human too. MCA x MineColonies Integration (CF, needs MCA 7.7.36+) gives colonists MCA's models, genetics, dialogue and a school for children. MCA Colony Integration (CF, beta) converts villagers between the systems and lists data-loss issues. VCA (MCA clothing) needs a global-datapack loader.
- **Iron's Spells dependents in the pack:** Create: Wizardry, Cataclysm Spellbooks, Discerning the Eldritch, Magic From The East, Dark Doppelganger, Apprentice's Codex, EMF Compat: Iron's, Ace's Spell Utils, plus Iron's-themed Alshanex's Familiars, Aeromancy Additions, Farmer's Spell, Iron's Sable compat (≈12). Dropping Iron's removes all of them and makes Ars 'n Spells pointless.
- Difficulty combo added: Improved Mobs, GraveStone, Gravestone x Sable patch. Hard is picked on the Create New World screen.
- Check: **270 files**, 0 errors, no Connector, no declared incompatibilities.

## Round 7 (2026-11-24): Iron's dropped, Alex's Caves code check, shaders

**Alex's Caves Continued vs our worldgen (source read on GitHub, branch main; TerraBlender branch 1.21.1; Lithostitched branch 21.1; Nature's Spirit branch 1.21.1; Lithosphere 1.9 jar):**
- *Biome placement:* Alex's Caves overrides `MultiNoiseBiomeSource.getNoiseBiome` at HEAD (priority −69420) with its own Voronoi rarity cells plus per-biome climate conditions (`ACBiomeRarity`, `BiomeGenerationConfig`). That's independent of TerraBlender regions and Lithostitched's biome injection, so it layers on top of Lithosphere + Nature's Spirit.
- *Cave materials (surface rules):* with TerraBlender loaded, Alex's Caves skips its own `NoiseGeneratorSettings` merge and hands its rules to TerraBlender (`ModCompatBridge`). The hand-off scan only accepts vanilla `BiomeConditionSource`. **Below 26.2 `isBiome` returns vanilla's condition on purpose** (comment in `ACSurfaceRuleConditionRegistry`), so on 1.21.1 the six cave biomes' rules are registered under the `alexscaves` namespace. TerraBlender's `NamespacedSurfaceRuleSource` applies rules by the biome's namespace, so they apply. The plain-stone bug is 26.2+ only.
- *Nature's Spirit:* uses Lithostitched when it's present (`NatureSpirit.java`: TerraBlender path only if Lithostitched is absent).
- *Side finding:* with TerraBlender loaded, `minecraft:` biomes use TerraBlender's default (vanilla) surface rules. Lithosphere's overworld `surface_rule` uses only vanilla rule types, but its Lithostitched modifier `surface_rule_stony_shore_sand` (sandy beaches instead of stony shores) lands in the fallback and is skipped. TerraBlender comes from Deep Aether, Nether Descent and Myths & Legends.
- Remaining Alex's Caves risk: the DH + Iris report (shader test). Its Primordial Caves already has dinosaurs.

**Dropped:** Iron's Spells + Ars 'n Spells, Create: Wizardry, Iron's Sable compat, EMF Compat: Iron's, Farmer's Spell, Alshanex's Familiars, Aeromancy Additions, Cataclysm Spellbooks, Discerning the Eldritch, Magic From The East, Dark Doppelganger, Apprentice's Codex.

**Added:** Ars Controle, Ars Unification; Ars Elemental 0.7.9.2 on the CF manual list (Ars' biggest addon, CF only). Bosses and enemies: Qliphoth Awakening, Fangs 'n Claws, Hedge's Bestiary, Myths & Legends (needs TerraBlender), The Day of the Beast (finale candidate).
**Skipped:** The Graveyard (needs VillagersTradingPlus, which touches villager trading: risky next to MCA); Reliquified Ars (needs Relics, we use Artifacts); dinosaur mods (Alex's Caves' Primordial Caves already has them underground; surface dinos clash with the semi-realistic world). "Wandering Dinos" doesn't exist; the closest is Wild Dinos (CF).

**Shaders:** every reference pack ships shaders **off** (`enableShaders=false`) with a pack preselected: Fresh & Smooth NeoForge 1.21.1 preselects Visual Vibrance (light); Create Plus preselects Complementary Reimagined; Fresh & Smooth 26.3 ships tuned "Complementary Reimagined + Euphoria Patches" settings. Our starter: Complementary Reimagined, off. Shader-look without shaders: **Visual Effects+** (Polytone; Fresh & Smooth and Create Plus), which overlaps Atmospherics + Better Clouds (decision pending).

**Check:** 262 files, 0 errors, no Connector, no declared incompatibilities.

## Round 8 (2026-11-24): space mods, visuals

**Planets and our worldgen:** planets are separate dimensions with their own noise settings, so Lithosphere (overworld/large_biomes noise only), TerraBlender (only dimension types tagged as overworld/nether regions) and Ecliptic (`ValidDimensions` = overworld) don't touch them. Alex's Caves only places its biomes in whitelisted dimensions and **fails closed** when the dimension is unknown (source comment: written after cave biomes leaked into a Nullscape End), so no cave biomes on planets or in our End.

| | Ad Astra 1.16.26 | Create: Northstar Redux 0.6.6 | Create Cosmonautics 26.08.307 |
|---|---|---|---|
| Status | release (2026-09), 6.1M / 2.4k | **beta only**, 303k / 200 | **beta only**, 134k / 167 |
| How you travel | Its own rockets (4 tiers) + rover | Build rockets from Create contraptions | Rocket engines on Aeronautics (Sable) ships |
| Destinations | Moon, Mars, Venus, Mercury, Glacio | Mars, Moon, Venus (more planned) | Space dimension, Moon, asteroids, orbital mechanics |
| Tech | Own machines, power, cables, oxygen, 250 blocks: a **second tech tree** next to Create | Create-native | Create + Aeronautics-native |
| Addons (NeoForge 1.21.1) | Giselle Addon (convenience/compat), More Structures (dungeons, bosses), Dungeons and Villages | AeroStar (beta) / Northstar Aeronautics Compat (airships between planets), Northstar Sable Iris Horizons Bridge (Iris/Complementary skies, DH fade, Sable structures between planets), Northstar Structures | Expansion (more planets), Warp Drive (Sable ships across dimensions), Deep Air (Deep Seas) |
| Alex's Caves compat | none exists or needed | none | none |
No pick yet: decision point.

**Visuals (no shaders):**
| | Atmospherics + Better Clouds (current) | Visual Effects+ (+ Polytone) |
|---|---|---|
| What | Per-biome fog, sky, haze, stars with smooth transitions (presets in `config/ambientfog`, editor on `B`); vanilla-style volumetric-looking clouds | One package: volumetric fog, sky, sun/moon lens flare and god rays, rain/cloud/star shaders, underwater light shafts, torch and ambient particles, recoloured grass/foliage |
| Evidence | Web research; Better Clouds 3.7k follows | Fresh & Smooth and Create Plus use it |
| 1.21.1 status | Both release (2026-09) | **beta 1.3.1, last 1.21.1 build** (newer versions are 26.x only) |
| With shaders on | Better Clouds has presets for Complementary and others | Its core shaders switch off under Iris shaderpacks |
| With Distant Horizons | DH bridge exists for Atmospherics | Effects apply to normal chunks only; LODs keep DH's own fog |
| With Ecliptic Seasons | No colour changes | **Changes grass/foliage colormaps through Polytone**: likely fights Ecliptic's seasonal colours |
| Effort | Atmospherics presets need tuning (we ship ours) | Works out of the box; wants to sit at the top of the resource-pack list (our totem must stay top) |
Verdict: keep Atmospherics + Better Clouds.

**LOD:** DH stays (Voxy on NeoForge 1.21.1 is still only via Roxy, a beta layer running the 1.21.11 jar). DH works without shaders; shaders aren't needed for DH.

## Round 9 (2026-11-24)

- **Mob mods (all NeoForge 1.21.1 releases):** Creeper Overhaul 4.0.6 (already in), Enderman Overhaul 2.0.3 (20+ biome variants), Golem Overhaul 1.1.1 (9 golem types), Critters and Companions 2.7.0 (small animals), Ribbits 4.1.6 (swamp frog villages; YUNG's API; spawns in swamp biomes by tag, so Nature's Spirit swamps count) + Ribbits: Croaks 2.0.0 (evil Ribbits raid Ribbit villages, Ribbot defenders). Optional, not added: Wandering Ribbit (trader). The overhauls use their own GeckoLib models; Fresh Animations keeps animating the vanilla versions.
- **Create Cosmonautics** 26.08.307 (beta only) + Expansion 1.0.0 (planets, oxygen, space stations, shader support) + Warp Drive 1.1.0 + Deep Air 1.0.2 (needs Create Deep Seas, which we have). Changelog notes: it draws a custom overworld sun, moon and sky (a config switch turns it off if it fights Atmospherics), shows a world-size warning on first join and offers a 40,000-block world-border lock: don't accept it before checking.
- Check: **271 files**, 0 errors, no Connector, no declared incompatibilities. New beta: Create Cosmonautics.

## Performance note

MineColonies (many citizens pathfinding), Aeronautics physics, Distant Horizons and shaders all compete for a GTX 1660 SUPER and 16 GB RAM. Plan on 8 GB allocated, shaders light, and a colony-size test during the boot test.

## Sources (web, 2026-11-24)

- Minecraft.net, 26.3 Snapshot 3 (straw bed, cushion): https://www.minecraft.net/en-us/article/minecraft-26-3-snapshot-3
- Xbox Wire, The Sift announcement: https://news.xbox.com/en-us/2026/09/26/minecraft-new-dimension-sift-dungeons-2/amp/
- Iron & Nouveau (CF): https://www.curseforge.com/minecraft/mc-mods/irons-nouveau
- Immersive Portals Sodium/Iris/DH fork (CF): https://www.curseforge.com/minecraft/mc-mods/immersive-portals-sodium-iris-dh-compat-fork
- MineColonies (CF): https://www.curseforge.com/minecraft/mc-mods/minecolonies
- Create: MineColonies Link (CF): https://www.curseforge.com/minecraft/mc-mods/create-minecolonies
- GitHub: straw-bed-backport recipe (gvoze32/strawbedbackport)

## Round 10 (2026-11-25): enemy variety instead of stat scaling

Owner's direction: variety over number scaling. Gap found: everyday night mobs (zombies, skeletons, spiders, illagers) are vanilla; bosses, caves, oceans and dimensions are already well covered (~15 creature mods). Owner shortlisted 5; checked offline against the installed 0.1.5 set (jar checks: versions, entry points, mixins, deps all clean; 0 feature-order cycles over 143 overworld biomes with them added; 0 shared non-tag data paths; no `@Overwrite` mixins):

| Mod | Build (NeoForge 1.21.1) | Signals | Adds | Compat notes |
|---|---|---|---|---|
| [Create: Hostile Skies](https://modrinth.com/mod/create-hostile-skies) | 0.2.6 **beta**, 2026-09 | 13k dl, 6 open issues (lag near ships, mobs vanish when a ship crashes, despawn bugs) | pillager airship patrols as real Sable ships, 3 tiers | needs Create + Sable + Aeronautics (have); **requires simulation distance 10** (ours 8); physics cost on a memory-tight PC; custom licence. Verdict: perfect theme, not ready |
| [Variants & Ventures](https://modrinth.com/mod/variants-and-ventures) | 1.0.30, 2026-11-16 | 1.9M dl, 893 followers, 25 builds since 2024-08, 0 open issues (faboslav) | Gelid, Thicket, Verdant, Murk + dungeon/trial spawners | Resourceful Lib already installed; biome tags use `c:`/`forge:`/vanilla, some older names (`c:snowy`, `c:swamp`) so a few Nature's Spirit biomes may miss variants (KubeJS tag patch possible); patches `Zombie` alongside VB/MCA/C&C (injections) |
| [Illager Invasion](https://modrinth.com/mod/illager-invasion) | v21.1.6, 2025-05 (1.21.1 branch frozen) | 8.4M dl, MIT (Fuzs port), 48 open issues all versions | ~12 illagers, Invoker boss, 6 structures, Imbuing Table, Platinum Chunk/Sheet | new lib Puzzles Lib; "platinum" name also used by Create Propulsion (different items); mixins on FoodData/mansion pieces/IllagerModel shared with Cataclysm, Alex's Caves, Lithostitched, VB (injections) |
| [Spider Overhaul](https://modrinth.com/mod/spider-overhaul) | 0.1.0, 2026-10-24 | 66k dl, young (since 2026-07), ARR, 7 open issues (Sculk Spiders trigger Wardens; crash with Fowlplay, not in pack) | 7 biome spiders replacing vanilla spiders by `c:` biome tags, 4 structures, swamp lily pads | lily pads checked in the cycle test; patches spawn classes alongside Lithium/Lithostitched; declares MC `[1.21]` (accepted on 1.21.1 like other 1.21 mods) |
| [Undead Unleashed - Continued](https://modrinth.com/mod/undead-unleashed) | 2.0.6-hotfix, 2026-09-24 | 170k dl, ARR, no public tracker | Dreadknight (overworld, weight 10), Wraith (overworld, weight 67, groups of 2-3), Flamebreather (vanilla Nether biomes), plate armour | 8 client-render mixins (camera, player model, held items) in crowded territory with EMF/Fresh Moves/NEA/Better Combat: watch in the boot test; spawn weights tunable by its datapack |
