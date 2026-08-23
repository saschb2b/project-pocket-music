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
a PortMaster port on ROCKNIX.

- [x] Platform survey, architecture, verification strategy — [`docs/`](docs/index.md)
- [x] Design system: tokens, components, patterns, guidelines — [`design/system/`](design/system/index.md)
- [x] Twenty-three screens, four motion studies, four panel geometries
- [x] Search, settings, songs list, empty and scanning states
- [x] Favourites, volume HUD, input map, missing-art placeholder
- [x] Playback order, playlist editing, sorting, sleep timer, error states
- [x] Non-goals recorded, so exclusions are decisions not oversights
- [ ] Cross-compile toolchain
- [ ] Software renderer, audio pipeline, library scanner
- [ ] PortMaster port — [submission path documented](docs/publishing/portmaster-submission.md)

## How this repo is organised

The documentation is not prose for people to read top to bottom. It is two
bundles written for an agent to navigate, in formats designed for exactly that.

| Path | What it is |
|---|---|
| [`docs/`](docs/index.md) | An [OKF](https://github.com/GoogleCloudPlatform/knowledge-catalog) v0.2 bundle. Thirty-nine concepts: platforms, device budgets, architecture layers, packaging targets, publishing and submission, verification procedures, and the decisions taken. |
| [`design/system/`](design/system/index.md) | An [ODSF](https://github.com/saschb2b/Open-Design-System-Format) v0.2 bundle. Thirty-three concepts carrying the token model, plus self-rendering HTML examples and the `styles/tokens.css` projection. |
| [`design/mockup/`](design/mockup/README.md) | The Python renderer that produces the screens and motion studies. |
| [`design/out/`](design/out) | Rendered PNGs and animated transition studies. |

Both bundles are markdown with YAML frontmatter, in version control next to the
code they describe. Any agent can read them without an SDK. They validate clean
under the producer gate:

```bash
./tools/validate-bundles.sh
```

Engineering knowledge is plain OKF; design knowledge an agent builds UI from is
ODSF. That split is why they are two bundles rather than one.

If you are an agent working in this repo, start with [AGENTS.md](AGENTS.md) —
it carries the contract for keeping the bundles in sync.

## Getting it onto a device

Nothing is shippable yet. When it is, there are two channels, both documented in
[`docs/publishing/`](docs/publishing/index.md):

- **Sideload.** Drop `pocketmusic.zip` into your firmware's PortMaster
  autoinstall folder (`/roms/ports/PortMaster/autoinstall/` on ROCKNIX,
  AmberELEC and ArkOS; `/mmc/MUOS/PortMaster/autoinstall/` on muOS) and run
  PortMaster. No catalogue acceptance needed.
- **PortMaster catalogue.** A pull request to
  [PortMaster-New](https://github.com/PortsMaster/PortMaster-New), after which
  it installs from inside the PortMaster app on every supported firmware.

PortMaster does accept non-game applications despite its guidelines describing
only games — [GMU, the incumbent handheld music player, ships there
today](docs/references/gmu-port.md) under the `other` genre.

## Screens

Rendered at true device resolutions by [`design/mockup`](design/mockup). Every
screen comes from the same tokens the C implementation will consume, so these
are a spec rather than a drawing.

![Eight screens at 640x480](design/out/sheet.png)

The screens that decide whether it survives a real library — search with a
d-pad keyboard, a flat songs list crossable by letter, settings, and the states
most players leave as a dead end:

![Utility screens at 640x480](design/out/sheet-utility.png)

Two ideas carry those. The keyboard dims every key that cannot extend the
query — the library is a known set, so after `BL` only A and I lead anywhere —
and the songs list is indexed by an
[alphabet rail](design/system/components/alpha-rail.md) rather than a
scrollbar, because in an alphabetical list the useful position is a letter, not
a percentage.

Favourites, the volume overlay, and the placeholder shown when an album has no
cover — deliberately flat and typographic, so missing art stays visibly missing
rather than being papered over with a generated image:

![Favourites, volume and art placeholder](design/out/sheet-favourites.png)

Choosing, editing and failing. Sort, sleep timer and add-to-playlist are one
[option sheet](design/system/components/option-sheet.md) rather than three
pickers — and it distinguishes *where the cursor is* from *what is currently
set*, which a tick doubling as a cursor cannot express:

![Option sheets, playlist editing and errors](design/out/sheet-manage.png)

## Motion

Transitions are rendered as frame sequences at the 30 fps the device would
actually hit. Watching them produced two of the rules now recorded in the design
system — the [pivot header](design/system/components/pivot-header.md) does not
crossfade, and [centred text dips](design/system/guidelines/text-in-motion.md)
rather than dissolving.

| Pivot — `music → playlists` | Cover Flow flick |
|---|---|
| ![](design/out/motion/miyoomini-pivot.gif) | ![](design/out/motion/miyoomini-flick.gif) |

## One design, four panels

640x480 (Miyoo Mini, RG35XX), 1024x768 (TrimUI Brick), 720x720 (RG CubeXX,
RGB30), 1280x720 (TrimUI Smart Pro). Aspect ratio selects the layout family;
spatial metrics scale linearly while type scales at ~55% of that rate, so
bigger panels show more content rather than the same content enlarged. The rule
is [`foundations/scaling`](design/system/foundations/scaling.md).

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

See [`docs/verification/`](docs/verification/index.md).

## License

MIT — see [LICENSE](LICENSE).
