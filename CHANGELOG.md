_Created: 30-06-2026 · Last updated: 10-11-2026_

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Audited (nightly bug hunt)
- **Bug hunt 06-11-2026** ([`BUGHUNT-FINDINGS-csl-orig-06.11.2026.md`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/BUGHUNT-FINDINGS-csl-orig-06.11.2026.md)): 0 HIGH · 1 MEDIUM · 3 LOW over the code surface (`scripts/`, `.githooks/`, `.github/workflows/`). MEDIUM: shell-injection shape (unenv-routed `${{ }}` interpolation) + unpinned floating-tag `tj-actions/changed-files@v47` in the StarDict sync workflow. LOW: malformed bot commit email (`drdhaval2785gmail.com`, missing `@`), `git diff --quiet` gates blind to untracked files in the weekly hwnorm1 pipeline, and CI `ack-deletion:` lines truncating multi-path acks to the first path. Secret sweep clean; guard suite 10/10 green; no auto-fix (nothing HIGH), no GTD row.

### Fixed
- **PD sources staged where the pipeline reads them**: `generate_orig.sh` reads PD from `csl-orig/v02/pd/` (inventory: `pd.txt`, `pd-meta2.txt`, `pdheader.xml`, `pd_hwextra.txt`), but the weekly workflow staged them under `sanskrit-lexicon/pd/orig/`, so `generate_dict.sh pd` failed and hwnorm1's hardened `redo.sh` died on the missing `pdhw2.txt` (10-12-2026). The fetched files are now copied into the ephemeral runner checkout (never committed) and `pd_hwextra.txt` is placed in both locations.
- **Weekly hwnorm1 lane: transient PD download failure hardened** (the 06-12-2026 scheduled run went red at `Fetch data of PD dictionary`, unzip exit 9): [`regenerate-hwnorm1-sqlite.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/regenerate-hwnorm1-sqlite.yml) now fetches with `curl -fL --retry 5 --retry-delay 15 --retry-max-time 300 --retry-all-errors`, so a network hiccup is retried and a real failure surfaces as curl's error instead of a confusing unzip exit 9. The Cologne server intermittently answers **HTTP 500 to GitHub runner IPs** (200 from other networks, 10-12-2026), hence the minutes-long budget. Verified: the URL serves the 19 MB zip and a 404 fails loudly without writing a bogus zip.
- **`validate-all-xml` negative control corrected**: corrupting a dictionary source does not reliably fail the pipeline (truncated and malformed trailing records both pass, verified 09-12-2026), so the control now drives a stub pipeline through the documented `CSL_ORIG_PYWORK_V02` test seam ([`check_generate_dict.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_generate_dict.sh)) and asserts the red-line + `SUMMARY ... FAILED` failure path.
- **Shellcheck findings cleared so the new static gate starts green**: `cd` without `|| exit` in [`.githooks/pre-commit`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.githooks/pre-commit), an unused `read` field in [`check_deletions.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_deletions.sh), indirect `$?` checks plus a pipefail-racy `grep -q` pipeline in [`test_pre_commit_guard.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/test_pre_commit_guard.sh), and the quoted `[[ =~ ]]` pattern in [`update-stardict.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/update-stardict.yml) (now a `case` membership test). The guard suite still passes all scenarios.
- **StarDict sync workflow hardened** (bug hunt 06-11-2026 MEDIUM-1): [`update-stardict.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/update-stardict.yml) detects changed `v02/` files with plain `git diff` instead of the floating-tag `tj-actions/changed-files@v47` (a compromised-tag risk in a workflow that later holds `secrets.PAT_TOKEN` with write access), and the changed-file list reaches the shell through `env:` instead of direct `${{ }}` interpolation (CWE-78 shape).
- **Bot commit email fixed** (bug hunt 06-11-2026 LOW-1): `"drdhaval2785gmail.com"` → `"drdhaval2785@gmail.com"` in the StarDict sync workflow.
- **hwnorm1 pipeline commit gates no longer blind to untracked files** (bug hunt 06-11-2026 LOW-2): the three `git diff --quiet` gates in [`regenerate-hwnorm1-sqlite.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/regenerate-hwnorm1-sqlite.yml) now test `git status --porcelain`, so a week whose regeneration produces only untracked (non-ignored) files no longer reports "No changes" and silently skips the whole publish chain.
- **CI `ack-deletion:` parsing no longer truncates multi-path acks** (bug hunt 06-11-2026 LOW-3): [`guard-backstop.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/guard-backstop.yml) captures every path after the marker instead of the first token only; proved by replay: `ack-deletion: v02/aaa/aaa.txt v02/bbb/bbb.txt` now acknowledges both paths (the old regex left the second deletion unacked and the guard failed).
- **updateByLine.py defects cleaned with byte-identical outputs** (H7961): the `v02/gra/greek` + `v02/stc/abbrev` twins (kept byte-identical to each other) now use `except IndexError` carrying the lnum context, `sys.exit(1)`, and plain `print(out)` (py3 printed `b'...'` reprs on error paths); the dead duplicate old-line `re.search`, the unreachable second `(not m)/(not m1)` guard and the unused `sep` local are gone. The `transcoder.py` twins lose only their dead `if (False):` debug-writer block (FSM matching, the slp1_deva look-ahead and the deva_slp1 vowel-sign hack untouched), and `v02/pwkvn/update/final.py` the unreachable tail of `unused_transcode_as_misc`. Correction-queue tool outputs are byte-identical (proved by the parity harness).
- **Generate-dict guard now fails on a nonzero pipeline exit** (H4227, H3487
  audit O1 residual): `scripts/check_generate_dict.sh` discarded the
  pipeline's exit status (`|| true`) and keyed only on ANSI-red output, so a
  pipeline that died without emitting its red marker passed as "OK: no red
  lines". The status is now captured and the hook fails on nonzero exit OR
  red lines, printing which of the two fired.
