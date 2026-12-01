// Magitech 0.1.35: hide Vanilla Backport's copper lanterns in the recipe viewers (see server_scripts/no_copper_lanterns.js)
const MAGITECH_HIDDEN_LANTERNS = ['minecraft:copper_lantern', 'minecraft:exposed_copper_lantern', 'minecraft:weathered_copper_lantern', 'minecraft:oxidized_copper_lantern',
  'minecraft:waxed_copper_lantern', 'minecraft:waxed_exposed_copper_lantern', 'minecraft:waxed_weathered_copper_lantern',
  'minecraft:waxed_oxidized_copper_lantern']
RecipeViewerEvents.removeEntriesCompletely('item', event => {
  MAGITECH_HIDDEN_LANTERNS.forEach(id => event.remove(id))
})
