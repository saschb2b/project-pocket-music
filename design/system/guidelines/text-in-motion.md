---
type: Guideline
title: Text in motion
description: Why centred text dips instead of crossfading.
tags: [guideline, motion, typography]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:18:25Z }
sources:
  - id: theme
    resource: design/mockup/pmui/theme.py in this repository, read 2026-08-23
    title: Mockup renderer theme module
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

**Centred text dips out and back. It never crossfades.**

# The failure
Two centred strings at 50% opacity each, occupying the same box, overlap into
unreadable mush. Left-aligned text degrades gracefully because the two strings
share a left edge and the eye can still parse the longer one. Centred text
shares only a midpoint, so the glyphs interleave.

This was found by rendering the [Cover Flow](../patterns/cover-flow.md) flick
and looking at the middle frame, where *Black Sands* and *Simple Things*
crossfaded into `SBlack Sands`. It was not predicted.[^recalled]

# The rule
Given a transition of duration $d$ and progress $t \in [0,1]$:

$$
\alpha_{\text{out}} = \max(0,\ 1 - 2t), \qquad
\alpha_{\text{in}} = \max(0,\ 2t - 1)
$$

The outgoing string is gone by the midpoint and the incoming one starts there.
They never share the box.

# Scope
Applies to any centred string that changes during a transition: Cover Flow
captions, the square-family [Now Playing](../patterns/now-playing.md) text
block, centred section labels.

Left-aligned text may crossfade normally — the
[split pane](../patterns/split-pane.md) context panel does exactly that over
`{motion.dur-panel-fade}`.

# The general lesson
A transition that is fine for a rectangle is not automatically fine for text.
Check every transition on its actual content, not on a placeholder block.
Durations are in [motion](../foundations/motion.md).

[^theme]: Mockup renderer theme module
[^recalled]: Producer knowledge, unverified against a source
