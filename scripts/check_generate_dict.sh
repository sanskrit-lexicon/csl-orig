#!/usr/bin/env bash
# scripts/check_generate_dict.sh
# Pre-commit hook: for each dict with staged changes under v02/<dict>/,
# runs the full generate_dict.sh pipeline from ../csl-pywork/v02 and
# fails if the pipeline exits nonzero OR produces red-line (ANSI \033[31m)
# output.
#
# Called by pre-commit with the list of staged file paths as arguments
# (pass_filenames: true).  The outdir convention matches the project:
#   cd ../csl-pywork/v02 && sh generate_dict.sh <dict> ../../<dict>
# which targets the sibling directory /path/to/sanskrit-lexicon/<dict>.
#
# --all mode (weekly full validation, validate-all-xml.yml):
#   scripts/check_generate_dict.sh --all [dict...]
# iterates EVERY canonical source in the index (or only the named dicts),
# creates each outdir itself and prints a pass/fail SUMMARY at the end.
# Exit 0 only if every dictionary passed.
# CSL_ORIG_PYWORK_V02 overrides the csl-pywork/v02 location (test seam used
# by the workflow's negative control; default is the sibling checkout).

set -uo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
PYWORK_V02="${CSL_ORIG_PYWORK_V02:-$REPO_ROOT/../csl-pywork/v02}"

# --all [dict...]: validate every canonical source (or the named subset)
mode=paths
if [ "${1:-}" = "--all" ]; then
    mode=all
    shift
fi

# ---------------------------------------------------------------------------
# Prerequisite check — hard block if csl-pywork is absent
# ---------------------------------------------------------------------------
if [ ! -d "$PYWORK_V02" ]; then
    echo "ERROR [generate-dict-check]: ../csl-pywork/v02 not found."
    echo "  Expected at: $PYWORK_V02"
    echo "  csl-pywork must be a sibling of csl-orig."
    exit 1
fi

# ---------------------------------------------------------------------------
# Collect the dict names to check
# (bash 3.2-compatible — no associative arrays)
# ---------------------------------------------------------------------------
dicts=()
if [ "$mode" = all ]; then
    if [ "$#" -gt 0 ]; then
        dicts=("$@")
    else
        while IFS= read -r dict; do
            dicts+=("$dict")
        done < <(git -C "$REPO_ROOT" ls-files 'v02/*/*.txt' \
            | awk -F/ '$1=="v02" && $3==$2".txt" {print $2}' | sort -u)
    fi
else
    while IFS= read -r dict; do
        dicts+=("$dict")
    done < <(
        for f in "$@"; do
            if [[ "$f" =~ ^v02/([^/]+)/ ]]; then
                echo "${BASH_REMATCH[1]}"
            fi
        done | sort -u
    )
fi

if [ "${#dicts[@]}" -eq 0 ]; then
    # Nothing under v02/<dict>/ was staged (or no canonical source exists) — nothing to do.
    exit 0
fi
# H3631 fix pass 07-11: a v02/ dir with no canonical <dict>.txt in the index
# is either a non-dictionary project dir (e.g. v02/etymology_stats/ —
# analysis tooling, not a dict source), or its canonical source is being
# deleted/renamed away in this commit — the latter is vetted by the stage-0
# deletion guard (check_deletions.sh --cached), which fails closed unless
# acknowledged. Either way there is no dict pipeline to run: skip.
real_dicts=()
for d in "${dicts[@]}"; do
    if git -C "$REPO_ROOT" ls-files --error-unmatch -- "v02/$d/$d.txt" > /dev/null 2>&1; then
        real_dicts+=("$d")
    else
        echo "note: no canonical source in the index for $d/ — nothing to generate-check"
        continue
    fi
done
if [ "${#real_dicts[@]}" -eq 0 ]; then
    # All staged v02 dirs were filtered out (no canonical sources) — nothing to do.
    exit 0
fi
dicts=("${real_dicts[@]}")

