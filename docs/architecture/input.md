---
type: Software Layer
title: Input
description: How button events reach the app, why the logical mapping is stable, and where volume keys come from.
tags: [architecture, input, sdl, gamepad]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: pm-packaging
    resource: https://portmaster.games/packaging.html
    title: PortMaster packaging guide
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

# Logical buttons are stable; labels are not
SDL's GameController API reports the bottom face button as `A` on every device,
whatever the vendor printed on it. Nintendo-layout handhelds print `B` there;
Xbox-layout ones print `A`. Using the GameController abstraction rather than
raw joystick indices means the app never sees the difference.[^recalled]

What the app *does* need per device is a label table, so the on-screen legend
can print what the user's hardware actually says. That is a UI concern; the
design rule is in the design system's `behaviors/input-map` concept.

# Where the mapping comes from
On [PortMaster](../platforms/portmaster.md), `control.txt` exposes
`get_controls` and sets `SDL_GAMECONTROLLERCONFIG` for the running
device.[^pm-packaging] The launch script exports it and SDL picks it up, so a
port inherits a correct mapping without shipping one.

On [MinUI](../platforms/minui.md) there is no equivalent, so
[the platform layer](platform-layer.md) carries a small per-platform map. This
is one of the few places the two packaging targets genuinely differ rather than
just wrapping differently.

# Volume
Volume keys are not uniform. Some devices expose dedicated hardware keys that
the kernel handles before userspace sees them; others surface them as ordinary
buttons; some have none and expect a chord. Three consequences:

- The app must not assume it will receive a volume event at all.
- Where it does, it adjusts its own output gain rather than the system mixer,
  because on several firmwares the mixer is shared with the launcher.
- The on-screen HUD is raised only when the app itself handled the change. A
  device whose kernel owns the keys will show its firmware's own indicator, and
  drawing a second one on top would be wrong.[^recalled]

# D-pad repeat
Held directions repeat after an initial delay. Both values are tuning that
needs hardware to settle, and they are on the short list of things a
[desktop simulator](../verification/desktop-simulator.md) cannot answer.

[^pm-packaging]: PortMaster packaging guide
[^recalled]: Producer knowledge, unverified against a source
