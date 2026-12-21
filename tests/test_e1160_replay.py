"""Exercise the Problem 1160 replay script without the network or a Lean build."""

from __future__ import annotations

import os
import pathlib
import shutil
import subprocess

import pytest

__all__ = [
    'test_replay_checks_every_target',
    'test_replay_rejects_incomplete_or_conflicting_output',
    'test_replay_preserves_the_process_exit_code',
    'test_fetch_reports_an_executable_bit_difference',
]

_SCRIPT = (
    pathlib.Path(__file__).resolve().parents[1]
    / 'library/group_theory/plasma_ai_2026_group_counts_below_powers_of_two'
    / 'evidence/util/replay.sh'
)

# Keep the real directory comparison. Stand in for the remote and the two archives.
_GIT = r"""
case "$1" in
    clone) mkdir -p "${!#}" ;;
    -C) if [[ $3 == rev-parse ]]; then echo "$PWD"; fi ;;
    *) exec "$REAL_GIT" "$@" ;;
esac
"""
_TAR = r"""
echo leanprover/lean4:v4.35.0 > "$4/lean-toolchain"
if [[ $1 == -xf && $CASE == mode ]]; then chmod +x "$4/lean-toolchain"; fi
"""
_LAKE = r"""
if [[ $* != *Replay.lean* ]]; then exit 0; fi
target=${!#}
case "$CASE" in
    empty) exit 0 ;;
    interrupted) exit 57 ;;
    other) target=Erdos1160.other ;;
esac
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
matches=true
if [[ $CASE == type ]]; then matches=false; fi
echo "challenge $target type == solution $target type: $matches"
if [[ $CASE != no_statement ]]; then
    echo 'statement closure: 4 constants, identical in challenge and solution: true #[]'
fi
case "$CASE" in
    truncated) exit 0 ;;
    duplicate) echo 'RESULT: PASS' ;;
    conflict) echo 'RESULT: FAIL' ;;
esac
echo 'RESULT: PASS'
if [[ $CASE == failed ]]; then exit 57; fi
"""


def _run(tmp_path: pathlib.Path, case: str) -> subprocess.CompletedProcess[str]:
    """Run both phases with tiny trees and the selected replay transcript."""
    git = shutil.which('git')
    assert git is not None
    for name, body in (
        ('git', _GIT),
        ('tar', _TAR),
        ('lake', _LAKE),
        ('uname', 'echo Linux'),
        ('landrun', 'exit 1'),
    ):
        tool = tmp_path / name
        tool.write_text('#!/bin/bash\nset -eu\n' + body + '\n', encoding='utf-8')
        tool.chmod(0o755)
    return subprocess.run(
        ['bash', str(_SCRIPT), str(tmp_path / 'work')],
        env={
            **os.environ,
            'PATH': f'{tmp_path}:{os.environ["PATH"]}',
            'REAL_GIT': git,
            'CASE': case,
        },
        capture_output=True,
        text=True,
        check=False,
    )


def test_replay_checks_every_target(tmp_path: pathlib.Path) -> None:
    """A complete run preserves the records needed for a receipt."""
    result = _run(tmp_path, 'complete')
    assert result.returncode == 0, result.stderr
    assert 'matches git archive' in result.stdout
    assert result.stdout.count('RESULT: PASS') == 41
    lines = result.stdout.splitlines()
    assert len({line for line in lines if line.startswith('closure of ')}) == 41


@pytest.mark.parametrize(
    'case',
    [
        'empty',
        'other',
        'skipped',
        'missing',
        'extra',
        'no_kernel',
        'type',
        'no_statement',
        'truncated',
        'duplicate',
        'conflict',
    ],
)
def test_replay_rejects_incomplete_or_conflicting_output(
    tmp_path: pathlib.Path, case: str
) -> None:
    """A bad first replay stops the run before any later target or the axiom check."""
    result = _run(tmp_path, case)
    assert result.returncode != 0
    assert result.stdout.count('kernel replay of ') == 1
    assert '== axioms' not in result.stdout


@pytest.mark.parametrize('case', ['interrupted', 'failed'])
def test_replay_preserves_the_process_exit_code(
    tmp_path: pathlib.Path, case: str
) -> None:
    """Keep a tool failure whether it prints nothing or a complete success record."""
    result = _run(tmp_path, case)
    assert result.returncode == 57, result.stderr
    assert '== axioms' not in result.stdout


def test_fetch_reports_an_executable_bit_difference(tmp_path: pathlib.Path) -> None:
    """A mode change alone warrants a warning but does not prevent replay."""
    result = _run(tmp_path, 'mode')
    assert result.returncode == 0, result.stderr
    assert 'differs from git archive' in result.stderr
    assert 'matches git archive' not in result.stdout
    assert result.stdout.count('RESULT: PASS') == 41
