// Modpack 1 (owner decision 2026-11-25): flight from Ars Nouveau's Ritual of Flight only works near the ritual brazier.
// Ars Controle's Portable Brazier Relay carries a ritual's effect anywhere in the same dimension. It refuses rituals whose
// tablet is in the item tag `ars_controle:ritual_blacklist` (checked in Ars Controle's PortableBrazierRelayItem#canRelay,
// branch 1.21). Its default list is burrowing, awakening, sunrise, moonfall and challenge; this adds flight.
// Every other ritual (Sanctuary, Fertility, ...) can still be relayed.
ServerEvents.tags('item', event => {
  event.add('ars_controle:ritual_blacklist', 'ars_nouveau:ritual_flight')
})
