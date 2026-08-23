---
type: Checklist
title: Release checklist
description: What must be true before a build is published anywhere.
tags: [publishing, quality, checklist]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:50:46Z }
sources:
  - id: pm-new
    resource: https://github.com/PortsMaster/PortMaster-New/blob/main/README.md
    title: PortMaster-New README
  - id: recalled
    resource: producer knowledge at 2026-08-23, not read from a source
    title: Producer knowledge
---

Applies to a [sideload](sideloading.md) release and a
[catalogue submission](portmaster-submission.md) alike. A sideload has no
reviewer, so the list matters more there, not less.

# Build
- [ ] `tools/build_release.py --do-check` passes with no warnings[^pm-new]
- [ ] The published zip is the one `build_release.py` produced, not a hand-made one
- [ ] Binary is stripped, and `licenses/` carries the Selawik OFL text and every
      decoder licence
- [ ] `port.json` genre is from the closed vocabulary — `other`, never `utility`

# Verified without hardware
- [ ] [Golden images](../verification/golden-images.md) pass on all four device profiles
- [ ] [The WAV sink](../verification/audio-wav-sink.md) shows no gapless discontinuity
      and no ring-buffer underruns

# Verified on hardware
The short list that cannot be checked any other way:

- [ ] Audio latency is acceptable and no underruns occur under real scheduling
- [ ] Buttons map correctly, including the vendor A/B swap
- [ ] The app survives a sleep and resume cycle
- [ ] Battery drain during screen-off playback is sane
- [ ] First-run scan of a real card completes without blocking the UI

# Documentation
- [ ] `README.md` states where the user puts music, mirroring how
      [the GMU port](../references/gmu-port.md) uses `attr.inst`
- [ ] The release note gives both autoinstall paths, not just one
- [ ] `screenshot.jpg` is a real screen, 4:3, at least 640x480

# The one that is easy to skip
Install the artifact on a clean card and run it as a stranger would, with no
config left over from development. Most first-release failures are a missing
directory or a permission the development device happened to already
have.[^recalled]

[^pm-new]: PortMaster-New README
[^recalled]: Producer knowledge, unverified against a source
