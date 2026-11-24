# Modpack 1: pre-build audit (2026-11-24)

Scope: `pack.toml` as of this date (271 files: 224 picked + 47 libraries, NeoForge 1.21.1), plus the CurseForge jars added by hand. Recipes quoted here and in the early-game guide were read from each mod's own source (GitHub, 1.21.1 branches), not from memory.

## Verdict

**The pack is coherent and ready for a first boot test**, once the CurseForge jars are in and the five "fix before the real world" items below are handled. It isn't polished yet: no configs are written, and nothing has been launched.

The three pillars feed each other:
- **Colony** (MineColonies, MCA): workers, food, materials, a home base.
- **Magitech** (Create, Aeronautics, Ars): machines, airships, magical automation.
- **Exploration** (big Lithosphere world, three extra dimensions, structures, bosses): loot, End eyes, rare materials.

What's still missing is the feedback from exploration back into the colony (postponed by the owner) and a written finale.

## Game flow (as the pack stands)

| Stage | What you do | Systems |
|---|---|---|
| 1. Survive (days 1–2) | Tools, food, shelter, straw beds, backpack, paraglider | vanilla, Sophisticated Backpacks, Paragliders, Farmer's Delight |
| 2. Settle (days 2–5) | Find an MCA village, start the colony (Supply Camp → Town Hall → Builder) | MineColonies, MCA, Handcrafted, Supplementaries |
| 3. Magic (week 1) | Worn Notebook, Archwood, Scribe's Table, Imbuement, Source, Novice Spell Book | Ars Nouveau (+ Ars Elemental) |
| 4. Machines (weeks 1–2) | Andesite alloy, water wheel, press, iron plates | Create |
| 5. First flight (week 2) | Hot-air balloon (envelopes + burner + Physics Assembler + steering wheel) | Aeronautics |
| 6. Midgame | Brass and propellers, Nether, Aether, waystones, trains, End Remastered eyes, Alex's Caves | Create, Aeronautics, dimensions |
| 7. Late | Sift, End (Nullscape), bosses, space (Cosmonautics), finale boss | |

The pacing is good: a balloon is possible at andesite/iron tier, so exploration opens early, while propeller airships need brass (Nether trip), which naturally gates long-range travel to the midgame.

## Fix before the real world (configs and recipe tweaks, no mod changes)

