#!/usr/bin/env python3
"""Scenario tests for the shell logic embedded in this repo's workflows.

Sibling of scripts/test_pre_commit_guard.sh (which pins the HOOK). This file
pins the two workflow snippets that have real branching and were fixed
after the 06-11-2026 bug hunt:

  A. update-stardict.yml :: "Get changed files" (id: changed-files)
     - base resolution: github.event.before, empty, all-zero, unfetchable,
       and the no-parent fallback cascade;
     - v02/ filtering and the any_changed / all_changed_files outputs.

  B. guard-backstop.yml :: "Stage 1b" ack extraction
     - every ack-deletion: path on a line is honoured (the old regex kept
       only the first token), from commit messages AND the PR body;
     - an unacked deletion still fails.

The snippets are extracted from the YAML at test time (PyYAML), so a workflow
edit is what is tested - never a copy. Each scenario runs in a throwaway git
repo.

Usage: python3 scripts/test_workflow_logic.py
Exit 0 = every scenario passed.
"""
import os
import shutil
import subprocess
import sys
import tempfile

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FAILED = []


def run_step(workflow, job, step_id=None, step_name_prefix=None):
    """Return the `run:` script of one step, read from the committed YAML."""
    doc = yaml.safe_load(open(os.path.join(ROOT, '.github', 'workflows', workflow),
                             encoding='utf-8'))
    for step in doc['jobs'][job]['steps']:
        if step_id and step.get('id') == step_id:
            return step['run']
        if step_name_prefix and step.get('name', '').startswith(step_name_prefix):
            return step['run']
    raise SystemExit(f'step not found in {workflow}: {job}')


def git(repo, *args):
    subprocess.run(['git', '-C', repo, *args], check=True,
                   capture_output=True, text=True)


def seed_repo(tmp):
    repo = os.path.join(tmp, 'r')
    os.makedirs(repo)
    git(repo, 'init', '-q')
    git(repo, 'config', 'user.email', 't@t')
    git(repo, 'config', 'user.name', 't')
    return repo


def parse_output(path):
    """Parse a GITHUB_OUTPUT file (key=value and key<<EOF heredoc)."""
    out, cur, buf = {}, None, []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if cur is not None:
            if line == 'EOF':
                out[cur] = '\n'.join(buf)
                cur, buf = None, []
            else:
                buf.append(line)
        elif '<<' in line:
            key, _, marker = line.partition('<<')
            cur = key
            assert marker == 'EOF'
        elif '=' in line:
            key, _, value = line.partition('=')
            out[key] = value
    return out


def pass_(name):
    print(f'PASS: {name}')


def fail_(name, detail=''):
    print(f'FAIL: {name}' + (f' :: {detail}' if detail else ''))
    FAILED.append(name)


# ---------------------------------------------------------------------------
# A. changed-files base resolution (update-stardict.yml)
# ---------------------------------------------------------------------------
def scenario_changed_files(tmp):
    script = run_step('update-stardict.yml', 'build-and-sync',
                      step_id='changed-files')

    def run(repo, before):
        out = os.path.join(repo, '..', 'ghout')
        env = dict(os.environ, BEFORE=before, GITHUB_OUTPUT=out)
        res = subprocess.run(['bash', '-c', script], cwd=repo, env=env,
                             check=True, capture_output=True, text=True)
        return parse_output(out), res.stdout

    repo = seed_repo(tmp)
    os.makedirs(os.path.join(repo, 'v02', 'aaa'))
    os.makedirs(os.path.join(repo, 'docs'))
    open(os.path.join(repo, 'v02', 'aaa', 'aaa.txt'), 'w').write('one\n')
    open(os.path.join(repo, 'v02', 'aaa', 'extra.txt'), 'w').write('two\n')
    open(os.path.join(repo, 'docs', 'a.md'), 'w').write('d\n')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', 'c1')
    open(os.path.join(repo, 'v02', 'aaa', 'aaa.txt'), 'a').write('changed\n')
    open(os.path.join(repo, 'v02', 'aaa', 'new.txt'), 'w').write('fresh\n')
    open(os.path.join(repo, 'docs', 'b.md'), 'w').write('new\n')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', 'c2')
    head_parent = subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD^'],
                                 capture_output=True, text=True,
                                 check=True).stdout.strip()

    expected = 'v02/aaa/aaa.txt\nv02/aaa/new.txt'
    for label, before in (('BEFORE=HEAD^', head_parent),
                          ('BEFORE empty', ''),
                          ('BEFORE all-zero', '0' * 40),
                          ('BEFORE unfetchable', 'deadbeef' * 5)):
        out, _ = run(repo, before)
        name = f'changed-files {label}'
        if out.get('any_changed') == 'true' and out.get('all_changed_files') == expected:
            pass_(name)
        else:
            fail_(name, f'anys={out.get("any_changed")!r} files={out.get("all_changed_files")!r}')

    # non-v02-only change -> no v02 output
    open(os.path.join(repo, 'docs', 'c.md'), 'w').write('only docs\n')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', 'c3')
    out, _ = run(repo, subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD^'],
                                     capture_output=True, text=True,
                                     check=True).stdout.strip())
    if out.get('any_changed') == 'false' and out.get('all_changed_files') == '':
        pass_('changed-files non-v02 change -> any_changed=false')
    else:
        fail_('changed-files non-v02 change -> any_changed=false', repr(out))

    # no parent at all -> ls-files fallback + warning
    sub = os.path.join(tmp, 'lone')
    os.makedirs(sub)
    git(sub, 'init', '-q')
    git(sub, 'config', 'user.email', 't@t')
    git(sub, 'config', 'user.name', 't')
    os.makedirs(os.path.join(sub, 'v02', 'zzz'))
    open(os.path.join(sub, 'v02', 'zzz', 'zzz.txt'), 'w').write('x\n')
    git(sub, 'add', '-A')
    git(sub, 'commit', '-qm', 'lone')
    out, raw = run(sub, '')
    if out.get('any_changed') == 'true' and 'v02/zzz/zzz.txt' in out.get('all_changed_files', '') \
            and '::warning::' in raw:
        pass_('changed-files no parent -> ls-files fallback with warning')
    else:
        fail_('changed-files no parent -> ls-files fallback with warning', raw)


