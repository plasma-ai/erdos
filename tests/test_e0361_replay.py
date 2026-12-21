"""Exercise Problem 361 replay, archive comparison and retry without Lean or the network."""

from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess
import tarfile

import pytest

__all__ = [
    'test_replay_and_retry',
    'test_replay_rejects_bad_records',
    'test_fetch_reports_an_executable_bit_difference',
    'test_check_and_retry_require_the_archived_tree',
]

_SCRIPT = (
    pathlib.Path(__file__).resolve().parents[1]
    / 'library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums'
    / 'evidence/util/replay.sh'
)

# Keep the real Git comparison, tar extraction and saved-input checks.
_GIT = r"""
case "$1" in
    clone) mkdir -p "${!#}" ;;
    -C)
        case "$3" in
            rev-parse) echo "$ROOT" ;;
            archive) cp "$ROOT/fresh.tar" "$5" ;;
        esac ;;
    *) exec "$REAL_GIT" "$@" ;;
esac
"""
_LAKE = r"""
if [[ $* == *leanexport* ]]; then echo '{}'; fi
if [[ $* != *Replay.lean* ]]; then exit 0; fi
target=${!#}
if [[ $CASE == empty ]]; then exit 0; fi
if [[ $CASE == other ]]; then target=Erdos361.other; fi
echo "closure of $target: 10 constants [(axiom, 3), (theorem, 7)]"
skipped='[]'
axioms='#[propext, Classical.choice, Quot.sound]'
case "$CASE" in
    skipped) skipped='[partialDecl]' ;;
    missing) axioms='#[propext]' ;;
    extra) axioms='#[propext, Classical.choice, Quot.sound, sorryAx]' ;;
esac
echo "unsafe or partial constants in closure (not replayed by Environment.replay): $skipped"
echo "axioms in closure: $axioms"
if [[ $CASE != no_kernel ]]; then echo "kernel replay into an empty environment: OK in 1 ms"; fi
echo "challenge $target type == solution $target type: true"
echo 'statement closure: 4 constants, identical in challenge and solution: true #[]'
case "$CASE" in
    truncated) exit 0 ;;
    duplicate) echo 'RESULT: PASS' ;;
    last) if [[ $target == Erdos361.all_targets ]]; then echo 'RESULT: FAIL'; exit 0; fi ;;
esac
echo 'RESULT: PASS'
if [[ $CASE == interrupted ]]; then exit 57; fi
"""


def _prepare(root: pathlib.Path, case: str) -> None:
    """Hold a small git-style archive and a second copy for the upstream comparison."""
    script = _SCRIPT.read_text(encoding='utf-8')
    pin = re.search(r'^commit=([a-f0-9]{40})$', script, re.MULTILINE)
    assert pin is not None
    config = {
        'challenge_module': 'Challenge',
        'solution_module': 'Solution',
        'theorem_names': re.findall(r'^    (Erdos361\.\w+)$', script, re.MULTILINE),
        'permitted_axioms': ['propext', 'Quot.sound', 'Classical.choice'],
    }
    (root / 'util').mkdir()
    shutil.copyfile(_SCRIPT, root / 'util/replay.sh')
    (root / 'assets').mkdir()
    tree = root / 'source'
    tree.mkdir()
    (tree / 'comparator.json').write_text(json.dumps(config), encoding='utf-8')
    (tree / 'lean-toolchain').write_text('leanprover/lean4:v4.36.0\n', encoding='utf-8')
    (tree / 'scripts').mkdir()
    helper = tree / 'scripts/check'
    helper.write_text('exit 0\n', encoding='utf-8')
    helper.chmod(0o755)
    archive = root / 'assets/erdos_361_formalization.tar.gz'
    for dest in (archive, root / 'fresh.tar'):
        if dest != archive and case == 'mode':
            helper.chmod(0o644)
        with tarfile.open(
            dest, 'w:gz' if dest == archive else 'w', pax_headers={'comment': pin[1]}
        ) as tar:
            for child in tree.iterdir():
                tar.add(child, arcname=child.name)
    (root / 'bin').mkdir()
    for name, body in (
        ('git', _GIT),
        ('uname', 'echo Linux'),
        ('lake', _LAKE),
        ('lean', 'echo "$ROOT"'),
        ('nanoda_bin', 'echo "checked export"'),
        ('bwrap', '"$ROOT/bin/nanoda_bin"'),
    ):
        tool = root / 'bin' / name
        tool.write_text('#!/bin/bash\nset -eu\n' + body + '\n', encoding='utf-8')
        tool.chmod(0o755)