1. **Ars Controle's Portable Brazier Relay** lets you carry a ritual's effect anywhere, including the *Ritual of Flight*. That makes paragliders, balloons and airships pointless. **Recommend:** remove just that item's recipe with KubeJS (keep the rest of Ars Controle). *Owner decision.*
2. **Improved Mobs vs the colony:** mobs that break and place blocks will dig into MineColonies buildings. **Recommend:** limit block-breaking to a short list (doors, glass, leaves) or turn it off, and keep the item-use and scaling features. *Config.*
3. **Ecliptic crops vs colony farmers:** MineColonies farmers (and Farmer's Delight crops) will plant out of season, so winter can starve the colony. **Recommend:** shorter seasons (`LastingDaysOfEachTerm` 7 → 3–4) and check Ecliptic's crop settings before the first winter. *Config.*
4. **Cosmonautics:** it draws its own overworld sun, moon and sky (turn that off so Atmospherics owns the sky), and offers a 40,000-block world-border lock on first join (decline). *Config / habit.*
5. **Waystones balance** (approved): no village waystones, rare wild ones, distance XP + item cost, no free global ones, cooldown. *Config.*

Also planned after the first boot: Better Days (20/10 minutes), Ecliptic `DynamicDaylightDuration` off, Xaero's minimal minimap with a hide key, MCA AI on (free server), End Remastered eyes in YUNG's temple chests, Genesis pre-generation radius, Vanilla Backport worldgen check against Lithosphere, tuned Complementary settings (off by default).

## Risks to watch in the boot test

| Risk | Why | Test / fallback |
|---|---|---|
| **VanitySlots** | Needs Accessories (beta) as a second accessory system beside Curios; its 1.21.1 build is 2 years older than that beta; Artifacts may register into either system | Boot + open both inventories. Fallback: Cosmetic Armor Reworked Forked (no Accessories) |
| **Alex's Caves + DH + shaders** | One pack reported breakage | Shader test underground and near cave entrances |
| **Tree Physics + MineColonies lumberjacks** | Falling-tree physics might trigger on colonist chopping (lag) | Watch a forester work |
| **Mob crowding** | ~15 mob mods share the spawn cap: fewer vanilla mobs, more entities to tick | Check spawns; tune Alex's Mobs, Critters and fish weights |
| **Betas** | Create Cosmonautics, Create Deep Seas, Accessories, owo-lib, TerraBlender, playerAnimator, Diegesis, Sound Physics, Fresh Moves | Read the log for each |
| **Stale** | The Aether (last update 2025-09), VanitySlots (2024), YUNG's builds (2024–25, mature) | Boot test |
| **CurseForge jars** | MineColonies + 4 libraries, StyleColonies, MCA x MineColonies Integration, Ars Elemental: the builder can't check them | Boot test reads their errors |
| **Performance** | 271 files (~1.1 GB jars), MineColonies, airship physics, DH, ~15 mob mods, on a GTX 1660 SUPER / 16 GB with OBS | Measure startup, RAM, FPS. Expect 8–10 GB allocated |

**If performance is short, cut in this order:** Tree Physics → Better Leaves (RP) → Thunderhead → Wavify → Sound Physics Remastered → AmbientSounds → Critters and Companions → Unusual Fish → 3D Skin Layers → Hybrid Aquatic. Lower DH quality before cutting content.

## Redundancy check (one mod per job)

- ✅ One each: renderer, shader loader, LOD (DH), recipe viewer (EMI), minimap, zoom, dynamic lights, camera tilt (Camera Overhaul), seasons, day length, backpacks, chest storage, furniture (Handcrafted), loot trinkets (Artifacts), structure redesigns (YUNG's) + one add-on set (Explorify), economy (Numismatics), magic (Ars).
- ⚖ Deliberate pairs (approved): paraglider (early) + ornithopter (late); Hybrid Aquatic (real) + Unusual Fish (fictional); four storage roles (player / colony / factory / Ars).
- ⚠ Travel is stacked late (waystones, Warp Drive, Ars Controle's warp prism, airships, elytra): fine as long as waystones stay costly and Warp Drive stays in the space chapter.
- ⚠ Boss density is high (Cataclysm, Mowzie's, Legendary Monsters, Qliphoth, Myths & Legends, Aquamirae, Aether, Sift, End, Day of the Beast): the guide orders them by stage.

## Fixed in this audit

- Ledger tidy-up in `pack.toml`: Alex's Mobs Delight moved to `[food]`, Unusual Fish to `[wildlife_and_seas]`; outdated wording fixed (Enchantment Descriptions, difficulty comment).
- Added **Forgematica** 0.4.3 (Litematica's NeoForge port, needs MaFgLib; owner's request). Its known issues are with shaders on 1.21.3+ and with Valkyrien Skies + Sodium; neither applies, but test it next to Sable. A "Forgematica Patch Mod" exists for a NeoForge 21.1.235 issue: use it only if Forgematica crashes. createmod.com `.nbt` schematics also work with Create's own Schematic Table + Schematicannon.
- `--check`: **273 files**, 0 errors, no Connector, no declared incompatibilities.
- Early-game guide: `docs/Modpack1-Early-Game-Guide.pdf` (generated by `docs/guide/make_guide.py`).

## Resolved after the audit (2026-11-25)

- **Ars Controle stays.** Flight stays tied to the Ritual of Flight brazier: `overrides/kubejs/server_scripts/ars_controle_no_portable_flight.js` adds `ars_nouveau:ritual_flight` to `ars_controle:ritual_blacklist`, so the Portable Brazier Relay can't carry flight (every other ritual still relays). The owner's plan: a brazier on the airship, so you fly around the ship but not away from it. **Boot test:** Ars Sable has no ritual-brazier code, so check that a brazier on a moving airship still finds players in range.
- **Built:** `exports/Modpack-1-0.1.0.mrpack` (273 downloads, ~1.16 GB, 15 override files incl. the KubeJS script), `mods.md`, `pack.lock.json`. CurseForge jars not added yet.

## Open owner decisions

1. Keep VanitySlots or switch to Cosmetic Armor Reworked Forked now?
2. Finale boss: Day of the Beast, a Cataclysm boss, or a scripted KubeJS event.
3. Exploration → colony gating (postponed).
