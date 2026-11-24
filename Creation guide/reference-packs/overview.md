# Reference packs overview (2026-11-24)

Every project used by the reference packs, sorted by how many packs use it.
Availability columns = a build exists for that loader + Minecraft version (checked 2026-11-24 via Modrinth). `NO` = no build: needs an alternative or a port. `beta` = the newest build for that target is a beta/alpha (an older stable one may exist). `Connector` = the NeoForge build needs Fabric API / Sinytra Connector, i.e. it's a Fabric mod in disguise. `n/a` = not a mod (resource pack, shader, datapack).

Packs: cobbleverse★ = COBBLEVERSE - Pokemon Adventure [Cobblemon], fresh-smooth★ = Fresh & Smooth, fabulously-opt★ = Fabulously Optimized, vanilla-perfec★ = Vanilla Perfected, create_plus = Create+, chocolatemodpa = Chocolate, prehistoric-wo = prehistoric-world-ii

## Builds analysed

- cobbleverse `1.8.0-fabric` — MC 1.21.1, fabric-loader, 166 files (newest release, newest fabric 1.21.1)
- fresh-smooth `2.9.7+26.3-fabric` — MC 26.3, fabric-loader, 179 files (newest release)
- fresh-smooth `1.5.0-fabric` — MC 1.21.1, fabric-loader, 78 files (newest fabric 1.21.1)
- fresh-smooth `1.5.0-neoforge` — MC 1.21.1, neoforge, 83 files (newest neoforge 1.21.1)
- fabulously-optimized `14.1.2-fabric` — MC 26.2, fabric-loader, 51 files (newest release)
- fabulously-optimized `6.5.0-fabric` — MC 1.21.1, fabric-loader, 50 files (newest fabric 1.21.1)
- vanilla-perfected `1.0.0+26.3-fabric` — MC 26.3, fabric-loader, 108 files (newest release)
- vanilla-perfected `1.0.0+1.21.1-fabric` — MC 1.21.1, fabric-loader, 97 files (newest fabric 1.21.1)
- create_plus `6.0.0-alpha-f-neoforge` — MC 1.21.1, neoforge, 155 files (newest neoforge 1.21.1)
- chocolatemodpack `1.6.0-fabric` — MC 1.21.11, fabric-loader, 121 files (newest release)
- chocolatemodpack `1.5.0-fabric` — MC 1.21.1, fabric-loader, 139 files (newest fabric 1.21.1)

## mods (494)

