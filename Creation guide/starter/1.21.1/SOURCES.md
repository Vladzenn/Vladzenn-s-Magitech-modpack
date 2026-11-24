# Where the starter configs come from

The files in `overrides/`, `overrides-fabric/` and `overrides-neoforge/` are copied into every pack built with `starter = "1.21.1"`. A pack's own `overrides/` folder wins over them.

| File | Source | Why this source |
|---|---|---|
| `overrides/config/*` (all except below) | Cobbleverse 1.8.0 (Fabric 1.21.1, Nov 2026) | Newest favoured 1.21.1 build, so the config formats match the current mod versions. These mods use the same config file on Fabric and NeoForge. |
| `overrides-fabric/config/continuity.json`, `zoomify.json` | Cobbleverse 1.8.0 | Fabric-only mods |
| `overrides-neoforge/config/sodiumdynamiclights-client.toml` | Fresh & Smooth 1.5.0 (NeoForge 1.21.1) | The only favoured NeoForge build |

The builder generates `options.txt` (from `[options_txt]` in starter.toml, plus the resource-pack list) and `config/iris.properties` (from `[iris]`). Don't put those here.

**Replacing these with your own settings:** play the starter test pack, tune things in-game, then ask Claude to "harvest configs" from the SKlauncher instance (`%APPDATA%\.minecraft\modpacks\<id>\config`) back into this folder.
