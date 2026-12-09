# CLAUDE.md

_Created: 14-06-2026 · Last updated: 09-12-2026 (agent clone recipe pointer)_

**csl-orig** is the Cologne Digital Sanskrit Dictionaries **data store**.
Canonical digitised text lives at [`v02/<dict>/<dict>.txt`](https://github.com/sanskrit-lexicon/csl-orig/tree/main/v02)
(SLP1, one record per `<L>`…`<LEND>`). It is not a generator and not a web
frontend.

## How to run

Cloning for ONE dictionary? Use the slim partial + sparse recipe in
[docs/AGENT_CLONE_RECIPE.md](https://github.com/sanskrit-lexicon/csl-orig/blob/main/docs/AGENT_CLONE_RECIPE.md)
(measured 5.8 s / 2.0 MB vs 1.4 GB for a full clone) instead of cloning the
whole data store.

Agents **never commit or push dictionary source** under `v02/` — not even a
one-line dictionary fix. Prepare the change locally, XML-validate, then
queue. Delivery is one consolidated source PR at most ~monthly.

This file (`CLAUDE.md`) is a meta-doc, not dictionary text: land it via a
GitHub PR, never a direct push to `main`.

1. Express the edit as an `updateByLine.py` change file (UTF-8, **no BOM**):
   ```
   1234 old exact original line text here
   1234 new exact replacement line text here
   ```
   `ins` inserts after; `del` deletes. `;` starts a comment.
2. Validate XML **before** queueing (from sibling
   [csl-pywork](https://github.com/sanskrit-lexicon/csl-pywork) `v02/`):
   `sh generate_dict.sh <dict> tempparent/<dict>` then
   `sh xmlchk_xampp.sh <dict>`. On Windows without XAMPP / `xmllint`,
   [`make_xml.py`](https://github.com/sanskrit-lexicon/csl-pywork/blob/main/v02/makotemplates/pywork/make_xml.py)
   printing `All records parsed by ET` is the validate signal.
3. Park the validated change with
   [`/cologne-correction-queue`](https://github.com/gasyoun/claude-config/blob/main/commands/cologne-correction-queue.md).
   Ship the monthly bundle with
   [`/cologne-batch-pr`](https://github.com/gasyoun/claude-config/blob/main/commands/cologne-batch-pr.md).

The eight-stage snapshot → apply → regenerate → validate → audit sequence is
documented once:
[csl-corrections/docs/correction-workflow.md](https://github.com/sanskrit-lexicon/csl-corrections/blob/main/docs/correction-workflow.md).
Do not invent a second workflow.

## CI

[`.github/workflows/`](https://github.com/sanskrit-lexicon/csl-orig/tree/main/.github/workflows)
— none of these jobs edit dictionary source in this repo:

1. **encoding-guard** — BOM / invalid-UTF-8 gate
   ([`scripts/check_encoding.py`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_encoding.py));
   fires on any push/PR touching `v02/**/*.txt` or the guard script itself
   (push also triggers on `scripts/check_encoding.py` and this workflow's own
   YAML). A red run means the source bytes are broken — fix locally, never
   patch on `main`.
2. **Generate Dictionary** — manual (`workflow_dispatch`) per-dictionary
   regeneration through csl-pywork templates; uploads `pywork/` + `web/`
   artifacts.
3. **Regenerate hwnorm1.sqlite** — weekly (Sun 05:00 UTC) or manual.
4. **Generate and Sync Stardict Files** — when `v02/**` lands on `main`,
   rebuilds and syncs StarDict files downstream
   ([cologne-stardict](https://github.com/sanskrit-lexicon/cologne-stardict),
   [stardict-sanskrit](https://github.com/indic-dict/stardict-sanskrit)).
5. Dependabot PRs auto-merge when green.
6. **guard-backstop** — CI backstop for the opt-in `.githooks/pre-commit`
   guard ([`scripts/install-hooks.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/install-hooks.sh)):
   encoding guard over **all** canonical sources (scan-all), canonical
   deletion/rename guard vs the diff base, and the generate_dict pipeline for
   every touched dictionary; fires on any push/PR touching `v02/**`, the
   guard scripts, or `.githooks/`.
7. **Static checks** — pinned `actionlint` over the workflow YAML (schema,
   expressions, embedded shell at warning severity) + pinned `shellcheck`
   over `scripts/` and `.githooks/` + the repo's pre-commit hygiene hooks
   (check-yaml, EOF, trailing whitespace, merge conflicts) + the default ruff
   rule set over `scripts/` + the Markdown link guard over all docs + the
   workflow-logic scenario suite, each with a seeded-defect negative control
   ([`static-checks.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/static-checks.yml)).
8. **Validate all XML** — weekly (Mon 04:00 UTC) + manual: the generate
   pipeline for EVERY canonical dictionary via
   `scripts/check_generate_dict.sh --all`, with a corrupted-source negative
   control ([`validate-all-xml.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/validate-all-xml.yml)).

## Do not

- Commit or push dictionary source under `v02/` (the org fence on csl-orig).
- Write files with `utf-8-sig` (a UTF-8 BOM). After a write:
  `python -c "with open(f,'rb') as x: print(x.read(3).hex())"` must not start
  `efbbbf` (the pre-commit gate enforces this for every non-`v02` file;
  `check_encoding.py` owns canonical dictionary sources).
- Comment on Cologne issues unless a human asked (maintainer-noise rule).
- Treat csl-corrections [`<dict>_printchange.txt`](https://github.com/sanskrit-lexicon/csl-corrections) as a digital/markup fix log — it records deviations from the scanned print. Those files are not in this repo.

## Primer

Encodings, `key1`/`key2`, SLP1/IAST/Devanāgarī, and the broken
`iast_to_devanagari` trap:
[SANSKRIT_CONTEXT_PRIMER.md](https://github.com/gasyoun/github-spine/blob/main/SANSKRIT_CONTEXT_PRIMER.md).

Issues: this repo is a **data-store** in the
[tooling runbook](https://github.com/sanskrit-lexicon/csl-observatory/blob/main/runbook/cologne-tooling-runbook.md)
(types `bug` / `feature` / `infrastructure` / …). Digitisation issues that
still land here (`link-target`, `text-correction`, `encoding`, …) use
[`/cologne-issue-runbook`](https://github.com/gasyoun/claude-config/blob/main/commands/cologne-issue-runbook.md).
Live labels mix both; do not recopy either table into this file.

_Dr. Mārcis Gasūns_
