# Minecraft Modpack Creation Guide

The working version of `Minecraft modpack creation.docx`, which stays as the original notes. Claude reads this file before any modpack work.

## What we're making

Personal modpacks, played mainly by the owner on this PC, sometimes with friends. They're not published. For us, a **polished** pack means:

1. **A curated kitchen sink.** Add a lot, including cool mods the owner never mentioned, as long as each one is compatible, fits the world and doesn't overhaul too much. What we avoid is the *bad* kitchen sink: broken, redundant, incoherent or abandoned mods. Every addition is documented (see the pack document below).
2. **One mod per job.** No two minimaps, recipe viewers, backpack mods or storage networks, and no three kinds of copper. Overlap gets unified or cut.
3. **Verified, not assumed.** Every version, loader and dependency claim is checked against Modrinth, and every pack is boot-tested and play-tested before it counts as done.
4. **Reproducible.** The pack is defined in text files, versioned with git, and exportable to a `.mrpack`.
5. **Tuned.** Configs, recipes and keybinds are adjusted so the mods feel like one game.

Custom main menus, quest books, loading screens and branding are **optional and low priority**. Do them only when asked.

---

## Reference modpacks

These are the owner's favourite polished packs. They're our source for mod selection, especially the "can't live without" visual and QoL mods. They're listed in `reference-packs/packs.txt`. `tools/refpacks.py` downloads them and writes:

- `reference-packs/overview.md`: every mod across all packs, how many packs use it, and whether it has a build for our target loader and version.
- `reference-packs/<pack>/<version>.md`: the mod list for each downloaded build.
- `reference-packs/<pack>/<version>/overrides/...`: the pack's configs, for seeing how polished packs tune things.

```
python -I "R:\modpack projects\Creation guide\tools\refpacks.py" "R:\modpack projects\Creation guide\reference-packs" --mc 1.21.1 --targets neoforge:1.21.1,fabric:1.21.1
```

| Pack | Where | Loader / versions (Nov 2026) | Use it for |
|---|---|---|---|
| Cobbleverse ★ | Modrinth | Fabric · 1.21.1 | Cobblemon addons, balance, Cobblemon QoL |
| Fresh & Smooth ★ | Modrinth | Fabric (NeoForge up to 1.21.1) · up to 26.3 | Visuals, animations, polish |
| Fabulously Optimized ★ | Modrinth | Fabric · up to 26.3 | Performance baseline |
| Vanilla Perfected ★ | Modrinth | Fabric · up to 26.3 | Vanilla+ QoL and visuals |
| Create Plus | Modrinth | NeoForge · 1.21.1 (alpha) | Create addon selection |
| Chocolate Modpack | Modrinth | Fabric · 1.21.1, 1.21.11 | General vanilla+ content |
| Prehistoric World II | CurseForge | – | Skipped for now (CurseForge-only; commented out in packs.txt) |

★ = favoured. Refresh the reference data when starting a new pack if it's more than about two months old.

**Rules for using references**

- **Use the reference build that matches our Minecraft version, not its newest one.** Fabulously Optimized's newest build is for 26.3. For a 1.21.1 pack, read its 1.21.1 build, because the mod choices differ between versions.
- **A mod from a reference pack has to be re-checked for our loader.** Most references are Fabric. A Fabric-only mod needs a NeoForge build or an equivalent before it goes into a NeoForge pack. The overview's `NO` cells show which mods don't transfer.
- **Count matters.** A mod used by three or more references is a strong baseline candidate. A mod used by only one is a judgement call.
- References say what to try, not what is proven. Our own compatibility and boot checks still apply.

---

## Workflow

There are three checkpoints where the owner approves before we continue: **(A)** brief and platform, **(B)** mod ledger, **(C)** playtest. On top of those, there's a **decision point** whenever several mods compete for the same job (see Phase 2). Everything else Claude drives.

### The order (owner's version; the phases below detail it)

**worldbuild → core mods → boilerplate (starter visuals and performance) → compatibility coverage → additional unmentioned mods → test and polish.**

