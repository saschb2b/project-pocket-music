---
type: Software Layer
title: Platform layer
description: The six-call surface each backend implements; adding a device means adding a backend, not touching the UI.
tags: [architecture, platform, sdl]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

`plat/` is the only code that includes an SDL header. The surface is small
enough to state completely:

```c
bool     pm_plat_init(const pm_plat_cfg *cfg);
void     pm_plat_present(const pm_surface *fb);   // blit our framebuffer out
bool     pm_plat_poll(pm_input_event *out);       // buttons, normalised
uint32_t pm_plat_ticks_ms(void);
bool     pm_plat_audio_open(int rate, int channels, pm_audio_cb cb, void *user);
void     pm_plat_audio_close(void);
```

# Backends
| Backend | Used for |
|---|---|
| `plat_sdl2.c` | [ROCKNIX](../platforms/rocknix.md) and every SDL2 device, plus the [desktop simulator](../verification/desktop-simulator.md) |
| `plat_sdl1.c` | [Miyoo Mini](../devices/miyoo-mini.md) under [MinUI](../platforms/minui.md) |
| `plat_headless.c` | [headless rendering](../verification/headless-rendering.md); no window, fake clock |

Adding a device means adding a build target and possibly a button map. It does
not mean touching the UI.[^recalled]

# The fake clock
`plat_headless` advances `pm_plat_ticks_ms` from a script rather than the wall
clock. That is what makes animation reproducible frame by frame, and therefore
what makes [golden images](../verification/golden-images.md) stable.

# Audio
`pm_plat_audio_open` takes a callback the platform drains. The
[audio pipeline](audio-pipeline.md) fills a ring buffer that this callback reads,
so the decode thread never blocks on the device. A WAV sink is a fourth audio
backend rather than a fourth platform; see
[audio WAV sink](../verification/audio-wav-sink.md). On
[PortMaster](../platforms/portmaster.md) firmwares the per-CFW `mod_*.txt` hook
may adjust audio behaviour before the binary starts.

[^recalled]: Producer knowledge, unverified against a source