def _run(
    root: pathlib.Path, phase: str = 'all', case: str = 'complete'
) -> subprocess.CompletedProcess[str]:
    """Run a phase against the same archive, work folder and toolchain."""
    git = shutil.which('git')
    assert git is not None
    if phase in ('all', 'fetch'):
        _prepare(root, case)
    return subprocess.run(
        ['bash', str(root / 'util/replay.sh'), str(root / 'work'), phase],
        env={
            **os.environ,
            'PATH': f'{root}/bin:{os.environ["PATH"]}',
            'REAL_GIT': git,
            'ROOT': str(root),
            'CASE': case,
            'COMPARATOR_BWRAP': str(root / 'bin/bwrap'),
        },
        capture_output=True,
        text=True,
        check=False,
    )


def test_replay_and_retry(tmp_path: pathlib.Path) -> None:
    """Keep all targets in the output and permit Lake's generated files on retry."""
    result = _run(tmp_path)
    assert result.returncode == 0, result.stderr
    assert 'matches git archive' in result.stdout
    assert result.stdout.count('RESULT: PASS') == 14
    assert (
        len(
            {
                line
                for line in result.stdout.splitlines()
                if line.startswith('closure of ')
            }
        )
        == 14
    )
    build = tmp_path / 'work/erdos-361/.lake/build'
    build.mkdir(parents=True)
    (build / 'foo.olean').touch()
    retry = _run(tmp_path, 'nanoda')
    assert retry.returncode == 0, retry.stderr
    assert 'checked export' in retry.stdout
    assert 'kernel replay' not in retry.stdout


@pytest.mark.parametrize(
    'case',
    [
        'empty',
        'other',
        'skipped',
        'missing',
        'extra',
        'no_kernel',
        'truncated',
        'duplicate',
        'last',
        'interrupted',
    ],
)
def test_replay_rejects_bad_records(tmp_path: pathlib.Path, case: str) -> None:
    """A bad record or failed command stops the run even at the last target."""
    result = _run(tmp_path, case=case)
    assert result.returncode == (57 if case == 'interrupted' else 1), result.stderr
    assert result.stdout.count('kernel replay of ') == (14 if case == 'last' else 1)
    assert '== axioms' not in result.stdout
    assert 'checked export' not in result.stdout


def test_fetch_reports_an_executable_bit_difference(tmp_path: pathlib.Path) -> None:
    """A mode-only upstream difference warns without blocking the held archive."""
    result = _run(tmp_path, 'fetch', case='mode')
    assert result.returncode == 0, result.stderr
    assert 'differs from git archive' in result.stderr
    assert 'matches git archive' not in result.stdout


@pytest.mark.parametrize('phase', ['check', 'nanoda'])
@pytest.mark.parametrize(
    'change', ['extra', 'missing', 'mode', 'content', 'link', 'nested']
)
def test_check_and_retry_require_the_archived_tree(
    tmp_path: pathlib.Path, phase: str, change: str
) -> None:
    """A source change must stop both phases before they invoke the checkers."""
    before = _run(tmp_path, 'fetch' if phase == 'check' else 'all')
    assert before.returncode == 0, before.stderr
    src = tmp_path / 'work/erdos-361'
    helper = src / 'scripts/check'
    if change == 'extra':
        (src / 'lakefile.lean').touch()
    elif change == 'missing':
        helper.unlink()
    elif change == 'mode':
        helper.chmod(0o644)
    elif change == 'content':
        helper.write_text('exit 1\n', encoding='utf-8')
    elif change == 'link':
        helper.unlink()
        helper.symlink_to(tmp_path / 'source/scripts/check')
    else:
        (src / 'scripts/.lake').mkdir()
        (src / 'scripts/.lake/extra').touch()
    result = _run(tmp_path, phase)
    assert result.returncode != 0
    assert 'source' in result.stderr.lower() or 'archive' in result.stderr.lower()
    assert 'Comparator with' not in result.stdout
    assert 'checked export' not in result.stdout