- **Generate-dict guard failure path now shows the pipeline's own output**
  (H3631 audit G1, on top of H4227): on a nonzero exit or red-line hit,
  [`scripts/check_generate_dict.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_generate_dict.sh) now prints the last 40 lines of its ANSI-stripped output
  before the red-line summary — a crash that died without emitting its error
  marker still shows why it died.
- **Encoding guard no longer false-fails on non-dictionary dirs under v02/**
  (H3631 fix pass 07-11): `scripts/check_encoding.py` required a canonical
  `<dict>.txt` in the index for every `v02/<dir>/` carrying staged files, but
  `v02/etymology_stats/` is analysis tooling with no dict source — every
  commit staging its files (e.g. any merge bringing them in) failed
  spuriously. A dir with no canonical source in the index is now skipped with
  a note; unacked deletions/renames of real canonical sources remain covered
  by the stage-0 deletion guard, and suite scenario S8 pins the regression.

### Added
- **Workflow-logic scenario suite** ([`scripts/test_workflow_logic.py`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/test_workflow_logic.py), run by the `workflow-logic` job in [`static-checks.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/static-checks.yml)): extracts the committed workflow snippets at test time (never a copy) and pins them in throwaway git repos — the changed-files base-resolution cascade (`github.event.before`, empty, all-zero, unfetchable, no-parent `ls-files` fallback) and `v02/` output filtering; the ack-deletion extraction (every path on the line, from commit message AND PR body, `all` escape, unacked still fails). 11 scenarios. The workflow-side sibling of the hook's S-suite.
- **Weekly full XML validation** ([`validate-all-xml.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/validate-all-xml.yml) + the new `--all` mode of [`check_generate_dict.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_generate_dict.sh)): runs the generate_dict pipeline for EVERY canonical dictionary source, not just the ones a diff touched (guard-backstop already covers those per PR), with a corrupted-source negative control proving the pipeline refuses bad input. Scheduled Mondays 04:00 UTC + manual dispatch; a red run prints a `SUMMARY` line naming the failed dictionaries. Measured cost: snp 2 s, mw 39 s.
- **Markdown link guard** ([`scripts/check_md_links.py`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_md_links.py), run by the `md-links` job in [`static-checks.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/static-checks.yml) with a seeded-defect negative control): every link target that can be resolved locally must resolve — relative paths, `#anchors` against GitHub-style heading slugs, and full GitHub blob/tree URLs mapped back into this repo (line anchors ignored). External URLs are deliberately not fetched (offline, deterministic); links escaping the repo root are skipped as unverifiable from a clone; fenced and inline code are not links. Whole repo: 26 Markdown files, 0 broken links at landing.
- **Ruff gate beyond F821** (`ruff` job in [`static-checks.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/static-checks.yml)): the default pycodestyle/pyflakes set (`E4,E7,E9,F`) over `scripts/` with the same pinned ruff v0.16.5 as the F821 gate, `--isolated` so no ruff config can change the verdict, plus a seeded-defect negative control. `v02/` stays out of scope by design (dictionary tooling, 149 legacy findings; the F821 gate still covers the whole repo). The one finding it started with (`E401` multiple imports on one line in `scripts/check_encoding.py`) was fixed.
- **Static checks CI** ([`static-checks.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/static-checks.yml)): pinned `actionlint` v1.7.12 (checksum-verified against its release checksums) over every workflow at warning severity, plus pinned `shellcheck` v0.12.0 over `scripts/*.sh` and `.githooks/pre-commit` at full severity — each with a seeded-defect negative control proving the gate refuses bad input instead of merely existing.
- **Agent clone recipe** ([`docs/AGENT_CLONE_RECIPE.md`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/docs/AGENT_CLONE_RECIPE.md) + [metadoc](https://github.com/sanskrit-lexicon/csl-orig/blob/main/docs/AGENT_CLONE_RECIPE.meta.md)): partial (`--filter=blob:none`) + sparse (cone-mode) clone for agents that need one dictionary — measured live against the GitHub remote: 5.8 s and 2.0 MB on disk vs 1.4 GB for a full clone; covers the day-to-day `sparse-checkout` operations, the full-tree and no-history variants, and when NOT to use it. [CLAUDE.md](https://github.com/sanskrit-lexicon/csl-orig/blob/main/CLAUDE.md) "How to run" points at it.
- **Offline parity harness for the update tooling** ([`scripts/update_tooling_parity.py`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/update_tooling_parity.py)) (H7961): runs the `origin/main` copies (via `git show`) and the working-tree copies on committed fixtures — new/ins/del + old-text-mismatch + lnum-overflow for `updateByLine.py`, slp1_deva look-ahead and deva_slp1 vowel-sign strings for `transcoder_processString` — and diffs outputs byte-for-byte against committed old-code goldens; 72 checks green at landing.
- Canonical deletion/rename guard ([`scripts/check_deletions.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_deletions.sh)): deleting or renaming a `v02/<dict>/<dict>.txt` source now fails the commit unless explicitly acknowledged (`CSL_ORIG_ACK_DELETION`, or `ack-deletion:` lines in CI) — H3632 finding O3/O4
- CI backstop ([`.github/workflows/guard-backstop.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/guard-backstop.yml)): replicates both hook stages (encoding guard + per-dict generate pipeline, plus the deletion guard against the diff base) so hook-less clones are still gated on every `v02/`-touching push/PR — H3632 finding O10 gap
- Guard scenario test suite ([`scripts/test_pre_commit_guard.sh`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/test_pre_commit_guard.sh)): partial staging, deletion, rename, zero-`<LEND>`, and clone-move scenarios in a throwaway mini-clone

### Changed
- **BOM gate for non-`v02` files**: the pre-commit gate now runs `fix-byte-order-marker` over every non-`v02` file ([`.pre-commit-config.yaml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.pre-commit-config.yaml)), so a UTF-8 BOM in Markdown/JSON/YAML/scripts is refused in CI (the `v02/` exclusion stays: [`check_encoding.py`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/scripts/check_encoding.py) owns canonical dictionary sources). Seeded-defect control: a BOM'd file fails the hook; census at landing: zero BOMs in the tree.
- **The pre-commit hygiene hooks now actually run in CI**: the `pre-commit` job in [`static-checks.yml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.github/workflows/static-checks.yml) runs pinned `pre-commit` v4.7.0 over all files with a seeded-defect negative control per hook. [`.pre-commit-config.yaml`](https://github.com/sanskrit-lexicon/csl-orig/blob/main/.pre-commit-config.yaml) documents its exclusions (`v02/` is the correction lane's product; the parity fixtures are byte-level test inputs) and `check-merge-conflict` gained `--assume-in-merge` so committed conflict markers are caught outside a merge state. Legacy trailing whitespace in two workflows and one missing final newline in `v00/updateDistinctData.sh` were fixed to start the gate green.
- Pre-commit encoding guard validates **staged blobs** (`git show :v02/...`) instead of worktree bytes, so partial `git add -p` staging cannot commit unchecked content — H3632 finding O6
- `generate_dict.sh` smoke-test refuses to run when staged bytes differ from the worktree (the pipeline reads worktree bytes and would bless uncommitted content) — H3632 finding O6
- A canonical source with **zero `<LEND>` lines is now a failure** instead of a vacuous pass — H3632 finding O5
- Hook install switched to `git config core.hooksPath .githooks` (relative path survives clone moves; the old absolute symlink went stale silently); hook moved `hooks/` → `.githooks/` — H3632 finding O10

## [0.1.0] - 2026-06-30

### Added
- Initial release of csl-orig Cologne Digital Sanskrit Dictionaries source repository
- Comprehensive dictionary collections (AP90, BOR, GRA, INM, MW, PWG, PW, PWK, SCH, SHS, SKD, WIL)
- UTF-8 encoded source files with standardized markup

### Changed
- Branch reference updates: master → main for default-branch rename preparation

### Fixed
- SKD Sāyaṇa commentator attribution corrections (sAyanaH → sAyaNaH)
- INM Cologne #179 corrections
- SCH double-space normalization (DEV27)
- SKD local-dev fixes (csl-ldev#12)
- MWS issue #1060 fixes
- SHS bracket-infix k1/k2 metaline patterns (COLOGNE#430, COLOGNE#181)

### Deprecated

### Removed

### Security

_Dr. Mārcis Gasūns_
