---
type: Procedure
title: PortMaster submission
description: Getting a port merged into the PortMaster catalogue, from fork to crew review.
resource: https://github.com/PortsMaster/PortMaster-New
tags: [publishing, portmaster, submission]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:50:46Z }
sources:
  - id: pm-new
    resource: https://github.com/PortsMaster/PortMaster-New/blob/main/README.md
    title: PortMaster-New README
  - id: pm-porting
    resource: https://portmaster.games/porting.html
    title: PortMaster porting guidelines
  - id: ports-json
    resource: https://raw.githubusercontent.com/PortsMaster/PortMaster-Info/main/ports.json, read 2026-08-23
    title: PortMaster catalogue metadata
---

Merging into the catalogue means the port appears in the PortMaster application
on every supported firmware, which is the whole reason
[PortMaster](../platforms/portmaster.md) is the
[first target](../decisions/first-target-rocknix.md). Until then, users install
by [sideloading](sideloading.md).

# Will they take a music player?
Yes. The published guidelines describe five categories and all five are
games,[^pm-porting] but the catalogue itself settles it: of 1,406 ports, the
closed genre vocabulary has no `utility` entry, and non-game applications ship
under `other`.[^ports-json] The precedent is
[the GMU port](../references/gmu-port.md) — the incumbent handheld music player,
`genres: ["other"]`, `arch: ["aarch64"]`.

That is the same category and the same architecture Pocket Music targets, so the
question is settled by example rather than by policy.

# Workflow
1. Fork [PortsMaster/PortMaster-New](https://github.com/PortsMaster/PortMaster-New),
   then **disable GitHub Actions on the fork**.[^pm-new]
2. Clone with sparse checkout — the repo carries every port's payload and a full
   clone is not worth it.
3. Run `tools/prepare_repo.sh` from the repo root to pull the current release
   system files.
4. Create `ports/pocketmusic/` following the structure in
   [PortMaster port](../packaging/portmaster-port.md).
5. Validate: `python3 tools/build_release.py --do-check`. This checks the
   required files are present and warns on problems.
6. Build test zips: `python3 tools/build_release.py`, output in `releases/`.
   Install one through the [sideloading](sideloading.md) path and confirm it
   runs before opening anything.
7. Open a pull request. PortMaster crew members review it.

Any single file over ~90 MB must be split by `tools/build_data.py` into 50 MB
chunks before committing.[^pm-new] Pocket Music will not approach that; the
binary and Selawik together are a couple of megabytes.

# The review expectation
Reviewers compare the launch script against recently merged ports of a similar
type and ask why any non-standard logic exists. A script that is significantly
longer than its peers, or that adds steps no merged port uses, gets
questioned.[^pm-new]

The practical consequence: read two or three recently merged ports before
writing the script, not just the packaging guide.
[The GMU port](../references/gmu-port.md) is the closest analogue but is not
recent, so check its launch-script idioms against something merged lately.

# Before submitting
Work through the [release checklist](release-checklist.md).

[^pm-new]: PortMaster-New README
[^pm-porting]: PortMaster porting guidelines
[^ports-json]: PortMaster catalogue metadata
