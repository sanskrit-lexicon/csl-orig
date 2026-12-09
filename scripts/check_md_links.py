#!/usr/bin/env python3
"""Markdown link guard for csl-orig.

Checks every link target in tracked Markdown files and fails when a target
that can be resolved LOCALLY does not resolve:

  * relative paths (files and directories), URL-decoded;
  * `#anchor` fragments, against the GitHub-style heading slugs of the
    target file (a bare `#frag` checks the same file);
  * full GitHub URLs that point back into this repository
    (github.com/sanskrit-lexicon/csl-orig/blob|tree|raw/<ref>/<path>),
    mapped onto the local path; line anchors (`#L12`) are ignored.

Link targets that escape the repository root are skipped: they cannot be
verified from a clone (e.g. a v02 README pointing at a sibling checkout).

External http(s) links and mailto: are deliberately NOT fetched: the check
must stay offline and deterministic (network rot is a different problem
from a link pointing at a file that does not exist). Code fences are
skipped - examples inside them are not links.

Usage:
  python scripts/check_md_links.py               # all tracked *.md
  python scripts/check_md_links.py FILE [FILE..] # explicit files
Exit 0 = every locally-resolvable link resolves.
"""
import os
import re
import subprocess
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO_SLUG = 'sanskrit-lexicon/csl-orig'
GH_RE = re.compile(
    r'^https?://(?:www\.)?github\.com/' + re.escape(REPO_SLUG) +
    r'/(?:blob|tree|raw)/([^/]+)(/.*)?$')
LINK_RE = re.compile(r'!?\[[^\]]*\]\(\s*(<[^>]+>|[^\s)]+)(?:\s+"[^"]*")?\s*\)')
AUTOLINK_RE = re.compile(r'<((?:https?|mailto):[^>]+)>')
FENCE_RE = re.compile(r'^\s*(```|~~~)')


def tracked_md():
    out = subprocess.run(['git', '-C', ROOT, 'ls-files', '*.md'],
                         capture_output=True, text=True, check=True).stdout
    return [name for name in out.splitlines() if name]


def heading_slugs(path):
    """GitHub-style anchors for the headings of one Markdown file."""
    slugs, seen = set(), {}
    with open(path, encoding='utf-8', errors='replace') as fh:
        in_fence = False
        for line in fh:
            if FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            m = re.match(r'^(#{1,6})\s+(.*)$', line)
            if not m:
                continue
            text = re.sub(r'<[^>]+>', '', m.group(2).strip())
            text = re.sub(r'[`*]', '', text)
            slug = ''.join(ch for ch in text.lower()
                           if ch.isalnum() or ch in ' -_')
            slug = slug.strip().replace(' ', '-')
            n = seen.get(slug, 0)
            seen[slug] = n + 1
            slugs.add(slug if not n else f'{slug}-{n}')
    return slugs


def iter_links(path):
    with open(path, encoding='utf-8', errors='replace') as fh:
        in_fence = False
        for lineno, line in enumerate(fh, 1):
            if FENCE_RE.match(line):
                in_fence = not in_fence
                continue
            if in_fence:
                continue
            line = re.sub(r'`[^`]*`', '', line)  # inline code is not links
            for m in LINK_RE.finditer(line):
                target = m.group(1).strip('<>').strip()
                yield lineno, target
            for m in AUTOLINK_RE.finditer(line):
                yield lineno, m.group(1)


def check_one(path, errors):
    base = os.path.dirname(os.path.abspath(path))
    here = os.path.relpath(path, ROOT)
    for lineno, target in iter_links(path):
        if not target or target.startswith(('mailto:', 'tel:')):
            continue
        m = GH_RE.match(target)
        if m:
            target = '/' + (m.group(2) or '').lstrip('/')
        elif re.match(r'^https?://', target):
            continue  # external: not fetched offline
        path_part, _, anchor = target.partition('#')
        path_part = urllib.parse.unquote(path_part)
        if path_part:
            if path_part.startswith('/'):
                local = os.path.join(ROOT, path_part.lstrip('/'))
            else:
                local = os.path.normpath(os.path.join(base, path_part))
            src_inside = os.path.commonpath([base, ROOT]) == ROOT
            if src_inside and os.path.commonpath([local, ROOT]) != ROOT:
                continue  # escapes the repo: not verifiable from a clone
            if not os.path.exists(local):
                errors.append(f'{here}:{lineno}: target does not exist: {target}')
                continue
        else:
            local = os.path.abspath(path)
        if anchor and not re.match(r'^L\d+$', anchor) and \
                os.path.isfile(local) and local.endswith('.md'):
            if anchor not in heading_slugs(local):
                errors.append(f'{here}:{lineno}: anchor not found: {target}')


def main(argv):
    os.chdir(ROOT)
    files = argv[1:] or tracked_md()
    errors = []
    for f in files:
        if not os.path.isfile(f):
            errors.append(f'{f}: not a file')
            continue
        check_one(f, errors)
    for e in errors:
        print(e)
    print(f'check_md_links: {len(files)} file(s), {len(errors)} broken link(s)')
    return 1 if errors else 0


if __name__ == '__main__':
    raise SystemExit(main(sys.argv))
