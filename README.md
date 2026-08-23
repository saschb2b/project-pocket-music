# Pocket Music

A nostalgic audio player for retro handhelds — Zune and iPod Classic in feel,
built for the custom firmware that actually runs on these devices (MinUI,
ROCKNIX, muOS, Knulli, OnionOS).

Today these handhelds are excellent music players with terrible music software.
The state of the art on a Miyoo Mini is GMU, a capable but visually spartan
player from the SDL 1.2 era. There is room for something that treats the device
like a Zune HD instead of a filesystem browser.

## Status

Design exploration. No device code yet — see [docs/05-roadmap.md](docs/05-roadmap.md).

- [x] Platform and firmware survey — [docs/01-platforms.md](docs/01-platforms.md)
- [x] Architecture decision — [docs/02-architecture.md](docs/02-architecture.md)
- [x] Design language and mockups — [docs/03-design-language.md](docs/03-design-language.md)
- [x] Verification strategy — [docs/04-verification.md](docs/04-verification.md)
- [ ] Cross-compile toolchain
- [ ] Software renderer + headless harness
- [ ] Audio pipeline
- [ ] Library scanner
- [ ] MinUI pak / PortMaster packaging

## Mockups

Rendered at true device resolutions by [design/mockup](design/mockup). Every
screen is generated from the same tokens the C implementation will consume, so
the mockups are a spec rather than a drawing.

![Four screens at 640x480](design/out/sheet.png)

The same design at four panel geometries — 640x480 (Miyoo Mini, RG35XX),
1024x768 (TrimUI Brick), 720x720 (RG CubeXX, RGB30), 1280x720 (TrimUI Smart Pro):

| | |
|---|---|
| ![](design/out/miyoomini-nowplaying.png) | ![](design/out/cube-nowplaying.png) |
| ![](design/out/smartpro-artists.png) | ![](design/out/brick-album.png) |

Regenerate:

```bash
python design/mockup/render.py --sheet
```

## Why this repo has a mockup renderer

The expensive part of handheld development is the hardware loop: build, copy to
SD card, eject, boot, squint, repeat. Everything here is arranged so that loop
is needed as rarely as possible — the design is authored as data, rendered
headlessly to PNG, and diffed. See [docs/04-verification.md](docs/04-verification.md).

## License

MIT — see [LICENSE](LICENSE).
