// Modpack 1 (owner request 2026-11-25): freeze the world while Genesis pre-generates chunks, then unfreeze.
// While frozen, the clock, day counter, mobs and crops stand still; chunk generation keeps going because Genesis
// queues its work on the server task queue (PreGenJob -> server.execute(getChunkFuture ...)), which /tick freeze
// doesn't stop. Genesis itself holds you in spectator with a progress bar during its first-join pre-generation.
// Works for both the Create New World pre-generation and the in-game `/genesis pregen` command.
// Fallback if this script logs a warning: run `/tick freeze` before and `/tick unfreeze` after pre-generating.

let GenesisPreGen = null
try {
  GenesisPreGen = Java.loadClass('com.alkeari.genesis.pregen.PreGenManager')
} catch (e) {
  console.warn('[modpack1] Genesis PreGenManager is not reachable from KubeJS, auto-freeze disabled: ' + e)
}

let frozenByPregen = false
let ticks = 0

ServerEvents.tick(event => {
  if (GenesisPreGen == null) return
  ticks++
  if (ticks % 20 != 0) return // check once a second (own counter: the world tick counter stops while frozen)
  const server = event.server
  const running = GenesisPreGen.isRunning()
  if (running && !frozenByPregen) {
    server.runCommandSilent('tick freeze')
    frozenByPregen = true
    server.tell(Text.gold('Pre-generating chunks: the world is frozen until it finishes.'))
  } else if (!running && frozenByPregen) {
    server.runCommandSilent('tick unfreeze')
    frozenByPregen = false
    server.tell(Text.green('Pre-generation finished: the world is running again.'))
  }
})
