---
type: Decision
title: Design-only phase
description: Settle the design in the mockup renderer before writing any C, so no toolchain is on the critical path.
tags: [decision, process, scope]
status: stable
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: owner
    resource: project owner decision recorded in the 2026-08-23 working session
    title: Project owner decision
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

No device code is written until the design settles. Iteration happens in the
Python mockup renderer under `design/mockup/`.[^owner]

# Why
- **The design is the risk.** The engineering path is well understood; what a
  Zune-styled player should actually look like on a 640x480 d-pad device is
  not. Settling it first is cheaper than porting a half-formed design to C.
- **No toolchain on the critical path.** There is no C compiler on the
  authoring machine: Docker Desktop is installed but its engine does not start,
  and no WSL distribution is registered. The mockup renderer needs only Python
  and Pillow.[^recalled]
- **The loop is already fast.** Rendering eight screens across four panel
  geometries takes seconds, which is a genuinely explorable cadence.

# What carries forward
The mockup renderer is a spec, not a throwaway. Its tokens are the ones the C
implementation consumes, and its procedurally generated album art is what makes
[golden images](../verification/golden-images.md) byte-identical later. The
design system it encodes is the ODSF bundle at `design/system/`.

# Exit
The phase ends when the remaining screens exist — search, settings, songs with
jump-to-letter, and the empty and scanning states. [Roadmap](../roadmap.md) has
the sequence.

[^owner]: Project owner decision
[^recalled]: Producer knowledge, unverified against a source
