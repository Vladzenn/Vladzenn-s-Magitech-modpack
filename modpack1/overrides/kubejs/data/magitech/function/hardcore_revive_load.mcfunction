# KubeJS data loads after NeoForge mod data. Hardcore Revive+ has already
# registered its objectives by the time this function runs.
# Initialize the supported five-life preset before its first player tick.
execute unless score mnc_settings mncDefaults matches 1 run function hcrplus:defaults
execute unless score mnc_settings mncDefaults matches 1 run scoreboard players set mnc_settings mnc_defaultLives 5
scoreboard players set mnc_settings mncDefaults 1
