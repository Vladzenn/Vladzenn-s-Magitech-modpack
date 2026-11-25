const TitleScreen = Java.loadClass('net.minecraft.client.gui.screens.TitleScreen')
const AbstractWidget = Java.loadClass('net.minecraft.client.gui.components.AbstractWidget')
const TranslatableContents = Java.loadClass('net.minecraft.network.chat.contents.TranslatableContents')
const ScreenRenderPre = Java.loadClass('net.neoforged.neoforge.client.event.ScreenEvent$Render$Pre')

NativeEvents.onEvent(ScreenRenderPre, event => {
  const screen = event.getScreen()
  if (!(screen instanceof TitleScreen)) return

  let replayButton = null
  let accessibilityButton = null
  const children = screen.children()
  for (let index = 0; index < children.size(); index++) {
    const widget = children.get(index)
    if (!(widget instanceof AbstractWidget)) continue
    const label = widget.getMessage().getContents()
    if (!(label instanceof TranslatableContents)) continue
    const key = String(label.getKey())
    if (key === 'flashback.open_replays') replayButton = widget
    if (key === 'narrator.button.accessibility' || key === 'options.accessibility') {
      accessibilityButton = widget
    }
  }

  if (replayButton && accessibilityButton) {
    // Flashback checks its own position after init. Use the final FancyMenu utility row at render time.
    replayButton.setX(accessibilityButton.getX() + accessibilityButton.getWidth() + 4)
    replayButton.setY(accessibilityButton.getY())
  }
})
