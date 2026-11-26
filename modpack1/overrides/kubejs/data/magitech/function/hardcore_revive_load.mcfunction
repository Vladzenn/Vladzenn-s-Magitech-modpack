# KubeJS data loads after NeoForge mod data. Hardcore Revive+ has already
# registered its objectives by the time this function runs.
# Magitech plays with 10 lives (owner, 2026-11-26). Hardcore Revive+ only ships 1/3/5;
# the 10-life branch lives in the pack's hcrplus overrides (tuning/hcrplus_overrides.py).
scoreboard objectives add magitech_lives dummy

# New worlds: the mod's defaults, then 10 lives
execute unless score mnc_settings mncDefaults matches 1 run function hcrplus:defaults
execute unless score mnc_settings mncDefaults matches 1 run scoreboard players set mnc_settings mnc_defaultLives 10
scoreboard players set mnc_settings mncDefaults 1

# Worlds started on Magitech's earlier 5-life preset: switch to 10. hcrplus:main then gives every
# living player 5 more lives once (players who are offline get them when they next join).
execute if score mnc_settings mnc_defaultLives matches 5 run scoreboard players set migrate10 magitech_lives 1
execute if score mnc_settings mnc_defaultLives matches 5 run scoreboard players set mnc_settings mnc_defaultLives 10

# Teams for the Tab-list name colours at 6-10 lives (the mod creates 0-5)
team add 6
team add 7
team add 8
team add 9
team add 10

# Lives are shown in the Tab list
scoreboard players set mnc_settings mnc_tablist 1
scoreboard objectives setdisplay list Lives
