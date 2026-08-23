## 2026-08-23
* **Creation**: Added `non-goals`, splitting excluded features into never and not-yet so the exclusions are decisions rather than oversights.

## 2026-08-23
* **Creation**: Added `architecture/album-art` (sources, cache, non-square art, and the no-art path) and `architecture/input` (SDL logical buttons versus printed labels, where the mapping comes from per packaging target, and why volume cannot be assumed).

## 2026-08-23
* **Update**: Added a `publishing/` section covering PortMaster submission, sideloading, MinUI distribution and a release checklist. The bundle previously documented how to build a package and never how anyone else installs it.
* **Update**: Corrected `packaging/portmaster-port`. The catalogue metadata read on 2026-08-23 shows `genres` is a closed vocabulary with no `utility` value, and that `gameinfo.xml` and `cover` are optional rather than required. Added the `inst`, `rtr`, `porter`, `reqs`, `items_opt` and `image` fields, which the packaging guide does not document.
* **Creation**: Added `references/gmu-port` and `references/portmaster-new-repo`. GMU is the working precedent that PortMaster accepts a non-game music player.

* **Creation**: Restructured the five narrative design documents into an OKF v0.2 bundle of 30 concepts across platforms, devices, architecture, packaging, verification, decisions and references. Facts were carried across unchanged; the design-language document moved to the ODSF bundle at `design/system/` rather than into this bundle, because it is design knowledge an agent builds from rather than engineering knowledge it reads.
* **Creation**: Recorded the decisions taken in the 2026-08-23 session: PortMaster on ROCKNIX as first shipping target, and a design-only phase until the design settles.
