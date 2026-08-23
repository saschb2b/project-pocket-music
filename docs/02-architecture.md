# Architecture

## Language and rendering

**C99, SDL for platform services only, all drawing done in software into an
RGBA framebuffer we own.**

The reasoning:

- The Miyoo Mini is the floor, and it has a patched SDL 1.2 with a vendor 2D
  blitter. ROCKNIX has a current SDL2. A codebase that calls SDL directly from
  UI code cannot serve both without forking the UI.
- Drawing into our own surface makes the renderer a pure function of state.
  That is what makes headless PNG rendering — and therefore the whole
  no-hardware verification story — possible.
- No OpenGL. gl4es and Mali blobs are a per-device support burden, and at
  640x480 a software blitter is not the bottleneck.
- Native ELF is what both MinUI paks and PortMaster ports expect, and cold
  start matters on a device you turn on to play one album.

Rust was considered and rejected for the first target: the older platforms have
ancient glibc/uclibc userlands where matching a Rust target is fiddly. It stays
viable if the Miyoo Mini is dropped from scope.

## Layers

```
plat/     SDL2 | SDL1.2 | headless — window, events, audio sink, clock
  ^
gfx/      software blitter, glyph cache (stb_truetype), blur, scaler
  ^
ui/       widgets, layout, theme tokens — pure, draws into a pm_surface
  ^
app/      navigation state machine, playback controller
  ^
audio/    decoders, resampler, ring buffer     library/  scanner, tags, index
```

Dependencies point one way. `ui/` never includes an SDL header; `plat/` never
knows what a track is.

### plat/

The whole platform surface is small enough to list:

```c
bool  pm_plat_init(const pm_plat_cfg *cfg);
void  pm_plat_present(const pm_surface *fb);   // blit our framebuffer out
bool  pm_plat_poll(pm_input_event *out);       // buttons, normalised
uint32_t pm_plat_ticks_ms(void);
bool  pm_plat_audio_open(int rate, int channels, pm_audio_cb cb, void *user);
void  pm_plat_audio_close(void);
```

Three implementations: `plat_sdl2.c`, `plat_sdl1.c`, `plat_headless.c`.
Adding a device means adding a build target and possibly a button map — not
touching the UI.

### gfx/

A `pm_surface` is width, height, stride, and a 32-bit RGBA pixel buffer.
Operations: fill, alpha blit, rounded rect, 9-slice, downscale, box blur,
and text via a glyph atlas cached per (font, size).

Two rules from the hardware budget: blurred backdrops are computed once per
track and cached, and the compositor tracks dirty rectangles so a blinking
clock does not repaint an album grid.

### ui/

Immediate-mode drawing over a retained navigation state. Widgets take a
`pm_ctx` carrying the device profile and theme, and every dimension goes
through `px()` (spatial, scales 1:1) or `t()` (typographic, damped). This
mirrors the mockup renderer exactly — see
[03-design-language.md](03-design-language.md).

### audio/

Single-header decoders, chosen to avoid build-system entanglement on old
toolchains:

| Format | Decoder |
|---|---|
| MP3 | `dr_mp3` |
| FLAC | `dr_flac` |
| WAV | `dr_wav` |
| Ogg Vorbis | `stb_vorbis` |
| Opus | `libopusfile` (only real dependency) |

A decode thread fills a ring buffer; the platform audio callback drains it.
Gapless playback needs the decoder to pre-roll the next track, so the ring
buffer is per-queue rather than per-track.

### library/

Scanning thousands of files over slow SD storage cannot happen at launch. A
background scanner walks the music root, parses tags, and writes a compact
binary index plus a thumbnail cache next to it. Startup mmaps the index.

SQLite was considered; a flat index is smaller, loads faster, and the query
patterns here are trivial (sort, filter, group).

## Packaging

One binary per architecture, two wrappers.

**MinUI pak** — `/Tools/<platform>/Pocket Music.pak/` containing `launch.sh`
and `pocketmusic-<platform>`.

**PortMaster port** — `/roms/ports/Pocket Music.sh` plus a `pocketmusic/`
directory with `pocketmusic.aarch64` and `pocketmusic.armhf`, a `port.json`,
and a gptk file for firmwares that need keyboard translation.

## Open questions

- Whether the Miyoo Mini's `MI_GFX` blitter is worth using for the final
  present blit, or whether a plain memcpy to the framebuffer is fast enough.
- Whether to ship Opus at all on the smallest devices, given it is the one
  decoder that is not a single header.
- Bluetooth audio on devices that have it (Mini Plus, RG35XX H) — likely out
  of scope for v1, since it is a firmware-level concern.
