# Devices

Panel geometry and hardware budget per device. Aspect ratio, not resolution,
selects the layout family.

* [Miyoo Mini](miyoo-mini.md) - The floor device. Its CPU, memory and SDL 1.2 userland set the constraints every other target inherits slack from.
* [TrimUI Brick](trimui-brick.md) - 1024x768 4:3 panel on an SDL2 MinUI platform; the same layout family as the floor device at 1.6x scale.
* [RG CubeXX](rg-cubexx.md) - 720x720 square panel; the only geometry that changes the layout composition rather than just its scale.
* [TrimUI Smart Pro](trimui-smart-pro.md) - 1280x720 landscape panel; the wide layout family, and the case that proves type must not scale linearly.
