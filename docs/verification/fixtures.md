---
type: Test Fixture Set
title: Fixtures
description: A deterministic fake library whose default set is deliberately hostile to layouts.
resource: design/mockup/pmui/fixtures.py
tags: [verification, fixtures, testing]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: repo
    resource: design/mockup/pmui/fixtures.py in this repository, read 2026-08-23
    title: Fixture module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Twelve albums, ninety-seven tracks, twelve artists. Small enough to render
quickly, shaped to break things.

# The hostile cases
These are in the **default** set rather than a separate edge-case set, so every
render exercises them:[^repo]

| Case | Fixture |
|---|---|
| 70-character album title | *Since I Left You (Deluxe Remastered Anniversary Edition)* |
| CJK metadata | 坂本龍一 — *async* |
| Accented Latin | *Ce Matin-Là*, *Le Voyage de Pénélope*, Röyksopp |
| Single-track album, no year, no artist | *Unknown Artist* — *Unknown Album* |

A separate edge-case suite is the thing everyone forgets to run. Putting the
awkward metadata in the default set means a layout that breaks on a long title
breaks in the screenshot a reviewer is already looking at.[^recalled]

# Determinism
Album art is a pure function of a SHA-256 of `"artist/album"`, so renders are
byte-identical on any machine. That is what makes
[golden images](golden-images.md) and
[headless rendering](headless-rendering.md) usable as a regression gate rather
than an approximation.

Real cover art would be copyrighted and unstable across machines, which rules it
out for committed fixtures on both counts.

[^repo]: Fixture module
[^recalled]: Producer knowledge, unverified against a source
