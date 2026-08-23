# Architecture

Dependencies point one way: `plat` knows nothing about tracks, `ui` includes no
SDL header.

* [Rendering model](rendering-model.md) - The UI draws into an RGBA surface the application owns; SDL provides platform services only.
* [Platform layer](platform-layer.md) - The six-call surface each backend implements; adding a device means adding a backend, not touching the UI.
* [Graphics layer](graphics-layer.md) - Software blitter, glyph cache and blur, with the caching rules the floor device's budget requires.
* [Audio pipeline](audio-pipeline.md) - Single-header decoders behind one interface, a decode thread, and a per-queue ring buffer so gapless playback works.
* [Library index](library-index.md) - A background scanner writes a compact binary index and art cache; startup mmaps it rather than walking the card.
