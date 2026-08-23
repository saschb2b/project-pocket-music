---
type: Software Layer
title: Album art
description: Where cover art comes from, how it is cached, and what happens when there is none.
tags: [architecture, album-art, cache, library]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:05:00Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Art is the most expensive thing this player draws and the most likely to be
missing. Both facts shape the pipeline.

# Sources, in order
1. Embedded in the file — ID3v2 `APIC` frames for MP3, `PICTURE` blocks for
   FLAC, cover art in Ogg and Opus comment headers.
2. A file beside the audio: `cover`, `folder`, `front` or `album`, with a
   `.jpg`, `.jpeg` or `.png` extension, matched case-insensitively.
3. Nothing. This is a normal outcome, not an error.

The scanner resolves the source once per album at scan time, not per track. An
album whose twelve files each embed the same 400 KB JPEG must not decode it
twelve times or store it twelve times.[^recalled]

# Cache
Art is decoded once and stored pre-scaled at the sizes the design actually
uses, which are a fixed ladder rather than arbitrary values — that is why the
design system fixes them as tokens. Decoding a full-resolution JPEG per grid
tile is not affordable on the [Miyoo Mini](../devices/miyoo-mini.md).

The cache lives beside the binary index described in
[library index](library-index.md), keyed by album, and is invalidated when the
source file's mtime or size changes.

# Non-square art
Some covers are not square. They are fitted inside the square slot rather than
cropped, on the placeholder colour, because cropping a 4:3 sleeve loses the
part of the design that identifies it.

# When there is none
The renderer draws a placeholder: a flat tile with the album's initial. It is
deliberately not a synthesised image — the design reasoning is in the
`components/art-card` concept of the design system bundle.

The consequence for this layer is that **no code path may assume art exists**.
The blurred backdrop on the now-playing screen derives from the placeholder and
degrades to a plain dark field; the [Cover Flow](../verification/golden-images.md)
sprite cache holds placeholder tiles like any other.

# Verification
Two of the twelve fixture albums have no art, in the default set rather than an
edge-case set, so every golden image exercises the placeholder path. See
[fixtures](../verification/fixtures.md).

[^recalled]: Producer knowledge, unverified against a source
