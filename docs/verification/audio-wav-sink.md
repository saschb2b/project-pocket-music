---
type: Procedure
title: Audio WAV sink
description: Consume the ring buffer at simulated real time and write PCM, so decode and gapless are verifiable without speakers.
tags: [verification, audio, testing]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

```sh
pocketmusic --audio-sink wav:out.wav --script test/tours/gapless.tour
```

The WAV sink is a fourth audio backend, draining the
[audio pipeline](../architecture/audio-pipeline.md)'s ring buffer at simulated
real time and writing PCM to a file.

# What it covers
| Property | How it is checked |
|---|---|
| Decoder correctness | hash decoded output against a reference decode |
| Gapless transitions | assert no silence or discontinuity at track boundaries |
| Resampling | run against 48 kHz-only device settings |
| Underruns | the sink records every time the ring buffer starved |

Gapless is the one worth the harness on its own: it depends on the ring buffer
being per queue rather than per track, and a regression there is inaudible in
casual listening but obvious in a sample-level diff.[^recalled]

# What it does not cover
Latency and DAC noise. Those need the device, and they are on the short list of
things that do.

[^recalled]: Producer knowledge, unverified against a source
