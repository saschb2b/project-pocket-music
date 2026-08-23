---
type: Pattern
title: Settings
description: A dense settings list whose context panel explains the selected row instead of previewing art.
tags: [pattern, settings, split-pane]
examples: [settings-screen.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T18:20:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/utility.py in this repository, read 2026-08-23
    title: Mockup renderer utility screens
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

The [split pane](split-pane.md) reused with a different right-hand job. Where
browsing shows album art, settings shows **prose explaining the selected row**.

# Why the panel earns its space here
A handheld settings list has no tooltips, no hover, and no room for helper text
under each row. Without somewhere to explain them, options end up either
cryptic (`Gapless`) or padded into full sentences that wreck the density. Moving
the explanation into the panel keeps
[setting rows](../components/setting-row.md) at
`{spacing.row-setting}` and still answers "what does this do".[^recalled]

# Sections
Rows are grouped under `micro` headings in `{colors.accent}` — Playback,
Library, Display, About — which are skipped by the cursor. Grouping is what
makes a fourteen-row list feel like four short ones.

# The accent picker
`Accent colour` is the one row whose panel shows swatches instead of only prose,
because the choice is visual and naming six colours is worse than showing them.
The current choice carries a bar beneath it rather than a tick inside it, which
would obscure the colour being chosen.

Every accent is drawn from [color](../foundations/color.md), and nothing in any
layout depends on which is active.

[^theme]: Mockup renderer utility screens
[^recalled]: Producer knowledge, unverified against a source
