# Decisions

* [First target is a PortMaster port on ROCKNIX](first-target-rocknix.md) - Ship aarch64 through PortMaster before any MinUI pak, because one package covers six firmwares and needs no SDL 1.2 backend.
* [C99 with software rendering](c99-software-rendering.md) - Write in C99 and draw into an application-owned surface, because that is the only combination that spans SDL 1.2 devices, SDL2 devices and a headless harness.
* [Design-only phase](design-only-phase.md) - Settle the design in the mockup renderer before writing any C, so no toolchain is on the critical path.
