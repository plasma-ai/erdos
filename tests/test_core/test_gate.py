"""Test the ``tools.core.gate`` module."""

from __future__ import annotations

import hashlib
import json
import os
import pathlib
import re
import shlex
import shutil
import subprocess
import sys

import pytest

import tools.core.gate
from tools.constants import PROBLEM_LINKS_BEGIN, PROBLEM_LINKS_END
from tools.core.gate import run_gate
from tools.core.ledger import write_views

from .._helpers import run_git, write_claim, write_page

__all__ = [
    'test_gate_checks_marker_union_without_all',
    'test_empty_incoming_scope_is_visibly_skipped_with_debt',
    'test_one_marker_enrolls_a_malformed_page',
    'test_wiki_lint_failure_reports_issues_before_advisory_notes',
    'test_wiki_lint_command_errors_keep_their_diagnostics',
    'test_wiki_lint_advisory_notes_do_not_fail_the_gate',
    'test_wiki_lint_stale_wikilinks_fail_the_gate',
    'test_reflint_leg_caps_its_detail_and_fails_closed',
    'test_native_claim_legs_check_current_files_and_continue_other_legs',
    'test_problem_layout_leg_is_required_and_continues_other_legs',
    'test_problem_claims_leg_caps_its_detail_and_counts_library_dependences',
    'test_library_licenses_leg_names_an_unreadable_record_and_continues_other_legs',
    'test_library_licenses_leg_caps_its_detail',
    'test_gate_collects_root_tests_and_package_doctests_only',
    'test_missing_pytest_configuration_fails_without_starting_pytest',
    'test_intake_skips_only_the_repository_tests',
    'test_missing_required_roots_fail_their_legs_by_name',
    'test_lean_leg_skips_by_default_and_never_silently_certifies',
    'test_untrackable_lean_tree_runs_the_leg_and_states_why',
    'test_precommit_covers_all_existing_working_files',
    'test_precommit_does_not_follow_working_tree_symlinks',
    'test_precommit_fails_closed_on_unenumerable_working_files',
    'test_precommit_failures_name_the_hook_and_the_files_written',
    'test_lean_if_changed_writes_a_receipt_then_skips_unchanged_inputs',
    'test_lean_if_changed_revalidates_untrusted_receipts',
    'test_a_tracked_receipt_fails_the_conditional_leg',
    'test_admitted_names_agree_with_the_launcher',
    'test_a_receipt_is_not_trusted_beside_paths_a_disk_could_merge',
    'test_a_receipt_is_written_only_for_the_tracked_text',
    'test_a_receipt_is_written_only_for_the_tree_the_leg_took',
    'test_lean_leg_fails_a_launcher_that_passes_without_its_verdict',
    'test_lean_leg_fails_a_bare_verdict_in_a_checkout',
    'test_lean_gate_requires_a_fresh_selftest_stamp',
    'test_lean_changes_invalidate_the_receipt',
    'test_conditional_lean_leg_does_not_skip_beside_a_file_git_does_not_track',
    'test_receipt_ignores_lake_runtime_and_travels_between_worktrees',
    'test_lean_failures_and_shifting_inputs_write_no_receipt',
    'test_strict_fails_unavailable_tools_and_keeps_deliberate_skips',
    'test_the_lean_wrapper_runs_exactly_when_the_launcher_does',
]

#: a canonical problem page in the required opening order
_PROBLEM = (
    '---\ndesc: Synthetic problem.\n---\n\n***\n\n'
    '**Statement.** A synthetic question.\n\n'
    '**Status.** Open, from the synthetic import.\n\n'
    '**Source.** Synthetic site record.\n\n'
    '**Formalization.** None recorded.\n\n'
    '## Current assessment\n\nNo current assessment is recorded.'
)

#: the Lean leg's name in the battery summary
_LEAN_LEG = 'lean build+audit+stamp'

#: the launcher's kernel replay of every built corpus and audit module
_REPLAY = 'env /toolchain/bin/leanchecker Erdos Audit'

#: the launcher's Lake calls before it builds the corpus
_SOURCES_FIRST = ['build audit', 'exe audit --sources']

#: the receipt-match detail, lifted verbatim from docs/tools.md
_RECEIPT_SKIP = (
    'unchanged inputs previously validated (receipt lean/.lake/validated.json)'
)

#: the changed-inputs detail, lifted verbatim from docs/tools.md
_CHANGED_INPUTS = (
    'inputs under lean/ changed during validation; rerun the gate (no receipt written)'
)


def _lint_report(*rows: dict[str, str]) -> str:
    """Render a ``wiki lint --json`` document carrying ``rows``, issues and notes."""
    issues = [row for row in rows if row['severity'] == 'issue']
    notes = [row for row in rows if row['severity'] == 'note']
    summary = {'issues': len(issues), 'notes': len(notes)}
    return json.dumps({'issues': issues, 'notes': notes, 'summary': summary})


def _lint_row(severity: str, kind: str, text: str) -> dict[str, str]:
    """Build one ``wiki lint --json`` finding of ``kind`` with its rendered ``text``."""
    return {'severity': severity, 'kind': kind, 'path': 'page.md', 'text': text}


def _warm_cache(root: pathlib.Path) -> None:
    """Give ``root``'s lean project a warm cache: a compiled mathlib root object."""
    write_page(
        root
        / 'lean'
        / '.lake'
        / 'packages'
        / 'mathlib'
        / '.lake'
        / 'build'
        / 'lib'
        / 'lean'
        / 'Mathlib.olean',
        'object code',
    )


def _lean_project(root: pathlib.Path) -> None:
    """Build a tiny Lean surface using the real gate and a fresh fixture stamp."""
    scripts = pathlib.Path(__file__).resolve().parents[2] / 'lean' / 'scripts'
    shutil.copytree(scripts, root / 'lean' / 'scripts')
    for name in ('lakefile.toml', 'lake-manifest.json', 'lean-toolchain'):
        shutil.copyfile(scripts.parent / name, root / 'lean' / name)
    write_page(root / 'lean' / 'Manifest.json', '[]')
    write_page(root / 'lean' / 'Erdos' / 'Basic.lean', 'theorem t : True := trivial')
    write_page(root / 'lean' / 'Audit' / 'Main.lean', '-- fixture audit surface')
    digest = subprocess.run(
        ['bash', 'scripts/selftest_digest.sh'],
        cwd=root / 'lean',
        check=True,
        capture_output=True,
        text=True,
    )
    (root / 'lean' / 'scripts' / 'selftest.stamp').write_text(
        digest.stdout, encoding='utf-8'
    )
    _warm_cache(root)


def _repository(root: pathlib.Path) -> None:
    """Create the required surfaces for a synthetic gate repository."""
    write_page(root / 'scripts' / 'build_problem_library_links.py', 'content')
    write_page(root / 'scripts' / 'build_library_subjects.py', 'content')
    write_page(root / 'scripts' / 'build_wiki_excludes.py', 'content')
    write_page(root / 'scripts' / 'taxonomy.json', '{}')
    write_page(root / 'wiki' / '_index.md', '# mathematics')
    write_page(
        root / 'wiki' / 'problems' / 'number_theory' / 'E0002' / '_index.md', _PROBLEM
    )
    write_page(root / 'wiki' / 'theory' / '_index.md', '# theory')
    write_views(root)
    write_page(root / 'library' / '_index.md', '# library')
    write_page(root / 'docs' / '_index.md', '# docs')
    write_page(root / 'tracked.md', '# tracked')
    write_page(root / 'tests' / 'test_root.py', 'def test_root():', '    assert True')
    write_page(root / 'tools' / '__init__.py', '"""A fixture package."""')
    write_page(root / 'pyproject.toml', '[tool.pytest.ini_options]')
    write_page(root / '.pre-commit-config.yaml', 'repos: []')
    write_page(
        root / 'lean' / 'Manifest.json',
        json.dumps(
            {
                'ppWidth': 100,
                'ppOptions': {
                    'pp.universes': False,
                    'pp.notation': True,
                    'pp.funBinderTypes': True,
                    'pp.fullNames': True,
                    'pp.explicit': False,
                },
                'modules': ['Erdos.Core'],
                'declarations': [],
                'claims': [],
            }
        ),
    )


@pytest.fixture
def stub_binaries(monkeypatch: pytest.MonkeyPatch) -> dict[str, int]:
    """Stub unrelated subprocess legs green while keeping the Lean shell real."""
    calls: dict[str, int] = {}
    real = tools.core.gate._run_binary

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        calls[name] = calls.get(name, 0) + 1
        if name == 'bash':
            return real(name, *args, cwd=cwd)
        # a clean wiki lint reports its findings as one JSON document
        stdout = _lint_report() if (name, *args[:1]) == ('wiki', 'lint') else ''
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout=stdout, stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    return calls