In the "additional mods" step, sift for more:
- the cool-mods library (`Creation guide/cool-mods/`);
- the reference packs;
- **addons and submods of every popular mod in the pack**;
- web research.

Add anything compatible that makes the pack cooler, without asking. Example: TW's Decorative Food in an RPG pack. Then list it in the pack document.

### What Claude may do without asking

- **Add unrequested mods** that pass the compatibility checks and don't overhaul too much. Record each one in `pack.toml` with its why, and in the pack document.
- **Use subagents** for research sweeps, compatibility audits and QA passes.
- **Inspect mod code.** Download jars and read `fabric.mod.json` / `META-INF/neoforge.mods.toml` (dependencies and version ranges) and the mixin configs (two mods mixing into the same method is a classic conflict). Decompile with a decompiler such as Vineflower when needed (Java 21 is installed).
- **Write datapacks and KubeJS scripts**, and **write our own small compat mods** when two mods must both be in the concept but don't work together. Compat mods that need new art assets are hard, so prefer ones that don't.
- **Get mods from Modrinth, CurseForge, GitHub, or free Patreon posts** (for example the Physics Mod). The builder only auto-downloads from Modrinth. Other jars go in `<pack>/overrides/mods/` with their source and version noted in `pack.toml` comments. Patreon files need the owner's login, so the owner downloads them into `cool-mods/manual/`.

### Re-decisions

