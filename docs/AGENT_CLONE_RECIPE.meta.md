# AGENT_CLONE_RECIPE.md — metadoc

_Created: 09-12-2026 · Last updated: 09-12-2026_

Companion record for
[docs/AGENT_CLONE_RECIPE.md](https://github.com/sanskrit-lexicon/csl-orig/blob/main/docs/AGENT_CLONE_RECIPE.md).

## Purpose

How an agent clones this 1.4 GB data store without paying for all of it: a
partial (`--filter=blob:none`) + sparse (cone-mode) clone, the day-to-day
sparse-checkout operations, the variants (full tree lazily, no history), and
the cases where the slim recipe is the wrong tool. Every number in it was
measured live against the GitHub remote on 09-12-2026, not estimated.

## Audience

- An agent or contributor working on ONE dictionary (corrections, per-dict
  generate, markup audits).
- A new maintainer setting up a first clone on a slow link.

## Provenance

Authored 09-12-2026 by SubQ Savant 1.4 Free (`opencode-go/subq-savant-1.4-free`)
during the csl-orig optimisation pass that also fixed the 06-11-2026 bug-hunt
findings. The recipe was verified in a throwaway clone against
`https://github.com/sanskrit-lexicon/csl-orig.git` (git 2.56.0): clone 5.8 s,
2.0 MB with one dictionary materialised, 2.2 MB with two. Shipped as a
doc-only PR per the csl-orig discipline note (no `v02/` contact).

## Ranked improvement backlog

| # | Item | Status |
|---|---|---|
| 1 | Point CLAUDE.md's "How to run" at this recipe | done in the same PR |
| 2 | Re-measure and bump the numbers when the repo size changes materially | open |

## Known limitations

- Sizes are the 09-12-2026 state; the repo grows with every dictionary batch.
- Only the check-out side is covered; CI checkout strategy is each workflow's
  own business.
- No Windows-specific variant is documented (the commands are transport-level
  and identical; `git` for Windows ships the same features).

## Related documents

- [CLAUDE.md](https://github.com/sanskrit-lexicon/csl-orig/blob/main/CLAUDE.md) — agent rules for this repo
- [README.md](https://github.com/sanskrit-lexicon/csl-orig/blob/main/README.md) — repo overview
- [docs/CORRECTION_MANUAL.md](https://github.com/sanskrit-lexicon/csl-orig/blob/main/docs/CORRECTION_MANUAL.md) — the correction lane this recipe feeds
- [git partial clone docs](https://git-scm.com/docs/partial-clone) · [git sparse-checkout docs](https://git-scm.com/docs/git-sparse-checkout)

## Revision history

| Date | Change | By |
|---|---|---|
| 09-12-2026 | Initial version | SubQ Savant 1.4 Free (`opencode-go/subq-savant-1.4-free`) |

---

_Dr. Mārcis Gasūns_
