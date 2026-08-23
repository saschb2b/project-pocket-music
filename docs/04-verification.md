# Verifying without the hardware loop

The default handheld development loop is: build, copy to SD card, unmount,
reseat, boot, squint, repeat. It is slow enough to discourage iteration, which
is why so much handheld software looks unfinished.

The goal here is that hardware is needed for exactly three things — audio
latency, real input feel, and thermal/battery behaviour — and nothing else.

## 1. Headless PNG rendering

The renderer draws into a surface we own, so the platform layer can be replaced
with one that never opens a window:

```bash
pocketmusic --plat headless --device miyoomini \
            --script test/tours/browse.tour --out frames/
```

A tour is a deterministic input script: button events with virtual timestamps.
The headless platform advances a fake clock, so animations are reproducible
frame by frame. Output is a numbered PNG sequence.

This is what makes design review possible without a device, and it is already
working in the mockup renderer ahead of the C implementation.

## 2. Golden images

Tours render to PNGs that are committed and diffed. A layout regression shows
up as a pixel diff in a pull request rather than as a squint on a 3.5" screen.

Because the fixtures are deterministic — including the procedurally generated
album art in `design/mockup/pmui/art.py` — the same tour produces byte-identical
output on any machine. That is the whole reason the fixtures do not use real
cover art.

Golden images are rendered per device profile, so a change that only breaks the
720x720 stacked layout still fails.

## 3. Desktop simulator

The same binary, SDL2 platform, window sized to the target panel:

```bash
pocketmusic --device cube        # 720x720 window, keyboard mapped to the pad
```

Not a separate app and not a mockup — the shipping code, with a different
`plat/` backend and a device profile. If it is wrong here it is wrong on
hardware.

## 4. Audio without speakers

Audio correctness is verifiable without listening:

```bash
pocketmusic --audio-sink wav:out.wav --script test/tours/gapless.tour
```

The WAV sink consumes the ring buffer at simulated real time and writes PCM.
That covers the things most likely to break:

- decoder correctness — hash the decoded output against a reference decode
- gapless transitions — assert no silence or discontinuity at track boundaries
- resampler behaviour on 48 kHz-only devices
- underruns — the sink records every time the ring buffer starved

Latency and DAC noise still need hardware. Everything above does not.

## 5. Fixtures that are hostile on purpose

`design/mockup/pmui/fixtures.py` includes the cases that break layouts: a
70-character album title, CJK metadata (坂本龍一 — `async`), accented Latin,
a single-track album, and a record with no year and no artist. They are in the
default fixture set rather than a separate edge-case set, so they are exercised
by every render.

## What still requires a device

- audio latency and buffer sizing under real scheduling
- button feel, and whether the d-pad repeat rate is right
- battery drain during screen-off playback
- SD card read throughput during background scanning
- SigmaStar `MI_GFX` behaviour on the Miyoo Mini

These are batched into a single hardware pass per milestone rather than being
hit on every change.
