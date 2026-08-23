---
type: Pattern
title: Search
description: A modal find-anything screen: keyboard on one side, live results on the other.
tags: [pattern, search, modal]
examples: [search.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T18:20:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/utility.py in this repository, read 2026-08-23
    title: Mockup renderer utility screens
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Reached with a button from any browse screen, not from the pivot axis. The
header shows `search` alone, with no cropped neighbour — the absence of the
[pivot](../components/pivot-header.md) siblings is what marks the screen as a
modal task rather than a place you navigated to.

# Why it is not a pivot
The pivot row is expensive: each word costs a large slice of a 640px header, and
the axis is meant to be the four places the app *is*. Search is a transient
task you enter, use and leave, so it borrows the screen instead of claiming a
permanent slot.[^recalled]

# Composition
| Family | Arrangement |
|---|---|
| standard, wide | [keyboard](../components/keyboard.md) left, results right |
| square | keyboard centred, results stacked beneath |

Same layout-family rule as everywhere else, from
[scaling and layout](../foundations/scaling.md). The square case stacks rather
than leaving the lower half of the panel empty.

# Results
Grouped by kind — artists, then albums, then songs — each with a count, and
capped at three per group with a `+n more` line. The cap is deliberate: a
d-pad user is not scanning a hundred hits, they are checking whether the thing
they want is near the top and adding another letter if it is not.

The match count sits opposite the query so the feedback loop is one glance:
type a letter, watch the number fall.

# Empty query
With nothing typed, the results pane says where the alternative is — the
[alphabet rail](../components/alpha-rail.md) in
[songs](songs-list.md). Search is the second-best way to find a track you can
name; browsing is the first, and the empty state should not pretend otherwise.

[^theme]: Mockup renderer utility screens
[^recalled]: Producer knowledge, unverified against a source
