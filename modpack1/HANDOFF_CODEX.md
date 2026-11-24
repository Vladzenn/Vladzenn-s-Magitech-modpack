# Handoff: Modpack 1 ("Vladzenn's Magitech") — continue from Claude, 2026-11-25

Read first: `R:\modpack projects\CLAUDE.md` (owner rules; they apply to you too), then `Creation guide/known-issues.md`, `modpack1/changes.md` (latest entries at the top of "Config and recipe changes"), `modpack1/brief.md` (decisions table).

## Where things stand
- Pack 0.1.5 (`modpack1/pack.toml`) boots and generates worlds. The owner's live instance is SKlauncher profile "Vladzenn's Magitech": `C:\Users\VladCodes\AppData\Roaming\.minecraft\modpacks\fee8c424-a93c-3229-adc9-bb2c5161d411\` (junction to `Y:\.minecraft\…`). The owner does NOT reimport: you update it in place (below).
- Custom menu is done: `modpack1/branding/tools/install_menu.py` generates FancyMenu/Drippy files into `overrides/config/` from `branding/art/` + `branding/templates/`. Rerun it after any version bump (the footer shows the version).
- Gameplay tuning lives in `modpack1/tuning/apply_tuning.py` (Improved Mobs "Moderate" curve, MineColonies excluded, no stealing/block-entity breaking, doors+gates only from difficulty 30, guards ×1.5 health, raiders can't tunnel). Rerun it if those mods regenerate configs.
- Tools: `Creation guide/tools/buildpack.py` (build), `Creation guide/tools/syncinstance.py` (sync instance; dry run by default, `--apply`, `--overrides <folders/files>`), `Creation guide/tools/checks/` (jar checks, see below).

## Your tasks (owner-approved)
1. **Drop** `carryon-aeronautics-compat` from `[building]`/`[maps_qol]` in `pack.toml` (it crashes with Carry On 2.2.6; see known-issues). Keep Carry On itself.
2. **Add** these 4 mods (new section, e.g. `[enemy_variety]`, each with a one-line "why"): `variants-and-ventures`, `illager-invasion`, `spider-overhaul`, `create-hostile-skies`. Do NOT add Undead Unleashed. Puzzles Lib is the only new library (auto-added); Resourceful Lib is already in. Hostile Skies is beta and needs Create + Sable + Aeronautics (present).
3. **Simulation distance ≥ 10** (Hostile Skies requires it): add `simulationDistance = 10` under `[options_txt]` in `pack.toml` (pack-level overrides the starter's 8; the builder writes first-launch defaults to `config/defaultoptions/options.txt`). The existing instance won't pick up defaultoptions, so also set `simulationDistance:10` in the instance's `options.txt` — only while the game is closed.
4. Bump `version` to 0.1.6, rerun `install_menu.py` (footer version), build, run the checks, sync, log.

## Procedure (follow exactly)
- **Is the game running?** SKlauncher runs it as `MinecraftJava.exe`: `Get-Process MinecraftJava`. Never sync or edit instance files while it runs.
- Build: `python -I "Creation guide/tools/buildpack.py" "modpack1"` (from `R:\modpack projects`). Expect warnings only (betas, DH+worldgen, emi+jei).
- Sync: `python -I "Creation guide/tools/syncinstance.py" modpack1 "<instance>"` (dry run) then `--apply`; add `--overrides config/fancymenu config/drippyloadingscreen config/defaultoptions` as needed. Replaced files go to `<instance>/sync-backup/`.
- **Jar checks before telling the owner to launch** (scripts in `Creation guide/tools/checks/`, run with `python -I`, `<mods>` = instance `mods` folder after sync):
  - `versions.py <mods> > v.tsv` then `java Check.java v.tsv` → must be 0 unparseable (Java module versions).
  - `entrypoints.py <mods>` → 0 dangling (`@Mod` id not declared in its jar).
  - `mixincheck.py <mods>` → known false positives only: CrashAssistant + Sodium NOCONFIG (configs in nested jars), iris-flywheel BADJSON (trailing comma, harmless).
  - `validate.py <listfile of jar paths>` → known false positives: `[1.21,1.21.1)` minecraft ranges, suppsquared ranges, cameraoverhaul `>=16`, cloth_config 15.0.128 (nested older copy), spider_overhaul `[1.21]` (NeoForge accepts 1.21 ranges on 1.21.1).
  - `cyclefix.py "<mods>;<dir with zz-kubejs-data.jar>"` → worldgen feature-order cycles; pack the instance's `kubejs/data` into a jar named `zz-kubejs-data.jar` (paths `data/...`) so our Archwood Forest fix is included. Must report 0 cycle groups "as shipped".
- Log every change in `modpack1/changes.md` (reason included) and add a changelog line for 0.1.6. Anything that breaks → `Creation guide/known-issues.md`.

## Open items (ask the owner; don't decide alone)
- **Improved Mobs "behaviors only"** (turn off health/damage multipliers now that variety mods are in) was proposed; owner hasn't answered. Currently Moderate.
- **GitHub**: private repo `https://github.com/Vladzenn/Vladzenn-s-Magitech-modpack`. Commit or push only when explicitly requested for that snapshot. The root `.gitignore` excludes downloaded reference packs, cached JARs, exports, logs and sync backups.
- **General audit** (owner asked after the world test): quality, failure cases, bugs. Known candidates: DH hides vanilla clouds so Better Clouds doesn't render (DH Advanced > Graphics > Override Vanilla Settings); silence DH's G1 GC chat warning (keep G1; ZGC rejected for memory); Cosmonautics' world-size limit prompt (owner decision); don't enable Ars `/ars-light` (LambDynamicLights does it); V&V uses some old biome tag names (`c:snowy`, `c:swamp`) so a few Nature's Spirit biomes may miss variants (KubeJS tag patch); Illager Invasion "platinum" vs Create Propulsion platinum naming; Alex's Caves fog/sky overrides vs DH (verify in game).
- **Memory**: PC has 16 GB; two crashes were Windows commit exhaustion. A system-managed page file on Y: was added but needs a **reboot**. Recommend 7 GB game RAM; close other heavy apps; pregen with Genesis at world creation.

## Don'ts
- Sinytra Connector is approved in this pack for Flashback as of 0.1.9. Ask before using it for another mod. Don't hand-pick starter mods. Don't push to GitHub or reimport the instance without the owner's go-ahead. Don't edit files under `branding/art/` except via the art brief flow.
