---
type: Software Layer
title: Audio pipeline
description: Single-header decoders behind one interface, a decode thread, and a per-queue ring buffer so gapless playback works.
tags: [architecture, audio, decoders]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

# Decoders
Chosen to avoid build-system entanglement on old toolchains: single-header
where possible.

| Format | Decoder |
|---|---|
| MP3 | `dr_mp3` |
| FLAC | `dr_flac` |
| WAV | `dr_wav` |
| Ogg Vorbis | `stb_vorbis` |
| Opus | `libopusfile` |

Opus is the only real dependency, and the only one that is not a single header.
Whether to ship it on the smallest devices is an open question.[^recalled]

# Threading
A decode thread fills a ring buffer; the platform audio callback drains it. The
callback belongs to [the platform layer](platform-layer.md) and must never
block, so all file and decode work stays on the decode thread.

# Gapless
The ring buffer is **per queue, not per track**. Gapless playback requires the
decoder to pre-roll the next track before the current one ends, which a
per-track buffer structurally cannot do. This is the single design choice in the
audio path that is hard to retrofit.[^recalled]

# Verification
Decode correctness, gapless transitions, resampling on 48 kHz-only devices and
buffer underruns are all checked without hardware by
[the audio WAV sink](../verification/audio-wav-sink.md). Latency and DAC noise
are not, and stay on the hardware list.

[^recalled]: Producer knowledge, unverified against a source
