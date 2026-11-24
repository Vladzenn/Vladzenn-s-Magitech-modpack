# Modpack 1: changes

Config, recipe and tuning changes (with the reason for each), plus one changelog line per version.

## Config and recipe changes

- 2026-11-25 · Added Flashback 0.39.7, Flashback NeoForge Fixed 1.0.20, Sinytra Connector 2.0.0-beta.17 and Forgified Fabric API 0.116.15+2.3.6 for gameplay B-roll. Checked the Minecraft 1.21.1 files against the Modrinth API and pinned the Flashback build targeted by the compatibility addon. The builder now resolves explicitly listed Fabric projects through Connector on NeoForge. Flashback is the only such project in this pack. [Compatibility addon](https://github.com/tatuto-riku/flashback-neoforge-fixed)
- 2026-11-25 · Rebuilt 0.1.9 and synced the closed SKlauncher instance in place. The sync added four JARs and replaced the index and FancyMenu footer. The previous files are in `sync-backup/20261125-053320`. All 273 installed JARs match the export. Static checks found 0 unparseable module versions, 0 dangling entry points, the same 5 mixin and 15 dependency checker flags, and 0 feature-order cycle groups across 143 Overworld biomes.
- 2026-11-25 · A disposable startup test reached resource loading and confirmed that Sinytra loaded Flashback and that Flashback detected Distant Horizons. Closed the test before reaching the menu. Recording, replaying and exporting an airship clip are pending. Recording is manual by default. Use Flashback's recording controls in the pause menu and **Select Replay** from the title screen. Updated the interactive mod list to 289 entries.

- 2026-11-25 · Replaced the legacy Looting function in six Unusual Fish entity loot tables with the Minecraft 1.21 function and explicit Looting enchantment. The overrides preserve each original count, condition, and drop.
- 2026-11-25 · Extended Variants&Ventures' snowy, swamp, and desert spawn collections with NeoForge's current biome tags. Resolving the installed tags with the KubeJS overrides covers 17 additional Nature's Spirit biomes.
- 2026-11-25 · Replaced three stale Copycat physics selectors with optional block tags for their original IDs. Sable skips those rules when the blocks are absent. The catwalk keeps its mass and volume values if re-enabled. Existing Copycat blocks retain their current rules.
- 2026-11-25 · Disabled Distant Horizons' vanilla graphics override and enabled Minecraft Fancy Clouds for Better Clouds. Shipped both defaults and edited only those two settings in the existing instance. The original options and DH config are in `sync-backup/20261125-033020`.
- 2026-11-25 · Bumped to 0.1.8, rebuilt the menu footer, ledger, lockfile, and export, and synced the closed instance. The 269 installed jars match the export. Checks found 0 unparseable module versions, 0 dangling entry points, only the existing mixin and dependency checker flags, and 0 worldgen feature-order cycle groups across 143 Overworld biomes. In-game verification of mob drops, spawn behavior, ship physics, and cloud rendering is pending.
- 2026-11-25 · Moved the owner's exported interactive mod list into `docs/Modpack 1 Mod List.html` and reconciled all 285 entries with the 0.1.8 build. Added a dedicated section for all 15 resource packs and kept shaders in their own section. Updated and regenerated the early-game field guide in HTML and PDF.

- 2026-11-25 · Removed Illager Invasion from `pack.toml` at the owner's request. The Modrinth resolver also dropped Puzzles Lib because Illager Invasion was its only dependent in this pack. Create Propulsion now supplies the only Platinum Sheet among those two mods.
- 2026-11-25 · Bumped to 0.1.7, regenerated the menu footer, ledger, lockfile, and export, and synced the closed SKlauncher instance after reviewing the dry run. The removed jars, previous menu layout, and previous index are in `sync-backup/20261125-031348`. All 269 installed jars match the export. The checks found 0 unparseable module versions out of 324, 0 dangling entry points, only the 5 known mixin checker false positives across 6,331 entries, only the 15 known dependency checker false positives, and 0 feature-order cycle groups across 143 Overworld biomes. In-game testing is pending.
- 2026-11-25 · Probed End Remastered's eye loot in the installed YUNG's structure jars. The redesigned desert temples, jungle temples, and Nether fortresses still reference the matching vanilla chest tables in their structure templates. Better Mineshafts references the vanilla mineshaft table in its generator code. The shipped files show routes for these four eyes, so a blanket loot override could add duplicate rolls. Checked the Voxy bridge requirements and existing shader files without changing the renderer.

- 2026-11-25 · Removed Carry On 2.2.6.13, Carry On + Create Aeronautics Compat 1.1.1, and EMF Compat: Carry On 2.2.0 at the owner's request. The old Aeronautics bridge crashed on block interaction because its pickup mixin targets a call that changed in Carry On 2.2.6.
- 2026-11-25 · Added Variants&Ventures 1.0.30 for biome-specific undead, Illager Invasion 21.1.6 for village raid and fort encounters, Spider Overhaul 0.1.0 for biome-specific spiders, and Create: Hostile Skies 0.2.6 beta for piloted pillager airship encounters. The build resolved these NeoForge 1.21.1 files through Modrinth. Puzzles Lib 21.1.66 was the only new library.
- 2026-11-25 · Set simulation distance to 10 chunks in the shipped Default Options and the live instance's `options.txt` to meet the Create: Hostile Skies requirement. The live edit replaced just the simulation distance line. [Hostile Skies requirements](https://modrinth.com/mod/create-hostile-skies)
- 2026-11-25 · Bumped the pack to 0.1.6 and reran the menu installer so the title-screen footer matches. Rebuilt the export, generated mod ledger, and lockfile. Synced the closed SKlauncher instance in place after reviewing the dry run. The sync added five jars, moved the three removed jars into its backup, updated the FancyMenu footer and Default Options file, and replaced the Modrinth index. Drippy already matched the export. The previous index, configs, and live `options.txt` are in instance backup `sync-backup/20261125-025815`.
- 2026-11-25 · Verified all 271 installed jars against the export. The required checks found 0 unparseable module versions out of 326, 0 dangling entry points, only the 5 known mixin checker false positives across 6,357 entries, and only the 15 known dependency range checker false positives. The worldgen scan included the shipped KubeJS data and found 0 feature-order cycle groups across 143 Overworld biomes. In-game boot and play testing are pending.

- 2026-11-25 · `overrides/kubejs/server_scripts/ars_controle_no_portable_flight.js` · adds `ars_nouveau:ritual_flight` to the item tag `ars_controle:ritual_blacklist`, so Ars Controle's Portable Brazier Relay can't carry flight. Why: flight should only work near a ritual brazier (owner's plan: a brazier on the airship).

- 2026-11-25 · `overrides/kubejs/server_scripts/genesis_pregen_freeze.js` · runs `/tick freeze` while Genesis pre-generates (checks `PreGenManager.isRunning()` once a second) and `/tick unfreeze` when it finishes. Why: the owner wants the clock and day counter to stay still during pre-generation, without hiding in a hole. Genesis keeps generating while frozen (its chunk work runs on the server task queue). Untested: boot test.
- 2026-11-25 · CurseForge jars copied from `curseforge/` to `overrides/mods/`: MineColonies 1.1.1424, Structurize 1.0.840, BlockUI 1.0.212, Domum Ornamentum 1.0.237, MultiPiston 1.2.58, StyleColonies 1.15.68, MCA x MineColonies 1.0.4, Ars Elemental 0.7.11.3. Their declared dependencies are all satisfied (checked from each jar's `neoforge.mods.toml`).

- 2026-11-25 · boot test 1 fixes in `pack.toml` (crash: 18 mod-loading errors):
  - `[pins] geckolib = "4.9.4"`: the builder had used 4.6.6 because The Sift's Modrinth listing points at that exact version (its jar accepts [4.5.8,5)); 12 mods need 4.7–4.9.1.
  - `exclude` TooManyRecipeViewers + added **JEI** 19.64: TMRV reports itself as JEI 19.27, and Sophisticated Core/Backpacks/Storage integrations need JEI ≥19.32. EMI hides JEI's own UI and uses its plugins.
  - `exclude` Reese's Sodium Options: declared incompatible with Sodium Options API, which Sodium Dynamic Lights requires.
  - Added **FDLib** 1.0.9: Qliphoth Awakening (`fdbosses`) requires it, not declared on Modrinth.
  - Removed **Better Combat Particle** (its NeoForge-tagged file is a Fabric jar) and **Create Aeronautics: Delivery Required** (needs LDLib2 and PonderJS, neither on Modrinth).
  - Checked offline against every installed jar's `neoforge.mods.toml`: all 32 requirements on JEI, GeckoLib, FDLib and Sodium Options API are met with the new versions.

- 2026-11-25 · boot test 2 fixes (0.1.1 crashed three times: "sodiumoptionsapi requires reeses_sodium_options"; then, with RSO added by hand, "reeses_sodium_options is incompatible with sodiumoptionsapi"; then, with both removed, `3.1-1.21.1+: Empty pre-release` in stderr with no crash report):
  - `[pins] malfu-combat-animation = "6kKftwaA"` (3.0): the 3.1 jar's version isn't a valid Java module version, so NeoForge can't build the module layer. It only showed once the dependency errors were gone.
  - Starter: **LambDynamicLights** 4.8.11 replaces Sodium Dynamic Lights, and Reese's Sodium Options is back. Sodium Options API (pulled in by SDL) requires RSO, while RSO refuses SOA, so no version of the old trio can load; SDL was made for Sodium 0.6 anyway. LDL's jar is native NeoForge, and the builder now skips its listing's Fabric API dependency (`ignore_deps`), so no Connector.
  - **Contraption Lights** 1.6.0 replaces Create Sable Dynamic Lights (which needs SDL): airship and contraption lights shine on the world and back through LDL, with optional coloured light (`enableColoredLight`).
  - Checked offline on the exact 0.1.2 jar set (instance jars + the new ones): every version string passes Java's parser, and every required dependency, version range and incompatibility in `neoforge.mods.toml` (nested jars included) is met. The only flags were known false positives of the checker (the 1.21 → 1.21.1 ranges NeoForge accepts, Maven-style ranges, and a bundled older Cloth Config).

- 2026-11-25 · boot test 3 fix (0.1.2 got past the module layer, then crashed at mixin prepare: Forgematica's `IMixinAbstractBlock` "was not found"): Modrinth lists Forgematica 0.4.3's `-sources.jar` as its primary file, so the pack shipped source code instead of the mod. The builder now skips source/javadoc/dev jars. The "Vladzenn's Magitech" instance (`modpacks/fee8c424-…`) was patched in place: real jar swapped in (sha512 checked against Modrinth) and `modrinth.index.json` replaced with 0.1.3's, so it matches 0.1.3 file for file. Offline checks on the patched instance: every listed mixin class exists, every dependency is met, every version string parses.

- 2026-11-25 · boot test 4 fix (0.1.3 reached mod loading, then "Failed to initialize mod containers: dangling_entrypoint smoothswapping" in `bia-1.0.1-1.21-neoforge.jar`; the crash report blamed The Sift, which only broke because registration was skipped): **Smooth Swapping** 0.9.3.2 replaces BIA, which is just a repack of it. Instance patched in place again (BIA jar out, Smooth Swapping in, index 0.1.4); every jar's hash matches the 0.1.4 index. Offline checks on the instance: no other entry class mismatches anywhere in the ~270 jars (nested ones included); mixins, dependencies and version strings are clean.

- 2026-11-25 · 0.1.4 boots (owner). Start of the "proper modpack" branding, named **Vladzenn's Magitech** (owner): `[branding]` adds FancyMenu 3.11.0 and Drippy Loading Screen 3.1.5 (+ Konkrete, Melody). The art brief for Codex is `branding/CODEX_PROMPT.md`, with output in `branding/art/`. No layouts yet: this build only checks that the mods load and lets them write their default configs. Instance synced in place with the new `Creation guide/tools/syncinstance.py`.

- 2026-11-25 · `overrides/kubejs/data/ars_nouveau/worldgen/biome/archwood_forest.json` · Ars Nouveau's Archwood Forest with `minecraft:forest_flowers` moved after `minecraft:trees_plains` in the vegetation step. Why: the first new world (on 0.1.4) froze at 0 % with "Feature order cycle found" (plains vs archwood_forest), because Nature's Spirit's `modified_plains` orders those features the other way. Nothing else in the biome changes. Pushed to the instance with `syncinstance.py --overrides kubejs/data`.

- 2026-11-25 · **Branding installed** with `branding/tools/install_menu.py` (rerun it after art or version changes). The script uses Codex's art in `branding/art/` (verified: 13 files, sizes and alpha correct; reviewed visually, no regeneration needed) and the configs captured from the first 0.1.5 launch in `branding/templates/`. The title-screen layout `config/fancymenu/customization/magitech_title.txt` is built from Cobbleverse's FancyMenu 3.10 blocks:
  - four backgrounds cross-fading every 10 s, and a dark fade down the left edge (`menu_bg_1` is bright where the logo sits);
  - the logo, with our own splash texts (`assets/magitech/splashes.txt`) and a version line top-right;
  - Singleplayer, Multiplayer, Mods, Options and Quit in a column on brass-and-walnut 9-slice buttons, scaled 400×40 → 200×20 so the trim is 1 texture pixel per GUI unit;
  - Realms, the vanilla logo and the vanilla splash hidden.
  FancyMenu options: modpack mode, window title "Vladzenn’s Magitech" (curly apostrophe, because the config quotes values with `'`), and the window icon from `icon_16/32`. Drippy: the NeoForge early loading window gets `loading_bg` and the logo, plus the same title. `[options_txt] darkMojangStudiosBackground = true` makes the later Mojang screen black instead of red. Synced to the instance with `--overrides config/fancymenu config/drippyloadingscreen`, and the dark Mojang background set in its `options.txt`. Not yet seen in game.

- 2026-11-25 · **Title screen fixes from the first in-game look** (Codex's review of the owner's screenshot):
  - the five main buttons share one width, 150, every 24 units; Language and Accessibility form a utility row below them;
  - the splash moved beside the top buttons, clear of the wordmark;
  - the version moved into a bottom-left footer that replaces the vanilla branding: pack + version, then live `mcversion` / `loadername` / `loaderver` / `loadedmods`;
  - the copyright line is inset 7 px with its baseline aligned to the footer.

  Off in shipped configs: FancyMenu's editor bar (`show_customization_overlay`); Cumulus Menus' menu-selection, world-toggle and quick-load buttons (`cumulus_menus-client.toml`); Create's main-menu config button (`create-client.toml mainMenuConfigButtonRow = 0`); Supplementaries' config button (`supplementaries-client.toml configs_button = false`). All of it is generated by `install_menu.py` from `branding/templates/` and synced to the instance. Not yet checked in game at two GUI scales.

- 2026-11-25 · **Difficulty tuning (owner: Moderate).** `overrides/kubejs/data/improvedmobs/improvedmobs/config/attributes.json` replaces Improved Mobs' scaling: up to health ×3.5, melee ×2.5, arrow/explosion ×2, +25 % magic resistance, +0.05 speed at difficulty 250 (≈83 h; +0.1 every 2 min). `config/improvedmobs/common.toml`: MineColonies excluded (`Entity Configs` += `minecolonies`; its raids already scale with colony size and `raidDifficulty`), `STEAL` blacklisted, `Break BlockEntities = false` (huts, chests, Create machines), armor/enchant odds toned down to match. `config/minecolonies-server.toml`: `guardhealthmult = 1.5`. Bosses keep scaling. Explosions in colonies were already `DAMAGE_ENTITIES` (no block damage). Synced to the instance.

- 2026-11-25 · **Block breaking (owner: doors & gates only).** Improved Mobs' `Block Break Whitelist` is now wooden doors + fence gates (no glass), from difficulty 30 (~hour 10; `Difficulty Break AI`), and only while chasing a target. MineColonies `raidersbreakblocks = false` (raiders open doors but can't tunnel through walls, so walls and iron gates count), `raidersbreakdoors = true`. MineColonies has no automatic repair (only the hut's Repair button), so glass breaking was dropped. All tuning now comes from `tuning/apply_tuning.py`, which patches `tuning/templates/` copies into `overrides/`. Synced to the instance.

## Changelog

- 0.1.9 (2026-11-25) · Added Flashback for replay B-roll and its NeoForge compatibility stack, rebuilt the export, and synced the existing instance.

- 0.1.8 (2026-11-25) · Fixed six Unusual Fish loot tables, extended variant spawn tags, made three Copycat physics rules conditional, and corrected the cloud defaults. Synced the existing instance and refreshed the mod list and field guide.

- 0.1.7 (2026-11-25) · Removed Illager Invasion and its unused Puzzles Lib dependency, updated the menu footer, and synced and statically verified the existing instance.

- 0.1.6 (2026-11-25) · Removed Carry On and both compatibility addons. Added Variants&Ventures, Illager Invasion, Spider Overhaul, and Create: Hostile Skies. Set simulation distance to 10, updated the menu footer, and synced and statically verified the existing instance.

- 0.1.5 (2026-11-25) · FancyMenu + Drippy Loading Screen with the Vladzenn's Magitech title screen, loading screen, window title and icon; Archwood Forest feature-order fix, so new worlds generate (confirmed: the spawn area generates). Menu not yet seen in game.

- 0.1.4 (2026-11-25) · Smooth Swapping instead of BIA. Not yet boot-tested.

- 0.1.3 (2026-11-25) · the real Forgematica jar instead of its source jar. Not yet boot-tested.

- 0.1.2 (2026-11-25) · boot test 2 fixes above: Malfu 3.0, LambDynamicLights + Contraption Lights instead of Sodium Dynamic Lights + Create Sable Dynamic Lights, RSO back. 272 Modrinth files + 8 CurseForge jars. Not yet boot-tested.

- 0.1.1 (2026-11-25) · boot-test fixes above. 272 Modrinth files + 8 CurseForge jars. Not yet re-tested.

- 0.1.0 (2026-11-25) · first build: 273 Modrinth files (NeoForge 21.1.267, Minecraft 1.21.1), 8 CurseForge jars, two KubeJS scripts (flight relay, pre-generation freeze), starter configs. Not boot-tested.
