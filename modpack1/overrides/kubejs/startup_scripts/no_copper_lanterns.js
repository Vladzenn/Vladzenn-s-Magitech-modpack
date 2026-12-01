// Magitech 0.1.35: take Vanilla Backport's copper lanterns out of the creative tabs (see server_scripts/no_copper_lanterns.js)
const MAGITECH_TAB_LANTERNS = ['minecraft:copper_lantern', 'minecraft:exposed_copper_lantern', 'minecraft:weathered_copper_lantern', 'minecraft:oxidized_copper_lantern',
  'minecraft:waxed_copper_lantern', 'minecraft:waxed_exposed_copper_lantern', 'minecraft:waxed_weathered_copper_lantern',
  'minecraft:waxed_oxidized_copper_lantern']
;['vanillabackport:vanilla_backport', 'minecraft:functional_blocks'].forEach(tab => {
  StartupEvents.modifyCreativeTab(tab, event => {
    MAGITECH_TAB_LANTERNS.forEach(id => event.remove(id))
  })
})
