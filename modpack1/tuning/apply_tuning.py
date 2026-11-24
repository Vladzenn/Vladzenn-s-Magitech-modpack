"""Gameplay tuning for Modpack 1 (Vladzenn's Magitech). Rerun after a mod update regenerates its config.

  python -I "modpack1/tuning/apply_tuning.py"

Reads the mods' default configs captured in tuning/templates/ and writes patched copies into overrides/.
Each value carries its reason; the decisions are in brief.md (2026-11-25).
"""
import json, re
from pathlib import Path

HERE = Path(__file__).resolve().parent
TPL, OV = HERE / "templates", HERE.parent / "overrides"


def patch(template, target, values):
    text = (TPL / template).read_text(encoding="utf-8")
    for key, value in values.items():
        text, n = re.subn(rf"^(\s*){re.escape(key)} = .*$", lambda m: f"{m.group(1)}{key} = {value}", text, flags=re.M)
        if n != 1:
            raise SystemExit(f"{template}: {key} found {n} times (template out of date?)")
    out = OV / target
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {target} ({len(values)} values)")


# Improved Mobs: owner picked the Moderate curve; colony stays defensible
patch("improvedmobs-common.default.toml", "config/improvedmobs/common.toml", {
    '"Entity Configs"': '["#improvedmobs:non_hostile_mobs", "minecolonies"]',  # raids already scale with the colony
    '"Feature Blacklist"': '["STEAL"]',                                         # no chest stealing
    '"Break BlockEntities"': "false",                                           # huts, chests, Create machines are safe
    '"Block Break Whitelist"': '["#minecraft:fence_gates", "#c:fence_gates", "#minecraft:wooden_doors"]',  # no glass
    '"Difficulty Break AI"': "30.0",                                            # door/gate breaking from ~hour 10
    '"Equipment Chance"': '"0.1 + min(difficulty * 0.5 / 250, 0.5)"',
    '"Additional Equipment Chance"': '"0.3 + min(difficulty * 0.35 / 250, 0.35)"',
    '"Enchanting Chance"': '"0.2 + min(difficulty * 0.4 / 250, 0.4)"',
})

# MineColonies: guards keep pace with scaled mobs; raiders open doors but can't tunnel, so walls are real defenses
patch("minecolonies-server.default.toml", "config/minecolonies-server.toml", {
    "guardhealthmult": "1.5",
    "raidersbreakblocks": "false",
    "raidersbreakdoors": "true",
})

# Improved Mobs' scaling curve (data file inside its jar, overridden through KubeJS data): Moderate
moderate = {
    "additional": {
        "EXPLOSION_DAMAGE_MULTIPLIER": "1 + min(difficulty * 1 / 250, 1)",
        "MAGIC_RESISTANCE": "min(difficulty * 0.25 / 250, 0.25)",
        "PROJECTILE_DAMAGE_MULTIPLIER": "1 + min(difficulty * 1 / 250, 1)",
    },
    "attributes": {
        "minecraft:generic.attack_damage": {"operation": "add_multiplied_base", "value": "min(difficulty * 1.5 / 250, 1.5)"},
        "minecraft:generic.max_health": {"operation": "add_multiplied_base", "value": "min(difficulty * 2.5 / 250, 2.5)"},
        "minecraft:generic.movement_speed": {"operation": "add_value", "value": "min(difficulty * 0.05 / 250, 0.05)"},
        "minecraft:generic.scale": {"operation": "add_multiplied_base", "value": "random(-0.1, 0.1)"},
    },
}
out = OV / "kubejs/data/improvedmobs/improvedmobs/config/attributes.json"
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(moderate, indent=2), encoding="utf-8")
print("wrote kubejs/data/improvedmobs/improvedmobs/config/attributes.json (Moderate)")
