# Working in this repo

Pocket Music is a Zune/iPod-styled audio player for retro handhelds running
custom firmware. Read this before changing anything.

## The one thing that matters most

Most of this repo's knowledge lives in **two conformant bundles**, not in prose:

| Path | Format | Holds |
|---|---|---|
| `docs/` | [OKF](https://github.com/GoogleCloudPlatform/knowledge-catalog) v0.2 | platforms, device budgets, architecture, packaging, publishing, verification, decisions |
| `design/system/` | [ODSF](https://github.com/saschb2b/Open-Design-System-Format) v0.2 | design tokens, components, patterns, guidelines, runnable examples |

They are the source of truth. If you learn something durable while working
here, it belongs in a bundle — not in a comment, not in a chat reply, and not
in a new top-level markdown file.

**Keep them conformant as you go.** Both formats have an implicit-mode
contract: editing knowledge without the bookkeeping is how bundles rot.

## Before you commit

```bash
./tools/validate-bundles.sh
```

Both bundles must pass under `--strict` with zero warnings, no orphans and no
broken links. The validators ship with the `okf` and `odsf` skills rather than
being vendored here; the script finds them, or tells you how to get them.

## The sync contract

### When you change a concept

1. **Refresh `generated`** on every concept you materially changed — both `by`
   and `at`, since the actor may differ from last time. A meaning-preserving
   transform (a link-form fix, punctuation) updates `log.md` and leaves
   `generated` alone; a prose rewrite refreshes it.
2. **Append to `log.md`** in that bundle, newest first, dated `YYYY-MM-DD`,
   tagged `Creation` / `Update` / `Deprecation`.
3. **Refresh the index listing.** Each `index.md` bullet must repeat the target
   concept's `description` verbatim — `okf-validate --drift` fails otherwise.
   Do not hand-edit; regenerate with `python tools/okf-index.py <bundle>`.
4. **Add links** whenever you create a relationship. Every concept needs at
   least one concept-to-concept link, in or out. A link from an `index.md` does
   not count; index files are reserved, not concepts.
5. **Drop `verified`** from any concept whose meaning you changed. That event
   confirmed text that no longer exists.

### Actors

Every identity field uses one convention:

- `claude-code/<model-id>` or `<producer>/<version>` for an agent or tool
- `human:<id>` for a person
- `process:<id>` for automation

Never write `human:` for content an agent produced — consumers compute a trust
tier from that prefix, and mislabelling it destroys the signal. Never seed a
`verified` entry to make a bundle look better; omit it. Nothing here has been
human-verified yet, which is the honest state.

### Sources

Every factual claim needs a `sources` entry or an explicit user decision.
Something you supplied from your own knowledge rather than read gets its own
entry whose `resource` is a scope descriptor, not a link:

```yaml
  - id: recalled
    resource: producer knowledge at YYYY-MM-DD, not read from a source
    title: Producer knowledge
```

That is what lets a reader tell recalled from read, and re-check only the
second.

### Links

Use **relative** targets (`customers.md`, `../tables/events.md`). The
spec-recommended bundle-absolute form (`/tables/customers.md`) 404s on GitHub.
Relative links break when a file moves, so re-run the validator after any move.

## Design tokens: the known drift risk

Tokens exist in **three** places and only one is canonical:

```
design/system/foundations/*.md   tokens: frontmatter   <- source of truth
design/system/styles/tokens.css  mechanical projection (a.b -> --a-b)
design/mockup/pmui/theme.py      the renderer's copy
```

Changing a token means changing all three. The ODSF `edit` ripple also reaches
`styles/components.css`, the affected `*.example.html`, the component's
`# Variants & States` table, each touched concept's `generated`, and `log.md`.

This duplication is a real defect, not a design. The fix is to have the mockup
renderer parse the bundle's token frontmatter directly. Until then, treat a
token change as a multi-file edit and verify with:

```bash
python design/mockup/render.py --sheet
```

## Where new knowledge goes

- Design knowledge an agent builds UI from (a token, a component spec, a
  do/don't rule) → `design/system/`, ODSF, with an example asset.
- Engineering knowledge an agent reads (a device budget, a packaging contract,
  a procedure, a decision) → `docs/`, plain OKF.
- Neither → `README.md`. It is human prose and deliberately **not** a bundle,
  as is this file. Both skills guard against converting human-facing documents,
  and a `README.md` placed inside a bundle would be read as a malformed concept.

External documentation you rely on becomes a `type: Reference` concept under
`references/` with its URL in `resource`. Absorb the substance into the body so
the bundle stands alone offline — a summary that defers to the live link is a
stub.

## Repo layout

```
docs/                 OKF bundle
design/system/        ODSF bundle
design/mockup/        Python renderer: screens and motion studies
design/out/           generated PNGs and GIFs (committed, for review)
tools/                validate-bundles.sh, okf-index.py
```

```bash
python design/mockup/render.py --sheet     # all screens, all device profiles
python design/mockup/motion.py             # transition studies as GIF/WebP
```

## State of the project, so you do not assume otherwise

- **No C code exists.** The architecture in `docs/architecture/` is designed,
  not written. Do not describe it as implemented.
- **No toolchain.** Docker Desktop is installed on the author's machine but its
  engine does not start, and no WSL distro is registered. `docs/roadmap.md`
  treats this as the gate on device code.
- **Design-only phase**, deliberately. Iteration happens in the mockup
  renderer. See `docs/decisions/design-only-phase.md`.
- **First shipping target** is a PortMaster port on ROCKNIX, aarch64. Not
  MinUI, not Android. See `docs/decisions/first-target-rocknix.md`.
- **Nothing has been run on hardware.** Any claim about latency, button feel or
  battery is untested.

## Conventions

- Prose is plain and specific. No marketing register, no throat-clearing, no
  summary paragraphs restating what was just said.
- Prefer the sharpest markdown form for a fact: a table for field-by-field
  facts, a definition list for terms, Mermaid for topology, TeX for formulas, a
  task list for stateful checklists.
- Commit messages say what changed and why, including what the change
  disproved.
