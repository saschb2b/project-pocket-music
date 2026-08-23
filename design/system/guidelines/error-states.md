---
type: Guideline
title: Error states
description: Saying what broke, what still works, and what to try.
tags: [guideline, errors, resilience]
examples: [error-states.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T19:40:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui in this repository, read 2026-08-23
    title: Mockup renderer
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

**An error names what failed, says what still works, and gives one action.**
Two of those three are what separate this from a shrug; the middle one is the
one most software omits.

# Scale the response to the blast radius
| Failure | Treatment |
|---|---|
| One track will not decode | inline: the row dims and its duration becomes `unplayable` in `{colors.error}` |
| The music folder is unreadable | full screen |
| A cover fails to load | silent: fall back to the [art placeholder](../components/art-card.md) |

A single bad file must never take over the screen. It is one row of a library
that otherwise works, so it gets one row of feedback, and the queue skips past
it rather than stopping.[^recalled]

# The full-screen case
Distinct from [empty](empty-and-progress.md): empty means nothing was ever
there, this means something was and is gone. The wording says so — *the card
may have been removed* — because the two states are indistinguishable in a
message like "no music found", and the recovery is completely different.

It carries the same literal path as the empty state, but in `{colors.text-2}`
rather than `{colors.accent}`: there it is an instruction to act on, here it is a
fact being reported.

Then the part that matters: **what still works**. The index is on disk, so
browsing is fine and only playback fails. Saying so stops the user reflashing a
card over a loose connector.

# Colour
`{colors.error}` is used for the condition label and the inline `unplayable`
meta, and nowhere else. It is the only hue in the system besides the accent, so
spending it on anything routine would cost it its meaning.

# Do & Don't
- Do say which of browsing and playback still work.
- Do keep a retry on the screen; card errors are usually transient.
- Don't show a raw errno or a file path the user did not choose.
- Don't block browsing because playback broke.

[^theme]: Mockup renderer
[^recalled]: Producer knowledge, unverified against a source
