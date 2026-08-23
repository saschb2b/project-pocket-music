# Verification

Hardware is needed for three things — audio latency, input feel, and
thermal/battery behaviour. Everything else is checked here.

* [Headless rendering](headless-rendering.md) - Render a scripted input tour to a numbered PNG sequence with no window and no device.
* [Golden images](golden-images.md) - Committed frame renders diffed on every change, per device profile, so a layout regression fails a pull request instead of a squint.
* [Desktop simulator](desktop-simulator.md) - The shipping binary running under the SDL2 backend in a window sized to the target panel.
* [Audio WAV sink](audio-wav-sink.md) - Consume the ring buffer at simulated real time and write PCM, so decode and gapless are verifiable without speakers.
* [Fixtures](fixtures.md) - A deterministic fake library whose default set is deliberately hostile to layouts.
