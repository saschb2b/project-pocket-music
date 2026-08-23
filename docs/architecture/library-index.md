---
type: Software Layer
title: Library index
description: A background scanner writes a compact binary index and art cache; startup mmaps it rather than walking the card.
tags: [architecture, library, storage]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Scanning thousands of files over slow SD storage cannot happen at launch. A
background scanner walks the music root, parses tags, and writes a compact
binary index plus a thumbnail cache beside it. Startup mmaps the index.

# Why not SQLite
SQLite was considered. A flat index is smaller, loads faster, and the query
patterns here are trivial: sort, filter, group. SQLite's value is in
transactions and ad-hoc queries, neither of which this workload
needs.[^recalled]

# Constraint origin
The rule against a launch-time scan comes from the
[Miyoo Mini](../devices/miyoo-mini.md): SD reads are slow enough that a cold
scan would dominate startup on a device people switch on to play one album.

# Art cache
Album art is extracted from ID3 and FLAC picture blocks at scan time and stored
pre-scaled, because decoding a full-resolution JPEG per grid tile is not
affordable on the floor device.[^recalled]

# Verification
Cold start is measured against a 5,000-track fixture tree rather than a real
card, so the number is reproducible. The smaller curated set used for screen
rendering is [fixtures](../verification/fixtures.md).

[^recalled]: Producer knowledge, unverified against a source