# ---------------------------------------------------------------------------
# B. ack-deletion extraction (guard-backstop.yml stage 1b)
# ---------------------------------------------------------------------------
def scenario_ack_extraction(tmp):
    script = run_step('guard-backstop.yml', 'backstop',
                      step_name_prefix='Stage 1b')
    repo = seed_repo(tmp)
    os.makedirs(os.path.join(repo, 'scripts'))
    shutil.copy(os.path.join(ROOT, 'scripts', 'check_deletions.sh'),
                os.path.join(repo, 'scripts', 'check_deletions.sh'))
    os.makedirs(os.path.join(repo, 'v02', 'aaa'))
    os.makedirs(os.path.join(repo, 'v02', 'bbb'))
    open(os.path.join(repo, 'v02', 'aaa', 'aaa.txt'), 'w').write('a\n')
    open(os.path.join(repo, 'v02', 'bbb', 'bbb.txt'), 'w').write('b\n')
    git(repo, 'add', '-A')
    git(repo, 'commit', '-qm', 'base')
    base = subprocess.run(['git', '-C', repo, 'rev-parse', 'HEAD'],
                          capture_output=True, text=True, check=True).stdout.strip()

    def run(pr_body):
        env = dict(os.environ, BASE=base, PR_BODY=pr_body)
        return subprocess.run(['bash', '-c', script], cwd=repo, env=env,
                              capture_output=True, text=True)

    cases = [
        ('commit message, two-path ack',
         'cleanup\n\nack-deletion: v02/aaa/aaa.txt v02/bbb/bbb.txt', '', 0),
        ('PR body, two-path ack', 'cleanup', 
         'ack-deletion: v02/aaa/aaa.txt v02/bbb/bbb.txt', 0),
        ('commit message, single ack (second path unacked)', 
         'cleanup\n\nack-deletion: v02/aaa/aaa.txt', '', 1),
        ('no ack at all', 'cleanup', '', 1),
        ('ack=all escape', 'cleanup\n\nack-deletion: all', '', 0),
    ]
    for label, msg, body, want in cases:
        git(repo, 'reset', '--hard', '-q', base)
        git(repo, 'rm', '-q', 'v02/aaa/aaa.txt')
        git(repo, 'rm', '-q', 'v02/bbb/bbb.txt')
        git(repo, 'commit', '-qm', msg)
        res = run(body)
        name = f'ack {label}'
        if (res.returncode == 0) == (want == 0):
            pass_(name)
        else:
            fail_(name, f'rc={res.returncode} want={want}\n{res.stdout[-400:]}')


def main():
    for scenario in (scenario_changed_files, scenario_ack_extraction):
        with tempfile.TemporaryDirectory() as tmp:
            scenario(tmp)
    print()
    if FAILED:
        print(f'{len(FAILED)} scenario(s) FAILED: {", ".join(FAILED)}')
        return 1
    print('ALL SCENARIOS PASSED')
    return 0


if __name__ == '__main__':
    sys.exit(main())
