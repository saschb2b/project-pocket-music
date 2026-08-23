---
okf_version: "0.2"
---

# Pocket Music engineering knowledge

What an agent needs to know to build Pocket Music, a Zune/iPod-styled audio
player for retro handhelds running custom firmware. The design system is a
separate ODSF bundle at `design/system/`.

# Decisions
* [First target is a PortMaster port on ROCKNIX](decisions/first-target-rocknix.md) - Ship aarch64 through PortMaster before any MinUI pak, because one package covers six firmwares and needs no SDL 1.2 backend.
* [C99 with software rendering](decisions/c99-software-rendering.md) - Write in C99 and draw into an application-owned surface, because that is the only combination that spans SDL 1.2 devices, SDL2 devices and a headless harness.
* [Design-only phase](decisions/design-only-phase.md) - Settle the design in the mockup renderer before writing any C, so no toolchain is on the critical path.

* [Non-goals](non-goals.md) - What Pocket Music deliberately will not do, and which of those are "not yet" rather than "never".

# Platforms
* [MinUI](platforms/minui.md) - Minimal handheld launcher whose applications are .pak folders, spanning both SDL 1.2 and SDL2 devices.
* [PortMaster](platforms/portmaster.md) - The distribution channel for six handheld firmwares, supplying the SDL2 runtime and controller configuration a port would otherwise ship itself.
* [ROCKNIX](platforms/rocknix.md) - Community Linux distribution for handheld gaming devices, and the first firmware Pocket Music ships to.
* [Android on Retroid Pocket](platforms/android-retroid.md) - The third packaging target, deferred because Android already has good music players and the aesthetic gap is narrowest there.

# Devices
* [Miyoo Mini](devices/miyoo-mini.md) - The floor device. Its CPU, memory and SDL 1.2 userland set the constraints every other target inherits slack from.
* [TrimUI Brick](devices/trimui-brick.md) - 1024x768 4:3 panel on an SDL2 MinUI platform; the same layout family as the floor device at 1.6x scale.
* [RG CubeXX](devices/rg-cubexx.md) - 720x720 square panel; the only geometry that changes the layout composition rather than just its scale.
* [TrimUI Smart Pro](devices/trimui-smart-pro.md) - 1280x720 landscape panel; the wide layout family, and the case that proves type must not scale linearly.

# Architecture
* [Rendering model](architecture/rendering-model.md) - The UI draws into an RGBA surface the application owns; SDL provides platform services only.
* [Album art](architecture/album-art.md) - Where cover art comes from, how it is cached, and what happens when there is none.
* [Input](architecture/input.md) - How button events reach the app, why the logical mapping is stable, and where volume keys come from.
* [Platform layer](architecture/platform-layer.md) - The six-call surface each backend implements; adding a device means adding a backend, not touching the UI.
* [Graphics layer](architecture/graphics-layer.md) - Software blitter, glyph cache and blur, with the caching rules the floor device's budget requires.
* [Audio pipeline](architecture/audio-pipeline.md) - Single-header decoders behind one interface, a decode thread, and a per-queue ring buffer so gapless playback works.
* [Library index](architecture/library-index.md) - A background scanner writes a compact binary index and art cache; startup mmaps it rather than walking the card.

# Packaging
* [PortMaster port](packaging/portmaster-port.md) - The package layout, launch script contract and port.json metadata for shipping through PortMaster.
* [MinUI pak](packaging/minui-pak.md) - The .pak folder layout and launch.sh contract for shipping as a MinUI tool.

# Publishing
* [PortMaster submission](publishing/portmaster-submission.md) - Getting a port merged into the PortMaster catalogue, from fork to crew review.
* [Sideloading](publishing/sideloading.md) - How anyone installs a build before, or without, catalogue acceptance.
* [MinUI distribution](publishing/minui-distribution.md) - There is no MinUI catalogue; paks are published as archives users unzip onto the card.
* [Release checklist](publishing/release-checklist.md) - What must be true before a build is published anywhere.

# Verification
* [Headless rendering](verification/headless-rendering.md) - Render a scripted input tour to a numbered PNG sequence with no window and no device.
* [Golden images](verification/golden-images.md) - Committed frame renders diffed on every change, per device profile, so a layout regression fails a pull request instead of a squint.
* [Desktop simulator](verification/desktop-simulator.md) - The shipping binary running under the SDL2 backend in a window sized to the target panel.
* [Audio WAV sink](verification/audio-wav-sink.md) - Consume the ring buffer at simulated real time and write PCM, so decode and gapless are verifiable without speakers.
* [Fixtures](verification/fixtures.md) - A deterministic fake library whose default set is deliberately hostile to layouts.

# Reference
* [Roadmap](roadmap.md) - Milestones with exit criteria, and the toolchain gap that gates everything after the design phase.
* [Glossary](glossary.md) - The recurring vocabulary of retro handheld custom firmware, in one place.
* [External references](references/index.md) - Mirrored upstream documentation.