Every decision-point pick (for example Tree Physics over Panda's Falling Trees or Dynamic Trees) is recorded in `brief.md` **with its dependencies**: Tree Physics needs Sable. When a later mod conflicts with an earlier pick, or with its dependency, **stop and ask the owner**: switch the earlier pick (say which alternatives fit now), or drop the new mod. Weigh picks against the surrounding mods: compat addons, mods that add trees or blocks the pick must handle, and overall fit.

### The pack document (for the owner)

Each build gets a readable document, PDF or similar, in `<pack>/docs/`. It covers:
- what was added (core, boilerplate, the additions Claude made without asking, each with a screenshot or gallery image from its Modrinth or CurseForge page and a one-line why);
- what changed (configs, recipes, datapacks, compat mods);
- decisions and re-decisions.

Modrinth's API gives `icon_url` and `gallery` images for this.

### Phase 0: Brief

Start from the owner's prompt. Ask only about what the prompt leaves open, in one batch of questions. Save the answers to `<pack>/brief.md`.

- **Pitch:** one sentence.
- **Gameplay loop:** what the player does in hour 1, hour 10 and hour 50, and what the end goal is.
- **Core mods:** the non-negotiables.
- **Difficulty:** vanilla, slightly harder or hard, and which systems (temperature/thirst, mob strength, hunger, death penalty).
- **Progression:** whether parts of the game are gated, and by what (for example, each gym's dimension unlocks with better airship tech).
- **Players:** solo, LAN, or a friends server. This decides how much client/server-side checking we do.
- **World:** vanilla terrain or terrain mods, new dimensions, structure density.
- **Storage and inventory:** backpacks (which mod), and the storage approach (chests, Sophisticated Storage, Create logistics, AE2/RS).
- **Taste:** must-have QoL, banned mods, minimap or not, recipe viewer preference (EMI or JEI).
- **Extras:** shaders, Distant Horizons.

### Phase 1: Platform (Minecraft version and loader)

1. For each core mod, list every loader and Minecraft version that has a **release** build, using the Modrinth API (see Tooling).
2. Pick the **newest Minecraft version where all core mods have stable builds**. If several loaders qualify, choose the one most supporting mods are on.
3. Flag core mods that only have beta builds or haven't been updated in over a year.
4. Write the decision and its reasons into `brief.md`.

> **Situation as of Nov 2026:** Minecraft is on year-based versions (26.1 to 26.3), and performance and visual mods have moved there. The big content mods haven't: Cobblemon, Create and Create Aeronautics all top out at **1.21.1**. The content core decides the version, so expect most packs to land on 1.21.1.

**→ Checkpoint A:** the owner approves the brief and the platform.

### Phase 2: Core and supporting mods

1. Start with the core mods' own addons and integrations (for example Cobblemon addons and Create addons).
2. Then look through the reference packs' mod lists for the same theme.
3. Then **research on the web** for what's still missing. Claude's built-in knowledge is out of date, so web research is required, not optional. Use Modrinth search (sort by *Recently updated* and *Follows*, not only *Downloads*), CurseForge, the mod's GitHub issues and changelog, and recent community discussion such as r/feedthebeast and showcase videos.
4. **Vet every candidate**, because popularity is a signal, not a verdict. Download counts favour old packs and mods, including abandoned kitchen sinks, while good new ones start low. Weigh these, roughly in order:
   - a native build for our exact version and loader;
   - **maintained**: updated in the last ~6 months, and issues get answered;
   - fits the loop and the favoured packs' style;
   - recent momentum: follows relative to downloads, and growth since release;
   - total downloads, as a tie-breaker only;
   - open crash or compatibility issues with our core mods.
5. Every mod goes into `<pack>/pack.toml` (template below) with **why it serves the loop**. The builder turns this into the ledger, `mods.md`. The test: would the player notice it's gone, and would the pack be worse? If not, cut it.
6. Check for redundancy: one mod per job (see the watch-outs).

**Decision points: list the options, the owner picks.** When several mods compete for the same job with a different flavour, Claude **doesn't choose**. Examples: "somewhat realistic terrain" (some go too far, some barely change anything), a tech or magic system, storage, difficulty overhauls. Claude researches them and presents a short table with one row per option:

- what it changes, with a screenshot or showcase link;
- intensity (subtle → extreme);
- native build for our version and loader;
- maintenance status;
- known conflicts with our core mods and the starter (Distant Horizons, Vanilla Backport worldgen);
- performance cost.

Claude then waits for the pick and records it, with the reason, in `brief.md`.

### Phase 3: Baseline (the starter set)

The usual mods are **not picked by hand for each pack**. `starter = "1.21.1"` in a pack.toml pulls in `starter/1.21.1/starter.toml`, which contains:

- about 38 performance, visual and QoL mods, with loader-specific swaps already made (for example Zoomify on Fabric and Zume on NeoForge);
- borderless fullscreen (Cubes Without Borders), Distant Horizons and Vanilla Backport;
- Fresh Animations, Fresh Moves and the owner's **avatar totem pack** (always on, top priority);
- Complementary Reimagined (installed, off);
- configs taken from the favoured packs;
- the owner's preferred options: GUI 2, FOV Quake Pro, Shift = sprint, Ctrl = sneak, starting in borderless fullscreen.

- **To drop a starter mod from one pack:** add `exclude = ["slug"]` to its pack.toml.
- **To change the starter for every future pack:** edit `starter.toml`. Uncomment the optional lines there (minimap, camera mods and so on).
- **For a new Minecraft version:** create `starter/<mc>/` from `reference-packs/overview.md` and `baselines/<mc>.md`. Use mods used by two or more favoured packs that have a native build for the target.
- **After playtesting:** harvest your own tuned configs from the SKlauncher instance into `starter/<mc>/overrides/` so every future pack starts with your settings.

### Phase 4: Static compatibility check

Do this before anything is launched. `buildpack.py --check` handles checks 1 to 3 automatically, plus a one-mod-per-job check and a Connector warning.

1. Every mod has a build for the **exact** Minecraft version and loader.
2. Every required dependency is included. The builder adds them, and the boot test catches library version-range problems.
3. No Modrinth `incompatible` dependency is violated.
4. Nothing on the known-conflict list (`known-issues.md`) is present. The usual ones: two rendering engines (Sodium alongside Embeddium/Rubidium), OptiFine with anything, two mods replacing the same system (two minimaps, two inventory sorters, two animation overhauls).
5. For core and large mods, read the description and the open issues for "incompatible with".
6. Look for **bridge mods** between our content mods (for example Cobblemon and Create compat) and note the gaps they leave.
7. **Sinytra Connector** (runs Fabric mods on NeoForge) is allowed only for a few client-side visual mods the owner specifically wants. Never use it for content or worldgen. Flag every Connector mod in the ledger. Both NeoForge reference packs use it this way. See `baselines/1.21.1.md`.

**→ Checkpoint B:** the owner reviews the ledger.

### Phase 5: Build and boot test

1. **Build:** `python -I "R:\modpack projects\Creation guide\tools\buildpack.py" "R:\modpack projects\<pack>"`. This writes `<pack>/exports/<name>-<version>.mrpack`.
2. **Import:** in SKlauncher, use **Import modpack** and pick the `.mrpack`. SKlauncher puts the instance in `%APPDATA%\.minecraft\modpacks\<id>\`, and `launcher_profiles.json` maps the profile name to that folder. **After the first import, don't reimport for fixes:** `python -I "Creation guide/tools/syncinstance.py" "<pack>" "<instance folder>"` shows what changed, and `--apply` updates the instance in place (downloads are hash-checked; replaced files go to `sync-backup/`). Add `--overrides config/<mod>` to push shipped config folders too.
3. **Boot test:** reach the main menu, create a test world, open the recipe viewer, and try each core feature (craft the key items, find and catch a Pokémon, assemble a small airship, and so on).
4. Claude reads `logs/latest.log` and any `crash-reports/` in that instance folder and looks for errors, mixin failures, missing dependencies, duplicate registrations and "conflicts with" warnings.
5. Record numbers: startup time, RAM in use after loading the world, and FPS in a busy scene. Compare them against the target hardware in `CLAUDE.md`.
6. **Crashes:** read the stack trace first. If it isn't conclusive, bisect: remove half the non-core mods, retest, and repeat on the failing half. Log every finding in `known-issues.md` so the next pack benefits.

### Phase 6: Tuning (configs, recipes, unification)

- **Configs:** difficulty, spawn rates, ore generation, worldgen overlaps, and client defaults. Log each change with the reason in `<pack>/changes.md`.
- **Unification:** use Almost Unified (NeoForge/Forge 1.21.1) to merge duplicate ores, ingots and plates from different mods, then hide the leftovers in the recipe viewer.
- **Recipes and progression gates:** use KubeJS. Use datapacks for simple changes.
- **Keybinds:** resolve every conflict (Controlling shows them). Ship a default `options.txt` with sensible render distance, GUI scale and keybinds.
- **Memory:** set the instance's RAM allocation to fit the pack and the hardware.

### Phase 7: Playtest and polish

Play 1 to 2 hours of the actual loop. Note friction: items with no recipe, dead-end items, difficulty spikes, lag spikes, confusing early game. Fix what turns up, then go through the polish checklist.

**→ Checkpoint C:** the owner plays it and signs off.

### Phase 8: Snapshot

Bump `version` in pack.toml and rebuild. The `.mrpack` lands in `<pack>/exports/`, and `pack.lock.json` records the exact mod versions. Add a changelog line to `<pack>/changes.md`. Use `--update` only when you deliberately want newer mod versions. Back up the world before major updates.

---

## Polish checklist

- [ ] Boots with no errors in the log, and no crash in the first hour of play
- [ ] No duplicate items: unified or hidden
- [ ] Every modded item is obtainable (checked in the recipe viewer), with no orphan items
- [ ] No keybind conflicts
- [ ] Startup time, RAM and FPS are acceptable on the target hardware
- [ ] Difficulty and progression match the brief
- [ ] Shaders and Distant Horizons are tested and working, or deliberately left out
- [ ] Ledger is up to date and every mod has a reason
- [ ] Config changes are logged in `changes.md`

## Things to watch out for

- **Kitchen sink:** mods that don't connect to the loop. The mod count isn't the problem; mods without a purpose are.
- **Redundant modded items:** the same ore or metal from several mods, overlapping tech machines, two storage systems, two backpack mods.
- **Stale mods:** a mod whose only build for our version is beta, or that hasn't been updated in over a year. Flag it in the ledger.
- **Unofficial ports and forks:** prefer the original author's builds.
- **CurseForge-only mods:** we can't verify them through the API, and the builder can only include Modrinth-hosted files. Prefer Modrinth-hosted mods. A CF-only jar can go in `<pack>/overrides/mods/` by hand, but only when nothing else does the job.
- **Backports (packs on 1.21.1, 1.20.1 and other older versions):** add features from later **released** vanilla drops, but only when they're **vanilla-accurate**. Vanilla Backport is in the starter: every feature can be toggled in `vanillabackport-common.toml`, and it covers copper tools/armor, spears + Lunge and more. Never backport an announced-but-unreleased feature (for example throwing discs) with guessed stats, and never use a backport whose stats don't match vanilla (Copper Age Backport ≤0.1.4: armor with no durability). `buildpack.py` refuses these (BLOCKLIST).
- **Backported worldgen vs terrain mods:** some backported drops change world generation, for example the pale garden, sulfur caves and geysers (Chaos Cubed) and the dappled forest (Wilderness Bound). These can clash with custom terrain or biome mods. When a pack has terrain mods, either turn off Vanilla Backport's worldgen toggles in `vanillabackport-common.toml` (keep the items and mobs), or confirm a compat addon exists (for example "Vanilla Backport x Regions Unexplored"). Then check in a fresh world.
- **Backported enchantments vs enchanted-book resource packs:** a book-retexture pack made for the old version has no texture for backported enchantments (Lunge), so that one book looks vanilla. The builder warns when both are present. Either use a pack version that covers the new enchantments, or skip book retextures. Even Better Enchants also needs CIT Resewn, which is Fabric-only.
- **LOD mods** (Distant Horizons; Voxy only on newer Fabric versions) clash with some rendering and worldgen mods. DH is in the starter. Remove it with `exclude = ["distanthorizons"]` if a pack's mods fight it, and only turn on shaders that support DH.
- **"NeoForge" builds that are really Fabric mods:** some NeoForge listings require Fabric API and Sinytra Connector (Continuity on 1.21.1). The builder warns when Connector gets pulled in. The reverse also happens: a multi-loader file tagged Fabric + NeoForge shares one dependency list, so a native NeoForge jar can look like it needs Fabric API (LambDynamicLights 4.8.x). Open the jar: if `META-INF/neoforge.mods.toml` doesn't need Fabric API, add the mod to `[ignore_deps.neoforge]`.
- **The crash report can blame the wrong mod:** when NeoForge hits a mod-loading error (for example a jar whose `@Mod` entry class doesn't match the mod it declares: BIA), it skips registration and carries on, and some unrelated mod crashes later (`Registry is already frozen`). Search `latest.log` for the first `FATAL` line before trusting the crash report's top trace.
- **A Modrinth "primary" file that isn't the mod:** authors sometimes mark a `-sources.jar` as primary (Forgematica 0.4.3). The builder skips `-sources/-javadoc/-dev` jars and warns. A crash naming a mixin class that "was not found" in a mod's own package is the tell.
- **Mod versions Java can't parse:** NeoForge turns each mod's version into a Java module version, and a malformed one (Malfu Combat Animation 3.1: `3.1-1.21.1+`) kills the game before the main menu, with no crash report; the error is only in `logs/stderr_stream.log`. Modrinth's auto-generated mod jars for datapacks copy the version name as-is, so they're the usual cause.
- **Client-only mods on a server:** if friends will play on a server, check each mod's client/server side.

## Known gaps and failure cases (found 2026-11-24, fix before the first real pack)

**High: fix before shipping a pack you'll update**
1. ✅ **Fixed 2026-11-24:** Default Options is in the starter. The builder writes `config/defaultoptions/{options,keybindings}.txt` and `defaultoptions-common.toml` (resource packs) instead of `options.txt`, so they apply on first launch only. Other configs in `config/` are still replaced on update, so harvest tuned configs into the starter. *Original issue:* the builder shipped `options.txt` and configs as plain overrides, so re-importing or updating a pack resets keybinds and video settings. Fix: ship defaults through a "first launch only" mod and stop bundling `options.txt`. Options:
   - **Default Options**: NeoForge/Fabric/Forge, needs Balm. Cobbleverse uses it.
   - **YOSBR/YOSBS**: Fabric, `config/yosbr/`. Fabulously Optimized uses it.
   - Keybind Overrides, Options Enforcer, Dovetail.
   
   This is a decision point. Then teach `buildpack.py` to write defaults into that mod's folder.
2. ✅ **Builder warns** when Create + Iris are present with no bridge, and refuses both bridges together (one mod per job). **Create + shaders.** Iris needs a Flywheel bridge to render Create's moving parts. The two options are *Iris & Oculus Flywheel Compat* (NeoForge 1.21.1, needs Iris 1.8+ and Sodium) and *Colorwheel*. They conflict, so use one only. Contraptions can still turn invisible (Create issue #10600). Any Create pack with shaders needs a shader test with a contraption.
3. ✅ **Builder errors** on DH + Oculus or Embeddium, and **warns** on DH + any non-starter worldgen mod. **Distant Horizons conflicts are case by case.** Known: Iris ≤1.7.4, Oculus, Vertigo; Embeddium on Forge 1.20.1; Lost Cities. Some mods need bridge addons: Serene Seasons, Atmospherics, LittleTiles and Immersive Railroading (BE LOD compat). For every worldgen or rendering mod, search "<mod> distant horizons" and check DH's Mod Support wiki before adding.

**Medium: tool limits; the boot test catches them**
4. **No version-range check for libraries.** Modrinth dependencies carry no version ranges, so the builder picks the newest library. Read `latest.log` for "requires … version" errors. Future: read the jar metadata from the SKlauncher instance after import.
5. ✅ **Fixed:** when a mod asks for a specific dependency version, the builder now uses it if it exists for our target, and falls back to the newest otherwise.
6. **Resource packs with the wrong pack_format get dropped by the game.** The log shows "Removed resource pack … no longer compatible". Only local `file:` packs get retargeted, so check the log after every boot.
7. **`--update` mid-world** can change worldgen or remove items. Back up the world first, update deliberately, and keep the lock file otherwise.
8. **RAM can't be set in a `.mrpack`.** Set it in the SKlauncher profile: 6–8 GB, toward 8 with Distant Horizons.
9. **Vanilla Backport major versions** ("Age of Mayhem" rework) can break VB addons. Pin VB in packs that use them.

**Low: not supported yet**
10. No server-pack export (friends server), and no automatic loader version or pack_format for 26.x (set `loader_version` by hand). ✅ Datapacks are supported since 2026-11-26: a `[datapacks]` section takes Modrinth's datapack file (and its datapack dependencies) and installs it in `moonlight-global-datapacks/`, which Moonlight Lib loads into every world. Use it when a mod's "NeoForge" build is really a Fabric jar but a datapack version exists (Spawn Animations).
11. Fresh Moves "With Animated Eyes" shows black eyes on skins without eye pixels. Pin the No-Eyes build if that happens.
12. Ctrl = sneak: mods that use the sneak *keybind* follow the swap, but mods that hard-code Shift (some tooltips, shift-click) don't. That's expected.

## Optional (only when asked)

Custom main menu (FancyMenu), quest book (FTB Quests), loading screen, pack icon and branding.

---

## Templates

### `<pack>/pack.toml` (the pack definition, which is also the ledger)

```toml
name = "Skybound Gyms"
version = "0.1.0"
summary = "Airship travel between Cobblemon gym dimensions"
minecraft = "1.21.1"
loader = "neoforge"              # neoforge | fabric
starter = "1.21.1"               # pulls in starter/1.21.1 (mods, resource packs, shader, configs, options)
exclude = ["xaeros-minimap"]     # starter mods to drop from this pack
# fabric_via_connector = ["flashback"]  # explicitly approved Fabric mods in a NeoForge pack with Connector

[core]                           # key = Modrinth slug, value = why it's here
cobblemon = "The game: catch, battle, gyms"
create-aeronautics = "Airships are how you travel between gym regions"

[supporting]
tough-as-nails = "Slightly harder survival: temperature/thirst (only a 2024 beta for 1.21.1)"

[supporting.neoforge]            # loader-only entries
sophisticated-backpacks = "Backpacks"

[resourcepacks]                  # highest priority first; "file:" = a local pack from Creation guide/assets/resourcepacks
"file:Some-Local-Pack.zip" = "why"

[datapacks]                      # Modrinth datapack files -> moonlight-global-datapacks/ (needs Moonlight Lib)
# spawn-animations = "why"

[pins]                           # freeze a mod at a version number or version id
# cobblemon = "1.8.4NF"

[ignore_deps.neoforge]           # Modrinth deps the builder must not follow (shared multi-loader listings); check the jar first
# lambdynamiclights = ["fabric-api"]   # already in the starter
# flashback = ["fabric-api"]          # Connector brings Forgified Fabric API

[options_txt]                    # overrides the starter's options.txt defaults
# renderDistance = 10

[iris]
# enableShaders = true
```

Section names are free-form (core, supporting, worldgen and so on) and become the groups in `mods.md`. Required libraries are added automatically and labelled with what needs them.

### `<pack>/` folder

```
<pack>/
  pack.toml         the definition (edit this)
  mods.md           generated ledger, with warnings at the top
  pack.lock.json    exact versions used in the last build
  overrides/        this pack's configs, kubejs/, defaultconfigs/ ... (wins over the starter's)
  exports/          built .mrpack files: import these into SKlauncher
  brief.md          brief + platform decision
  changes.md        config/recipe changes + changelog
```

---

## Worked example: the airship + Cobblemon pack

> *Prompt:* "Make a modpack about going around the world in an airship with Cobblemon. The gameplay loop is basically a slightly harder survival where you look for gyms in different dimensions in an airship."

- **Core:** Cobblemon and Create: Aeronautics.
- **Platform check (Nov 2026):** Cobblemon has Fabric and NeoForge builds for 1.21.1. Create: Aeronautics is **NeoForge 1.21.1 only** and requires Create and Sable. Sophisticated Backpacks is NeoForge-only on 1.21.1. That makes the platform **NeoForge 1.21.1**.
- **Consequence:** Cobbleverse, the favoured Cobblemon reference, is Fabric. Each of its Cobblemon addons has to be re-checked for a NeoForge build.
- **Flag:** Tough As Nails only has a 2024 beta build for 1.21.1. Accept it, or find another way to make survival harder.
- **Questions still open for the brief:** how gyms are placed and found, which dimensions, whether progression is gated by airship tech, whether Sophisticated Backpacks is in, and solo or with friends.

---

## Tooling

- **Modrinth API** (no key needed; send a generic User-Agent such as `modpack-planner/0.1 (personal use)`):
  - Project info: `GET https://api.modrinth.com/v2/project/<slug>`
  - Builds for one loader and version: `GET /v2/project/<slug>/version?loaders=["neoforge"]&game_versions=["1.21.1"]`
  - Many projects at once (IDs or slugs): `GET /v2/projects?ids=[...]`
  - Check a set of mods for a target: `POST /v2/version_files/update` with `{hashes, algorithm, loaders, game_versions}`
- **CurseForge:** its API needs a key, so check CF-only mods on the website. Prefer Modrinth mods, because the builder can only include Modrinth-hosted files.
- **`tools/buildpack.py`:** pack.toml in, `.mrpack` out. It resolves versions, adds libraries, runs the static checks (missing builds, incompatible flags, one mod per job, Connector, blocklist, enchanted-book coverage), and merges the starter and pack overrides. It also bundles local resource packs, retargeting their `pack_format` to the pack's Minecraft version (for example 34 → 15 for 1.20.1), and generates `options.txt` (resource packs switched on) and `iris.properties`. Flags: `--check` (report only) and `--update` (move to the newest builds).
- **`assets/resourcepacks/`:** the owner's own resource packs, such as `Vladzenn-Unimpressed-Totem-1.21.1.zip` (the avatar totem). Reference them as `"file:<name>"`.
- **SKlauncher** (the owner's launcher): **Import modpack** accepts Modrinth `.mrpack` and CurseForge zips. Instances go to `%APPDATA%\.minecraft\modpacks\<id>\`. packwiz and Prism aren't needed: the builder covers what packwiz did, and any launcher that imports `.mrpack` works.
- **Reference packs:** `tools/refpacks.py` (see the top of this file). It marks NeoForge builds that are really Fabric mods needing Sinytra Connector.
