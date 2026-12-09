# Agent clone recipe

_Created: 09-12-2026 · Last updated: 09-12-2026_

csl-orig is a 1.4 GB data store (`v02/` ~405 MB of dictionary sources, `.git`
~840 MB after `git gc`). An agent that needs ONE dictionary — a correction, a
per-dict generate run, a markup audit — must not clone everything. Use a
partial + sparse clone.

## Quick recipe (verified 09-12-2026 against the GitHub remote, git 2.56)

```bash
# Full history (commits + trees), no file contents; near-empty working tree
git clone --filter=blob:none --sparse https://github.com/sanskrit-lexicon/csl-orig.git
cd csl-orig

# Materialise exactly one dictionary (cone mode: just this directory)
git sparse-checkout set v02/mw
```

Measured on the live remote: clone in **5.8 s**; with `v02/snp` materialised
the whole clone is **2.0 MB** on disk (vs 1.4 GB full); adding `v02/nmmb`
brings it to 2.2 MB.

## What each piece does

| Piece | Effect |
|---|---|
| `--filter=blob:none` | Partial clone: file *contents* (blobs) are omitted; commits and directory trees are fetched. A blob is fetched the first time it is checked out or read. |
| `--sparse` | The initial checkout is sparse (root files only). |
| `git sparse-checkout set <path>` | Restricts the working tree to that path (cone mode) and fetches only its contents. |

## Common operations

```bash
git sparse-checkout add v02/pwg     # bring in another dictionary on demand
git sparse-checkout list           # what is materialised now
git log --oneline -- v02/mw         # history works offline (trees are local)
git sparse-checkout disable        # give up sparseness: materialises everything (~1.4 GB)
```

## Variants

- **Full working tree, fast clone:** drop `--sparse`:
  `git clone --filter=blob:none <url>` — contents stream in lazily as files
  are read.
- **No history at all:** `git clone --depth=1 <url>`.
- **Scripts and hooks:** root-level files (`scripts/`, `.githooks/`) are
  always present in cone mode; `scripts/install-hooks.sh` works unchanged.

## Caveats

- Needs git ≥ 2.25 for cone-mode sparse-checkout, and a remote that supports
  filtering (GitHub does).
- Offline, reading a never-fetched file fails until the promisor remote is
  reachable again.
- Repo-wide scans (`grep -r`, whole-corpus builds) silently trigger mass lazy
  fetches; for pipeline work that touches every dictionary use a full clone
  or `git sparse-checkout disable`.
- The correction lane needs the target dictionary materialised
  (`v02/<dict>/` includes its `update/` tooling) plus the sibling repos the
  workflow names.

## When not to use this

- Org-wide censuses or cross-dictionary scripts.
- Anything that must run offline after the clone.
- CI jobs: they already check out only what they need per job.

---

_Dr. Mārcis Gasūns_
