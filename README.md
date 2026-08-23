# Pocket Music

A nostalgic audio player for retro handhelds — Zune and iPod Classic in feel,
built for the custom firmware that actually runs on these devices (ROCKNIX,
muOS, Knulli, MinUI, OnionOS).

Today these handhelds are excellent music players with terrible music software.
The state of the art on a Miyoo Mini is GMU, a capable but visually spartan
player from the SDL 1.2 era. There is room for something that treats the device
like a Zune HD instead of a filesystem browser.

## Status

Design exploration — no device code yet, deliberately. First shipping target is
a PortMaster port on ROCKNIX. See [docs/05-roadmap.md](docs/05-roadmap.md).

- [x] Platform and firmware survey — [docs/01-platforms.md](docs/01-platforms.md)
- [x] Architecture decision — [docs/02-architecture.md](docs/02-architecture.md)
- [x] Design language — [docs/03-design-language.md](docs/03-design-language.md)
- [x] Verification strategy — [docs/04-verification.md](docs/04-verification.md)
- [x] Eight screens, four motion studies, four panel geometries
- [ ] Search, settings, songs list, empty/scanning states
- [ ] Cross-compile toolchain
- [ ] Software renderer, audio pipeline, library scanner
- [ ] PortMaster port

## Screens

Rendered at true device resolutions by [design/mockup](design/mockup). Every
screen comes from the same tokens the C implementation will consume, so these
are a spec rather than a drawing.

![Eight screens at 640x480](design/out/sheet.png)

## Motion

Transitions are rendered as frame sequences at the 30 fps the device would
actually hit. Watching them is what produced two of the rules in the design
doc — the pivot header does not crossfade, and centred text dips rather than
dissolving.

| Pivot — `music → playlists` | Cover Flow flick |
|---|---|
| ![](design/out/motion/miyoomini-pivot.gif) | ![](design/out/motion/miyoomini-flick.gif) |

## One design, four panels

640x480 (Miyoo Mini, RG35XX), 1024x768 (TrimUI Brick), 720x720 (RG CubeXX,
RGB30), 1280x720 (TrimUI Smart Pro). Aspect ratio selects the layout family;
spatial metrics scale linearly while type scales at ~55% of that rate, so
bigger panels show more content rather than the same content enlarged.

| | |
|---|---|
| ![](design/out/cube-nowplaying.png) | ![](design/out/smartpro-artists.png) |

Regenerate everything:

```bash
python design/mockup/render.py --sheet
```

## Why this repo has a mockup renderer

The expensive part of handheld development is the hardware loop: build, copy to
SD card, eject, boot, squint, repeat. Everything here is arranged so that loop
is needed as rarely as possible — the design is authored as data, rendered
headlessly to PNG, and diffed. The same approach carries into the C
implementation as golden-image tests and a WAV audio sink, so hardware is only
needed for latency, button feel, and battery.

See [docs/04-verification.md](docs/04-verification.md).

## License

MIT — see [LICENSE](LICENSE).