@pytest.fixture
def fake_lake(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> pathlib.Path:
    """Replace the external Lean toolchain with a logged, controllable executable."""
    binary = write_page(
        tmp_path / 'bin' / 'lake',
        '#!/bin/sh',
        'printf "%s\\n" "$*" >> "$LEAN_TEST_CALLS"',
        'case "$*" in',
        '  "build audit") ;;',
        '  "exe audit --sources")',
        '    echo "read 3 of 3 sources in 1 import environments, 9 commands: SOURCES PASS"',
        '    ;;',
        '  build)',
        '    if [ "${LEAN_TEST_SCENARIO:-}" = "build fails" ]; then',
        '      echo "lake said no" >&2; exit 1',
        '    fi',
        '    if [ "${LEAN_TEST_SCENARIO:-}" = "inputs change during validation" ]; then',
        '      printf "%s\\n" "-- changed during build" >> Erdos/Basic.lean',
        '    fi',
        '    ;;',
        '  "exe audit --check")',
        '    if [ "${LEAN_TEST_SCENARIO:-}" = "audit fails" ]; then',
        '      echo "lake said no" >&2; exit 1',
        '    fi',
        '    echo "audited 4 constants in 1 modules, 0 claims, 0 compiler axioms: AUDIT PASS"',
        '    ;;',
        '  "env /toolchain/bin/leanchecker Erdos Audit")',
        '    if [ "${LEAN_TEST_SCENARIO:-}" = "replay fails" ]; then',
        '      echo "lake said no" >&2; exit 1',
        '    fi',
        '    ;;',
        '  *) echo "unexpected lake command: $*" >&2; exit 2 ;;',
        'esac',
    )
    binary.chmod(0o755)
    toolchain = write_page(tmp_path / 'bin' / 'lean', '#!/bin/sh', 'echo /toolchain')
    toolchain.chmod(0o755)
    calls = tmp_path / 'lake-calls.log'
    monkeypatch.setenv('PATH', f'{binary.parent}{os.pathsep}{os.environ["PATH"]}')
    monkeypatch.setenv('LEAN_TEST_CALLS', str(calls))
    monkeypatch.delenv('LEAN_TEST_SCENARIO', raising=False)
    return calls


@pytest.fixture
def lean_repo(tmp_path: pathlib.Path) -> pathlib.Path:
    """Build a committed checkout with current views and a warm lean/ project."""
    # a current math tree beside a small lean project with its manifest
    root = tmp_path / 'repo'
    write_claim(root / 'wiki', 'graphs', 1, 'fixture')
    write_views(root)
    write_page(root / '.gitignore', '.lake/', '*.log')
    _lean_project(root)
    # commit everything trackable
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    return root


@pytest.fixture
def green_runner(
    monkeypatch: pytest.MonkeyPatch,
) -> list[tuple[str, tuple[str, ...], pathlib.Path]]:
    """Stub every process green while recording the complete invocation."""
    calls = []

    def runner(
        name: str,
        *arguments: str,
        cwd: pathlib.Path,
    ) -> subprocess.CompletedProcess:
        calls.append((name, arguments, cwd))
        # a clean wiki lint reports its findings as one JSON document
        stdout = _lint_report() if (name, *arguments[:1]) == ('wiki', 'lint') else ''
        return subprocess.CompletedProcess(
            args=(name, *arguments), returncode=0, stdout=stdout, stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    monkeypatch.setattr(
        tools.core.gate.tools.core.files,
        'repository_files',
        lambda root: [root / 'tracked.md', root / 'new.py'],
    )
    return calls


def test_gate_checks_marker_union_without_all(
    tmp_path: pathlib.Path,
    green_runner: list[tuple[str, tuple[str, ...], pathlib.Path]],
) -> None:
    """Test marker discovery, explicit selection, de-duplication, and test scope."""
    _repository(tmp_path)
    write_page(
        tmp_path / 'wiki' / 'problems' / 'number_theory' / 'E0001' / '_index.md',
        _PROBLEM + f'\n{PROBLEM_LINKS_BEGIN}\nlinks\n{PROBLEM_LINKS_END}',
    )
    write_page(
        tmp_path / 'wiki' / 'problems' / 'number_theory' / 'E0002' / '_index.md',
        _PROBLEM,
    )
    legs = run_gate(
        tmp_path,
        problems=('E0002', 'E0001', 'E0002'),
        precommit=True,
    )
    by_name = {leg.name: leg for leg in legs}
    assert by_name['problem library links'].state == 'PASS'
    assert 'checked 2 problem(s)' in by_name['problem library links'].detail
    assert '1 canonical problem page(s) have no managed block' in (
        by_name['problem library links'].detail
    )
    builder = next(
        arguments
        for name, arguments, _ in green_runner
        if name == 'python' and 'scripts/build_problem_library_links.py' in arguments
    )
    assert '--all' not in builder
    assert builder[-1] == '--check'
    assert builder.count('--problem') == 2
    first = builder.index('--problem')
    assert builder[first : first + 4] == ('--problem', 'E0001', '--problem', 'E0002')
    pytest_call = next(
        arguments
        for name, arguments, _ in green_runner
        if name == 'python' and '-m' in arguments and 'pytest' in arguments
    )
    assert pytest_call == (
        '-m',
        'pytest',
        '-c',
        'pyproject.toml',
        '-q',
    )
    precommit = [
        arguments for name, arguments, _ in green_runner if name == 'pre-commit'
    ]
    assert precommit == [('run', '--color=never', '--files', 'tracked.md', 'new.py')]
    assert by_name['lean build+audit+stamp'].state == 'SKIPPED'
    assert not any(leg.failed for leg in legs)


@pytest.mark.parametrize('strict', [False, True])
def test_empty_incoming_scope_is_visibly_skipped_with_debt(
    tmp_path: pathlib.Path,
    green_runner: list[tuple[str, tuple[str, ...], pathlib.Path]],
    strict: bool,
) -> None:
    """Test that an unfinished global rollout neither passes nor becomes all."""
    _repository(tmp_path)
    write_page(
        tmp_path / 'wiki' / 'problems' / 'number_theory' / 'E0002' / '_index.md',
        _PROBLEM,
    )
    legs = run_gate(tmp_path, precommit=False, strict=strict)
    incoming = next(leg for leg in legs if leg.name == 'problem library links')
    # an empty scope is a deliberate skip, kept under --strict
    assert incoming.state == 'SKIPPED'
    assert incoming.unavailable is False
    assert 'checked 0 problem(s)' in incoming.detail
    assert '1 canonical problem page(s) have no managed block' in incoming.detail
    assert not any(
        name == 'python' and 'scripts/build_problem_library_links.py' in arguments
        for name, arguments, _ in green_runner
    )
    precommit = next(leg for leg in legs if leg.name == 'pre-commit')
    assert precommit.state == 'SKIPPED'
    assert '--no-precommit' in precommit.detail


def test_one_marker_enrolls_a_malformed_page(
    tmp_path: pathlib.Path,
    green_runner: list[tuple[str, tuple[str, ...], pathlib.Path]],
) -> None:
    """Test that either marker enrolls a page for generator validation."""
    _repository(tmp_path)
    write_page(
        tmp_path / 'wiki' / 'problems' / 'number_theory' / 'E0003' / '_index.md',
        PROBLEM_LINKS_BEGIN,
    )
    run_gate(tmp_path, precommit=False)
    builder = next(
        arguments
        for name, arguments, _ in green_runner
        if name == 'python' and 'scripts/build_problem_library_links.py' in arguments
    )
    assert builder[-3:-1] == ('--problem', 'E0003')


def test_wiki_lint_failure_reports_issues_before_advisory_notes(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Keep an actionable issue when later issues and notes exceed the summary."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary
    issue = 'library/example.md:59: Hyphen dangle: rejoin the wrapped line.'
    report = _lint_report(
        _lint_row('issue', 'hyphen_dangle', issue),
        *[_lint_row('issue', 'hyphen_dangle', 'Another hard issue.')] * 100,
        *[_lint_row('note', 'desc_long', 'unrelated.md: advisory note')] * 100,
    )

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            return subprocess.CompletedProcess((name, *args), 1, report, '')
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.failed
    assert issue in leg.detail
    assert 'unrelated.md' not in leg.detail
    assert len(leg.detail) < 600


@pytest.mark.parametrize(('returncode', 'stdout'), [(1, ''), (2, 'Preparing wiki\n')])
def test_wiki_lint_command_errors_keep_their_diagnostics(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
    returncode: int,
    stdout: str,
) -> None:
    """An absent issue report must still expose a command's stderr failure."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            return subprocess.CompletedProcess(
                (name, *args), returncode, stdout=stdout, stderr='Invalid wiki settings'
            )
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.failed
    assert 'Invalid wiki settings' in leg.detail


def test_wiki_lint_advisory_notes_do_not_fail_the_gate(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The exit status remains authoritative when lint returns only notes."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary

    report = _lint_report(
        *[_lint_row('note', 'desc_long', 'page.md: advisory note')] * 30
    )

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            return subprocess.CompletedProcess((name, *args), 0, report, '')
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.state == 'PASS'
    assert leg.detail == ''


def test_wiki_lint_stale_wikilinks_fail_the_gate(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """A stale wikilink fails the leg although wiki lint reports it as a note."""
    (tmp_path / 'docs').mkdir()
    runner = tools.core.gate._run_binary
    stale = 'guide.md: Stale link [[absent]]'
    report = _lint_report(
        _lint_row('note', 'desc_long', 'page.md: advisory note'),
        _lint_row('note', 'link_stale', stale),
    )
    arguments = []

    def lint(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'wiki' and args[0] == 'lint':
            arguments.append(args)
            return subprocess.CompletedProcess((name, *args), 0, report, '')
        return runner(name, *args, cwd=cwd)

    monkeypatch.setattr(tools.core.gate, '_run_binary', lint)
    leg = next(leg for leg in run_gate(tmp_path) if leg.name == 'wiki docs')
    assert leg.failed
    assert leg.detail == f'lint: {stale}'
    assert ('lint', '--path', 'docs', '--json') in arguments


def test_reflint_leg_caps_its_detail_and_fails_closed(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test the leg's name and states, the capped detail and its failure modes."""
    _repository(tmp_path)
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    run_git(tmp_path, 'add', '-A')
    run_git(tmp_path, 'commit', '-qm', 'seed')
    leg = next(
        leg for leg in run_gate(tmp_path, precommit=False) if leg.name == 'reflint'
    )
    assert leg == tools.core.gate.LegResult(
        'reflint', 'PASS', 'reflint: 8 page(s), 0 link(s), 0 finding(s)'
    )
    # twelve findings show as ten, a count of the rest and the summary
    write_page(
        tmp_path / 'wiki' / '_index.md',
        '# mathematics',
        '',
        *(f'See [gone](missing_{number}.md).' for number in range(12)),
    )
    leg = next(
        leg for leg in run_gate(tmp_path, precommit=False) if leg.name == 'reflint'
    )
    assert leg.state == 'FAIL'
    assert leg.unavailable is False
    shown = leg.detail.split('; ')
    assert shown[0] == 'wiki/_index.md:3: dangling link target missing_0.md'
    assert shown[9] == 'wiki/_index.md:12: dangling link target missing_9.md'
    assert shown[10:] == [
        '... 2 more (run `erdos reflint` for the full list)',
        'reflint: 8 page(s), 12 link(s), 12 finding(s)',
    ]
    # a page the lint cannot decode fails the leg, naming the page
    (tmp_path / 'tracked.md').write_bytes(b'# tracked\n\xff\n')
    leg = next(
        leg for leg in run_gate(tmp_path, precommit=False) if leg.name == 'reflint'
    )
    assert leg == tools.core.gate.LegResult(
        'reflint', 'FAIL', 'tracked.md: not UTF-8 (invalid start byte at byte 10)'
    )
    # a tree Git cannot list fails the leg by name
    shutil.rmtree(tmp_path / '.git')
    leg = next(
        leg for leg in run_gate(tmp_path, precommit=False) if leg.name == 'reflint'
    )
    assert leg.state == 'FAIL'
    assert leg.detail.startswith('working-file enumeration: ')
    assert 'not a git repository' in leg.detail


@pytest.mark.parametrize('failure', ['none', 'metadata', 'ledger', 'manifest'])
def test_native_claim_legs_check_current_files_and_continue_other_legs(
    tmp_path: pathlib.Path,
    green_runner: list[tuple[str, tuple[str, ...], pathlib.Path]],
    failure: str,
) -> None:
    """Test real metadata/view/manifest checks, read-only behavior, and aggregation."""
    _repository(tmp_path)
    relative = 'wiki/theory/graphs/L1_fixture/_index.md'
    metadata = (
        '---\nid: L1\nstatement: Every fixture vertex has finite degree.\n'
        'status: proved\ntier: 0\ndepends_on: []\n---\n\n***'
    )
    write_page(tmp_path / relative, metadata)
    write_page(
        tmp_path / 'wiki/theory/graphs/L1_fixture/evidence/test_never_run.py',
        'from pathlib import Path',
        'Path(__file__).with_name("executed").write_text("ran")',
        'raise RuntimeError("Evidence must not execute")',
    )
    write_views(tmp_path)
    if failure == 'metadata':
        write_page(tmp_path / relative, metadata.replace('id: L1', 'id: L2'))
    elif failure == 'ledger':
        write_page(
            tmp_path / relative,
            metadata.replace('finite degree', 'even degree'),
        )
    elif failure == 'manifest':
        write_page(tmp_path / 'lean/Manifest.json', '{"claims":')
    before = {
        path: (path.read_bytes(), path.stat().st_mtime_ns)
        for path in tmp_path.rglob('*')
        if path.is_file()
    }
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert len(legs) == 15
    ledger = by_name['native claim ledger']
    references = by_name['native claim references']
    assert ledger.state == ('FAIL' if failure in {'metadata', 'ledger'} else 'PASS')
    assert references.state == (
        'FAIL' if failure in {'metadata', 'manifest'} else 'PASS'
    )
    if failure == 'metadata':
        assert relative in ledger.detail
        assert 'blocked' in references.detail
        assert relative not in references.detail
    elif failure == 'ledger':
        # a statement edit leaves the standing view current
        assert ledger.detail == (
            'wiki/lemmas.md: stale generated ledger (run `erdos ledger`)'
        )
    elif failure == 'manifest':
        assert 'lean/Manifest.json' in references.detail
    assert by_name['library subjects'].state == 'PASS'
    assert by_name['problem claims'].state == 'PASS'
    assert by_name['wiki excludes'].state == 'PASS'
    assert by_name['library licenses'].state == 'PASS'
    assert by_name['wiki wiki'].state == 'PASS'
    assert by_name['wiki library'].state == 'PASS'
    assert by_name['wiki docs'].state == 'PASS'
    assert by_name['reflint'].state == 'PASS'
    assert by_name['pytest'].state == 'PASS'
    assert by_name['pre-commit'].state == 'PASS'
    assert by_name['lean build+audit+stamp'].state == 'SKIPPED'
    assert not any(name == 'bash' for name, _, _ in green_runner)
    assert {
        path: (path.read_bytes(), path.stat().st_mtime_ns)
        for path in tmp_path.rglob('*')
        if path.is_file()
    } == before
    assert not list(tmp_path.rglob('executed'))


def test_problem_layout_leg_is_required_and_continues_other_legs(
    tmp_path: pathlib.Path,
    green_runner: list[tuple[str, tuple[str, ...], pathlib.Path]],
) -> None:
    """Test a real layout failure is named while independent legs still run."""
    _repository(tmp_path)
    page = tmp_path / 'wiki/problems/number_theory/E0002/_index.md'
    write_page(page, _PROBLEM.replace('## Current assessment', '## Finite research'))
    before = page.read_bytes()
    legs = run_gate(tmp_path, precommit=False)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['problem layout'].state == 'FAIL'
    assert (
        'wiki/problems/number_theory/E0002/_index.md'
        in by_name['problem layout'].detail
    )
    assert 'Current assessment' in by_name['problem layout'].detail
    for name in (
        'problem claims',
        'library subjects',
        'wiki excludes',
        'library licenses',
        'wiki wiki',
        'wiki library',
        'wiki docs',
        'pytest',
    ):
        assert by_name[name].state == 'PASS'
    assert by_name['pre-commit'].state == 'SKIPPED'
    assert by_name['lean build+audit+stamp'].state == 'SKIPPED'
    assert not any(name == 'bash' for name, _, _ in green_runner)
    assert page.read_bytes() == before


def test_problem_claims_leg_caps_its_detail_and_counts_library_dependences(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test the capped findings, the dependence count and the closing notes."""
    _repository(tmp_path)
    disclaimer = 'Schema checks read the claims as recorded and award no standing.'
    leg = next(
        leg
        for leg in run_gate(tmp_path, precommit=False)
        if leg.name == 'problem claims'
    )
    assert leg == tools.core.gate.LegResult(
        'problem claims',
        'PASS',
        '0 problem(s); 0 claim page(s); 0 provisional standing(s) without a claim'
        f' page; 0 claim page(s) without authors; {disclaimer}',
    )
    # thirteen solved problems, one with an accepted claim resting on two library
    # result pages and twelve with no claim page
    problems = tmp_path / 'wiki' / 'problems' / 'number_theory'
    standing = 'desc: Synthetic problem.\nstatus: solved\nclaim: proved\ntags: [primes]'
    for number in range(3, 16):
        write_page(
            problems / f'E{number:04d}' / '_index.md',
            _PROBLEM.replace('desc: Synthetic problem.', standing),
        )
    write_page(
        problems / 'E0003' / 'claims' / '2026_01_02_claimant.md',
        '---',
        'title: A claimed proof',
        'desc: A synthetic claim.',
        'authors:',
        '- A. Claimant',
        'status: accepted',
        'claim: proved',
        'scope: full',
        'evidence:',
        '- refereed',
        'published: 2026-01-02',
        'submitted: 2026-01-02',
        'links:',
        '- url: https://example.org/paper',
        '  kind: paper',
        '  date: 2026-01-02',
        '---',
        '',
        '***',
        '',
        'The claimant proves the statement.',
        '',
        '**Depends on.** [[../library/subject/first/theorem_1|Theorem 1]] and',
        '[[../library/subject/first/lemma_2|Lemma 2]].',
    )
    card = tmp_path / 'library' / 'subject' / 'first'
    write_page(card / '_index.md', '---', 'name: subject/first', '---', '', '***')
    for result in ('theorem_1', 'lemma_2'):
        write_page(card / f'{result}.md', '---', f'name: subject/first/{result}', '---')
    # the dependences show as a count beside the counts and the disclaimer
    dependences = '2 library dependence(s) (run `erdos problem-claims` to list them)'
    counts = (
        '13 problem(s); 1 claim page(s); 12 provisional standing(s) without a claim'
        ' page; 0 claim page(s) without authors'
    )
    leg = next(
        leg
        for leg in run_gate(tmp_path, precommit=False)
        if leg.name == 'problem claims'
    )
    assert leg == tools.core.gate.LegResult(
        'problem claims', 'PASS', '; '.join([dependences, counts, disclaimer])
    )
    # with --settled, twelve findings show as ten and a count of the rest, and
    # the pointers name the settled command
    settled_dependences = (
        '2 library dependence(s) (run `erdos problem-claims --settled` to list them)'
    )
    findings = [
        f'wiki/problems/number_theory/E{number:04d}/_index.md:'
        " provisional 'solved'/'proved' with no claim page"
        for number in range(4, 14)
    ]
    leg = next(
        leg
        for leg in run_gate(tmp_path, precommit=False, settled=True)
        if leg.name == 'problem claims'
    )
    assert leg == tools.core.gate.LegResult(
        'problem claims',
        'FAIL',
        '; '.join(
            [
                *findings,
                '... 2 more (run `erdos problem-claims --settled` for the full list)',
                settled_dependences,
                counts,
                disclaimer,
            ]
        ),
    )


def test_library_licenses_leg_names_an_unreadable_record_and_continues_other_legs(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test an arXiv record that is not JSON is a finding of the leg naming it, and the gate goes on."""
    _repository(tmp_path)
    # a card holding a PDF and its transcription, with a malformed arXiv record
    card = tmp_path / 'library' / 'subject' / 'first'
    write_page(card / '_index.md', '---', 'license: MIT', '---', '', '***')
    (card / 'first.pdf').write_bytes(b'')
    write_page(card / 'first.md', 'The paper.')
    write_page(card / '.arxiv' / 'first.json', '{not json')
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    legs = run_gate(tmp_path, precommit=False)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['library licenses'].state == 'FAIL'
    assert by_name['library licenses'].detail.startswith(
        'library/subject/first/_index.md: arXiv record'
        ' library/subject/first/.arxiv/first.json is not JSON ('
    )
    for name in ('problem layout', 'problem claims', 'native claim ledger'):
        assert by_name[name].state == 'PASS'


def test_library_licenses_leg_caps_its_detail(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int]
) -> None:
    """Test twelve findings show as ten, a count of the rest and the summary."""
    _repository(tmp_path)
    # twelve cards, each holding a file under no license
    for number in range(12):
        card = tmp_path / 'library' / 'subject' / f'card_{number:02d}'
        write_page(card / '_index.md', '---', 'desc: A card.', '---', '', '***')
        write_page(card / 'notes.txt', 'Notes.')
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    leg = next(
        leg
        for leg in run_gate(tmp_path, precommit=False)
        if leg.name == 'library licenses'
    )
    findings = [
        f'library/subject/card_{number:02d}/_index.md: missing license (holds notes.txt)'
        for number in range(10)
    ]
    assert leg == tools.core.gate.LegResult(
        'library licenses',
        'FAIL',
        '; '.join(
            [
                *findings,
                '... 2 more (run `erdos license-audit` for the full list)',
                'license-audit: 12 cards, 12 held files, 12 findings, 0 notes',
            ]
        ),
    )


def test_gate_collects_root_tests_and_package_doctests_only(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test root tests and package doctests gate without collecting evidence."""
    # each subprocess must read changed fixture source, not same-second bytecode
    monkeypatch.setenv('PYTHONDONTWRITEBYTECODE', '1')
    # the real root configuration drives collection; only the worker count changes
    shutil.copyfile(
        pathlib.Path(__file__).resolve().parents[2] / 'pyproject.toml',
        tmp_path / 'pyproject.toml',
    )
    monkeypatch.setenv('PYTEST_ADDOPTS', '-n 0')
    write_page(tmp_path / 'tools' / '__init__.py', '"""A fixture package."""')
    write_page(
        tmp_path / 'tools' / 'probe.py',
        '"""A checked example.',
        '',
        '>>> 2 + 2',
        '4',
        '"""',
    )
    test = tmp_path / 'tests' / 'test_probe.py'
    write_page(test, 'def test_probe():', '    assert True')
    for name in (
        'evidence/test_never_collect.py',
        'wiki/theory/fixture/evidence/test_never_collect.py',
        'scripts/test_never_collect.py',
    ):
        write_page(
            tmp_path / name,
            'raise RuntimeError("Mathematical evidence must not be collected.")',
        )
    # both intended roots are collected and unrelated programs stay untouched
    legs = run_gate(tmp_path, precommit=False)
    leg = next(leg for leg in legs if leg.name == 'pytest')
    assert leg.state == 'PASS', leg
    # a failure confined to the relocated tests still blocks the battery
    write_page(test, 'def test_probe():', '    assert False')
    legs = run_gate(tmp_path, precommit=False)
    leg = next(leg for leg in legs if leg.name == 'pytest')
    assert leg.state == 'FAIL', leg
    assert 'failed' in leg.detail, leg
    # a package doctest failure independently blocks the same leg
    write_page(test, 'def test_probe():', '    assert True')
    write_page(
        tmp_path / 'tools' / 'probe.py',
        '"""A failing example.',
        '',
        '>>> 2 + 2',
        '5',
        '"""',
    )
    legs = run_gate(tmp_path, precommit=False)
    leg = next(leg for leg in legs if leg.name == 'pytest')
    assert leg.state == 'FAIL', leg
    assert 'failed' in leg.detail, leg


def test_missing_pytest_configuration_fails_without_starting_pytest(
    tmp_path: pathlib.Path,
    green_runner: list[tuple[str, tuple[str, ...], pathlib.Path]],
) -> None:
    """Test that missing pytest configuration is a named required-leg failure."""
    _repository(tmp_path)
    (tmp_path / 'pyproject.toml').unlink()
    by_name = {leg.name: leg for leg in run_gate(tmp_path, precommit=False)}
    assert by_name['pytest'].state == 'FAIL'
    assert by_name['pytest'].detail == 'missing pyproject.toml'
    assert by_name['pytest'].unavailable is False
    assert not any(
        arguments[:2] == ('-m', 'pytest') for _, arguments, _ in green_runner
    )


@pytest.mark.parametrize('strict', [False, True])
def test_intake_skips_only_the_repository_tests(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
    strict: bool,
) -> None:
    """Test that --intake skips a failing test suite visibly and runs every other leg."""
    _repository(tmp_path)
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    run_git(tmp_path, 'add', '-A')
    run_git(tmp_path, 'commit', '-qm', 'seed')
    green = tools.core.gate._run_binary
    suites: list[tuple[str, ...]] = []

    def failing_suite(
        name: str, *args: str, cwd: pathlib.Path
    ) -> subprocess.CompletedProcess:
        if args[:2] != ('-m', 'pytest'):
            return green(name, *args, cwd=cwd)
        suites.append(args)
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=1, stdout='1 failed', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', failing_suite)
    # the full battery runs the suite and fails on it
    full = {leg.name: leg for leg in run_gate(tmp_path, strict=strict)}
    assert full['pytest'].state == 'FAIL'
    assert len(suites) == 1
    # the intake battery runs every other leg alike and never starts the suite
    legs = run_gate(tmp_path, intake=True, strict=strict)
    assert [leg.name for leg in legs] == list(full)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['pytest'].state == 'SKIPPED'
    assert by_name['pytest'].detail == 'disabled by --intake'
    assert all(
        (leg.state, leg.detail) == (full[leg.name].state, full[leg.name].detail)
        for leg in legs
        if leg.name != 'pytest'
    )
    assert not any(leg.failed for leg in legs)
    assert len(suites) == 1


@pytest.mark.parametrize('strict', [False, True])
def test_missing_required_roots_fail_their_legs_by_name(
    tmp_path: pathlib.Path, stub_binaries: dict[str, int], strict: bool
) -> None:
    """Test that an absent corpus or wiki root fails its leg instead of skipping."""
    _repository(tmp_path)
    shutil.rmtree(tmp_path / 'wiki')
    shutil.rmtree(tmp_path / 'docs')
    legs = run_gate(tmp_path, precommit=False, strict=strict)
    by_name = {leg.name: leg for leg in legs}
    for name in (
        'problem layout',
        'problem claims',
        'problem library links',
        'library subjects',
        'wiki excludes',
        'library licenses',
        'native claim ledger',
        'native claim references',
        'wiki wiki',
    ):
        assert by_name[name].state == 'FAIL', by_name[name]
        assert by_name[name].detail == 'missing required wiki/ root'
    assert by_name['wiki docs'].state == 'FAIL'
    assert by_name['wiki docs'].detail == 'missing required docs/ root'
    assert by_name['wiki library'].state == 'PASS'
    # a missing input is a failure of the request, never an unavailable tool
    assert not any(leg.unavailable for leg in legs)
    # only the present root reached the wiki tool
    assert stub_binaries['wiki'] == 2


def test_lean_leg_skips_by_default_and_never_silently_certifies(
    tmp_path: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that the lean leg runs only under a flag, else reports SKIPPED.

    A requested leg without the launcher fails by name. Off a git checkout
    there is no prospective tree to record, so both flags run the leg and
    neither writes a receipt.
    """
    write_claim(tmp_path / 'wiki', 'graphs', 1, 'fixture')
    write_views(tmp_path)
    # a requested leg without the launcher fails by name and runs nothing
    legs = run_gate(tmp_path, lean=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'FAIL'
    assert by_name['lean build+audit+stamp'].detail == 'missing lean/scripts/gate.sh'
    assert not fake_lake.exists()
    _lean_project(tmp_path)
    legs = run_gate(tmp_path)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'SKIPPED'
    assert 'never certified' in by_name['lean build+audit+stamp'].detail
    assert by_name['lean build+audit+stamp'].unavailable is False
    assert not fake_lake.exists()
    # --lean runs the leg; off a git checkout no receipt can be recorded
    legs = run_gate(tmp_path, lean=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'PASS'
    assert by_name['lean build+audit+stamp'].detail == (
        'build, audit, self-test stamp, and kernel replay checked;'
        ' not a git checkout; no receipt written'
    )
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    # --lean-if-changed falls back to running the leg, saying why
    legs = run_gate(tmp_path, lean_if_changed=True)
    by_name = {leg.name: leg for leg in legs}
    assert by_name['lean build+audit+stamp'].state == 'PASS'
    assert by_name['lean build+audit+stamp'].detail == (
        'build, audit, self-test stamp, and kernel replay checked;'
        ' not a git checkout; no receipt written'
    )
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            *_SOURCES_FIRST,
            'build',
            'exe audit --check',
            _REPLAY,
        ]
        * 2
    )
    assert not (tmp_path / 'lean' / '.lake' / 'validated.json').exists()


def test_untrackable_lean_tree_runs_the_leg_and_states_why(
    tmp_path: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that a lean/ tree Git cannot fingerprint runs the leg, saying why.

    A checkout whose lean/ holds only ignored content has no prospective
    tree, which is not the same as being outside a checkout: the detail
    carries Git's reason, the leg runs every time, and no receipt is
    written.
    """
    # a committed checkout whose entire lean/ project is ignored
    root = tmp_path / 'repo'
    write_claim(root / 'wiki', 'graphs', 1, 'fixture')
    write_views(root)
    write_page(root / '.gitignore', 'lean/')
    _lean_project(root)
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    # the leg runs, the detail names git's reason and counts every file of the
    # ignored lean/ as untracked, and nothing is recorded
    legs = run_gate(root, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert leg.detail.startswith(
        'build, audit, self-test stamp, and kernel replay checked,'
        ' not on the tracked text: 0 tracked files edited, '
    )
    assert '; no prospective lean/ tree (' in leg.detail
    assert leg.detail.endswith('); no receipt written')
    assert 'prefix lean/ not found' in leg.detail
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    assert not (root / tools.core.gate._LEAN_RECEIPT).exists()
    # with nothing recorded, the next conditional run runs the leg again
    legs = run_gate(root, lean_if_changed=True)
    assert _lean(legs).state == 'PASS'
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            *_SOURCES_FIRST,
            'build',
            'exe audit --check',
            _REPLAY,
        ]
        * 2
    )


def test_precommit_covers_all_existing_working_files(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test untracked coverage, ignored/deleted omissions, and complete batches."""
    run_git(tmp_path, 'init', '-q', '-b', 'main')
    write_page(
        tmp_path / '.pre-commit-config.yaml',
        'exclude: ^wiki/|^lean/(?!scripts/.*\\.sh$)',
        'repos: []',
    )
    write_page(tmp_path / '.gitignore', 'ignored.py')
    write_page(tmp_path / 'existing.py', 'pass')
    write_page(tmp_path / 'deleted.py', 'pass')
    run_git(tmp_path, 'add', '.')
    (tmp_path / 'deleted.py').unlink()
    write_page(tmp_path / 'ignored.py', 'pass')
    expected = {'.pre-commit-config.yaml', '.gitignore', 'existing.py'}
    # the configuration's top-level exclude keeps wiki/ and lean/ apart
    # from its scripts/ shell scripts away from the hooks
    write_page(tmp_path / 'wiki' / 'theory' / 'note.md', '# note')
    write_page(tmp_path / 'lean' / 'Erdos' / 'Basic.lean', '-- lean')
    write_page(tmp_path / 'lean' / 'scripts' / 'README.md', '# scripts')
    write_page(tmp_path / 'lean' / 'scripts' / 'gate.sh', '#!/usr/bin/env bash')
    expected.add('lean/scripts/gate.sh')
    # enough long names that their arguments need more than one run
    folder = '/'.join(['scripts', *(letter * 200 for letter in 'abc')])
    for index in range(450):
        name = f'{folder}/helper_{index:03d}.py'
        write_page(tmp_path / name, 'pass')
        expected.add(name)
    batches = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            assert args[:3] == ('run', '--color=never', '--files')
            batches.append(args[3:])
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    legs = run_gate(tmp_path)
    covered = [path for batch in batches for path in batch]
    assert len(batches) > 1
    assert set(covered) == expected
    assert len(covered) == len(expected)
    assert next(leg for leg in legs if leg.name == 'pre-commit').state == 'PASS'


def test_precommit_does_not_follow_working_tree_symlinks(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test mutating hooks cannot reach final or replaced-directory link targets."""
    root = tmp_path / 'repo'
    write_page(root / '.pre-commit-config.yaml', 'repos: []')
    write_page(root / 'regular.py', 'pass')
    write_page(root / 'nested' / 'helper.py', 'external')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    index = root / '.git' / 'index'
    before = (index.read_bytes(), index.stat().st_mtime_ns)
    outside = tmp_path / 'outside'
    (root / 'nested').rename(outside)
    (root / 'nested').symlink_to(outside, target_is_directory=True)
    (root / 'final.py').symlink_to(outside / 'helper.py')
    covered = []

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            assert args[:3] == ('run', '--color=never', '--files')
            covered.extend(args[3:])
            for name in args[3:]:
                path = cwd / name
                if path.suffix == '.py':
                    path.write_text('formatted\n', encoding='utf-8')
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    legs = run_gate(root)
    assert next(leg for leg in legs if leg.name == 'pre-commit').state == 'PASS'
    assert set(covered) == {'.pre-commit-config.yaml', 'regular.py'}
    assert (root / 'regular.py').read_text(encoding='utf-8') == 'formatted\n'
    assert (outside / 'helper.py').read_text(encoding='utf-8') == 'external\n'
    assert (index.read_bytes(), index.stat().st_mtime_ns) == before


@pytest.mark.parametrize('strict', [False, True])
@pytest.mark.parametrize('failure', ['missing git', 'broken index', 'noncheckout'])
def test_precommit_fails_closed_on_unenumerable_working_files(
    tmp_path: pathlib.Path,
    stub_binaries: dict[str, int],
    monkeypatch: pytest.MonkeyPatch,
    strict: bool,
    failure: str,
) -> None:
    """Test incomplete Git coverage fails by leg name without invoking hooks."""
    write_page(tmp_path / '.pre-commit-config.yaml', 'repos: []')
    if failure != 'noncheckout':
        run_git(tmp_path, 'init', '-q', '-b', 'main')
    if failure == 'missing git':
        monkeypatch.setenv('PATH', str(tmp_path / 'no-executables'))
        reason = 'git unavailable'
    elif failure == 'broken index':
        broken = write_page(tmp_path / 'broken-index', 'broken')
        monkeypatch.setenv('GIT_INDEX_FILE', str(broken))
        reason = 'index file smaller than expected'
    else:
        reason = 'not a git repository'
    legs = run_gate(tmp_path, strict=strict)
    leg = next(leg for leg in legs if leg.name == 'pre-commit')
    assert leg.state == 'FAIL'
    assert leg.detail.startswith('working-file enumeration: ')
    assert reason in leg.detail
    assert 'pre-commit' not in stub_binaries


@pytest.mark.parametrize(
    ('hook', 'reported', 'absent'),
    [
        # a fixing hook rewrites a batch file in place
        (
            'path = pathlib.Path("page.md")\n'
            'path.write_text(path.read_text().replace(" \\n", "\\n"))',
            [
                'hook probe failed (files were modified by this hook)',
                'written in the batch during the run',
                'review and commit): page.md',
            ],
            ['outside the batch', 'nothing written'],
        ),
        # another writer edits a tracked file the hooks never see
        (
            'pathlib.Path(".notes/memory.md").write_text("# Edited\\n")',
            [
                'hook probe failed (files were modified by this hook)',
                'written outside the batch during the run',
                'while the gate runs): .notes/memory.md',
            ],
            ['in the batch', 'nothing written'],
        ),
        # another process stages an earlier edit, writing no file
        (
            'subprocess.run(["git", "add", ".notes/memory.md"], check=True)',
            [
                'hook probe failed (files were modified by this hook)',
                'nothing written during the run (another process changed the index',
            ],
            ['written in', 'written outside'],
        ),
        # a checker reports a fault in its own output
        (
            'print("page.md:1: trailing space")\nraise SystemExit(1)',
            ['hook probe failed (exit code: 1): page.md:1: trailing space'],
            ['written', 'modified'],
        ),
    ],
)
def test_precommit_failures_name_the_hook_and_the_files_written(
    tmp_path: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    hook: str,
    reported: list[str],
    absent: list[str],
) -> None:
    """Test a failed batch names its hook, its output and the files written meanwhile."""
    root = tmp_path / 'repo'
    write_page(
        root / '.pre-commit-config.yaml',
        'exclude: ^\\.notes/',
        'repos:',
        '  - repo: local',
        '    hooks:',
        '      - id: probe',
        '        name: probe',
        f'        entry: {json.dumps(f"{shlex.quote(sys.executable)} hook.py")}',
        '        language: unsupported',
        '        files: ^page\\.md$',
    )
    write_page(root / 'hook.py', 'import pathlib', 'import subprocess', hook)
    write_page(root / 'page.md', '# Page ')
    write_page(root / '.notes' / 'memory.md', '# Memory')
    run_git(root, 'init', '-q', '-b', 'main')
    run_git(root, 'add', '-A')
    run_git(root, 'commit', '-qm', 'seed')
    # an uncommitted edit outside the hooks' files, which the staging scenario adds
    write_page(root / '.notes' / 'memory.md', '# Memory', 'More.')
    real = tools.core.gate._run_binary

    def runner(name: str, *args: str, cwd: pathlib.Path) -> subprocess.CompletedProcess:
        if name == 'pre-commit':
            return real(name, *args, cwd=cwd)
        return subprocess.CompletedProcess(
            args=(name, *args), returncode=0, stdout='', stderr=''
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', runner)
    # keep pre-commit's store out of the user's cache
    monkeypatch.setenv('PRE_COMMIT_HOME', str(tmp_path / 'store'))
    leg = next(leg for leg in run_gate(root) if leg.name == 'pre-commit')
    assert leg.state == 'FAIL'
    for text in reported:
        assert text in leg.detail
    for text in absent:
        assert text not in leg.detail


# ------ conditional lean leg


@pytest.mark.parametrize('conditional', [False, True])
def test_lean_if_changed_writes_a_receipt_then_skips_unchanged_inputs(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, conditional: bool
) -> None:
    """Test that a passing conditional run records the tree and unchanged inputs skip.

    The receipt names the prospective ``lean/`` tree, so on a clean
    checkout it equals the committed subtree; a docs-only change leaves
    it matching, an explicit ``--lean`` always runs the leg, and the
    real index is never touched along the way.
    """
    index = run_git(lean_repo, 'ls-files', '-s').stdout
    committed = run_git(lean_repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    # the first conditional run finds no receipt: the leg runs, names the tree
    # it judged, and records it
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert leg.detail == (
        f'build, audit, self-test stamp, and kernel replay checked on tree {committed};'
        ' receipt written (lean/.lake/validated.json)'
    )
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    receipt = lean_repo / tools.core.gate._LEAN_RECEIPT
    assert json.loads(receipt.read_text(encoding='utf-8')) == {
        'version': 2,
        'tree': committed,
    }
    # a docs-only change leaves the lean/ tree alone: the leg skips visibly
    write_page(lean_repo / 'docs' / 'notes.md', '# notes')
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'SKIPPED'
    assert leg.detail == _RECEIPT_SKIP
    assert leg.unavailable is False
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    # an explicit --lean always runs the leg and refreshes the receipt
    legs = run_gate(lean_repo, lean=True, lean_if_changed=conditional)
    assert _lean(legs).state == 'PASS'
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            *_SOURCES_FIRST,
            'build',
            'exe audit --check',
            _REPLAY,
        ]
        * 2
    )
    assert json.loads(receipt.read_text(encoding='utf-8'))['tree'] == committed
    # the real index never changed
    assert run_git(lean_repo, 'ls-files', '-s').stdout == index


@pytest.mark.parametrize(
    'receipt_kind', ['older schema', 'malformed', 'not a record', 'wrong tree']
)
def test_lean_if_changed_revalidates_untrusted_receipts(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, receipt_kind: str
) -> None:
    """Test that old, malformed, or mismatching receipts cannot skip validation."""
    committed = run_git(lean_repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    data = {'version': 2, 'tree': committed}
    if receipt_kind == 'older schema':
        data['version'] = 1
    elif receipt_kind == 'wrong tree':
        data['tree'] = '0000'
    receipt = lean_repo / tools.core.gate._LEAN_RECEIPT
    if receipt_kind == 'malformed':
        text = '{'
    elif receipt_kind == 'not a record':
        text = json.dumps([committed])
    else:
        text = json.dumps(data)
    receipt.write_text(text, encoding='utf-8')
    legs = run_gate(lean_repo, lean_if_changed=True)
    assert _lean(legs).state == 'PASS', _lean(legs)
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    assert json.loads(receipt.read_text(encoding='utf-8')) == {
        'version': 2,
        'tree': committed,
    }


def test_a_tracked_receipt_fails_the_conditional_leg(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that a receipt committed by force fails the leg instead of skipping it.

    The fingerprint leaves ``lean/.lake`` out, so a committed receipt still
    names the prospective tree and would let the leg skip. A tracked name at the
    top of ``lean/`` outside those the launcher admits is refused first, with
    the launcher's message, and the launcher does not run.
    """
    legs = run_gate(lean_repo, lean_if_changed=True)
    assert _lean(legs).state == 'PASS', _lean(legs)
    run_git(lean_repo, 'add', '-f', tools.core.gate._LEAN_RECEIPT)
    run_git(lean_repo, 'commit', '-qm', 'receipt')
    before, _ = tools.core.gate._fingerprint(lean_repo)
    assert before == tools.core.gate._read_receipt(lean_repo)
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'FAIL', leg
    assert leg.detail == (
        'Error: lean/.lake is not one of the names the gate admits at the top of lean/.'
    )
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]


def test_admitted_names_agree_with_the_launcher() -> None:
    """Keep the Python leg's list of admitted names equal to the launcher's."""
    launcher = (
        pathlib.Path(__file__).resolve().parents[2] / 'lean' / 'scripts' / 'gate.sh'
    )
    listed = re.search(
        r'^ADMITTED_NAMES=\((.*?)\)$',
        launcher.read_text(encoding='utf-8'),
        flags=re.MULTILINE | re.DOTALL,
    )
    assert listed is not None
    assert {name.encode() for name in listed.group(1).split()} == set(
        tools.core.gate._LEAN_TOP_NAMES
    )


@pytest.mark.parametrize(
    argnames=('paths', 'refusal'),
    argvalues=[
        (
            ['lean/Erdos/L1.lean', 'lean/Erdos/l1.lean'],
            'Error: lean/Erdos/L1.lean and lean/Erdos/l1.lean differ only in case.',
        ),
        (
            ['lean/Erdos/a b.lean'],
            'Error: lean/Erdos/a b.lean has a byte outside A-Z a-z 0-9 . _ / - in'
            ' its name.',
        ),
    ],
    ids=['case-pair', 'space'],
)
def test_a_receipt_is_not_trusted_beside_paths_a_disk_could_merge(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, paths: list[str], refusal: str
) -> None:
    """Test that a receipt naming the tree is not trusted while T1 refuses a path.

    The paths are tracked through the index alone, so no disk folds them, and
    the receipt is made to name the prospective tree, as one that would let the
    leg skip; the leg fails with the launcher's message and does not run it.
    """
    legs = run_gate(lean_repo, lean_if_changed=True)
    assert _lean(legs).state == 'PASS', _lean(legs)
    for path in paths:
        blob = subprocess.run(
            ['git', 'hash-object', '-w', '--stdin'],
            cwd=lean_repo,
            input=f'-- {path}\n',
            capture_output=True,
            text=True,
            check=True,
        ).stdout.strip()
        run_git(
            lean_repo, 'update-index', '--add', '--cacheinfo', f'100644,{blob},{path}'
        )
    run_git(lean_repo, 'commit', '-qm', 'paths')
    before, _ = tools.core.gate._fingerprint(lean_repo)
    assert before is not None
    tools.core.gate._write_receipt(lean_repo, before)
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'FAIL', leg
    assert leg.detail == refusal
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]


@pytest.mark.parametrize('change', ['edited', 'untracked'])
def test_a_receipt_is_written_only_for_the_tracked_text(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, change: str
) -> None:
    """Test that a gate beside edited or untracked files passes and writes no receipt.

    The launcher's last line counts what it compiled besides the tracked text;
    the leg's detail carries the counts, no receipt is written, and the next
    conditional run runs the whole Lean leg.
    """
    if change == 'edited':
        write_page(
            lean_repo / 'lean' / 'Erdos' / 'Basic.lean', 'theorem t : 1 = 1 := rfl'
        )
    else:
        write_page(
            lean_repo / 'lean' / 'Erdos' / 'Extra.lean', 'theorem u : True := trivial'
        )
    counts = (
        '1 tracked files edited, 0 untracked'
        if change == 'edited'
        else ('0 tracked files edited, 1 untracked')
    )
    for _ in range(2):
        legs = run_gate(lean_repo, lean_if_changed=True)
        leg = _lean(legs)
        assert leg.state == 'PASS', leg
        assert leg.detail == (
            'build, audit, self-test stamp, and kernel replay checked,'
            f' not on the tracked text: {counts}; no receipt written'
        )
        assert not (lean_repo / tools.core.gate._LEAN_RECEIPT).exists()
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            *_SOURCES_FIRST,
            'build',
            'exe audit --check',
            _REPLAY,
        ]
        * 2
    )


def test_a_receipt_is_written_only_for_the_tree_the_leg_took(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that a launcher naming another tree than the leg's fingerprint writes no receipt."""
    other = '0' * 40
    write_page(
        lean_repo / 'lean' / 'scripts' / 'gate.sh',
        f'echo "Lean gate passed on tree {other}."',
    )
    run_git(lean_repo, 'commit', '-qam', 'a launcher naming another tree')
    committed = run_git(lean_repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert leg.detail == (
        f'build, audit, self-test stamp, and kernel replay checked on tree {other};'
        f' a commit made now would record tree {committed}; no receipt written'
    )
    assert not (lean_repo / tools.core.gate._LEAN_RECEIPT).exists()


def test_lean_leg_fails_a_launcher_that_passes_without_its_verdict(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that a launcher exiting zero without saying what it judged fails the leg."""
    write_page(lean_repo / 'lean' / 'scripts' / 'gate.sh', 'echo "all is well"')
    leg = _lean(run_gate(lean_repo, lean=True))
    assert leg.state == 'FAIL', leg
    assert leg.detail == 'the launcher ended without its verdict line'
    assert not (lean_repo / tools.core.gate._LEAN_RECEIPT).exists()


def test_lean_leg_fails_a_bare_verdict_in_a_checkout(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that the bare verdict fails the leg where it took a fingerprint.

    In a checkout the launcher names a tree or gives two counts; the bare line
    says it took itself to be outside a checkout and judged no tracked file.
    """
    write_page(lean_repo / 'lean' / 'scripts' / 'gate.sh', 'echo "Lean gate passed."')
    leg = _lean(run_gate(lean_repo, lean=True))
    assert leg.state == 'FAIL', leg
    assert leg.detail == (
        'the launcher named no tree and gave no counts in a checkout:'
        ' it judged no tracked file'
    )
    assert not (lean_repo / tools.core.gate._LEAN_RECEIPT).exists()


@pytest.mark.parametrize('flag', ['lean', 'lean_if_changed'])
@pytest.mark.parametrize('stamp', ['missing', 'stale', 'fresh'])
def test_lean_gate_requires_a_fresh_selftest_stamp(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, flag: str, stamp: str
) -> None:
    """Test that successful build and audit commands require a fresh self-test stamp."""
    path = lean_repo / 'lean' / 'scripts' / 'selftest.stamp'
    if stamp == 'missing':
        path.unlink()
    elif stamp == 'stale':
        write_page(lean_repo / 'lean' / 'Audit' / 'Main.lean', '-- changed audit')
    legs = run_gate(
        lean_repo, lean=flag == 'lean', lean_if_changed=flag == 'lean_if_changed'
    )
    leg = _lean(legs)
    # the replay runs only once the stamp check has passed
    replayed = [_REPLAY] if stamp == 'fresh' else []
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        *replayed,
    ]
    receipt = lean_repo / tools.core.gate._LEAN_RECEIPT
    if stamp == 'fresh':
        assert leg.state == 'PASS', leg
        assert receipt.is_file()
    else:
        assert leg.state == 'FAIL', leg
        assert (
            'no audit self-test stamp' if stamp == 'missing' else 'stamp is stale'
        ) in leg.detail
        assert not receipt.exists()


@pytest.mark.parametrize(
    argnames='change',
    argvalues=[
        'staged',
        'unstaged',
        'untracked',
        'deleted',
        'renamed',
        'force-staged ignored',
        'committed without the gate',
    ],
)
def test_lean_changes_invalidate_the_receipt(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path, change: str
) -> None:
    """Test that every kind of lean/ change makes the conditional leg run again.

    The fingerprint reads the working tree as a commit made now would,
    so an unstaged edit, a bare deletion, a rename, and an ignored file
    forced into the index all count -- and so does a commit made
    without running the gate, since the receipt names content, not a
    commit.
    """
    # record the current tree
    run_gate(lean_repo, lean_if_changed=True)
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    # change the lean/ tree the given way
    source = lean_repo / 'lean' / 'Erdos' / 'Basic.lean'
    if change == 'staged':
        source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
        run_git(lean_repo, 'add', 'lean/Erdos/Basic.lean')
    elif change == 'unstaged':
        source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
    elif change == 'untracked':
        write_page(
            lean_repo / 'lean' / 'Erdos' / 'Extra.lean', 'theorem u : True := trivial'
        )
    elif change == 'deleted':
        source.unlink()
    elif change == 'renamed':
        source.rename(source.with_name('Renamed.lean'))
    elif change == 'force-staged ignored':
        write_page(lean_repo / 'lean' / 'Erdos' / 'build.log', 'ignored, forced in')
        run_git(lean_repo, 'add', '-f', 'lean/Erdos/build.log')
    elif change == 'committed without the gate':
        source.write_text('theorem t : True := by trivial\n', encoding='utf-8')
        run_git(lean_repo, 'commit', '-qam', 'force-save')
    # the receipt no longer matches: the leg runs again
    legs = run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(legs)
    assert leg.state == 'PASS', leg
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines()
        == [
            *_SOURCES_FIRST,
            'build',
            'exe audit --check',
            _REPLAY,
        ]
        * 2
    )


def test_conditional_lean_leg_does_not_skip_beside_a_file_git_does_not_track(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that the leg skips on no receipt beside a file Git ignores under ``lean/``.

    Lake compiles a source whether or not Git ignores it, and an ignored file
    is in no fingerprint, so the receipt still names the tree. The leg runs the
    launcher, which counts the file, and skips again once the file is gone.
    """
    run_gate(lean_repo, lean_if_changed=True)
    leg = _lean(run_gate(lean_repo, lean_if_changed=True))
    assert leg.state == 'SKIPPED', leg
    ignored = lean_repo / 'lean' / 'Erdos' / 'build.log'
    write_page(ignored, 'ignored by pattern')
    calls = fake_lake.read_text(encoding='utf-8')
    leg = _lean(run_gate(lean_repo, lean_if_changed=True))
    assert leg.state == 'PASS', leg
    assert leg.detail == (
        'build, audit, self-test stamp, and kernel replay checked,'
        ' not on the tracked text: 0 tracked files edited, 1 untracked;'
        ' no receipt written'
    )
    assert fake_lake.read_text(encoding='utf-8') != calls
    ignored.unlink()
    leg = _lean(run_gate(lean_repo, lean_if_changed=True))
    assert leg.state == 'SKIPPED', leg


def test_receipt_ignores_lake_runtime_and_travels_between_worktrees(
    lean_repo: pathlib.Path, fake_lake: pathlib.Path
) -> None:
    """Test that lake runtime changes never invalidate and identical trees share a receipt."""
    run_gate(lean_repo, lean_if_changed=True)
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    # runtime content under lean/.lake is outside the fingerprint
    lake = lean_repo / 'lean' / '.lake'
    write_page(lake / 'build' / 'lib' / 'Erdos' / 'Basic.olean', 'object code')
    write_page(lake / 'packages' / 'mathlib' / 'Mathlib.lean', 'import Mathlib')
    legs = run_gate(lean_repo, lean_if_changed=True)
    assert _lean(legs).state == 'SKIPPED'
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]
    # a linked worktree with identical lean/ content honors a copied receipt
    worktree = lean_repo.parent / 'worktree'
    run_git(lean_repo, 'worktree', 'add', '-q', f'{worktree}', '-b', 'leaf')
    _warm_cache(worktree)
    receipt = tools.core.gate._LEAN_RECEIPT
    shutil.copyfile(lean_repo / receipt, worktree / receipt)
    legs = run_gate(worktree, lean_if_changed=True)
    assert _lean(legs).state == 'SKIPPED'
    assert _lean(legs).detail == _RECEIPT_SKIP
    assert fake_lake.read_text(encoding='utf-8').splitlines() == [
        *_SOURCES_FIRST,
        'build',
        'exe audit --check',
        _REPLAY,
    ]


@pytest.mark.parametrize(
    argnames='scenario',
    argvalues=[
        'build fails',
        'audit fails',
        'replay fails',
        'launcher unavailable',
        'inputs change during validation',
    ],
)
def test_lean_failures_and_shifting_inputs_write_no_receipt(
    lean_repo: pathlib.Path,
    fake_lake: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
    scenario: str,
) -> None:
    """Test that only a clean pass over unchanged inputs records a receipt.

    A build, audit or replay failure fails the leg, a launcher that cannot run fails
    it whether or not the gate is strict, and inputs that shift while the
    leg runs fail it too, since the validated bytes are not the bytes a
    commit would record. No case writes a receipt.
    """
    monkeypatch.setenv('LEAN_TEST_SCENARIO', scenario)
    if scenario == 'launcher unavailable':
        runner = tools.core.gate._run_binary

        def unavailable(
            name: str, *args: str, cwd: pathlib.Path
        ) -> subprocess.CompletedProcess:
            if name != 'bash':
                return runner(name, *args, cwd=cwd)
            return subprocess.CompletedProcess(
                args=(name, *args), returncode=127, stdout='bash unavailable', stderr=''
            )

        monkeypatch.setattr(tools.core.gate, '_run_binary', unavailable)
    before = _lean_bytes(lean_repo)
    for strict in (False, True):
        legs = run_gate(lean_repo, lean_if_changed=True, strict=strict)
        leg = _lean(legs)
        assert leg.state == 'FAIL'
        if scenario == 'inputs change during validation':
            assert leg.detail == _CHANGED_INPUTS, _stamp_report(lean_repo, before)
        elif scenario == 'launcher unavailable':
            assert leg.detail == 'bash unavailable'
            assert leg.unavailable is True
        else:
            assert leg.detail.endswith('lake said no')
        assert not (lean_repo / tools.core.gate._LEAN_RECEIPT).exists()
    # the launcher ran twice, or never when it could not run
    calls = {
        'build fails': [*_SOURCES_FIRST, 'build'],
        'audit fails': [*_SOURCES_FIRST, 'build', 'exe audit --check'],
        'launcher unavailable': [],
    }
    assert (
        fake_lake.read_text(encoding='utf-8').splitlines() if fake_lake.exists() else []
    ) == calls.get(
        scenario, [*_SOURCES_FIRST, 'build', 'exe audit --check', _REPLAY]
    ) * 2


def test_strict_fails_unavailable_tools_and_keeps_deliberate_skips(
    lean_repo: pathlib.Path,
    fake_lake: pathlib.Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Test that missing wiki and pre-commit skip visibly until --strict fails them."""
    green = tools.core.gate._run_binary
    write_page(lean_repo / 'library' / '_index.md', '# library')
    write_page(lean_repo / 'docs' / '_index.md', '# docs')
    write_page(lean_repo / '.pre-commit-config.yaml', 'repos: []')

    def missing(
        name: str, *args: str, cwd: pathlib.Path
    ) -> subprocess.CompletedProcess:
        if name not in ('wiki', 'pre-commit'):
            return green(name, *args, cwd=cwd)
        return subprocess.CompletedProcess(
            args=(name, *args),
            returncode=127,
            stdout=f'{name} unavailable',
            stderr='',
        )

    monkeypatch.setattr(tools.core.gate, '_run_binary', missing)
    # a missing tool is never a silent pass: a marked skip, or a failure
    for strict in (False, True):
        by_name = {leg.name: leg for leg in run_gate(lean_repo, strict=strict)}
        for name in (
            'wiki wiki',
            'wiki library',
            'wiki docs',
            'pre-commit',
        ):
            leg = by_name[name]
            assert leg.state == ('FAIL' if strict else 'SKIPPED'), leg
            assert leg.unavailable is True
            assert leg.detail.endswith(
                'unavailable (required under --strict)' if strict else 'unavailable'
            )
        # a Lean leg left unrequested stays a deliberate skip
        assert by_name[_LEAN_LEG].state == 'SKIPPED'
        assert 'never certified' in by_name[_LEAN_LEG].detail
    assert not fake_lake.exists()
    # so does a receipt match
    monkeypatch.setattr(tools.core.gate, '_run_binary', green)
    run_gate(lean_repo, lean_if_changed=True)
    legs = run_gate(lean_repo, lean_if_changed=True, strict=True)
    assert _lean(legs).state == 'SKIPPED'
    assert _lean(legs).detail == _RECEIPT_SKIP


@pytest.mark.parametrize(
    argnames=('receipt', 'ending', 'state', 'detail'),
    argvalues=[
        ('matching', ('exec "$@"',), 'SKIPPED', None),
        (
            None,
            ('echo "the wrapper ran nothing" >&2', 'exit 3'),
            'FAIL',
            'the wrapper ran nothing',
        ),
        (None, ('exit 0',), 'FAIL', 'the launcher ended without its verdict line'),
        (None, ('exec "$@"',), 'PASS', None),
    ],
    ids=[
        'matching receipt',
        'wrapper refuses',
        'wrapper exits zero without the launcher',
        'wrapper runs the launcher',
    ],
)
def test_the_lean_wrapper_runs_exactly_when_the_launcher_does(
    lean_repo: pathlib.Path,
    fake_lake: pathlib.Path,
    tmp_path: pathlib.Path,
    receipt: str | None,
    ending: tuple[str, ...],
    state: str,
    detail: str | None,
) -> None:
    """Test that a named wrapper starts only for a launcher run and governs its outcome.

    A leg the receipt skips never starts the wrapper. A wrapper that exits
    without running the launcher fails the leg and leaves no receipt: with its
    own words when it exits nonzero, and as a launcher without its verdict line
    when it exits zero. One that runs the launcher passes the leg, which
    records the tree.
    """
    starts = tmp_path / 'wrapper-starts.log'
    wrapper = write_page(
        tmp_path / 'wrapper.sh', f'echo started >>{shlex.quote(str(starts))}', *ending
    )
    path = lean_repo / tools.core.gate._LEAN_RECEIPT
    committed = run_git(lean_repo, 'rev-parse', 'HEAD:lean').stdout.strip()
    if receipt == 'matching':
        path.write_text(json.dumps({'version': 2, 'tree': committed}), encoding='utf-8')
    legs = run_gate(
        lean_repo, lean_if_changed=True, lean_wrapper=('bash', f'{wrapper}')
    )
    leg = _lean(legs)
    assert leg.state == state, leg
    # the wrapper started exactly when the leg ran, and Lake only inside it
    assert starts.exists() == (state != 'SKIPPED')
    assert fake_lake.exists() == (state == 'PASS')
    if state == 'FAIL':
        assert leg.detail == detail
        assert not path.exists()
    else:
        assert json.loads(path.read_text(encoding='utf-8'))['tree'] == committed


# ------ helpers


def _lean(legs: list[tools.core.gate.LegResult]) -> tools.core.gate.LegResult:
    """Return the Lean leg of a battery run."""
    return next(leg for leg in legs if leg.name == _LEAN_LEG)


def _lean_bytes(root: pathlib.Path) -> dict[str, str]:
    """Return the SHA-256 of every file under ``lean/``, the Lake cache left out."""
    lean = root / 'lean'
    return {
        path.relative_to(lean).as_posix(): hashlib.sha256(path.read_bytes()).hexdigest()
        for path in sorted(lean.rglob('*'))
        if path.is_file() and '.lake' not in path.relative_to(lean).parts
    }


def _stamp_report(root: pathlib.Path, before: dict[str, str]) -> str:
    """Return the stamp, the recomputed digest and the files moved since ``before``.

    A failure message for the shifting-inputs scenario: when the launcher
    reports a stale stamp although the scenario changes no digest input,
    the message names the files under ``lean/`` whose bytes differ from the
    fixture's instead of the launcher's tail line.
    """
    lean = root / 'lean'
    after = _lean_bytes(root)
    moved = sorted(
        path
        for path in before.keys() | after.keys()
        if before.get(path) != after.get(path)
    )
    stamp = (lean / 'scripts' / 'selftest.stamp').read_text(encoding='utf-8').strip()
    digest = subprocess.run(
        ['bash', 'scripts/selftest_digest.sh'],
        cwd=lean,
        capture_output=True,
        text=True,
    )
    return (
        f'stamp {stamp}; recomputed {digest.stdout.strip()}{digest.stderr.strip()};'
        f' moved since the fixture: {moved}'
    )
