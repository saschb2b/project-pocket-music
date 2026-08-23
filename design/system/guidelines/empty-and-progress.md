---
type: Guideline
title: Empty and progress states
description: What a screen must do when there is nothing to show yet.
tags: [guideline, empty-state, onboarding, progress]
examples: [empty-and-progress.example.html]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T18:20:00Z }
sources:
  - id: theme
    resource: design/mockup/pmui/utility.py in this repository, read 2026-08-23
    title: Mockup renderer utility screens
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

**An empty state names the next action and where to perform it. A progress
state says what is happening, how far along it is, and what the user may do
meanwhile.**

Neither is allowed to be a shrug. "No music found" with nothing else is the
most common failure in handheld software, and it is the first screen a new user
sees.

# Empty
The no-music screen carries four things, in this order:

1. A `micro` label naming the condition — `NO MUSIC YET`.
2. A `hero` line naming the action, phrased as an instruction to the person:
   *Put some albums on the card*.
3. **The literal path**, in `{colors.accent}` on a raised panel. This is the
   load-bearing element. A user who has just flashed a card does not know where
   this app looks, and a screen that omits the path sends them to a forum.
4. What formats work, and how to change the folder.

That path string is the same fact a PortMaster port carries in its `inst`
field, so the two must not disagree. If the default folder changes, both
change.[^recalled]

# Progress
First-run scanning gets a full screen because there is genuinely nothing to
browse. It shows the running count, a progress line, the folder currently being
read, and — the part that matters — **an explicit invitation to start
listening**. A scan over thousands of files on slow storage takes minutes; a
progress bar with no escape reads as a lock screen.

Every subsequent scan is a strip on [songs](../patterns/songs-list.md) instead,
because by then there is a library to show.

# The rule underneath
A state with nothing to display still has the user's full attention. It is the
cheapest place in the app to answer a question, and the most expensive place to
say nothing.

# Do & Don't
- Do give the exact path, not "your music folder".
- Do say playback can start before a scan finishes, if it can.
- Don't animate a spinner with no count. Unbounded progress on slow storage is
  indistinguishable from a hang.
- Don't use an illustration where a path would fit. These panels are small and
  the user came here with a question.

[^theme]: Mockup renderer utility screens
[^recalled]: Producer knowledge, unverified against a source
