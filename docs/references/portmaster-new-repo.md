---
type: Reference
title: PortMaster-New repository
description: The submission repo, its required port structure and the tooling that validates a port before review.
resource: https://github.com/PortsMaster/PortMaster-New
tags: [portmaster, external, submission, tooling]
generated: { by: claude-code/claude-opus-5, at: 2026-08-23T17:50:46Z }
stale_after: 2027-02-23
sources:
  - id: pm-new
    resource: https://github.com/PortsMaster/PortMaster-New/blob/main/README.md
    title: PortMaster-New README
---

# Summary
The repository ports are submitted to by pull request. It carries every port's
payload, the runtimes, and the tooling that builds and checks a release.[^pm-new]

# Required port structure
Under `ports/<portname>/`:

| File | Required |
|---|---|
| `port.json` | yes |
| `README.md` | yes |
| `screenshot.jpg` or `.png` | yes |
| `Port Name.sh` | yes, capitalised, ending `.sh` |
| `<portname>/` including `licenses/` | yes |
| `cover.jpg` or `.png` | no |
| `gameinfo.xml` | no |

The port directory name must start with a lowercase letter or digit and contain
only lowercase letters, digits, periods and underscores, and must be unique
across the catalogue.

# Tooling
| Command | Purpose |
|---|---|
| `tools/prepare_repo.sh` | fetch current release-system files after cloning |
| `python3 tools/build_release.py --do-check` | validate a port against the standards |
| `python3 tools/build_release.py` | build release zips into `releases/` |
| `tools/build_data.py` | split any file over ~90 MB into 50 MB chunks |

Generators exist for two of the required files: a `port.json` builder at
`portmaster.games/port-json.html` and a `README.md` builder at
`portmaster.games/port-markdown.html`.

# Review note
The README asks submitters to compare their launch script against recently
merged ports of a similar type and to remove logic that does not appear in
them unless there is a specific reason. Reviewers ask about non-standard logic.

Applied in [PortMaster submission](../publishing/portmaster-submission.md).

[^pm-new]: PortMaster-New README