# ---------------------------------------------------------------------------
# Partial-staging guard (paths mode only): the pipeline reads WORKTREE bytes,
# while the commit records the STAGED blob. If the two differ (e.g. after
# `git add -p`), a run here would bless content that is NOT being committed.
# Fail closed and ask for convergence; the encoding stage
# (.githooks/pre-commit step 1 / CI stage 1a) validates the staged blob itself.
# ---------------------------------------------------------------------------
if [ "$mode" = paths ]; then
for dict in "${dicts[@]}"; do
    canon="v02/$dict/$dict.txt"
    if git -C "$REPO_ROOT" diff --quiet -- "$canon" 2>/dev/null; then
        :
    else
        echo "ERROR [generate-dict-check]: staged content differs from worktree for '$canon'."
        echo "  The pipeline reads worktree bytes, so it would validate content that is NOT being committed."
        echo "  Converge first: stage the rest (git add '$canon') or discard the unstaged edit"
        echo "  (git restore '$canon'), then commit."
        exit 1
    fi
done
fi

# ---------------------------------------------------------------------------
# Run the pipeline for each affected dict
# ---------------------------------------------------------------------------
overall_exit=0
failed=()

for dict in "${dicts[@]}"; do
    outdir_abs="$REPO_ROOT/../$dict"   # absolute path to target dir
    outdir_rel="../../$dict"           # relative path as seen from csl-pywork/v02

    echo ""
    echo "=== [generate-dict-check] dict='$dict' ==="

    if [ "$mode" = all ]; then
        mkdir -p "$outdir_abs"
    fi
    if [ ! -d "$outdir_abs" ]; then
        echo "ERROR: output directory does not exist: $outdir_abs"
        echo "  Cannot run generate_dict.sh for '$dict' — pre-build the target first."
        overall_exit=1
        failed+=("$dict")
        continue
    fi

    # Run the full pipeline; capture stdout+stderr (ANSI codes are always
    # emitted by generate_dict.sh regardless of tty status).
    # H4227 O1: the exit status is no longer discarded. A pipeline that dies
    # without producing red output (crash before any stage marker, missing
    # interpreter, etc.) must fail the hook exactly like a red-lined run;
    # `set -e` is deliberately not set, so the assignment below cannot abort
    # the script and $? reliably holds the pipeline status.
    pipeline_output=$(cd "$PYWORK_V02" && sh generate_dict.sh "$dict" "$outdir_rel" 2>&1)
    pipeline_status=$?

    # Detect red lines: generate_dict.sh marks errors with \033[31m ... \033[0m
    red_lines=$(printf '%s\n' "$pipeline_output" | grep -F $'\033[31m' || true)

    if [ "$pipeline_status" -ne 0 ] || [ -n "$red_lines" ]; then
        echo "FAIL: generate_dict.sh failed for '$dict' (exit status $pipeline_status):"
        echo "------"
        # H3631 G1: show the stripped tail of the pipeline output too, so a
        # crash that died without emitting its red error marker still shows
        # why it died.  Red lines remain the precise diagnostic on top of it.
        printf '%s\n' "$pipeline_output" | sed $'s/\033\\[[0-9;]*m//g' | tail -40
        echo "------"
        if [ -n "$red_lines" ]; then
            echo "Error (red) lines detected:"
            # Strip ANSI codes for cleaner display in pre-commit's output
            printf '%s\n' "$red_lines" | sed $'s/\033\\[[0-9;]*m//g'
        else
            echo "(no red-line output — the pipeline exited without emitting its error marker)"
        fi
        echo "------"
        overall_exit=1
        failed+=("$dict")
    else
        echo "OK: generate_dict.sh passed for '$dict' (exit status 0, no red lines)."
    fi
done

echo ""
if [ "$mode" = all ]; then
    if [ "${#failed[@]}" -eq 0 ]; then
        echo "=== [generate-dict-check] SUMMARY: all ${#dicts[@]} dictionaries OK ==="
    else
        echo "=== [generate-dict-check] SUMMARY: ${#failed[@]} of ${#dicts[@]} dictionaries FAILED: ${failed[*]} ==="
    fi
fi
exit $overall_exit