| # | Project | Used by | Categories | Client/Server | neoforge 1.21.1 | fabric 1.21.1 | Updated |
|---|---|---|---|---|---|---|---|
| 6 | [[EMF] Entity Model Features](https://modrinth.com/project/entity-model-features) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | mobs, utility | required/unsupported | yes | yes | 2026-10-15 |
| 6 | [[ETF] Entity Texture Features](https://modrinth.com/project/entitytexturefeatures) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | decoration, utility | required/unsupported | yes | yes | 2026-11-03 |
| 6 | [Cloth Config API](https://modrinth.com/project/cloth-config) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | library | optional/optional | yes | yes | 2026-09-23 |
| 6 | [Continuity](https://modrinth.com/project/continuity) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | decoration, utility | required/unsupported | Connector | yes | 2026-09-16 |
| 6 | [Entity Culling](https://modrinth.com/project/entityculling) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | optimization | required/unsupported | yes | yes | 2026-11-22 |
| 6 | [FerriteCore](https://modrinth.com/project/ferrite-core) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | optimization, utility | optional/optional | yes | yes | 2026-03-24 |
| 6 | [ImmediatelyFast](https://modrinth.com/project/immediatelyfast) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | optimization | required/unsupported | yes | yes | 2026-10-13 |
| 6 | [Lithium](https://modrinth.com/project/lithium) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | optimization | optional/optional | yes | yes | 2026-11-19 |
| 6 | [More Culling](https://modrinth.com/project/moreculling) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | library, optimization, utility | required/unsupported | yes | yes | 2026-11-08 |
| 6 | [Sodium](https://modrinth.com/project/sodium) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | optimization | required/unsupported | yes | yes | 2026-11-23 |
| 6 | [YetAnotherConfigLib (YACL)](https://modrinth.com/project/yacl) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | library, management, utility | optional/optional | yes | yes | 2026-11-03 |
| 5 | [Architectury API](https://modrinth.com/project/architectury-api) | cobbleverse★, fresh-smooth★, vanilla-perfec★, create_plus, chocolatemodpa | library | required/required | yes | yes | 2026-11-16 |
| 5 | [Fabric API](https://modrinth.com/project/fabric-api) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | library | optional/optional | NO | yes | 2026-11-23 |
| 5 | [Fabric Language Kotlin](https://modrinth.com/project/fabric-language-kotlin) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | library | optional/optional | NO | yes | 2026-10-09 |
| 5 | [Forge Config API Port](https://modrinth.com/project/forge-config-api-port) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | library | optional/optional | yes | yes | 2026-09-21 |
| 5 | [Iris Shaders](https://modrinth.com/project/iris) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | decoration, optimization | required/unsupported | yes | yes | 2026-09-30 |
| 5 | [LambDynamicLights - Dynamic Lights](https://modrinth.com/project/lambdynamiclights) | fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus, chocolatemodpa | adventure, decoration, utility | required/unsupported | Connector | yes | 2026-09-15 |
| 5 | [Mod Menu](https://modrinth.com/project/modmenu) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | utility | required/unsupported | NO | yes | 2026-11-18 |
| 5 | [Not Enough Animations](https://modrinth.com/project/not-enough-animations) | cobbleverse★, fresh-smooth★, vanilla-perfec★, create_plus, chocolatemodpa | adventure, decoration | required/unsupported | yes | yes | 2026-11-01 |
| 5 | [Reese's Sodium Options](https://modrinth.com/project/reeses-sodium-options) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus | utility | required/unsupported | yes | yes | 2026-11-23 |
| 5 | [Text Placeholder API](https://modrinth.com/project/placeholder-api) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | library | optional/optional | NO | yes | 2026-09-09 |
| 5 | [Zoomify (Zoom)](https://modrinth.com/project/zoomify) | cobbleverse★, fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | utility | required/unsupported | NO | yes | 2026-10-08 |
| 4 | [BadOptimizations](https://modrinth.com/project/badoptimizations) | cobbleverse★, fresh-smooth★, vanilla-perfec★, create_plus | optimization | required/unsupported | yes | yes | 2026-09-16 |
| 4 | [CIT Resewn](https://modrinth.com/project/cit-resewn) | fresh-smooth★, fabulously-opt★, vanilla-perfec★, chocolatemodpa | utility | required/unsupported | NO | beta | 2024-10-18 |
| 4 | [Concurrent Chunk Management Engine (Fabric)](https://modrinth.com/project/c2me-fabric) | cobbleverse★, fresh-smooth★, vanilla-perfec★, chocolatemodpa | optimization | optional/required | NO | beta | 2026-11-21 |
| 4 | [Controlling](https://modrinth.com/project/controlling) | cobbleverse★, fresh-smooth★, vanilla-perfec★, create_plus | utility | required/unsupported | yes | yes | 2026-10-09 |
| 4 | [Fzzy Config](https://modrinth.com/project/fzzy-config) | cobbleverse★, fresh-smooth★, create_plus, chocolatemodpa | game-mechanics, library | required/required | yes | yes | 2026-10-26 |
| 4 | [ModernFix](https://modrinth.com/project/modernfix) | cobbleverse★, fabulously-opt★, vanilla-perfec★, create_plus | optimization, utility | optional/optional | yes | yes | 2026-11-18 |
| 4 | [MRU](https://modrinth.com/project/mru) | fresh-smooth★, vanilla-perfec★, create_plus, chocolatemodpa | library | optional/optional | yes | yes | 2026-11-02 |
| 4 | [oωo (owo-lib)](https://modrinth.com/project/owo-lib) | cobbleverse★, fresh-smooth★, vanilla-perfec★, chocolatemodpa | library | required/required | beta | beta | 2026-11-18 |
| 4 | [Searchables](https://modrinth.com/project/searchables) | cobbleverse★, fresh-smooth★, vanilla-perfec★, create_plus | library, utility | required/unsupported | yes | yes | 2026-10-09 |
| 4 | [ShatterLib \| OctoLib](https://modrinth.com/project/shatterbyte-lib) | fresh-smooth★, vanilla-perfec★, create_plus, chocolatemodpa | library | required/required | yes | yes | 2026-11-22 |
| 4 | [Sodium Extra](https://modrinth.com/project/sodium-extra) | fresh-smooth★, fabulously-opt★, vanilla-perfec★, create_plus | cursed, optimization, utility | required/unsupported | yes | yes | 2026-11-23 |
| 3 | [Balm](https://modrinth.com/project/balm) | cobbleverse★, create_plus, chocolatemodpa | library | optional/optional | yes | yes | 2026-11-02 |
| 3 | [Better Block Entities](https://modrinth.com/project/better-block-entities) | fresh-smooth★, fabulously-opt★, vanilla-perfec★ | management, optimization, utility | required/unsupported | yes | yes | 2026-11-07 |
| 3 | [BetterF3](https://modrinth.com/project/betterf3) | cobbleverse★, fresh-smooth★, vanilla-perfec★ | decoration, game-mechanics, utility | required/unsupported | yes | yes | 2026-10-04 |
| 3 | [Chat Animation [Smooth Chat]](https://modrinth.com/project/chatanimation) | fresh-smooth★, vanilla-perfec★, chocolatemodpa | decoration, social | required/unsupported | yes | yes | 2026-10-16 |
| 3 | [Detail Armor Bar Reconstructed](https://modrinth.com/project/detail-armor-bar-reconstructed) | fresh-smooth★, vanilla-perfec★, create_plus | equipment, game-mechanics, utility | required/unsupported | beta | beta | 2026-10-31 |
| 3 | [Eating Animation](https://modrinth.com/project/eating-animation) | fresh-smooth★, vanilla-perfec★, chocolatemodpa | food | required/unsupported | NO | yes | 2024-12-13 |
| 3 | [Enhanced Block Entities](https://modrinth.com/project/ebe) | fabulously-opt★, vanilla-perfec★, chocolatemodpa | optimization, utility | required/unsupported | NO | yes | 2025-01-20 |
| 3 | [Fast Noise](https://modrinth.com/project/zfastnoise) | cobbleverse★, fresh-smooth★, create_plus | optimization, worldgen | unsupported/required | yes | yes | 2026-11-13 |
| 3 | [Geckolib](https://modrinth.com/project/geckolib) | cobbleverse★, fresh-smooth★, chocolatemodpa | game-mechanics, library, utility | required/optional | yes | yes | 2026-11-23 |
| 3 | [Iceberg](https://modrinth.com/project/iceberg) | cobbleverse★, vanilla-perfec★, chocolatemodpa | library | required/required | yes | yes | 2026-10-11 |
| 3 | [Indium](https://modrinth.com/project/indium) | fresh-smooth★, vanilla-perfec★, chocolatemodpa | utility | required/unsupported | NO | yes | 2025-02-25 |
| 3 | [Ixeris](https://modrinth.com/project/ixeris) | fresh-smooth★, fabulously-opt★, create_plus | optimization | required/unsupported | yes | yes | 2026-10-31 |
| 3 | [Konkrete](https://modrinth.com/project/konkrete) | cobbleverse★, create_plus, chocolatemodpa | library | optional/optional | yes | yes | 2026-09-18 |
| 3 | [LibJF](https://modrinth.com/project/libjf) | cobbleverse★, fresh-smooth★, vanilla-perfec★ | library | optional/optional | yes | yes | 2026-09-21 |
| 3 | [Model Gap Fix](https://modrinth.com/project/modelfix) | fabulously-opt★, vanilla-perfec★, create_plus | optimization, utility | required/unsupported | yes | yes | 2025-10-14 |
| 3 | [ModernFix-mVUS](https://modrinth.com/project/modernfix-mvus) | fresh-smooth★, fabulously-opt★, vanilla-perfec★ | optimization, utility | optional/optional | NO | NO | 2026-10-13 |
| 3 | [Moonlight Lib](https://modrinth.com/project/moonlight) | fresh-smooth★, create_plus, chocolatemodpa | library | required/required | yes | yes | 2026-11-23 |
| 3 | [Mouse Tweaks](https://modrinth.com/project/mouse-tweaks) | cobbleverse★, vanilla-perfec★, create_plus | storage, utility | required/unsupported | yes | yes | 2026-09-20 |
| 3 | [No Chat Reports](https://modrinth.com/project/no-chat-reports) | fresh-smooth★, fabulously-opt★, vanilla-perfec★ | social, utility | optional/optional | yes | yes | 2026-11-20 |
| 3 | [Packed Packs](https://modrinth.com/project/packed-packs) | fresh-smooth★, vanilla-perfec★, chocolatemodpa | management, utility | required/unsupported | yes | yes | 2026-11-14 |
| 3 | [Particle Effects](https://modrinth.com/project/particle-effects) | fresh-smooth★, vanilla-perfec★, create_plus | decoration, game-mechanics, magic | required/unsupported | yes | yes | 2026-11-20 |
| 3 | [Particle Rain](https://modrinth.com/project/particle-rain) | cobbleverse★, fresh-smooth★, vanilla-perfec★ | decoration | required/unsupported | yes | yes | 2026-11-19 |
| 3 | [Particular ✨](https://modrinth.com/project/particular) | fresh-smooth★, vanilla-perfec★, chocolatemodpa | decoration | required/unsupported | NO | beta | 2025-04-20 |
| 3 | [Particular ✨ Reforged](https://modrinth.com/project/particular-reforged) | cobbleverse★, fresh-smooth★, chocolatemodpa | game-mechanics | required/unsupported | yes | yes | 2026-11-13 |
| 3 | [Polytone](https://modrinth.com/project/polytone) | fresh-smooth★, fabulously-opt★, create_plus |  | required/unsupported | yes | yes | 2026-11-21 |
| 3 | [Puzzles Lib](https://modrinth.com/project/puzzles-lib) | vanilla-perfec★, create_plus, chocolatemodpa | library | optional/optional | yes | yes | 2026-11-12 |
| 3 | [Respackopts](https://modrinth.com/project/respackopts) | cobbleverse★, fresh-smooth★, vanilla-perfec★ | utility | optional/optional | yes | yes | 2026-09-15 |
| 3 | [Sound Physics Remastered](https://modrinth.com/project/sound-physics-remastered) | cobbleverse★, fresh-smooth★, chocolatemodpa | adventure, utility | required/optional | beta | beta | 2026-11-18 |
| 3 | [Sounds](https://modrinth.com/project/sound) | fresh-smooth★, create_plus, chocolatemodpa | game-mechanics, utility | required/unsupported | yes | yes | 2026-10-04 |
| 3 | [Visuality](https://modrinth.com/project/visuality) | fresh-smooth★, vanilla-perfec★, chocolatemodpa | decoration | required/unsupported | NO | yes | 2026-09-20 |
| 2 | [3D Skin Layers](https://modrinth.com/project/3dskinlayers) | vanilla-perfec★, chocolatemodpa | adventure, decoration | required/unsupported | yes | yes | 2026-10-18 |
| 2 | [Accessories](https://modrinth.com/project/accessories) | cobbleverse★, fresh-smooth★ | equipment | required/required | beta | beta | 2026-10-16 |
| 2 | [AmbientSounds](https://modrinth.com/project/ambientsounds) | fresh-smooth★, chocolatemodpa | decoration | required/unsupported | yes | yes | 2026-10-19 |
| 2 | [Amendments](https://modrinth.com/project/amendments) | fresh-smooth★, create_plus |  | required/required | yes | yes | 2026-11-23 |
| 2 | [Animatica](https://modrinth.com/project/animatica) | fabulously-opt★, vanilla-perfec★ | decoration, utility | required/unsupported | NO | yes | 2025-06-22 |
| 2 | [Animatica Refabricated](https://modrinth.com/project/animaticarefabricated) | fabulously-opt★, vanilla-perfec★ | decoration, utility | required/unsupported | NO | NO | 2026-10-27 |
| 2 | [AsyncParticles](https://modrinth.com/project/asyncparticles) | fresh-smooth★, create_plus | game-mechanics, optimization | required/unsupported | beta | beta | 2026-11-23 |
| 2 | [Auto HUD](https://modrinth.com/project/autohud) | fresh-smooth★, chocolatemodpa | utility | required/unsupported | Connector | yes | 2026-10-18 |
| 2 | [Better Beds](https://modrinth.com/project/better-beds) | cobbleverse★, vanilla-perfec★ | decoration, optimization, utility | required/unsupported | yes | yes | 2025-01-27 |
| 2 | [Better F1 Reborn](https://modrinth.com/project/better-f1-reborn) | cobbleverse★, fresh-smooth★ | decoration | required/unsupported | yes | yes | 2026-09-17 |
| 2 | [Better Mount HUD](https://modrinth.com/project/better-mount-hud) | fresh-smooth★, fabulously-opt★ | utility | required/unsupported | NO | yes | 2026-06-19 |
| 2 | [Camera Overhaul](https://modrinth.com/project/cameraoverhaul) | fresh-smooth★, chocolatemodpa | decoration, utility | required/unsupported | yes | yes | 2026-09-26 |
| 2 | [Capes](https://modrinth.com/project/capes) | fresh-smooth★, fabulously-opt★ | utility | required/unsupported | NO | yes | 2026-09-16 |
| 2 | [Chat Heads](https://modrinth.com/project/chat-heads) | fresh-smooth★, create_plus | decoration, social | required/unsupported | yes | yes | 2026-11-22 |
| 2 | [Collective](https://modrinth.com/project/collective) | fresh-smooth★, vanilla-perfec★ | library | optional/optional | yes | yes | 2026-11-22 |
| 2 | [Connector Extras](https://modrinth.com/project/connector-extras) | fresh-smooth★, create_plus | utility | optional/optional | Connector | NO | 2026-10-14 |
| 2 | [Controlify (Controller support)](https://modrinth.com/project/controlify) | fabulously-opt★, vanilla-perfec★ | utility | required/optional | yes | yes | 2026-09-23 |
| 2 | [Cool Rain](https://modrinth.com/project/coolrain) | fresh-smooth★, chocolatemodpa | adventure, decoration, game-mechanics | required/optional | NO | yes | 2026-09-17 |
| 2 | [Crash Assistant](https://modrinth.com/project/crash-assistant) | fresh-smooth★, fabulously-opt★ | utility | required/unsupported | yes | yes | 2026-09-20 |
| 2 | [CreativeCore](https://modrinth.com/project/creativecore) | fresh-smooth★, chocolatemodpa | library | required/optional | yes | yes | 2026-11-20 |
| 2 | [Cut Through](https://modrinth.com/project/cut-through) | vanilla-perfec★, create_plus | game-mechanics | required/unsupported | yes | yes | 2026-09-23 |
| 2 | [Debugify](https://modrinth.com/project/debugify) | cobbleverse★, fabulously-opt★ | optimization, utility | optional/optional | NO | yes | 2026-09-28 |
| 2 | [Default Options](https://modrinth.com/project/default-options) | cobbleverse★, chocolatemodpa | management, utility | required/unsupported | yes | yes | 2026-09-16 |
| 2 | [Dungeons and Taverns](https://modrinth.com/project/dungeons-and-taverns) | vanilla-perfec★, chocolatemodpa | adventure, worldgen | optional/required | yes | yes | 2026-11-18 |
| 2 | [Dynamic FPS](https://modrinth.com/project/dynamic-fps) | fabulously-opt★, create_plus | management, optimization, utility | required/unsupported | yes | yes | 2026-09-16 |
| 2 | [e4mc](https://modrinth.com/project/e4mc) | fabulously-opt★, create_plus | social, utility | required/required | yes | yes | 2026-10-01 |
| 2 | [EclipseUI](https://modrinth.com/project/eclipseui) | fresh-smooth★, vanilla-perfec★ | library | required/unsupported | beta | beta | 2026-10-30 |
| 2 | [Ecologics](https://modrinth.com/project/ecologics) | create_plus, chocolatemodpa | food, worldgen | required/required | yes | yes | 2026-11-15 |
| 2 | [Elytra Contrails Mod](https://modrinth.com/project/elytra-contrails-mod) | fresh-smooth★, vanilla-perfec★ | decoration | required/optional | NO | beta | 2026-11-14 |
| 2 | [EMI](https://modrinth.com/project/emi) | create_plus, chocolatemodpa | library, utility | required/optional | yes | yes | 2026-05-13 |
| 2 | [Entity Pin Cushions](https://modrinth.com/project/entity-pin-cushions) | fresh-smooth★, chocolatemodpa | mobs | required/unsupported | yes | yes | 2025-02-12 |
| 2 | [Euphoria Patches](https://modrinth.com/project/euphoria-patches) | cobbleverse★, fresh-smooth★ | utility | required/unsupported | yes | yes | 2026-11-20 |
| 2 | [Fabrishot](https://modrinth.com/project/fabrishot) | fabulously-opt★, chocolatemodpa | utility | required/unsupported | NO | yes | 2026-10-31 |
| 2 | [Fancy Toasts \| Better Advancements](https://modrinth.com/project/fancy-toasts) | fresh-smooth★, chocolatemodpa | adventure, decoration, utility | required/unsupported | yes | yes | 2026-10-01 |
| 2 | [Forgified Fabric API](https://modrinth.com/project/forgified-fabric-api) | fresh-smooth★, create_plus | library | required/required | yes | NO | 2026-10-23 |
| 2 | [Freecam](https://modrinth.com/project/freecam) | fresh-smooth★, vanilla-perfec★ | utility | required/unsupported | yes | yes | 2026-10-20 |
| 2 | [Hold My Items](https://modrinth.com/project/hold-my-items) | fresh-smooth★, chocolatemodpa | decoration, equipment, game-mechanics | required/unsupported | NO | yes | 2025-12-25 |
| 2 | [Kotlin for Forge](https://modrinth.com/project/kotlin-for-forge) | fresh-smooth★, create_plus | library | optional/optional | yes | NO | 2026-11-16 |
| 2 | [MaLiLib](https://modrinth.com/project/malilib) | vanilla-perfec★, chocolatemodpa | library, utility | required/unsupported | NO | yes | 2026-09-27 |
| 2 | [Melody](https://modrinth.com/project/melody) | cobbleverse★, chocolatemodpa | library | unknown/unknown | yes | yes | 2026-09-18 |
| 2 | [MidnightLib](https://modrinth.com/project/midnightlib) | cobbleverse★, chocolatemodpa | library, utility | optional/optional | yes | yes | 2026-10-14 |
| 2 | [Music Delay Remover (Infinite Music)](https://modrinth.com/project/infinite-music) | cobbleverse★, vanilla-perfec★ | utility | required/unsupported | NO | yes | 2024-12-19 |
| 2 | [Music Notification](https://modrinth.com/project/music-notification) | cobbleverse★, vanilla-perfec★ | utility | required/unsupported | yes | yes | 2026-10-26 |
| 2 | [NetherPortalFix](https://modrinth.com/project/netherportalfix) | cobbleverse★, create_plus | game-mechanics, social, utility | unsupported/required | yes | yes | 2026-09-16 |
| 2 | [Noisium](https://modrinth.com/project/noisium) | vanilla-perfec★, chocolatemodpa | optimization, worldgen | unsupported/required | yes | yes | 2025-06-24 |
| 2 | [OptiGUI](https://modrinth.com/project/optigui) | fabulously-opt★, vanilla-perfec★ | decoration, utility | required/unsupported | NO | beta | 2026-11-07 |
| 2 | [Paginated Advancements & Custom Frames](https://modrinth.com/project/paginatedadvancements) | cobbleverse★, fabulously-opt★ | utility | required/unsupported | NO | yes | 2026-11-06 |
| 2 | [Particle Core](https://modrinth.com/project/particle-core) | cobbleverse★, fresh-smooth★ | game-mechanics, optimization, utility | required/unsupported | yes | yes | 2026-10-10 |
| 2 | [Particle Interactions](https://modrinth.com/project/particle-interactions) | fresh-smooth★, chocolatemodpa | game-mechanics | required/unsupported | beta | beta | 2026-10-10 |
| 2 | [Perception](https://modrinth.com/project/perception) | fresh-smooth★, chocolatemodpa | adventure, decoration, utility | required/unsupported | yes | yes | 2026-10-18 |
| 2 | [Platform](https://modrinth.com/project/platform) | cobbleverse★, chocolatemodpa | library, utility | optional/optional | yes | yes | 2026-10-25 |
| 2 | [playerAnimator](https://modrinth.com/project/playeranimator) | fresh-smooth★, chocolatemodpa | library | required/required | beta | beta | 2025-12-28 |
| 2 | [Presence Footsteps](https://modrinth.com/project/presence-footsteps) | fresh-smooth★, chocolatemodpa | decoration | required/unsupported | NO | yes | 2026-11-20 |
| 2 | [Prism](https://modrinth.com/project/prism-lib) | vanilla-perfec★, chocolatemodpa | decoration, library, utility | required/unsupported | yes | yes | 2026-09-22 |
| 2 | [Puzzle](https://modrinth.com/project/puzzle) | fresh-smooth★, fabulously-opt★ | library, utility | required/unsupported | yes | yes | 2026-09-29 |
| 2 | [Remove Reloading Screen](https://modrinth.com/project/rrls) | fabulously-opt★, vanilla-perfec★ | optimization, utility | required/unsupported | beta | beta | 2026-11-22 |
| 2 | [ScalableLux](https://modrinth.com/project/scalablelux) | cobbleverse★, fresh-smooth★ | optimization | optional/optional | beta | beta | 2026-09-16 |
| 2 | [Sinytra Connector](https://modrinth.com/project/connector) | fresh-smooth★, create_plus | cursed, library, utility | optional/optional | Connector | NO | 2026-10-30 |
| 2 | [Skyboxify](https://modrinth.com/project/skyboxify) | fresh-smooth★, fabulously-opt★ | adventure, decoration, utility | required/unsupported | NO | yes | 2026-09-18 |
| 2 | [Smooth Gui](https://modrinth.com/project/smooth-gui) | fresh-smooth★, chocolatemodpa | decoration | required/unsupported | yes | yes | 2026-10-16 |
| 2 | [Smooth Swapping](https://modrinth.com/project/smooth-swapping) | fresh-smooth★, create_plus | decoration | required/unsupported | beta | beta | 2026-09-16 |
| 2 | [Sodium Shadowy Path Blocks (SSPB)](https://modrinth.com/project/sodium-shadowy-path-blocks) | fabulously-opt★, vanilla-perfec★ | decoration | required/unsupported | yes | yes | 2026-09-17 |
| 2 | [Subtle Effects](https://modrinth.com/project/subtle-effects) | fresh-smooth★, chocolatemodpa | adventure, decoration, game-mechanics | required/optional | yes | yes | 2026-11-17 |
| 2 | [Supplementaries](https://modrinth.com/project/supplementaries) | create_plus, chocolatemodpa | decoration, game-mechanics, utility | required/required | yes | yes | 2026-11-20 |
| 2 | [ToolTipFix](https://modrinth.com/project/tooltipfix) | cobbleverse★, create_plus | optimization, utility | required/unsupported | NO | yes | 2023-06-10 |
| 2 | [TxniLib](https://modrinth.com/project/txnilib) | fresh-smooth★, create_plus | library | required/required | yes | yes | 2025-05-15 |
| 2 | [Very Many Players (Fabric)](https://modrinth.com/project/vmp-fabric) | fresh-smooth★, vanilla-perfec★ | optimization | optional/required | NO | beta | 2026-09-15 |
| 2 | [Wakes](https://modrinth.com/project/wakes) | fresh-smooth★, chocolatemodpa | decoration | required/unsupported | NO | beta | 2026-10-17 |
| 2 | [Wavey Capes](https://modrinth.com/project/wavey-capes) | fresh-smooth★, chocolatemodpa | decoration | required/unsupported | yes | yes | 2026-10-17 |
| 2 | [Xaero's Minimap](https://modrinth.com/project/xaeros-minimap) | cobbleverse★, chocolatemodpa | adventure, transportation, utility | required/optional | yes | yes | 2026-10-25 |
| 2 | [Xaero's World Map](https://modrinth.com/project/xaeros-world-map) | cobbleverse★, chocolatemodpa | adventure, transportation, utility | required/optional | yes | yes | 2026-10-25 |
| 2 | [YUNG's API](https://modrinth.com/project/yungs-api) | create_plus, chocolatemodpa | library, worldgen | required/required | yes | yes | 2026-09-16 |
| 1 | [2D Projectiles ➵](https://modrinth.com/project/twod_projectiles) | fresh-smooth★ | decoration, equipment | required/unsupported | yes | yes | 2026-11-02 |
| 1 | [Accessories Compatibility Layer](https://modrinth.com/project/accessories-compat-layer) | cobbleverse★ | utility | required/required | yes | beta | 2026-10-16 |
| 1 | [Additional Structures](https://modrinth.com/project/additional-structures) | chocolatemodpa | adventure, worldgen | unsupported/required | yes | yes | 2025-12-28 |
| 1 | [Advancement Disable](https://modrinth.com/project/advancementdisable) | cobbleverse★ | utility | unsupported/required | yes | yes | 2026-07-11 |
| 1 | [Advancement Plaques](https://modrinth.com/project/advancement-plaques) | cobbleverse★ | adventure, game-mechanics, utility | required/unsupported | yes | yes | 2026-09-22 |
| 1 | [Aileron](https://modrinth.com/project/aileron) | create_plus | adventure, equipment, utility | required/required | yes | yes | 2025-09-23 |
| 1 | [Alloyed](https://modrinth.com/project/create-alloyed) | create_plus | equipment, technology | required/required | beta | beta | 2026-11-05 |
| 1 | [Almanac](https://modrinth.com/project/almanac) | fresh-smooth★ | library, utility | unsupported/required | yes | yes | 2026-11-03 |
| 1 | [Another Furniture](https://modrinth.com/project/another-furniture) | create_plus | decoration, utility | required/required | yes | yes | 2026-09-23 |
| 1 | [Apex Hosting Partner Link](https://modrinth.com/project/apex-hosting-partner-link) | cobbleverse★ | utility | required/unsupported | yes | yes | 2026-11-17 |
| 1 | [AppleSkin](https://modrinth.com/project/appleskin) | create_plus | food, utility | optional/optional | yes | yes | 2026-09-17 |
| 1 | [Armor Stand Arms](https://modrinth.com/project/armor-stand-arms) | vanilla-perfec★ | decoration, equipment, utility | optional/required | yes | yes | 2026-11-04 |
| 1 | [Armor Stand Poses](https://modrinth.com/project/armor-stand-poses) | vanilla-perfec★ | decoration, game-mechanics | optional/required | yes | yes | 2026-10-05 |
| 1 | [Armor Statues](https://modrinth.com/project/armor-statues) | create_plus | decoration, utility | required/optional | yes | yes | 2026-09-22 |
| 1 | [Arrow In The Knee](https://modrinth.com/project/aitk) | fresh-smooth★ | mobs | unknown/unknown | yes | yes | 2026-09-21 |
| 1 | [Astrocraft](https://modrinth.com/project/astrocraft) | chocolatemodpa | decoration, game-mechanics, utility | required/unsupported | NO | yes | 2025-05-10 |
| 1 | [Async Logger](https://modrinth.com/project/asynclogger) | create_plus | optimization, utility | required/unsupported | yes | yes | 2026-10-14 |
| 1 | [Athena](https://modrinth.com/project/athena-ctm) | cobbleverse★ | decoration, library | required/unsupported | yes | yes | 2026-11-22 |
| 1 | [ATMOSPHERICS](https://modrinth.com/project/atmospherics) | fresh-smooth★ | decoration, game-mechanics, management | required/unsupported | yes | NO | 2026-10-22 |
| 1 | [AutoModpack](https://modrinth.com/project/automodpack) | fresh-smooth★ | management, social, utility | required/required | beta | beta | 2026-10-24 |
| 1 | [Axes Are Weapons](https://modrinth.com/project/axes-are-weapons) | create_plus | equipment, game-mechanics | unsupported/required | yes | yes | 2026-09-15 |
| 1 | [Axiom](https://modrinth.com/project/axiom) | vanilla-perfec★ | management, utility | optional/optional | NO | yes | 2026-10-28 |
| 1 | [BaguetteLib](https://modrinth.com/project/baguettelib) | fresh-smooth★ |  | unsupported/required | yes | yes | 2026-10-11 |
| 1 | [BE Style Wither](https://modrinth.com/project/be-style-wither) | fresh-smooth★ | cursed | required/required | yes | yes | 2024-10-08 |
| 1 | [Beautify: Refabricated](https://modrinth.com/project/beautify-refabricated) | cobbleverse★ | decoration, utility | required/required | NO | yes | 2026-11-14 |
| 1 | [Bedrock Inventory Animations](https://modrinth.com/project/bia) | fresh-smooth★ | decoration | required/unsupported | yes | yes | 2024-10-15 |
| 1 | [BedrockIfy](https://modrinth.com/project/bedrockify) | chocolatemodpa | game-mechanics, utility | required/optional | NO | yes | 2026-07-18 |
| 1 | [Better Advancements](https://modrinth.com/project/better-advancements) | vanilla-perfec★ | utility | required/unsupported | beta | beta | 2026-10-23 |
| 1 | [Better Biome Reblend](https://modrinth.com/project/bbrb) | create_plus | optimization | required/unsupported | Connector | yes | 2026-01-10 |
| 1 | [Better Days](https://modrinth.com/project/betterdays) | chocolatemodpa | game-mechanics, utility | required/required | yes | yes | 2026-09-28 |
| 1 | [Better Nether Map](https://modrinth.com/project/better-nether-map) | cobbleverse★ | adventure, equipment, utility | unsupported/required | NO | yes | 2026-03-28 |
| 1 | [Better Recipe Book](https://modrinth.com/project/brb) | cobbleverse★ | utility | required/unsupported | NO | beta | 2024-07-08 |
| 1 | [Better Search](https://modrinth.com/project/bettersearch) | cobbleverse★ | game-mechanics, utility | required/unsupported | yes | yes | 2026-11-14 |
| 1 | [Better Smoke](https://modrinth.com/project/better-smoke) | fresh-smooth★ | decoration, game-mechanics, utility | required/unsupported | NO | yes | 2026-09-16 |
| 1 | [Better Snow Coverage](https://modrinth.com/project/better-snow-coverage) | chocolatemodpa | utility | required/unsupported | NO | yes | 2026-06-16 |
| 1 | [Better Statistics Screen](https://modrinth.com/project/better-stats) | vanilla-perfec★ | utility | required/optional | yes | yes | 2026-11-20 |
| 1 | [Better Third Person](https://modrinth.com/project/better-third-person) | cobbleverse★ | game-mechanics | required/unsupported | yes | yes | 2025-04-23 |
| 1 | [BetterGrassify](https://modrinth.com/project/bettergrassify) | fabulously-opt★ | optimization, utility | required/unsupported | Connector | yes | 2026-09-16 |
| 1 | [Biome Particle Weather](https://modrinth.com/project/biome_particle_weather) | fresh-smooth★ | decoration | required/unsupported | NO | yes | 2025-09-03 |
| 1 | [Biome Replacer](https://modrinth.com/project/biome-replacer) | cobbleverse★ | utility, worldgen | unsupported/required | beta | beta | 2026-06-18 |
| 1 | [Bookshelf](https://modrinth.com/project/bookshelf-lib) | create_plus | library, utility | required/required | yes | yes | 2026-09-29 |
| 1 | [Bookshelf Inspector](https://modrinth.com/project/bookshelf-inspector) | vanilla-perfec★ | management, utility | required/required | yes | yes | 2026-09-23 |
| 1 | [Borderless Fullscreen](https://modrinth.com/project/borderless-fullscreen) | vanilla-perfec★ | optimization, utility | required/unsupported | NO | yes | 2026-10-01 |
| 1 | [Brick & Mortar](https://modrinth.com/project/brick-and-mortar) | create_plus | decoration, game-mechanics, utility | required/required | yes | yes | 2026-10-18 |
| 1 | [Cape Provider](https://modrinth.com/project/cape-provider) | fabulously-opt★ | utility | required/unsupported | NO | yes | 2026-11-18 |
| 1 | [Cardinal Components API](https://modrinth.com/project/cardinal-components-api) | vanilla-perfec★ | library | optional/required | NO | yes | 2026-09-17 |
| 1 | [Carry On](https://modrinth.com/project/carry-on) | create_plus | game-mechanics, storage, transportation | required/required | yes | yes | 2026-11-09 |
| 1 | [Carry On + Create Aeronautics Compat](https://modrinth.com/project/carryon-aeronautics-compat) | create_plus | transportation | unsupported/required | yes | NO | 2026-05-17 |
| 1 | [Carved Wood](https://modrinth.com/project/carved-wood) | cobbleverse★ | decoration, storage | required/required | yes | yes | 2026-09-09 |
| 1 | [Catch Indicator [Cobblemon Addon]](https://modrinth.com/project/catch-indicator) | cobbleverse★ | game-mechanics, mobs, utility | required/unsupported | yes | yes | 2026-11-10 |
| 1 | [CavsCobbleMons](https://modrinth.com/project/cavscobblemons) | cobbleverse★ | mobs | optional/required | NO | NO | 2025-02-14 |
| 1 | [Cerulean](https://modrinth.com/project/cerulean-advancements) | create_plus | optimization | unsupported/required | yes | yes | 2025-05-03 |
| 1 | [Cherished Worlds](https://modrinth.com/project/cherished-worlds) | vanilla-perfec★ | management, utility | required/unsupported | yes | yes | 2026-09-25 |
| 1 | [Chunks fade in](https://modrinth.com/project/chunks-fade-in) | fresh-smooth★ | cursed, decoration, utility | required/unsupported | yes | yes | 2026-09-18 |
| 1 | [Chunky](https://modrinth.com/project/chunky) | chocolatemodpa | optimization, utility, worldgen | optional/optional | yes | yes | 2026-11-04 |
| 1 | [CICADA](https://modrinth.com/project/cicada) | vanilla-perfec★ | library | optional/optional | NO | yes | 2026-09-20 |
| 1 | [CobbleCuisine](https://modrinth.com/project/cobblecuisine) | cobbleverse★ | food, game-mechanics | required/required | NO | beta | 2026-11-02 |
| 1 | [CobbleDollars [Cobblemon Addon]](https://modrinth.com/project/cobbledollars) | cobbleverse★ | economy, game-mechanics, utility | required/required | beta | beta | 2026-07-22 |
| 1 | [CobbleFurnies](https://modrinth.com/project/cobblefurnies) | cobbleverse★ | decoration, storage, utility | required/required | yes | yes | 2026-11-21 |
| 1 | [Cobblemon](https://modrinth.com/project/cobblemon) | cobbleverse★ | adventure, mobs, worldgen | required/required | yes | yes | 2026-10-27 |
| 1 | [Cobblemon additions](https://modrinth.com/project/cobblemon-additions) | cobbleverse★ | adventure, decoration, worldgen | optional/required | NO | yes | 2026-11-23 |
| 1 | [Cobblemon Battle Extras](https://modrinth.com/project/cobblemon-battle-extras) | cobbleverse★ | utility | required/optional | yes | yes | 2026-11-08 |
| 1 | [Cobblemon Capture XP](https://modrinth.com/project/cobblemon-capture-xp) | cobbleverse★ | game-mechanics | unsupported/required | yes | yes | 2026-10-27 |
| 1 | [Cobblemon Catch Rate Display](https://modrinth.com/project/catch-rate-display) | cobbleverse★ | game-mechanics, mobs, utility | required/unsupported | yes | yes | 2026-11-23 |
| 1 | [Cobblemon Pasture Loot](https://modrinth.com/project/cobblemon-pasture-loot) | cobbleverse★ | game-mechanics | optional/required | NO | NO | 2026-11-20 |
| 1 | [Cobblemon PokeNav](https://modrinth.com/project/cobblemon-pokenav) | cobbleverse★ | equipment, utility | required/required | yes | yes | 2026-10-13 |
| 1 | [Cobblemon Raid Dens](https://modrinth.com/project/cobblemonraiddens) | cobbleverse★ | adventure, social | required/required | yes | yes | 2026-11-15 |
| 1 | [Cobblemon Raid Dens Icons](https://modrinth.com/project/cobblemon-raid-dens-icons) | cobbleverse★ | adventure, game-mechanics, utility | required/required | yes | yes | 2026-11-09 |
| 1 | [Cobblemon Tim Core](https://modrinth.com/project/cobblemon-tim-core) | cobbleverse★ | library | unsupported/required | yes | yes | 2026-11-14 |
| 1 | [Cobblemon: AllTheMons x Mega Showdown](https://modrinth.com/project/allthemons-x-mega-showdown-legacy) | cobbleverse★ | items, mobs, models | optional/required | yes | yes | 2026-10-16 |
| 1 | [Cobblemon: Legendary Monuments (CB 1.8 Version Out)](https://modrinth.com/project/legendary-monuments) | cobbleverse★ | game-mechanics, worldgen | required/required | yes | yes | 2026-10-05 |
| 1 | [Cobblemon: Mega Showdown](https://modrinth.com/project/cobblemon-mega-showdown) | cobbleverse★ | adventure, equipment, game-mechanics | required/required | yes | yes | 2026-11-20 |
| 1 | [Cobblemon: PlayerXP](https://modrinth.com/project/cobblemon-playerxp) | cobbleverse★ | game-mechanics, utility | unsupported/required | yes | yes | 2026-09-09 |
| 1 | [Cobblemon: SafePastures](https://modrinth.com/project/cobblemon-safepastures) | cobbleverse★ | game-mechanics, utility | unsupported/required | yes | yes | 2026-09-13 |
| 1 | [CobbleMotion - Animation Resource Pack](https://modrinth.com/project/cobblemotion) | cobbleverse★ | decoration, entities | optional/required | NO | NO | 2026-11-07 |
| 1 | [COBBLEVERSE: Badges & Trophies](https://modrinth.com/project/cobbleverse-badges) | cobbleverse★ | adventure, equipment, utility | required/required | NO | yes | 2025-11-23 |
| 1 | [Cobbreeding](https://modrinth.com/project/cobbreeding) | cobbleverse★ | game-mechanics | required/required | yes | yes | 2026-10-12 |
| 1 | [Comforts](https://modrinth.com/project/comforts) | cobbleverse★ | adventure, decoration | required/required | yes | yes | 2026-06-22 |
| 1 | [Companion 🐕](https://modrinth.com/project/companion) | create_plus | game-mechanics, utility | unsupported/required | yes | yes | 2026-11-21 |
| 1 | [Concurrent Chunk Management Engine (NeoForge)](https://modrinth.com/project/c2me-neoforge) | create_plus | optimization | optional/required | beta | NO | 2026-11-12 |
| 1 | [Config Manager](https://modrinth.com/project/configmanager) | fabulously-opt★ | management, utility | unsupported/required | yes | yes | 2026-11-22 |
| 1 | [Configurable](https://modrinth.com/project/configurable) | cobbleverse★ |  | optional/optional | yes | yes | 2026-10-15 |
| 1 | [Configuration](https://modrinth.com/project/configuration) | fresh-smooth★ | library, management, utility | required/required | yes | yes | 2026-11-03 |
| 1 | [Configured Defaults](https://modrinth.com/project/configured-defaults) | create_plus | utility | optional/optional | yes | yes | 2026-09-26 |
| 1 | [CoroUtil](https://modrinth.com/project/coroutil) | create_plus | library | required/required | yes | yes | 2026-11-03 |
| 1 | [Cosy Critters & Creepy Crawlies](https://modrinth.com/project/cosy-critters) | fresh-smooth★ | decoration, mobs | required/unsupported | yes | yes | 2026-07-07 |
| 1 | [Countered's Smooth F5](https://modrinth.com/project/countereds-smooth-f5) | fresh-smooth★ | game-mechanics | required/unsupported | yes | yes | 2026-11-16 |
| 1 | [Create](https://modrinth.com/project/create) | create_plus | decoration, technology, utility | optional/required | yes | NO | 2026-04-21 |
| 1 | [Create Aeronautics](https://modrinth.com/project/create-aeronautics) | create_plus | adventure, technology, transportation | required/required | yes | NO | 2026-11-20 |
| 1 | [Create Aeronautics: Encased Fluid Pipes](https://modrinth.com/project/create-aeronautics-encased-fluid-pipes) | create_plus | decoration | required/required | yes | NO | 2026-11-18 |
| 1 | [Create Big Cannons](https://modrinth.com/project/create-big-cannons) | create_plus | adventure, equipment, technology | required/required | yes | NO | 2026-06-22 |
| 1 | [Create Slice & Dice](https://modrinth.com/project/slice-and-dice) | create_plus | food, technology | required/required | yes | NO | 2026-09-20 |
| 1 | [Create Smart Bounds](https://modrinth.com/project/create-smart-bounds) | create_plus | game-mechanics, optimization, technology | required/unsupported | yes | NO | 2025-07-04 |
| 1 | [Create: Ballast](https://modrinth.com/project/create-ballast) | create_plus |  | required/required | yes | NO | 2026-09-13 |
| 1 | [Create: Bells & Whistles](https://modrinth.com/project/bellsandwhistles) | create_plus | decoration, utility | required/required | yes | NO | 2025-03-13 |
| 1 | [Create: Bits 'n' Bobs](https://modrinth.com/project/create-bits-n-bobs) | create_plus | decoration, technology | required/required | yes | NO | 2026-09-15 |
| 1 | [Create: Cardboarded Conveynience](https://modrinth.com/project/create-cardboarded-conveynience) | create_plus | transportation | required/required | yes | NO | 2026-04-24 |
| 1 | [Create: Components and Additions](https://modrinth.com/project/create-ca) | create_plus | technology | required/required | yes | NO | 2026-06-12 |
| 1 | [Create: Dragons Plus](https://modrinth.com/project/create-dragons-plus) | create_plus | game-mechanics, utility | required/required | yes | NO | 2026-11-18 |
| 1 | [Create: Enchantment Industry](https://modrinth.com/project/create-enchantment-industry) | create_plus | storage, technology | required/required | beta | NO | 2026-11-18 |
| 1 | [Create: Extended Wrenches](https://modrinth.com/project/extended-wrenches) | create_plus | cursed, equipment | required/required | yes | NO | 2026-04-22 |
| 1 | [Create: Factory](https://modrinth.com/project/create-factory) | create_plus | food, technology | required/required | yes | NO | 2026-08-15 |
| 1 | [Create: Framed](https://modrinth.com/project/create-framed) | create_plus | decoration | required/required | yes | NO | 2026-07-08 |
| 1 | [Create: Pattern Schematics](https://modrinth.com/project/create-pattern-schematics) | create_plus | technology, utility | required/required | yes | NO | 2026-04-17 |
| 1 | [Create: Prismatic Shine](https://modrinth.com/project/create-prismatic-shine) | create_plus | decoration, technology | required/required | yes | NO | 2026-05-07 |
| 1 | [Create: Shuffle Filter](https://modrinth.com/project/create-shuffle-filter) | create_plus | technology, utility | required/required | yes | NO | 2026-08-08 |
| 1 | [Cristel Lib](https://modrinth.com/project/cristel-lib) | chocolatemodpa | library, worldgen | optional/required | yes | yes | 2026-09-19 |
| 1 | [Crops Love Rain](https://modrinth.com/project/crops-love-rain) | vanilla-perfec★ | utility | unsupported/required | yes | yes | 2026-10-16 |
| 1 | [Crumbling Hearts](https://modrinth.com/project/crumbling-hearts) | fresh-smooth★ | decoration, equipment, game-mechanics | required/unsupported | NO | yes | 2025-02-26 |
| 1 | [Cubes Without Borders](https://modrinth.com/project/cubes-without-borders) | fabulously-opt★ | utility | required/unsupported | yes | yes | 2026-10-24 |
| 1 | [Custom Glow Enchantment Outline](https://modrinth.com/project/custom-glow-enchantment-outline) | fresh-smooth★ | decoration, equipment | required/unsupported | yes | yes | 2026-10-26 |
| 1 | [Custom Splash Screen](https://modrinth.com/project/custom-splash-screen) | cobbleverse★ | decoration, utility | required/unsupported | NO | yes | 2026-11-01 |
| 1 | [Customizable Elytra](https://modrinth.com/project/customizable-elytra) | vanilla-perfec★ | decoration, equipment | required/required | yes | yes | 2026-08-08 |
| 1 | [Day Count - a day counter HUD (Forge/NeoForge/Fabric)](https://modrinth.com/project/daycount) | vanilla-perfec★ | utility | required/unsupported | yes | yes | 2026-11-10 |
| 1 | [Dehydration](https://modrinth.com/project/dehydration) | chocolatemodpa | food | required/required | NO | yes | 2026-11-14 |
| 1 | [Delete Worlds To Trash](https://modrinth.com/project/delete-worlds-to-trash) | vanilla-perfec★ | utility | required/unsupported | yes | yes | 2026-09-22 |
| 1 | [Detail Armor Bar](https://modrinth.com/project/detail-armor-bar) | vanilla-perfec★ | equipment, utility | required/unsupported | NO | yes | 2024-10-23 |
| 1 | [Ding](https://modrinth.com/project/ding) | create_plus | game-mechanics, utility | required/unsupported | yes | yes | 2025-05-09 |
| 1 | [Distant Horizons](https://modrinth.com/project/distanthorizons) | chocolatemodpa | optimization, utility | optional/optional | yes | yes | 2026-09-29 |
| 1 | [Distracting Trims](https://modrinth.com/project/distracting-trims) | create_plus | equipment, game-mechanics, mobs | required/required | yes | yes | 2026-09-27 |
| 1 | [Draggable Lists](https://modrinth.com/project/draggable-lists) | fresh-smooth★ | decoration, utility | required/unsupported | yes | yes | 2025-08-27 |
| 1 | [Drip Sounds](https://modrinth.com/project/dripsounds) | chocolatemodpa | decoration | required/unsupported | beta | beta | 2026-10-12 |
| 1 | [Dynamic Crosshair](https://modrinth.com/project/dynamiccrosshair) | fresh-smooth★ | utility | required/unsupported | Connector | yes | 2026-09-16 |
| 1 | [Dynamic Surroundings](https://modrinth.com/project/dynamicsurroundingsfabric) | fresh-smooth★ | adventure | required/unsupported | yes | yes | 2026-11-17 |
| 1 | [Easy Anvils](https://modrinth.com/project/easy-anvils) | create_plus | equipment, game-mechanics | required/required | yes | yes | 2026-10-08 |
| 1 | [Easy Magic](https://modrinth.com/project/easy-magic) | chocolatemodpa | utility | required/required | yes | yes | 2026-11-12 |
| 1 | [Easy Shulker Boxes](https://modrinth.com/project/easy-shulker-boxes) | vanilla-perfec★ | storage, utility | required/required | yes | yes | 2026-11-09 |
| 1 | [Eating Animations](https://modrinth.com/project/eating-animations) | create_plus | food | required/unsupported | NO | NO | 2024-07-26 |
| 1 | [Effective](https://modrinth.com/project/effective) | fresh-smooth★ | decoration | required/unsupported | NO | beta | 2025-02-20 |
| 1 | [Effectual](https://modrinth.com/project/effectual) | fresh-smooth★ | decoration, social, utility | required/unsupported | yes | yes | 2026-09-24 |
| 1 | [Elytra Physics](https://modrinth.com/project/elytra-physics) | chocolatemodpa | decoration, equipment | required/unsupported | yes | yes | 2026-09-23 |
| 1 | [Elytra Trims](https://modrinth.com/project/elytra-trims) | vanilla-perfec★ | decoration, equipment | optional/optional | yes | yes | 2026-11-23 |
| 1 | [EMF Compat: Core](https://modrinth.com/project/emf-compat-core) | fresh-smooth★ | adventure, equipment, utility | required/unsupported | yes | yes | 2026-11-09 |
| 1 | [EMF Compat: Not Enough Animations](https://modrinth.com/project/not-enough-animations-emf-compat) | fresh-smooth★ | adventure, decoration | required/unsupported | yes | yes | 2026-11-09 |
| 1 | [EMI Loot](https://modrinth.com/project/emi-loot) | create_plus | library, management, utility | required/required | yes | yes | 2026-11-03 |
| 1 | [Enchanted Fishing Line](https://modrinth.com/project/enchanted-fishing-line) | fresh-smooth★ | adventure, decoration, utility | unknown/unknown | yes | yes | 2026-11-14 |
| 1 | [Enchantment Glint Outline](https://modrinth.com/project/enchantment-glint-outline) | fresh-smooth★ | decoration, equipment, utility | required/unsupported | NO | NO | 2026-08-05 |
| 1 | [End's Delight](https://modrinth.com/project/ends-delight) | create_plus | food | required/required | beta | beta | 2026-08-18 |
| 1 | [Explorify](https://modrinth.com/project/explorify) | chocolatemodpa | adventure, worldgen | optional/required | yes | yes | 2026-11-08 |
| 1 | [Explosive Enhancement](https://modrinth.com/project/explosive-enhancement) | fresh-smooth★ | adventure, decoration | required/unsupported | NO | yes | 2026-06-20 |
| 1 | [Explosive Enhancement: Reforged](https://modrinth.com/project/explosive-enhancement-forge) | create_plus | adventure, decoration, mobs | required/unsupported | yes | NO | 2026-09-24 |
| 1 | [Fancy World Animations [FWA]](https://modrinth.com/project/fwa) | fresh-smooth★ | decoration | required/unsupported | yes | yes | 2026-11-23 |
| 1 | [FancyMenu](https://modrinth.com/project/fancymenu) | cobbleverse★ | utility | required/optional | yes | yes | 2026-11-23 |
| 1 | [Farmer's Delight](https://modrinth.com/project/farmers-delight) | create_plus | decoration, equipment, food | required/required | yes | NO | 2026-08-29 |
| 1 | [Farmer's Delight Refabricated](https://modrinth.com/project/farmers-delight-refabricated) | chocolatemodpa | decoration, equipment, food | required/required | NO | yes | 2026-10-24 |
| 1 | [Fast Paintings](https://modrinth.com/project/fast-paintings) | create_plus | optimization | required/required | yes | yes | 2026-09-25 |
| 1 | [FastQuit](https://modrinth.com/project/fastquit) | fabulously-opt★ | optimization, utility | required/unsupported | NO | yes | 2026-07-30 |
| 1 | [Fish of Thieves](https://modrinth.com/project/fish-of-thieves) | chocolatemodpa | decoration, food, mobs | required/required | yes | yes | 2026-10-25 |
| 1 | [Flashback](https://modrinth.com/project/flashback) | vanilla-perfec★ | utility | required/unsupported | NO | yes | 2026-09-25 |
| 1 | [Flerovium](https://modrinth.com/project/flerovium) | create_plus | optimization | required/unsupported | beta | NO | 2026-09-26 |
| 1 | [Flow](https://modrinth.com/project/flow) | chocolatemodpa | decoration, utility | required/unsupported | NO | yes | 2024-11-16 |
| 1 | [Fog](https://modrinth.com/project/fog) | fresh-smooth★ | game-mechanics, utility | required/optional | yes | yes | 2026-10-17 |
| 1 | [Forgiving Void](https://modrinth.com/project/forgiving-void) | cobbleverse★ | adventure, game-mechanics, magic | unsupported/required | yes | yes | 2026-09-25 |
| 1 | [Fusion (Connected Textures)](https://modrinth.com/project/fusion-connected-textures) | cobbleverse★ | decoration | required/unsupported | yes | yes | 2026-11-08 |
| 1 | [Global Packs](https://modrinth.com/project/globalpacks) | cobbleverse★ | utility | optional/optional | yes | yes | 2026-11-14 |
| 1 | [Glowing Torchflower](https://modrinth.com/project/glowing-torchflower) | vanilla-perfec★ | decoration | optional/optional | yes | yes | 2026-08-16 |
| 1 | [Glowing Trims Mod](https://modrinth.com/project/glowing-trims-mod) | fresh-smooth★ | decoration, equipment, social | required/unsupported | NO | beta | 2026-11-01 |
| 1 | [Golem Spawn Animation](https://modrinth.com/project/golem-spawn-animation) | fresh-smooth★ | adventure, magic, mobs | required/required | yes | yes | 2026-11-09 |
| 1 | [GPUBooster](https://modrinth.com/project/gputape) | create_plus | library, optimization, utility | required/unsupported | beta | yes | 2026-09-27 |
| 1 | [GroovyModLoader (GML)](https://modrinth.com/project/gml) | create_plus | library | optional/optional | NO | NO | 2024-11-14 |
| 1 | [Handcrafted](https://modrinth.com/project/handcrafted) | cobbleverse★ | decoration, utility | required/required | yes | yes | 2025-03-22 |
| 1 | [Highlight](https://modrinth.com/project/highlight) | cobbleverse★ | decoration | required/unsupported | yes | yes | 2026-11-10 |
| 1 | [Horse Buff](https://modrinth.com/project/horsebuff) | vanilla-perfec★ | mobs, transportation, utility | optional/optional | NO | yes | 2025-03-25 |
| 1 | [HT's TreeChop](https://modrinth.com/project/treechop) | chocolatemodpa | game-mechanics, utility | required/required | yes | yes | 2025-03-03 |
| 1 | [Huge Structure Blocks](https://modrinth.com/project/huge-structure-blocks) | cobbleverse★ | optimization, utility | required/required | yes | yes | 2026-10-29 |
| 1 | [Hydro Reanimodel Pack [Cobblemon]](https://modrinth.com/project/hydro-reanimodel-pack) | cobbleverse★ | adventure, mobs | optional/required | NO | NO | 2026-11-02 |
| 1 | [iChunUtil](https://modrinth.com/project/ichunutil) | create_plus | library | required/required | yes | yes | 2025-05-09 |
| 1 | [Immersive Hotbar](https://modrinth.com/project/immersive-hotbar) | vanilla-perfec★ | decoration, game-mechanics, utility | required/unsupported | yes | yes | 2026-10-28 |
| 1 | [Immersive UI](https://modrinth.com/project/immersive-ui) | chocolatemodpa | decoration, utility | required/unsupported | yes | yes | 2026-10-19 |
| 1 | [ImmersiveThunder](https://modrinth.com/project/immersivethunder) | chocolatemodpa | adventure, game-mechanics, technology | required/unsupported | NO | yes | 2025-06-30 |
| 1 | [Info Overlay](https://modrinth.com/project/fpsoverlay) | chocolatemodpa | decoration, technology, utility | required/unsupported | NO | yes | 2026-10-08 |
| 1 | [Interactic](https://modrinth.com/project/interactic) | cobbleverse★ | utility | required/optional | NO | NO | 2024-08-03 |
| 1 | [Interactive Foliage](https://modrinth.com/project/mc2-interactive-foliage) | fresh-smooth★ | adventure, decoration, worldgen | required/unsupported | yes | yes | 2026-10-19 |
| 1 | [InteractiveStuff](https://modrinth.com/project/interactivestuff) | fresh-smooth★ | equipment, game-mechanics, utility | required/unsupported | NO | yes | 2026-11-03 |
| 1 | [Inventory Blur](https://modrinth.com/project/inventory-blur) | create_plus | utility | required/unsupported | NO | yes | 2026-06-20 |
| 1 | [Inventory Particles](https://modrinth.com/project/inventory-particles) | fresh-smooth★ | cursed, decoration, game-mechanics | required/unsupported | yes | yes | 2026-11-20 |
| 1 | [Item Borders](https://modrinth.com/project/item-borders) | chocolatemodpa | adventure, game-mechanics, utility | required/unsupported | yes | yes | 2026-09-22 |
| 1 | [JamLib](https://modrinth.com/project/jamlib) | vanilla-perfec★ | library | required/required | yes | yes | 2026-11-15 |
| 1 | [Just Enough Items (JEI)](https://modrinth.com/project/jei) | chocolatemodpa | library, utility | optional/optional | beta | beta | 2026-11-23 |
| 1 | [Kerria](https://modrinth.com/project/kerria-opt) | create_plus | optimization | required/unsupported | yes | yes | 2026-11-16 |
| 1 | [Kiwi 🥝](https://modrinth.com/project/kiwi) | create_plus | library | optional/optional | yes | yes | 2026-11-11 |
| 1 | [Krypton](https://modrinth.com/project/krypton) | cobbleverse★ | optimization, utility | optional/optional | NO | yes | 2026-09-30 |
| 1 | [Ksyxis](https://modrinth.com/project/ksyxis) | fresh-smooth★ | optimization, utility, worldgen | unsupported/required | yes | yes | 2026-10-08 |
| 1 | [Language Reload](https://modrinth.com/project/language-reload) | fabulously-opt★ | optimization, utility | required/unsupported | NO | yes | 2026-10-04 |
| 1 | [LeadPhysics](https://modrinth.com/project/leadphysics) | fresh-smooth★ | utility | required/unsupported | NO | NO | 2026-10-05 |
| 1 | [Legendary Item](https://modrinth.com/project/legendary-item) | chocolatemodpa | equipment | unknown/unknown | NO | NO | 2024-10-09 |
| 1 | [Legendary Tooltips](https://modrinth.com/project/legendary-tooltips) | chocolatemodpa | adventure, equipment, utility | required/unsupported | yes | yes | 2026-09-22 |
| 1 | [Lenient Death](https://modrinth.com/project/lenient-death) | cobbleverse★ | utility | unsupported/required | NO | yes | 2024-10-23 |
| 1 | [Let Me Despawn](https://modrinth.com/project/lmd) | fresh-smooth★ | optimization | unsupported/required | yes | yes | 2026-11-03 |
| 1 | [Light Overlay](https://modrinth.com/project/lightoverlay) | vanilla-perfec★ | utility | required/unsupported | NO | NO | 2026-11-08 |
| 1 | [Lighty](https://modrinth.com/project/lighty) | vanilla-perfec★ | utility | required/unsupported | beta | beta | 2026-09-16 |
| 1 | [Litematica](https://modrinth.com/project/litematica) | vanilla-perfec★ | utility | required/unsupported | NO | yes | 2026-09-27 |
| 1 | [Lodestone](https://modrinth.com/project/lodestonelib) | create_plus | library | required/required | yes | beta | 2026-01-12 |
| 1 | [Lootr](https://modrinth.com/project/lootr) | create_plus | utility | required/required | yes | yes | 2026-09-28 |
| 1 | [Lucky's Cozy Home: Refurnished](https://modrinth.com/project/cozy-home) | cobbleverse★ | decoration | required/required | NO | yes | 2025-11-29 |
| 1 | [LumyMon](https://modrinth.com/project/lumymon) | cobbleverse★ | adventure, game-mechanics, mobs | required/required | NO | beta | 2026-07-11 |
| 1 | [LumyREI](https://modrinth.com/project/lumyrei) | cobbleverse★ | utility | required/unsupported | NO | yes | 2026-04-02 |
| 1 | [Mace but 3D](https://modrinth.com/project/mace-but-3d) | vanilla-perfec★ | decoration, equipment, utility | required/unsupported | NO | yes | 2024-10-26 |
| 1 | [Main Menu Credits](https://modrinth.com/project/main-menu-credits) | fabulously-opt★ | library, utility | required/unsupported | NO | yes | 2026-06-17 |
| 1 | [Make Bubbles Pop](https://modrinth.com/project/make_bubbles_pop) | chocolatemodpa | adventure, decoration | required/unsupported | beta | yes | 2026-09-16 |
| 1 | [Map Atlases [Forge]](https://modrinth.com/project/map-atlases-forge) | create_plus |  | required/required | yes | NO | 2026-09-27 |
| 1 | [Miner's Delight](https://modrinth.com/project/miners-delight) | create_plus | decoration, food | required/required | yes | NO | 2026-05-27 |
| 1 | [MissingMons [cobblemon]](https://modrinth.com/project/missingmons-cobblemon) | cobbleverse★ | adventure, mobs | optional/required | yes | yes | 2026-07-27 |
| 1 | [MixinTrace Reborn](https://modrinth.com/project/mixintrace-reborn) | fabulously-opt★ | utility | optional/optional | yes | yes | 2026-04-21 |
| 1 | [Mo' Structures (NeoForge/Fabric)](https://modrinth.com/project/mo-structures) | chocolatemodpa | adventure, decoration, worldgen | unsupported/required | yes | yes | 2025-08-07 |
| 1 | [Moar Concrete](https://modrinth.com/project/moar-concrete) | cobbleverse★ | decoration | required/required | NO | yes | 2025-09-30 |
| 1 | [MobsBeGone](https://modrinth.com/project/mobsbegone) | cobbleverse★ | mobs, optimization, utility | unsupported/required | NO | yes | 2026-08-03 |
| 1 | [ModMenu Badges Lib](https://modrinth.com/project/modmenu-badges-lib) | chocolatemodpa | library, utility | required/unsupported | NO | yes | 2026-03-30 |
| 1 | [MonoLib](https://modrinth.com/project/monolib) | vanilla-perfec★ | library | required/required | yes | yes | 2026-10-26 |
| 1 | [More Chat History](https://modrinth.com/project/morechathistory) | fabulously-opt★ | social, utility | required/unsupported | NO | yes | 2026-03-24 |
| 1 | [More Sounds](https://modrinth.com/project/more-sounds) | create_plus | decoration, game-mechanics, utility | required/required | beta | NO | 2026-04-05 |
| 1 | [MoreCobblemonTweaks](https://modrinth.com/project/more-cobblemon-tweaks) | cobbleverse★ | management, utility | required/unsupported | yes | yes | 2026-10-19 |
| 1 | [MossyLib](https://modrinth.com/project/mossylib) | fresh-smooth★ | library | required/unsupported | yes | yes | 2026-11-20 |
| 1 | [MundialMons ReaniPack [CobbleMon]](https://modrinth.com/project/mundialmons) | cobbleverse★ | adventure, mobs | optional/required | NO | NO | 2025-11-12 |
| 1 | [My Nether's Delight](https://modrinth.com/project/my-nethers-delight) | create_plus | decoration, food | required/required | yes | NO | 2026-09-11 |
| 1 | [Naturally Trimmed](https://modrinth.com/project/naturally-trimmed) | vanilla-perfec★ | adventure, equipment, game-mechanics | unsupported/required | yes | yes | 2026-09-27 |
| 1 | [Navas ZA Megas](https://modrinth.com/project/navas-zamega) | cobbleverse★ | adventure | optional/required | yes | yes | 2026-10-13 |
| 1 | [Neo Bee Fix](https://modrinth.com/project/neo-bee-fix) | create_plus | utility | optional/optional | yes | yes | 2026-09-17 |
| 1 | [Neruina - Ticking Entity Fixer](https://modrinth.com/project/neruina) | cobbleverse★ | utility | optional/optional | yes | yes | 2026-10-17 |
| 1 | [No Chat Restrictions](https://modrinth.com/project/no-chat-restrictions) | cobbleverse★ | social, utility | required/unsupported | yes | yes | 2026-11-18 |
| 1 | [No Resource Pack Warnings](https://modrinth.com/project/no-resource-pack-warnings) | vanilla-perfec★ | utility | required/unsupported | NO | yes | 2026-03-24 |
| 1 | [Not Enough Crashes](https://modrinth.com/project/notenoughcrashes) | cobbleverse★ | utility | optional/optional | yes | yes | 2026-10-14 |
| 1 | [Not Enough Recipe Book [NERB]](https://modrinth.com/project/notenoughrecipebook) | create_plus | optimization, utility | required/required | yes | yes | 2026-11-12 |
| 1 | [Nuit](https://modrinth.com/project/nuit) | fabulously-opt★ | utility | required/unsupported | beta | beta | 2026-09-16 |
| 1 | [Nuit Interop](https://modrinth.com/project/nuit-interop) | fabulously-opt★ | utility | required/unsupported | yes | yes | 2026-09-16 |
| 1 | [Nvidium](https://modrinth.com/project/nvidium) | vanilla-perfec★ | optimization | required/unsupported | NO | beta | 2026-11-22 |
| 1 | [Only Bottle Caps](https://modrinth.com/project/only-bottle-caps) | cobbleverse★ | game-mechanics, optimization, utility | required/required | yes | yes | 2026-09-06 |
| 1 | [OS Cobblemon Library](https://modrinth.com/project/os-cobblemon-library) | cobbleverse★ | library, optimization, utility | required/required | yes | yes | 2026-11-21 |
| 1 | [OverlayLib](https://modrinth.com/project/overlaylib) | vanilla-perfec★ | library | required/unsupported | NO | NO | 2026-10-02 |
| 1 | [Packet Fixer](https://modrinth.com/project/packet-fixer) | cobbleverse★ | optimization, utility | optional/optional | yes | yes | 2026-09-20 |
| 1 | [Philips Ruins](https://modrinth.com/project/philips-ruins) | chocolatemodpa | adventure, cursed, worldgen | required/required | yes | yes | 2026-01-11 |
| 1 | [Pick Up Notifier](https://modrinth.com/project/pick-up-notifier) | vanilla-perfec★ | utility | required/optional | yes | yes | 2026-09-23 |
| 1 | [Pickup Notifications](https://modrinth.com/project/pickup-notifications) | vanilla-perfec★ | utility | required/required | NO | yes | 2026-09-20 |
| 1 | [Ping Wheel](https://modrinth.com/project/ping-wheel) | cobbleverse★ | social, utility | required/required | beta | yes | 2026-09-20 |
| 1 | [Planeta Cobblemon Pokémon Pack](https://modrinth.com/project/planeta-cobblemon-pokemon-pack) | cobbleverse★ | adventure, mobs | optional/required | NO | NO | 2025-05-05 |
| 1 | [Plants&Junk](https://modrinth.com/project/plantsjunk) | chocolatemodpa | adventure, mobs, worldgen | required/required | NO | yes | 2024-10-07 |
| 1 | [Player Animation Library](https://modrinth.com/project/player-animation-library) | fresh-smooth★ | library | required/optional | yes | yes | 2026-11-04 |
| 1 | [Pokeblocks](https://modrinth.com/project/pokeblocks) | cobbleverse★ | adventure, decoration | required/required | NO | yes | 2026-04-03 |
| 1 | [Pokemans Pack [Cobblemon]](https://modrinth.com/project/cobblemon-pokemans) | cobbleverse★ | adventure, game-mechanics, mobs | optional/required | NO | NO | 2025-07-24 |
| 1 | [PokéCenter PCs (Cobblemon Addon)](https://modrinth.com/project/pokecenter-pc-cobblemon) | cobbleverse★ | adventure, game-mechanics, utility | optional/required | NO | NO | 2026-09-06 |
| 1 | [Potion Stacks](https://modrinth.com/project/potion-stacks) | create_plus | equipment, utility | required/required | yes | NO | 2025-05-19 |
| 1 | [Pretty Rain](https://modrinth.com/project/pretty-rain) | fresh-smooth★ | game-mechanics | required/unsupported | yes | NO | 2025-06-20 |
| 1 | [Prickle](https://modrinth.com/project/prickle) | create_plus | library | required/required | yes | yes | 2026-09-24 |
| 1 | [Progress Peek](https://modrinth.com/project/progresspeek) | create_plus | utility | required/unsupported | yes | yes | 2026-11-07 |
| 1 | [Pufferfish's Attributes](https://modrinth.com/project/attributes) | chocolatemodpa | game-mechanics, library, utility | required/required | yes | yes | 2026-11-23 |
| 1 | [Pufferfish's Skills](https://modrinth.com/project/skills) | chocolatemodpa | adventure, game-mechanics, utility | required/required | beta | beta | 2026-10-08 |
| 1 | [Punchy!](https://modrinth.com/project/punchy-fpa) | fresh-smooth★ | decoration, equipment, game-mechanics | required/unsupported | yes | yes | 2026-11-12 |
| 1 | [Quark](https://modrinth.com/project/quark) | create_plus | game-mechanics, technology, utility | required/required | yes | NO | 2026-10-26 |
| 1 | [quick pack](https://modrinth.com/project/quick-pack) | create_plus | optimization | optional/optional | yes | yes | 2026-11-20 |
| 1 | [Radical Cobblemon Trainers](https://modrinth.com/project/rctmod) | cobbleverse★ | adventure, game-mechanics, mobs | required/required | beta | beta | 2026-09-22 |
| 1 | [Radical Cobblemon Trainers API](https://modrinth.com/project/rctapi) | cobbleverse★ | game-mechanics, management, utility | optional/optional | beta | beta | 2026-10-12 |
| 1 | [Raise Sound Limit Simplified](https://modrinth.com/project/rsls) | fresh-smooth★ | utility | required/unsupported | yes | yes | 2026-11-19 |
| 1 | [Reach Behind](https://modrinth.com/project/reach-behind) | vanilla-perfec★ | utility | optional/optional | yes | yes | 2026-09-23 |
| 1 | [Real Arrow Tip](https://modrinth.com/project/real-arrow-tip) | fresh-smooth★ | utility | required/unsupported | NO | yes | 2026-09-16 |
| 1 | [Rechiseled](https://modrinth.com/project/rechiseled) | cobbleverse★ | decoration | required/required | yes | yes | 2026-11-07 |
| 1 | [Reconnectible Chains](https://modrinth.com/project/reconnectible-chains) | create_plus | decoration | required/required | yes | yes | 2026-11-19 |
| 1 | [Reliable Advancements](https://modrinth.com/project/reliable-advancements) | create_plus | utility | required/optional | yes | yes | 2026-11-20 |
| 1 | [Reliable EMI (REMI)](https://modrinth.com/project/reliable-emi) | create_plus | utility | required/unsupported | yes | yes | 2026-11-20 |
| 1 | [Renice Shot](https://modrinth.com/project/renice-shot) | fabulously-opt★ | utility | required/unsupported | NO | NO | 2026-10-07 |
| 1 | [ReplayMod](https://modrinth.com/project/replaymod) | vanilla-perfec★ | utility | required/unsupported | NO | yes | 2026-10-18 |
| 1 | [Repurposed Structures - Fabric](https://modrinth.com/project/repurposed-structures-fabric) | cobbleverse★ | worldgen | unsupported/required | NO | yes | 2026-11-20 |
| 1 | [Resource Pack Overrides](https://modrinth.com/project/resource-pack-overrides) | cobbleverse★ | library, utility | required/unsupported | yes | yes | 2026-09-22 |
| 1 | [Resourceful Config](https://modrinth.com/project/resourceful-config) | create_plus | library | optional/optional | yes | yes | 2026-10-08 |
| 1 | [Resourceful Lib](https://modrinth.com/project/resourceful-lib) | cobbleverse★ | library | required/required | yes | yes | 2026-10-29 |
| 1 | [Resourcify](https://modrinth.com/project/resourcify) | create_plus | management, utility | required/unsupported | yes | yes | 2026-10-24 |
| 1 | [RightClickHarvest](https://modrinth.com/project/rightclickharvest) | vanilla-perfec★ | food, game-mechanics, utility | unsupported/required | yes | yes | 2026-11-22 |
| 1 | [Ripple](https://modrinth.com/project/ripple) | fresh-smooth★ |  | required/unsupported | NO | yes | 2026-10-03 |
| 1 | [Ritchie's Projectile Library](https://modrinth.com/project/rpl) | create_plus | library | required/required | yes | NO | 2026-02-07 |
| 1 | [Roughly Enough Items (REI)](https://modrinth.com/project/rei) | cobbleverse★ |  | optional/optional | beta | yes | 2026-10-07 |
| 1 | [Sable](https://modrinth.com/project/sable) | create_plus | library | required/required | yes | yes | 2026-10-03 |
| 1 | [Sable Beyond](https://modrinth.com/project/sable_beyond) | create_plus | game-mechanics, technology, utility | required/required | beta | beta | 2026-07-03 |
| 1 | [Sable: Physics Compat](https://modrinth.com/project/sablecompat) | create_plus | utility | unsupported/required | yes | NO | 2026-04-24 |
| 1 | [Scholar](https://modrinth.com/project/scholar) | create_plus | utility | required/required | yes | yes | 2026-11-22 |
| 1 | [Screenshot Gallery](https://modrinth.com/project/screenshot-gallery) | vanilla-perfec★ | management, utility | required/unsupported | yes | yes | 2026-09-20 |
| 1 | [Scribble](https://modrinth.com/project/scribble) | vanilla-perfec★ | social, utility | required/unsupported | yes | yes | 2026-10-09 |
| 1 | [Seamless Sleep](https://modrinth.com/project/seamless-sleep) | create_plus | game-mechanics, social, utility | required/required | yes | yes | 2026-09-11 |
| 1 | [Serious Player Animations](https://modrinth.com/project/serious-player-animations) | fresh-smooth★ | decoration, game-mechanics, mobs | required/unsupported | NO | beta | 2024-10-20 |
| 1 | [ServerCore](https://modrinth.com/project/servercore) | fresh-smooth★ | optimization, utility | unsupported/required | yes | yes | 2026-11-19 |
| 1 | [Shoulder Surfing Reloaded](https://modrinth.com/project/shoulder-surfing-reloaded) | fresh-smooth★ | adventure, utility | required/unsupported | yes | yes | 2026-11-10 |
| 1 | [Simple Menu](https://modrinth.com/project/simple-menu) | vanilla-perfec★ | decoration, management, utility | required/unsupported | yes | yes | 2026-10-28 |
| 1 | [Simple Netherite Horse Armor](https://modrinth.com/project/simple-netherite-horse-armor) | create_plus | adventure, equipment, mobs | required/required | yes | yes | 2025-09-30 |
| 1 | [Simple Voice Chat](https://modrinth.com/project/simple-voice-chat) | create_plus | adventure, social, utility | optional/optional | beta | beta | 2026-11-17 |
| 1 | [Sitting+](https://modrinth.com/project/sitting-plus) | fresh-smooth★ | adventure, social | required/required | NO | yes | 2025-05-23 |
| 1 | [Skin Shuffle](https://modrinth.com/project/skinshuffle) | vanilla-perfec★ | social, utility | required/optional | NO | yes | 2026-09-15 |
| 1 | [Smart Block Placement](https://modrinth.com/project/smartblockplacement) | create_plus | utility | required/unsupported | yes | yes | 2026-11-23 |
| 1 | [Smarter Farmers (farmers replant)](https://modrinth.com/project/smarter-farmers-farmers-replant) | create_plus | food | unsupported/required | yes | yes | 2025-10-18 |
| 1 | [Smooth Camera](https://modrinth.com/project/smoothcamera) | fresh-smooth★ | utility | required/unsupported | NO | yes | 2026-10-26 |
| 1 | [Smooth Scrolling](https://modrinth.com/project/smooth-scroll) | fresh-smooth★ | cursed, decoration, social | required/unsupported | NO | yes | 2026-10-17 |
| 1 | [Sodium Dynamic Lights](https://modrinth.com/project/sodium-dynamic-lights) | fresh-smooth★ | decoration, optimization | required/unsupported | yes | yes | 2025-04-10 |
| 1 | [Soft Imprints](https://modrinth.com/project/snow-imprints) | fresh-smooth★ | decoration, utility | required/unsupported | yes | yes | 2026-09-16 |
| 1 | [Sophisticated Backpacks](https://modrinth.com/project/sophisticated-backpacks) | create_plus | storage | required/required | yes | NO | 2026-11-22 |
| 1 | [Sophisticated Backpacks (Unoffical Fabric port)](https://modrinth.com/project/sophisticated-backpacks-unoffical-fabric-port) | cobbleverse★ | equipment, storage | required/required | NO | yes | 2025-10-25 |
| 1 | [Sophisticated Core](https://modrinth.com/project/sophisticated-core) | create_plus | library, storage | required/required | yes | NO | 2026-11-22 |
| 1 | [Sophisticated Core (Unofficial Fabric port)](https://modrinth.com/project/sophisticated-core-unofficial-fabric-port) | cobbleverse★ | library | required/required | NO | yes | 2025-12-17 |
| 1 | [Sophisticated Storage (Unofficial Fabric port)](https://modrinth.com/project/sophisticated-storage-unofficial-fabric-port) | cobbleverse★ | storage | required/required | NO | yes | 2026-05-03 |
| 1 | [Sound Culling](https://modrinth.com/project/sound-culling) | fresh-smooth★ | optimization, utility | required/unsupported | yes | yes | 2026-11-05 |
| 1 | [Sounds Be Gone!](https://modrinth.com/project/soundsbegone) | cobbleverse★ | game-mechanics, management, utility | required/unsupported | yes | yes | 2026-09-19 |
| 1 | [Spawn Animations](https://modrinth.com/project/spawn-animations) | chocolatemodpa | adventure, game-mechanics, mobs | optional/required | Connector | yes | 2026-09-29 |
| 1 | [Spawn Animations Compats](https://modrinth.com/project/spawn-animations-compats) | chocolatemodpa | game-mechanics, mobs, utility | optional/required | yes | yes | 2026-10-03 |
| 1 | [StackDeobfuscator](https://modrinth.com/project/stackdeobf) | cobbleverse★ | utility | optional/optional | NO | yes | 2024-07-07 |
| 1 | [Status Effect Bars](https://modrinth.com/project/status-effect-bars) | vanilla-perfec★ | decoration, utility | required/unsupported | NO | yes | 2026-06-18 |
| 1 | [Status Effect Bars Reforged](https://modrinth.com/project/status-effect-bars-reforged) | create_plus | utility | required/unsupported | yes | NO | 2026-09-04 |
| 1 | [Steam 'n' Rails Neoforge](https://modrinth.com/project/create-steam-n-rails-1.21.1) | create_plus | decoration, technology, transportation | required/required | beta | NO | 2026-07-27 |
| 1 | [Structory](https://modrinth.com/project/structory) | chocolatemodpa | adventure, decoration, worldgen | optional/required | yes | yes | 2026-09-24 |
| 1 | [Structure Layout Optimizer](https://modrinth.com/project/structure-layout-optimizer) | create_plus | optimization | unsupported/required | yes | yes | 2026-11-14 |
| 1 | [Structurify - Structure Control](https://modrinth.com/project/structurify) | chocolatemodpa | management, utility, worldgen | required/required | yes | yes | 2026-10-12 |
| 1 | [SuperMartijn642's Config Lib](https://modrinth.com/project/supermartijn642s-config-lib) | cobbleverse★ | library | optional/optional | yes | yes | 2026-09-29 |
| 1 | [SuperMartijn642's Core Lib](https://modrinth.com/project/supermartijn642s-core-lib) | cobbleverse★ | library | required/required | yes | yes | 2026-11-18 |
| 1 | [SWAY API](https://modrinth.com/project/sway) | fresh-smooth★ | adventure, cursed | required/unsupported | yes | yes | 2026-09-21 |
| 1 | [Swinging Lanterns](https://modrinth.com/project/swinging-lanterns) | fresh-smooth★ | decoration | required/unsupported | yes | yes | 2026-11-22 |
| 1 | [Take a Seat!](https://modrinth.com/project/tas) | fresh-smooth★ | decoration, social | required/optional | yes | NO | 2026-10-16 |
| 1 | [TCDCommons API](https://modrinth.com/project/tcdcommons) | vanilla-perfec★ | utility | optional/optional | yes | yes | 2026-11-21 |
| 1 | [Terralith](https://modrinth.com/project/terralith) | cobbleverse★ | worldgen | optional/required | yes | yes | 2026-09-27 |
| 1 | [Text Formatting Everywhere](https://modrinth.com/project/text-formatting-everywhere) | vanilla-perfec★ | utility | optional/optional | yes | yes | 2025-10-07 |
| 1 | [ThreadTweak](https://modrinth.com/project/threadtweak) | vanilla-perfec★ | optimization, utility | optional/optional | NO | yes | 2026-02-20 |
| 1 | [Tightfire](https://modrinth.com/project/tightfire) | fresh-smooth★ | decoration | required/unsupported | NO | yes | 2026-10-05 |
| 1 | [Tiny Item Animations](https://modrinth.com/project/tiny-item-animations) | vanilla-perfec★ | decoration, management, utility | required/unsupported | yes | yes | 2025-08-09 |
| 1 | [Tiny Skeletons](https://modrinth.com/project/tiny-skeletons) | chocolatemodpa | adventure | required/required | yes | yes | 2026-09-24 |
| 1 | [TLib](https://modrinth.com/project/tlib) | fresh-smooth★ | library | optional/optional | yes | yes | 2026-09-24 |
| 1 | [TMCraft](https://modrinth.com/project/tmcraft) | cobbleverse★ | adventure | required/required | NO | yes | 2026-10-31 |
| 1 | [Toggle Item Frames](https://modrinth.com/project/toggle-item-frames) | vanilla-perfec★ | decoration, game-mechanics, utility | optional/optional | NO | yes | 2025-10-08 |
| 1 | [Tom's Simple Storage Mod](https://modrinth.com/project/toms-storage) | cobbleverse★ | storage | required/required | yes | yes | 2026-10-15 |
| 1 | [Toni's Immersive Lanterns](https://modrinth.com/project/immersive-lanterns) | fresh-smooth★ | decoration, equipment, game-mechanics | required/required | yes | yes | 2025-01-04 |
| 1 | [Toolbar Sounds](https://modrinth.com/project/toolbar-sounds) | fresh-smooth★ | equipment, game-mechanics, utility | optional/required | yes | yes | 2026-10-22 |
| 1 | [TooltipRareness](https://modrinth.com/project/tooltiprareness) | chocolatemodpa | game-mechanics | required/unsupported | NO | yes | 2026-01-04 |
| 1 | [TooManyRecipeViewers](https://modrinth.com/project/tmrv) | create_plus | optimization, utility | required/unsupported | yes | NO | 2026-06-28 |
| 1 | [Towns and Towers](https://modrinth.com/project/towns-and-towers) | chocolatemodpa | adventure, worldgen | optional/required | yes | yes | 2026-10-27 |
| 1 | [TrashSlot](https://modrinth.com/project/trashslot) | create_plus | game-mechanics, management, utility | required/required | yes | yes | 2026-11-02 |
| 1 | [Traveler's Titles](https://modrinth.com/project/travelers-titles) | chocolatemodpa | adventure, decoration, utility | required/unsupported | yes | yes | 2026-06-24 |
| 1 | [Trek](https://modrinth.com/project/trek) | chocolatemodpa | adventure, worldgen | optional/required | beta | beta | 2026-10-24 |
| 1 | [Trinkets](https://modrinth.com/project/trinkets) | cobbleverse★ | equipment, library, utility | required/required | NO | yes | 2024-07-15 |
| 1 | [ukulib](https://modrinth.com/project/ukulib) | vanilla-perfec★ | library, utility | required/unsupported | NO | yes | 2026-10-30 |
| 1 | [Untitled Duck Mod](https://modrinth.com/project/untitled-duck-mod) | chocolatemodpa | worldgen | required/required | yes | yes | 2026-11-14 |
| 1 | [Updating World Icon](https://modrinth.com/project/updating-world-icon) | create_plus | utility | required/required | yes | yes | 2026-03-25 |
| 1 | [Vanilla Backport](https://modrinth.com/project/vanillabackport) | cobbleverse★ | adventure, mobs, worldgen | required/required | yes | yes | 2026-10-25 |
| 1 | [Vehicle Upgrade](https://modrinth.com/project/vehicle-upgrade) | vanilla-perfec★ | mobs, transportation, utility | required/required | yes | yes | 2026-09-29 |
| 1 | [VillagerConfig](https://modrinth.com/project/villagerconfig) | cobbleverse★ | library, management, utility | unsupported/required | yes | yes | 2026-09-23 |
| 1 | [Villages&Pillages](https://modrinth.com/project/villages-and-pillages) | chocolatemodpa | adventure, decoration, worldgen | unsupported/required | yes | yes | 2026-10-01 |
| 1 | [Visual Workbench](https://modrinth.com/project/visual-workbench) | chocolatemodpa | utility | required/required | yes | yes | 2026-09-23 |
| 1 | [voxy](https://modrinth.com/project/voxy) | chocolatemodpa | utility | required/unsupported | NO | NO | 2026-10-19 |
| 1 | [Voxygen](https://modrinth.com/project/voxy-worldgen) | chocolatemodpa | management, optimization, worldgen | required/required | beta | NO | 2026-10-24 |
| 1 | [Wakes Reforged](https://modrinth.com/project/wakes-reforged) | fresh-smooth★ |  | required/required | yes | NO | 2026-09-22 |
| 1 | [Waystones](https://modrinth.com/project/waystones) | cobbleverse★ | adventure, magic, transportation | required/required | yes | yes | 2026-11-15 |
| 1 | [William Wythers' Overhauled Overworld](https://modrinth.com/project/wwoo) | chocolatemodpa | worldgen | optional/required | yes | yes | 2026-09-16 |
| 1 | [Windy](https://modrinth.com/project/windy) | fresh-smooth★ | decoration | required/unsupported | yes | yes | 2026-04-07 |
| 1 | [Wooden Armor (+ Stone Armor)](https://modrinth.com/project/woodenarmor) | chocolatemodpa | equipment | required/required | NO | NO | 2024-06-28 |
| 1 | [World Play Time](https://modrinth.com/project/world-play-time) | vanilla-perfec★ | decoration, management, utility | required/unsupported | NO | yes | 2026-03-27 |
| 1 | [World Play Time Reborn](https://modrinth.com/project/world-play-time-reborn) | vanilla-perfec★ | decoration, management, utility | required/unsupported | NO | NO | 2026-09-16 |
| 1 | [Yeetus Experimentus](https://modrinth.com/project/yeetus-experimentus) | create_plus | utility, worldgen | required/unsupported | yes | yes | 2026-09-19 |
| 1 | [Your Options Shall Be Respected (YOSBR)](https://modrinth.com/project/yosbr) | fabulously-opt★ | utility | required/unsupported | NO | yes | 2023-06-12 |
| 1 | [YUNG's Better Desert Temples](https://modrinth.com/project/yungs-better-desert-temples) | create_plus | adventure, decoration, worldgen | unsupported/required | yes | yes | 2026-09-10 |
| 1 | [YUNG's Better Dungeons](https://modrinth.com/project/yungs-better-dungeons) | create_plus | adventure, decoration, worldgen | unsupported/required | yes | yes | 2026-09-10 |
| 1 | [YUNG's Better Nether Fortresses](https://modrinth.com/project/yungs-better-nether-fortresses) | create_plus | adventure, decoration, worldgen | unsupported/required | yes | yes | 2026-09-10 |
| 1 | [YUNG's Better Ocean Monuments](https://modrinth.com/project/yungs-better-ocean-monuments) | create_plus | adventure, decoration, worldgen | unsupported/required | yes | yes | 2026-09-10 |
| 1 | [YUNG's Better Strongholds](https://modrinth.com/project/yungs-better-strongholds) | create_plus | adventure, decoration, worldgen | unsupported/required | yes | yes | 2026-09-10 |
| 1 | [YUNG's Extras](https://modrinth.com/project/yungs-extras) | create_plus | adventure, decoration, worldgen | unsupported/required | yes | yes | 2026-06-24 |
| 1 | [ZConfig](https://modrinth.com/project/zconfig) | fresh-smooth★ | library | optional/optional | NO | yes | 2026-08-03 |
| 1 | [Zeta](https://modrinth.com/project/zeta) | create_plus | library | required/required | yes | NO | 2026-04-24 |
| 1 | [Zume](https://modrinth.com/project/zume) | create_plus | utility | required/unsupported | yes | yes | 2026-04-25 |

## resourcepacks (123)

| # | Project | Used by | Categories | Client/Server | neoforge 1.21.1 | fabric 1.21.1 | Updated |
|---|---|---|---|---|---|---|---|
| 5 | [Fresh Animations](https://modrinth.com/project/fresh-animations) | cobbleverse★, fresh-smooth★, vanilla-perfec★, create_plus, chocolatemodpa | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-11-01 |
| 2 | [(Bee's) Fancy Crops](https://modrinth.com/project/fancy-crops) | fresh-smooth★, vanilla-perfec★ | 16x, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-11-08 |
| 2 | [AL's Armor Stands Revamped](https://modrinth.com/project/als-armor-stands-revamped) | fresh-smooth★, vanilla-perfec★ | 16x, entities, items | required/unsupported | n/a | n/a | 2025-12-24 |
| 2 | [AL's Creepers Revamped](https://modrinth.com/project/als-creepers-revamped) | fresh-smooth★, vanilla-perfec★ | 16x, entities, simplistic | required/unsupported | n/a | n/a | 2026-02-08 |
| 2 | [Better Lanterns](https://modrinth.com/project/better-lanterns) | fresh-smooth★, chocolatemodpa | 16x, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-09-18 |
| 2 | [Even Better Enchants](https://modrinth.com/project/even-better-enchants) | vanilla-perfec★, chocolatemodpa | items, utility, vanilla-like | required/unsupported | n/a | n/a | 2025-12-21 |
| 2 | [Fresh Animations: Details](https://modrinth.com/project/fresh-animations-details) | fresh-smooth★, chocolatemodpa | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-31 |
| 2 | [Fresh Animations: Objects](https://modrinth.com/project/fresh-animations-objects) | fresh-smooth★, create_plus | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-06-23 |
| 2 | [Fresh Animations: Player Extension](https://modrinth.com/project/fa-player-extension) | fresh-smooth★, create_plus | models, realistic, tweaks | required/unsupported | n/a | n/a | 2026-06-14 |
| 2 | [Fresh Flower Pots](https://modrinth.com/project/fresh-flower-pots) | vanilla-perfec★, chocolatemodpa | decoration, models, vanilla-like | required/unsupported | n/a | n/a | 2026-09-19 |
| 2 | [Fresh Food](https://modrinth.com/project/fresh-food) | fresh-smooth★, chocolatemodpa | items, models, vanilla-like | required/unsupported | n/a | n/a | 2026-10-24 |
| 2 | [Fresh Skeleton Physics](https://modrinth.com/project/fresh-skeleton-physics) | fresh-smooth★, vanilla-perfec★ | entities, models, tweaks | required/unsupported | n/a | n/a | 2026-09-26 |
| 2 | [Theone's Eating Animation Pack](https://modrinth.com/project/theones-eating-animation-pack) | vanilla-perfec★, chocolatemodpa | 16x, items, tweaks | required/unsupported | n/a | n/a | 2026-09-25 |
| 2 | [Traben's 3D armor models](https://modrinth.com/project/trabens-3d-armor-models) | fresh-smooth★, chocolatemodpa | entities, models, vanilla-like | required/unsupported | n/a | n/a | 2024-07-05 |
| 2 | [Visual Effects+](https://modrinth.com/project/visual-effects-plus) | fresh-smooth★, create_plus | core-shaders, environment, realistic | required/unsupported | n/a | n/a | 2026-10-31 |
| 1 | [(Bee's) Blockier Goat Horn](https://modrinth.com/project/blockier-goat-horn) | fresh-smooth★ | 16x, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-10-11 |
| 1 | [1.15 Panorama with Shaders](https://modrinth.com/project/1.15-panorama-with-shaders) | chocolatemodpa | gui, realistic, tweaks | required/unsupported | n/a | n/a | 2025-12-23 |
| 1 | [3D Harnesses x Fresh Animations](https://modrinth.com/project/3d-harnesses-x-fresh-animations) | fresh-smooth★ | equipment, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-11-03 |
| 1 | [Actually 3D Stuff](https://modrinth.com/project/actually-3d-stuff) | fresh-smooth★ | 16x, models, vanilla-like | required/unsupported | n/a | n/a | 2026-10-07 |
| 1 | [AL's 3D Potions](https://modrinth.com/project/als-3d-potions) | chocolatemodpa | models, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-11-22 |
| 1 | [AL's Dungeons Boss Bars](https://modrinth.com/project/als-dungeons-boss-bars) | vanilla-perfec★ | combat, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-03-16 |
| 1 | [AL's Enderman Revamped](https://modrinth.com/project/als-enderman-revamped) | vanilla-perfec★ | models, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-05-17 |
| 1 | [AL's Piglins Revamped x Fresh Animations](https://modrinth.com/project/als-piglins-revamped-x-fresh-animations) | fresh-smooth★ | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-01-11 |
| 1 | [AL's Scorpions & Crabs](https://modrinth.com/project/als-scorpions-crabs) | vanilla-perfec★ | entities, models, vanilla-like | required/unsupported | n/a | n/a | 2026-11-12 |
| 1 | [AL's Zombies Revamped x Fresh Animations](https://modrinth.com/project/als-zombies-revamped-x-fresh-animations) | fresh-smooth★ | 16x, entities, vanilla-like | required/unsupported | n/a | n/a | 2025-11-22 |
| 1 | [Animated Items](https://modrinth.com/project/animated-items) | chocolatemodpa | decoration, items, vanilla-like | required/unsupported | n/a | n/a | 2026-09-20 |
| 1 | [Armored Legacy](https://modrinth.com/project/armored-legacy) | fresh-smooth★ | equipment, models, vanilla-like | required/unsupported | n/a | n/a | 2026-10-23 |
| 1 | [Armory Conglomery](https://modrinth.com/project/armory-conglomery) | fresh-smooth★ | entities, models, vanilla-like | required/unsupported | n/a | n/a | 2025-12-11 |
| 1 | [Ben's Bundles](https://modrinth.com/project/bens-bundles) | vanilla-perfec★ | gui, items, vanilla-like | required/unsupported | n/a | n/a | 2026-01-09 |
| 1 | [Better Bows](https://modrinth.com/project/better-bows) | fresh-smooth★ | models, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-09-17 |
| 1 | [Boss Refreshed](https://modrinth.com/project/boss-refreshed) | fresh-smooth★ | combat, entities, themed | required/unsupported | n/a | n/a | 2025-05-30 |
| 1 | [Bray & Cyber's Better, Fresher 3D Books](https://modrinth.com/project/bray-cyber-3d-enchanted-books) | fresh-smooth★ | 16x, items, vanilla-like | required/unsupported | n/a | n/a | 2026-05-11 |
| 1 | [Bray's Better Bow & Arrows](https://modrinth.com/project/brays-better-3d-bow) | fresh-smooth★ | models, utility, vanilla-like | required/unsupported | n/a | n/a | 2026-10-19 |
| 1 | [Brush & Juice](https://modrinth.com/project/brush-and-juice) | fresh-smooth★ | blocks, items, vanilla-like | required/unsupported | n/a | n/a | 2026-11-04 |
| 1 | [C418 Songs Only](https://modrinth.com/project/c418-songs-only) | vanilla-perfec★ | audio, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-09-16 |
| 1 | [Canon PC Wallpapers [Cobblemon]](https://modrinth.com/project/canon-pc-wallpapers) | cobbleverse★ | decoration, gui, modded | required/unsupported | n/a | n/a | 2025-11-22 |
| 1 | [Chat Reporting Helper](https://modrinth.com/project/chat-reporting-helper) | fabulously-opt★ | locale, realistic, simplistic | required/unsupported | n/a | n/a | 2026-11-21 |
| 1 | [Clearer Slot Highlight](https://modrinth.com/project/clearer-slot-highlight) | vanilla-perfec★ | gui, utility, vanilla-like | required/unsupported | n/a | n/a | 2024-09-14 |
| 1 | [Cobblemon 3D Poke Rods](https://modrinth.com/project/cobblemon-3d-poke-rods) | cobbleverse★ | 32x, modded, themed | required/unsupported | n/a | n/a | 2025-01-03 |
| 1 | [Cobblemon Classic Grass Pack](https://modrinth.com/project/cobblemon-classic-grass-pack) | cobbleverse★ | 16x, blocks, modded | required/unsupported | n/a | n/a | 2024-12-28 |
| 1 | [Cobblemon Emissive Ores](https://modrinth.com/project/cobblemon-emissive-ores) | cobbleverse★ |  | required/unsupported | n/a | n/a | 2025-11-17 |
| 1 | [Cobblemon Interface](https://modrinth.com/project/cobblemon-interface) | cobbleverse★ | audio, gui, modded | required/unsupported | n/a | n/a | 2025-11-14 |
| 1 | [Cobblemon Interface: Modded](https://modrinth.com/project/cobblemon-interface-modded) | cobbleverse★ | gui, modded | required/unsupported | n/a | n/a | 2025-10-02 |
| 1 | [Comforts Modernized](https://modrinth.com/project/comforts-modernized) | cobbleverse★ | 16x, modded, vanilla-like | required/unsupported | n/a | n/a | 2024-11-05 |
| 1 | [Connected World 16x](https://modrinth.com/project/connected-world-16x) | chocolatemodpa | 16x, decoration, vanilla-like | required/unsupported | n/a | n/a | 2023-12-12 |
| 1 | [Dani's Oxidizing Copper Tools](https://modrinth.com/project/oct) | vanilla-perfec★ | equipment, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-12-07 |
| 1 | [Detailed Animations](https://modrinth.com/project/detailed-animations) | chocolatemodpa | entities, themed, tweaks | required/unsupported | n/a | n/a | 2026-05-26 |
| 1 | [Dimanic Beds](https://modrinth.com/project/dimanic-beds) | fresh-smooth★ | blocks, decoration, vanilla-like | required/unsupported | n/a | n/a | 2026-07-25 |
| 1 | [Door Tweaks](https://modrinth.com/project/door-tweaks) | chocolatemodpa | decoration, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-02-22 |
| 1 | [Drodi's Blazes](https://modrinth.com/project/drodis-blazes) | vanilla-perfec★ | 16x, entities, vanilla-like | required/unsupported | n/a | n/a | 2025-08-02 |
| 1 | [Drodi's Illagers](https://modrinth.com/project/drodis-illagers) | vanilla-perfec★ | combat, entities, vanilla-like | required/unsupported | n/a | n/a | 2025-11-15 |
| 1 | [Drodi's Illagers x Fresh Animation](https://modrinth.com/project/drodis-illagers-fresh-animation) | fresh-smooth★ | 16x, simplistic, vanilla-like | required/unsupported | n/a | n/a | 2025-11-15 |
| 1 | [E19 - Cobblemon Minimap Icons](https://modrinth.com/project/e19_cobblemon_minimap_icons) | cobbleverse★ | entities, gui, modded | required/unsupported | n/a | n/a | 2026-11-21 |
| 1 | [Eggs N Eyes](https://modrinth.com/project/eggs-n-eyes) | vanilla-perfec★ | cursed, items, tweaks | required/unsupported | n/a | n/a | 2026-09-26 |
| 1 | [Elytra Contrails Resource Pack](https://modrinth.com/project/elytra-contrails) | fresh-smooth★ | models, simplistic, tweaks | required/unsupported | n/a | n/a | 2025-11-29 |
| 1 | [Embrace Pixels](https://modrinth.com/project/embrace-pixels) | chocolatemodpa | 16x, realistic, vanilla-like | required/unsupported | n/a | n/a | 2023-07-29 |
| 1 | [Enchant Icons](https://modrinth.com/project/enchant-icons-countxd) | vanilla-perfec★ | items, tweaks, utility | required/unsupported | n/a | n/a | 2026-08-11 |
| 1 | [Enchanted Books: Re-covered](https://modrinth.com/project/enchanted-books-re-covered) | vanilla-perfec★ | 16x, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-08-30 |
| 1 | [Enchantment Outlines](https://modrinth.com/project/glowing-glints) | vanilla-perfec★ | equipment, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-29 |
| 1 | [Enhanced Flower Pots](https://modrinth.com/project/enhanced-flower-pots) | fresh-smooth★ | realistic, simplistic, vanilla-like | required/unsupported | n/a | n/a | 2026-04-06 |
| 1 | [Enhanced Shulkers x Fresh Animations](https://modrinth.com/project/enhanced-shulkers-x-fresh-animations) | fresh-smooth★ | decoration, entities, vanilla-like | required/unsupported | n/a | n/a | 2025-12-29 |
| 1 | [Fast Better Grass](https://modrinth.com/project/fast-better-grass) | chocolatemodpa | decoration, models, tweaks | required/unsupported | n/a | n/a | 2026-09-15 |
| 1 | [Fox Refreshed:FA](https://modrinth.com/project/fox-refreshedfa) | fresh-smooth★ | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2024-12-22 |
| 1 | [Fresh Animations: Creepers](https://modrinth.com/project/fresh-animations-creepers) | fresh-smooth★ | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-31 |
| 1 | [Fresh Animations: Emissive](https://modrinth.com/project/fresh-animations-emissive) | fresh-smooth★ | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-31 |
| 1 | [Fresh Animations: Extensions](https://modrinth.com/project/fresh-animations-extensions) | fresh-smooth★ | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-31 |
| 1 | [Fresh Animations: Player Extension + Just Expressions](https://modrinth.com/project/fa-player-extension-plusjust-expressions) | fresh-smooth★ | models, realistic, tweaks | required/unsupported | n/a | n/a | 2026-04-10 |
| 1 | [Fresh Animations: Quivers](https://modrinth.com/project/fresh-animations-quivers) | create_plus | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-31 |
| 1 | [Fresh Animations: Spiders](https://modrinth.com/project/fresh-animations-spiders) | fresh-smooth★ | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-31 |
| 1 | [Fresh Buckets](https://modrinth.com/project/fresh-buckets) | vanilla-perfec★ | 16x, items, models | required/unsupported | n/a | n/a | 2026-10-25 |
| 1 | [Fresh Flower Pots: Rotated](https://modrinth.com/project/fresh-flower-pots-rotated) | vanilla-perfec★ | decoration, models, vanilla-like | required/unsupported | n/a | n/a | 2026-09-19 |
| 1 | [Fresh Flowers and Plants](https://modrinth.com/project/fresh-flowers-and-plants) | fresh-smooth★ | items, models, vanilla-like | required/unsupported | n/a | n/a | 2026-10-26 |
| 1 | [Fresh Moves](https://modrinth.com/project/tras-fresh-player) | cobbleverse★ | 16x, equipment, modded | required/unsupported | n/a | n/a | 2025-01-20 |
| 1 | [Fresh Music Discs](https://modrinth.com/project/fresh-music-discs) | fresh-smooth★ | gui, items, models | required/unsupported | n/a | n/a | 2026-10-26 |
| 1 | [Fresh Seeds](https://modrinth.com/project/fresh-seeds) | fresh-smooth★ | gui, items, vanilla-like | required/unsupported | n/a | n/a | 2026-11-01 |
| 1 | [Fresh Weapons & Tools](https://modrinth.com/project/fresh-weapons-and-tools) | fresh-smooth★ | combat, equipment, vanilla-like | required/unsupported | n/a | n/a | 2026-09-19 |
| 1 | [Fresh XP Orbs](https://modrinth.com/project/fresh-xp-orbs) | fresh-smooth★ | 512x+, entities, vanilla-like | required/unsupported | n/a | n/a | 2026-07-28 |
| 1 | [Fully Hisuian Starters (Cobblemon)](https://modrinth.com/project/fully-hisuian-starters) | cobbleverse★ | entities, modded | required/unsupported | n/a | n/a | 2026-10-23 |
| 1 | [Fyoncle's 3D Trims](https://modrinth.com/project/fyoncles-3d-trims) | fresh-smooth★ | core-shaders, items, modded | required/unsupported | n/a | n/a | 2026-10-11 |
| 1 | [Gentler Weather Sounds](https://modrinth.com/project/gentler-weather-sounds) | fresh-smooth★ | audio, tweaks | required/unsupported | n/a | n/a | 2026-09-14 |
| 1 | [Glowing 3D Totem](https://modrinth.com/project/glowing-3d-totem) | fresh-smooth★ | 16x, core-shaders, items | required/unsupported | n/a | n/a | 2026-09-24 |
| 1 | [Glowy Nether Portals](https://modrinth.com/project/glowy-nether-portals) | fresh-smooth★ | simplistic, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-09-06 |
| 1 | [Golems Refreshed + Fresh Animations](https://modrinth.com/project/golems-refreshed-plus-fresh-animations) | fresh-smooth★ | entities, models, themed | required/unsupported | n/a | n/a | 2025-07-04 |
| 1 | [Horse Armor & Stuff x Fresh Animations](https://modrinth.com/project/horse-armor-stuff-x-fresh-animations) | fresh-smooth★ | entities, models, vanilla-like | required/unsupported | n/a | n/a | 2026-11-12 |
| 1 | [Icon Fresh](https://modrinth.com/project/icon-fresh) | cobbleverse★ | entities, modded | required/unsupported | n/a | n/a | 2026-09-27 |
| 1 | [Icons](https://modrinth.com/project/icons) | fresh-smooth★ | gui, utility, vanilla-like | required/unsupported | n/a | n/a | 2026-09-17 |
| 1 | [Just 3D Armors HMI](https://modrinth.com/project/just-3d-armors) | fresh-smooth★ | combat, models, utility | required/unsupported | n/a | n/a | 2026-03-17 |
| 1 | [Just 3D Potions (Punchy!)](https://modrinth.com/project/just-3d-potions) | fresh-smooth★ | items, models, vanilla-like | required/unsupported | n/a | n/a | 2026-10-29 |
| 1 | [Leggings Fix](https://modrinth.com/project/leggings-fix) | vanilla-perfec★ | 16x, models, utility | required/unsupported | n/a | n/a | 2026-01-20 |
| 1 | [Low Fire](https://modrinth.com/project/low-fire-pack) | cobbleverse★ | tweaks, utility, vanilla-like | required/unsupported | n/a | n/a | 2026-06-17 |
| 1 | [Mace Fusion](https://modrinth.com/project/mace-fusion) | fresh-smooth★ | combat, models, vanilla-like | required/unsupported | n/a | n/a | 2026-09-22 |
| 1 | [MB-3D Items Pack](https://modrinth.com/project/mb3d-items-pack) | fresh-smooth★ | items, models, vanilla-like | required/unsupported | n/a | n/a | 2026-09-15 |
| 1 | [Mob Crates](https://modrinth.com/project/mob-crates) | vanilla-perfec★ | 16x, items, vanilla-like | required/unsupported | n/a | n/a | 2026-10-02 |
| 1 | [Motschen's Better Leaves](https://modrinth.com/project/better-leaves) | cobbleverse★ | models, realistic, vanilla-like | required/unsupported | n/a | n/a | 2026-09-14 |
| 1 | [Original Pokemon Battle Music](https://modrinth.com/project/cobblemon-original-pokemon-battle-music) | cobbleverse★ | audio | required/unsupported | n/a | n/a | 2023-11-05 |
| 1 | [Os' Colorful Grasses](https://modrinth.com/project/os-colorful-grasses) | chocolatemodpa | decoration, environment, vanilla-like | required/unsupported | n/a | n/a | 2026-09-21 |
| 1 | [Poké Discs](https://modrinth.com/project/pokediscs) | cobbleverse★ | audio, items, themed | required/unsupported | n/a | n/a | 2024-03-24 |
| 1 | [Pop-out Clocks](https://modrinth.com/project/pop-out-clocks) | vanilla-perfec★ | decoration, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-07-04 |
| 1 | [Puff Radio](https://modrinth.com/project/puffradio) | cobbleverse★ | audio, environment, modded | required/unsupported | n/a | n/a | 2026-06-22 |
| 1 | [qrafty's Capitalized Font](https://modrinth.com/project/qraftys-capitalized-font) | vanilla-perfec★ | 16x, fonts, vanilla-like | required/unsupported | n/a | n/a | 2026-09-15 |
| 1 | [RAY's 3D Rails](https://modrinth.com/project/rays-3d-rails) | chocolatemodpa | blocks, realistic, vanilla-like | required/unsupported | n/a | n/a | 2026-11-03 |
| 1 | [Recolourful Containers GUI + HUD](https://modrinth.com/project/recolourful-containers-gui) | vanilla-perfec★ | gui, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-10-01 |
| 1 | [Redstone Torch Backport](https://modrinth.com/project/redstone-torch-backport) | fresh-smooth★ | blocks, models, tweaks | required/unsupported | n/a | n/a | 2024-08-16 |
| 1 | [Refined Buckets](https://modrinth.com/project/refined-buckets) | fresh-smooth★ | items, models, vanilla-like | required/unsupported | n/a | n/a | 2026-10-29 |
| 1 | [Refined Torches](https://modrinth.com/project/refined-torches) | fresh-smooth★ | 16x, models, vanilla-like | required/unsupported | n/a | n/a | 2026-05-04 |
| 1 | [Renewed Bookshelf](https://modrinth.com/project/renewed-bookshelf) | vanilla-perfec★ | blocks, decoration, tweaks | required/unsupported | n/a | n/a | 2026-09-18 |
| 1 | [Resprited](https://modrinth.com/project/resprited) | fresh-smooth★ | 16x, blocks | required/unsupported | n/a | n/a | 2026-10-22 |
| 1 | [Rethoughted Spawn Eggs](https://modrinth.com/project/rethoughted-spawn-eggs) | fresh-smooth★ | items, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-09-20 |
| 1 | [Roman Numerals for Enchant Icons](https://modrinth.com/project/roman-numerals-for-enchant-icons) | vanilla-perfec★ | gui, locale, tweaks | required/unsupported | n/a | n/a | 2026-01-25 |
| 1 | [Serious Reanimated](https://modrinth.com/project/serious-reanimated) | fresh-smooth★ | entities, simplistic, vanilla-like | required/unsupported | n/a | n/a | 2024-06-07 |
| 1 | [Shiny Hearts](https://modrinth.com/project/shiny-hearts) | fresh-smooth★ | gui | required/unsupported | n/a | n/a | 2026-08-21 |
| 1 | [Simple Grass Flowers](https://modrinth.com/project/simple-grass-flowers) | vanilla-perfec★ | decoration, environment, vanilla-like | required/unsupported | n/a | n/a | 2026-07-26 |
| 1 | [Sound Balancing](https://modrinth.com/project/sound-balancing) | fresh-smooth★ | audio, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-04-27 |
| 1 | [Spectral](https://modrinth.com/project/spectral) | fresh-smooth★ | blocks, environment, themed | required/unsupported | n/a | n/a | 2026-07-29 |
| 1 | [Story Mode Clouds](https://modrinth.com/project/story-mode-clouds) | fresh-smooth★ | simplistic, themed, vanilla-like | required/unsupported | n/a | n/a | 2026-09-19 |
| 1 | [Sun and Moon Circular](https://modrinth.com/project/sun-and-moon-circular) | fresh-smooth★ | simplistic, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2025-12-02 |
| 1 | [Sunbathing Godrays](https://modrinth.com/project/sunbathing-godrays) | fresh-smooth★ | environment, realistic, vanilla-like | required/unsupported | n/a | n/a | 2026-10-28 |
| 1 | [Tears & Cheers - Ghast Revamp](https://modrinth.com/project/tears-and-cheers) | fresh-smooth★ | entities, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-08-13 |
| 1 | [Traben's 3D Arrow models](https://modrinth.com/project/trabens-3d-arrow-models) | fresh-smooth★ | 16x, entities, models | required/unsupported | n/a | n/a | 2025-02-27 |
| 1 | [Translations for Sodium](https://modrinth.com/project/translations-for-sodium) | fabulously-opt★ | locale, modded, utility | required/unsupported | n/a | n/a | 2026-11-21 |
| 1 | [Trident Fusion](https://modrinth.com/project/trident-fusion) | fresh-smooth★ | equipment, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-09-18 |
| 1 | [Visual: Armor Trims](https://modrinth.com/project/visual-armor-trims) | vanilla-perfec★ | items, tweaks, vanilla-like | required/unsupported | n/a | n/a | 2026-09-24 |
| 1 | [Weskerson's Torches](https://modrinth.com/project/weskersons-torches) | vanilla-perfec★ | 16x, items, vanilla-like | required/unsupported | n/a | n/a | 2026-10-04 |

## shaders (15)

| # | Project | Used by | Categories | Client/Server | neoforge 1.21.1 | fabric 1.21.1 | Updated |
|---|---|---|---|---|---|---|---|
| 3 | [Complementary Shaders - Reimagined](https://modrinth.com/project/complementary-reimagined) | fresh-smooth★, vanilla-perfec★, chocolatemodpa | colored-lighting, vanilla-like | required/unsupported | n/a | n/a | 2026-11-18 |
| 2 | [AstraLex Shaders](https://modrinth.com/project/astralex) | fresh-smooth★, chocolatemodpa | atmosphere, cartoon, fantasy | required/unsupported | n/a | n/a | 2024-06-16 |
| 2 | [I Like Vanilla](https://modrinth.com/project/i-like-vanilla) | fresh-smooth★, vanilla-perfec★ | fantasy, low, vanilla-like | required/unsupported | n/a | n/a | 2026-10-07 |
| 2 | [Photon Shaders](https://modrinth.com/project/photon-shader) | fresh-smooth★, chocolatemodpa | atmosphere, colored-lighting, semi-realistic | required/unsupported | n/a | n/a | 2026-10-19 |
| 2 | [Rethinking Voxels](https://modrinth.com/project/rethinking-voxels) | fresh-smooth★, chocolatemodpa | colored-lighting, shadows | required/unsupported | n/a | n/a | 2025-06-19 |
| 1 | [BSL Shaders - Classic](https://modrinth.com/project/bsl-shaders-classic) | fresh-smooth★ | bloom, low, vanilla-like | required/unsupported | n/a | n/a | 2025-05-10 |
| 1 | [Complementary Shaders - Unbound](https://modrinth.com/project/complementary-unbound) | cobbleverse★ | colored-lighting, fantasy | required/unsupported | n/a | n/a | 2026-11-18 |
| 1 | [Lux V1](https://modrinth.com/project/lux-v1) | chocolatemodpa | atmosphere, fantasy, medium | required/unsupported | n/a | n/a | 2026-09-26 |
| 1 | [MakeUp - Ultra Fast](https://modrinth.com/project/makeup-ultra-fast-shaders) | chocolatemodpa | potato, semi-realistic, shadows | required/unsupported | n/a | n/a | 2026-11-21 |
| 1 | [Noble Shaders](https://modrinth.com/project/noble) | chocolatemodpa | fantasy, pbr, realistic | required/unsupported | n/a | n/a | 2026-09-28 |
| 1 | [Nostalgia Shader](https://modrinth.com/project/nostalgia-shader) | chocolatemodpa | fantasy, medium, vanilla-like | required/unsupported | n/a | n/a | 2025-02-28 |
| 1 | [Super Duper Vanilla](https://modrinth.com/project/super-duper-vanilla) | fresh-smooth★ | low, pbr, vanilla-like | required/unsupported | n/a | n/a | 2025-07-08 |
| 1 | [Vanilla Plus Shader](https://modrinth.com/project/vanilla-plus-shader) | fresh-smooth★ | low, shadows, vanilla-like | required/unsupported | n/a | n/a | 2025-02-28 |
| 1 | [Visual Vibrance](https://modrinth.com/project/visual-vibrance) | fresh-smooth★ | reflections, shadows, vanilla-like | required/unsupported | n/a | n/a | 2026-02-01 |
| 1 | [Voyager shader 2.0](https://modrinth.com/project/voyager-shader-2.0) | chocolatemodpa | atmosphere, pbr, realistic | required/unsupported | n/a | n/a | 2024-05-23 |
