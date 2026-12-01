// Magitech 0.1.35 (owner, 2026-11-30): no copper lanterns. Vanilla Backport's copper lanterns have no 3D model in Better
// Lanterns, so they looked flat beside every other lantern, and the pack only wants the backported features it uses.
// Their recipe goes here; client_scripts/hide_copper_lanterns.js hides them in JEI/EMI and startup_scripts takes them
// out of the creative tabs. (Supplementaries Squared's brass, copper and crimson lanterns are off in its own config.)
const MAGITECH_COPPER_LANTERNS = ['minecraft:copper_lantern', 'minecraft:exposed_copper_lantern', 'minecraft:weathered_copper_lantern', 'minecraft:oxidized_copper_lantern',
  'minecraft:waxed_copper_lantern', 'minecraft:waxed_exposed_copper_lantern', 'minecraft:waxed_weathered_copper_lantern',
  'minecraft:waxed_oxidized_copper_lantern']
ServerEvents.recipes(event => {
  event.remove({ id: 'minecraft:copper_lantern' })
  MAGITECH_COPPER_LANTERNS.forEach(id => event.remove({ output: id }))
})
