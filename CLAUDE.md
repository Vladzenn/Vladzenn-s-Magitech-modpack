# Modpack projects: instructions for Claude

These are personal Minecraft modpacks, played mainly by the owner on this PC and not published. "Polished" means stable, coherent, performant and free of redundancy. Custom menus, quests and branding are low priority: do them only when asked.

**Before any modpack work, read `Creation guide/modpack-guide.md` and follow its phases and checkpoints.**

## Layout

```
modpack projects/
  CLAUDE.md                  this file
  README.txt                 owner's notes
  Creation guide/
    modpack-guide.md         the guide (the original .docx is kept as notes; don't edit it)
    reference-packs/         packs.txt + downloaded reference packs + overview.md
    baselines/<mc>.md        evidence: which reference packs use which perf/visual/QoL mods, and loader compat
    starter/<mc>/            the reusable starter set: starter.toml + configs (+ test-packs/ to boot-test it)
    assets/resourcepacks/    the owner's own resource packs (avatar totem)
    tools/buildpack.py       pack.toml -> .mrpack for SKlauncher
    known-issues.md          conflicts and crashes we've hit (keep adding)
    tools/refpacks.py        fetches and analyses the reference packs
  <pack-name>/               one folder per modpack (layout in the guide)
```

## Environment (checked 2026-11-24)

- **Hardware:** i5-10500, GTX 1660 SUPER (6 GB VRAM), 16 GB RAM. Packs target this machine: about 6–8 GB allocated to Minecraft, and shaders at light to medium settings.
- **Disk:** C: about 15 GB free, D: about 9 GB free, R: several TB free. Keep instances, exports and caches on **R:**.
- **Java:** 21 (Adoptium, on PATH), and also 25, 16 and 8 under `C:\Program Files\Java\`. 1.21.x needs Java 21; 26.x needs a newer Java (check before using).
- **Launcher: SKlauncher** (`%APPDATA%\.minecraft\sklauncher-fx.jar`, Desktop shortcut). Its **Import modpack** button accepts `.mrpack`. Imported packs live in `%APPDATA%\.minecraft\modpacks\<id>\`, and `.minecraft\launcher_profiles.json` maps profile names to those folders, which is where to read `logs/` and `crash-reports/` after a boot test. The CurseForge app and TLauncher are also installed but aren't used for our packs. The owner doesn't want Prism or packwiz for now; `tools/buildpack.py` covers it.
- **Tools available:** git, Python 3.13 (`python -I`), Node. pandoc is not installed, so `.docx` files need a Python reader.
- **APIs:** the Modrinth API works without a key; send the User-Agent `modpack-planner/0.1 (personal use)`. The CurseForge API needs a key, and automated access to the CurseForge site isn't allowed from here, so CurseForge packs and mods are handled by hand.

## Owner preferences (every pack; already in the starter)

- GUI scale 2, FOV Quake Pro (`fov:1.0`), **Shift = sprint, Ctrl = sneak**, start in borderless fullscreen.
- Avatar totem resource pack (`Creation guide/assets/resourcepacks/Vladzenn-Unimpressed-Totem-1.21.1.zip`) is always on and top priority.
- Likes Distant Horizons and Voxy: include one when the pack's mods are compatible.
- Lower-version packs (1.21.1, 1.20.1): add **vanilla-accurate** backports of **released** drops (Vanilla Backport). No unreleased features (throwing discs), and no backports with off-vanilla stats. Watch backported enchantments vs enchanted-book retexture packs.
- Favoured references (Fresh & Smooth, Fabulously Optimized, Vanilla Perfected, Cobbleverse) guide what goes in the starter, but the starter can change per pack. **Use their visual and performance mods as much as possible**; when the starter lacks one that fits, check `reference-packs/overview.md` first.
- **Curated kitchen sink:** scale mod counts way up. Add compatible, cool mods the owner didn't mention (addons of popular mods, the cool-mods library) **without asking**, and list them in the pack document (`<pack>/docs/`, with images). Subagents, mod code inspection, datapacks and our own compat mods are all allowed. Mods from GitHub, CurseForge and free Patreon posts are OK.
- **Re-decisions:** if a new mod conflicts with an earlier pick (or with its dependency, e.g. Tree Physics → Sable), ask the owner: switch the pick, or drop the new mod.
- **Cool-mods library:** when the owner sends links (YouTube etc.), identify the mods, add them to `Creation guide/cool-mods/coolmods.toml`, and run `tools/coolmods.py`, which downloads them and writes the catalog.
- **One Claude session per modpack.** Each pack lives in its own folder (`modpack1/`, `modpack2/` …) and is worked on in its own session.

## Rules

- Check every version, loader and dependency claim against the Modrinth API, never from memory, and note the date it was checked.
- **Research mods on the web.** Built-in knowledge is out of date. Popularity is a signal, not a verdict: top-downloaded packs and mods are often abandoned, outdated kitchen sinks, while good new ones start with few downloads. Vet maintenance, native version support and momentum first (see the guide, Phase 2).
- **Decision points:** when several mods compete for the same job with a different flavour (realistic terrain, tech/magic systems, storage, difficulty), present an options table and **let the owner pick**. Don't choose for them.
- Backported worldgen (Vanilla Backport's pale garden, sulfur caves, dappled forest) can clash with terrain mods. Turn it off or check compat whenever a pack has custom terrain gen.
- A pack is `<pack>/pack.toml`, where every mod has a "why". Build it with `python -I "Creation guide/tools/buildpack.py" "<pack>"`, which writes `mods.md` (the ledger), `pack.lock.json` and `exports/*.mrpack`. Never hand-pick the usual perf, visual and QoL mods: `starter = "1.21.1"` brings them in from `Creation guide/starter/1.21.1/`.
- Keep the NeoForge starter free of Sinytra Connector. Fabric-only extras are opt-in per pack.
- Commit or push to GitHub only when the owner explicitly requests it for that snapshot. Do not send reminders.
- Reference packs: the owner has approved downloading anything listed in `reference-packs/packs.txt`. Ask before downloading other files or installing tools.
- When something breaks or conflicts, add it to `Creation guide/known-issues.md`.
