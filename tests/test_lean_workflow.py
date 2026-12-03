"""Test Lean workflow scripts with real scratch projects and an external Lake stub."""

from __future__ import annotations

import json
import os
import pathlib
import re
import shutil
import subprocess

import pytest

__all__ = [
    'test_in_place_gate_requires_compiled_dependencies',
    'test_gate_rejects_invalid_arguments_before_lake',
    'test_clean_gate_validates_the_selected_archive',
    'test_clean_gate_rejects_a_fetch_without_compiled_dependencies',
    'test_gate_rejects_failed_digest_with_empty_stamp',
    'test_gate_rejects_a_build_that_uses_sorry',
    'test_gate_refuses_any_lakefile_but_the_admitted_text',
    'test_gate_stops_at_a_refusing_source_pass',
    'test_gate_admits_the_lakefile_with_another_commit_and_comments',
    'test_gate_refuses_a_second_lakefile_and_tracked_build_files',
    'test_gate_refuses_a_symbolic_link_in_the_project',
    'test_gate_refuses_an_admitted_name_that_is_a_link',
    'test_gate_passes_links_inside_the_build_folder',
    'test_gate_refuses_a_tracked_name_outside_the_admitted_list',
    'test_gate_refuses_tracked_paths_a_disk_could_merge',
    'test_clean_gate_refuses_a_copy_that_is_not_the_committed_text',
    'test_clean_gate_refuses_a_tracked_entry_other_than_a_regular_file',
    'test_clean_gate_refuses_a_copy_with_a_file_the_revision_does_not_track',
    'test_gate_refuses_a_tracked_entry_other_than_a_regular_file',
    'test_gate_refuses_a_checkout_that_is_not_the_tracked_text',
    'test_gate_verdict_counts_what_is_not_the_tracked_text',
    'test_gate_refuses_an_index_with_unmerged_entries',
    'test_gate_refuses_a_git_entry_under_lean',
    'test_gate_refuses_a_tree_that_leaves_out_a_listed_file',
    'test_gate_admits_only_its_own_configuration',
    'test_gate_refuses_a_caller_toolchain_other_than_the_admitted_one',
    'test_gate_admits_a_caller_toolchain_set_to_the_admitted_name',
    'test_gate_requires_each_audit_pass_to_end_with_its_verdict',
    'test_gate_rejects_a_failed_kernel_replay',
    'test_selftest_preserves_existing_probe_paths',
    'test_cold_selftest_creates_no_probe_or_stamp',
    'test_selftest_rejects_missing_expect',
    'test_selftest_admit_fixture_needs_pass_and_report',
    'test_selftest_runs_check_fixtures_under_check',
    'test_selftest_admit_fixture_must_pass_the_kernel_replay',
    'test_selftest_replay_fixture_needs_audit_pass_and_kernel_refusal',
    'test_selftest_source_fixture_is_refused_and_never_built',
    'test_selftest_plants_a_stray_module_for_a_source_fixture',
    'test_selftest_never_replaces_a_built_file_with_a_stray_module',
    'test_selftest_refuses_a_linked_source_in_the_scratch_project',
    'test_selftest_plants_a_stray_module_and_removes_it',
    'test_selftest_plants_a_shadow_of_the_corpus_and_removes_it',
    'test_selftest_failures_print_output_and_keep_the_stamp',
    'test_selftest_requires_every_expected_fragment',
    'test_selftest_places_compiler_records_by_structure',
    'test_selftest_rejects_a_print_fixture_without_records',
    'test_digest_is_independent_of_locale',
    'test_digest_tracks_only_refusal_inputs',
    'test_lake_calls_receive_the_thread_cap',
    'test_invalid_thread_caps_fail_before_lake',
]

#: the axiom name a native_decide proof of `Erdos.L9995.claim` mints
_MINTED = 'Erdos.L9995.claim._native.native_decide.ax_1'

#: the launcher's refusal of a lakefile other than the one text it admits
_CONFIGURED = 'lakefile.toml is not the configuration the gate admits'

#: the repository's lakefile, the one text the launcher admits
_LAKEFILE = (
    pathlib.Path(__file__).resolve().parents[1] / 'lean' / 'lakefile.toml'
).read_text(encoding='utf-8')

#: the repository's toolchain file, the one the launcher admits
_TOOLCHAIN = (
    pathlib.Path(__file__).resolve().parents[1] / 'lean' / 'lean-toolchain'
).read_text(encoding='utf-8')

#: the repository's manifest, the one the launcher admits by its digest
_MANIFEST = (
    pathlib.Path(__file__).resolve().parents[1] / 'lean' / 'lake-manifest.json'
).read_text(encoding='utf-8')

#: the launcher's refusal of a toolchain file other than the one it admits
_TOOLCHAIN_REFUSED = 'lean-toolchain is not the toolchain the gate admits'

#: the launcher's refusal of a manifest other than the one it admits
_MANIFEST_REFUSED = 'lake-manifest.json is not the manifest the gate admits'

#: the launcher's kernel replay of every built corpus and audit module
_REPLAY = 'env /toolchain/bin/leanchecker Erdos Audit'

#: the self-test's kernel replay of its probe module
_PROBE_REPLAY = 'env /toolchain/bin/leanchecker Erdos.AuditSelfTestProbe'

#: the build of the audit alone, before any corpus file is compiled
_AUDIT_BUILD = 'build audit'

#: the audit's source pass over the corpus
_SOURCES = 'exe audit --sources'

#: the source pass on the self-test's scratch project, as `_commands` names it
_SCRATCH = 'scratch source pass'

#: the launcher's Lake calls on a passing tree
_GATE = [_AUDIT_BUILD, _SOURCES, 'build', 'exe audit --check', _REPLAY]

#: the self-test's closing Lake calls: the links and pins controls, then the clean corpus
_CONTROL = [_SCRATCH, _SCRATCH, _SOURCES, 'build', 'exe audit --check']

#: a probe module's built file, relative to the Lean project
_BUILT_PROBE = '.lake/build/lib/lean/Erdos/AuditSelfTestProbe.olean'


# ------ fixtures


@pytest.fixture
def shell_environment(tmp_path: pathlib.Path) -> dict[str, str]:
    """Confine fake Lake calls, Git configuration, and shell temp files to pytest."""
    toolchain = tmp_path / 'bin' / 'lean'
    _write(
        toolchain,
        '#!/bin/sh\n'
        'if [ -n "${LEAN_TEST_TOOLCHAIN_CALLS:-}" ]; then\n'
        '  printf "%s\\n" "$*" >> "$LEAN_TEST_TOOLCHAIN_CALLS"\n'
        'fi\n'
        'echo /toolchain\n',
    )
    toolchain.chmod(0o755)
    binary = tmp_path / 'bin' / 'lake'
    _write(
        binary,
        '#!/bin/sh\n'
        'set -eu\n'
        'printf "%s|%s|%s|%s\\n" "$*" "$PWD" '
        '"$(cat Erdos/Basic.lean)" "${LEAN_NUM_THREADS:-unset}" '
        '>> "$LEAN_TEST_CALLS"\n'
        'case "$*" in\n'
        '  "exe cache get")\n'
        '    if [ "$LEAN_TEST_FETCH" = warm ]; then\n'
        '      mkdir -p .lake/packages/mathlib/.lake/build/lib/lean\n'
        '      printf "compiled fixture\\n" > '
        '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean\n'
        '    fi ;;\n'
        '  "build audit") ;;\n'
        '  "exe audit --sources")\n'
        '    if [ "$LEAN_TEST_SOURCES" = corpus ]; then\n'
        '      echo "FAIL corpus source refusal"; exit 1\n'
        '    fi\n'
        '    if [ "$LEAN_TEST_VERDICT" = short-sources ]; then\n'
        '      echo "read 2 of 3 sources in 1 import environments, 9 commands: '
        'SOURCES PASS"\n'
        '    elif [ "$LEAN_TEST_VERDICT" != no-sources ]; then\n'
        '      echo "read 3 of 3 sources in 1 import environments, 9 commands: '
        'SOURCES PASS"\n'
        '    fi ;;\n'
        '  "env bash -c "*)\n'
        '    if [ -f "$6/Erdos/AuditSelfTestProbe.lean" ]; then\n'
        '      if [ "$LEAN_TEST_SOURCES" = mismatch ]; then\n'
        '        echo "FAIL another source refusal"; exit 1\n'
        '      elif [ "$LEAN_TEST_SOURCES" != pass ]; then\n'
        '        echo "FAIL fixture source refusal"; exit 1\n'
        '      fi\n'
        '    elif [ -L "$6/Erdos/Linked.lean" ]; then\n'
        '      if [ "$LEAN_TEST_LINKS" != pass ]; then\n'
        '        echo "FAIL Erdos/Linked.lean: a symbolic link; the gate reads '
        'sources as files and refuses links"; exit 1\n'
        '      fi\n'
        '    elif [ "$LEAN_TEST_PINS" != pass ]; then\n'
        '      echo "FAIL lean-toolchain pins leanprover/lean4:v0.0.0"\n'
        '      echo "FAIL package mathlib: the manifest pins '
        '0000000000000000000000000000000000000000"\n'
        '      exit 1\n'
        '    fi ;;\n'
        '  build)\n'
        '    if [ -f Erdos/AuditSelfTestProbe.lean ]; then\n'
        '      mkdir -p .lake/build/lib/lean/Erdos\n'
        '      printf "built probe\\n" > '
        '.lake/build/lib/lean/Erdos/AuditSelfTestProbe.olean\n'
        '    fi\n'
        '    if [ "$LEAN_TEST_BUILD" = edit ]; then\n'
        '      printf "%s\\n" "-- edited during the run" >> Audit/alpha.lean\n'
        '    elif [ "$LEAN_TEST_BUILD" = sorry ]; then\n'
        "      echo 'warning: Erdos/Basic.lean:1:8: declaration uses `sorry`'\n"
        '    elif [ "$LEAN_TEST_BUILD" = probe-error ] &&\n'
        '        [ -f Erdos/AuditSelfTestProbe.lean ]; then\n'
        '      echo "fixture build error"; exit 1\n'
        '    fi ;;\n'
        '  "exe audit"|"exe audit --check"|"exe audit --print")\n'
        '    if [ -f .lake/packages/mathlib/.lake/build/lib/lean/'
        'Erdos/AuditSelfTestProbe.olean ]; then\n'
        '      echo "shadow planted"\n'
        '    fi\n'
        '    if [ -f .lake/packages/mathlib/.lake/build/lib/lean/'
        'Erdos/Basic.olean ]; then\n'
        '      echo "shadow holds the corpus"\n'
        '    fi\n'
        '    if [ -f Erdos/AuditSelfTestProbe.lean ]; then\n'
        '      if grep -q "^-- MODE: admit$" Erdos/AuditSelfTestProbe.lean; then\n'
        '        if [ "$LEAN_TEST_ADMIT" != silent ]; then\n'
        '          echo "NOTE fixture admitted"\n'
        '        fi\n'
        '        if [ "$LEAN_TEST_ADMIT" = refuse ]; then exit 1; fi\n'
        '      elif grep -q "^-- MODE: print$" Erdos/AuditSelfTestProbe.lean; then\n'
        '        echo "NOTE fixture admitted"\n'
        '        if [ -f "$LEAN_TEST_MANIFEST" ]; then cat "$LEAN_TEST_MANIFEST"; fi\n'
        '        echo "AUDIT PASS"\n'
        '      elif grep -q "^-- MODE: check$" Erdos/AuditSelfTestProbe.lean; then\n'
        '        if [ "$*" = "exe audit --check" ]; then\n'
        '          echo "FAIL fixture stale"; exit 1\n'
        '        fi\n'
        '      elif grep -q "^-- MODE: replay$" Erdos/AuditSelfTestProbe.lean; then\n'
        '        if [ "$LEAN_TEST_REPLAY" = audit ]; then\n'
        '          echo "FAIL fixture audit refusal"; exit 1\n'
        '        fi\n'
        '      elif [ "$LEAN_TEST_REFUSAL" = pass ]; then\n'
        '        echo "fixture audit passed"\n'
        '      elif [ "$LEAN_TEST_REFUSAL" = mismatch ]; then\n'
        '        echo "FAIL another refusal"; exit 1\n'
        '      else\n'
        '        echo "FAIL fixture refusal"; exit 1\n'
        '      fi\n'
        '    elif [ "$LEAN_TEST_CONTROL" = fail ] && [ "$*" = "exe audit --check" ]; then\n'
        '      echo "FAIL control audit error"; exit 1\n'
        '    fi\n'
        '    if [ "$*" = "exe audit --check" ] && '
        '[ "$LEAN_TEST_VERDICT" != no-audit ]; then\n'
        '      echo "audited 4 constants in 1 modules, 0 claims, 0 compiler axioms: '
        'AUDIT PASS"\n'
        '    fi ;;\n'
        '  "env /toolchain/bin/leanchecker Erdos.AuditSelfTestProbe")\n'
        '    if grep -q "^-- MODE: admit$" Erdos/AuditSelfTestProbe.lean; then\n'
        '      if [ "$LEAN_TEST_REPLAY" = admit ]; then\n'
        '        echo "admitted replay error"; exit 1\n'
        '      fi\n'
        '    elif [ "$LEAN_TEST_REPLAY" = mismatch ]; then\n'
        '      echo "another replay error"; exit 1\n'
        '    elif [ "$LEAN_TEST_REPLAY" != pass ]; then\n'
        '      echo "fixture replay refusal"; exit 1\n'
        '    fi ;;\n'
        '  "env lean -R "*)\n'
        '    while [ "$#" -gt 1 ]; do\n'
        '      if [ "$1" = "-o" ]; then\n'
        '        mkdir -p "$(dirname "$2")"; printf "built stray\\n" > "$2"\n'
        '      fi\n'
        '      shift\n'
        '    done ;;\n'
        '  "env /toolchain/bin/leanchecker Erdos Audit")\n'
        '    if [ "$LEAN_TEST_REPLAY" = corpus ]; then\n'
        '      echo "corpus replay error"; exit 1\n'
        '    fi ;;\n'
        '  *) echo "unexpected lake command: $*" >&2; exit 2 ;;\n'
        'esac\n',
    )
    binary.chmod(0o755)
    temporary = tmp_path / 'runtime'
    temporary.mkdir()
    return {
        'PATH': f'{binary.parent}{os.pathsep}{os.defpath}',
        'LC_ALL': 'C',
        'TMPDIR': str(temporary),
        'GIT_CONFIG_GLOBAL': os.devnull,
        'GIT_CONFIG_SYSTEM': os.devnull,
        'GIT_TERMINAL_PROMPT': '0',
        'LEAN_TEST_CALLS': str(tmp_path / 'lake-calls.log'),
        'LEAN_TEST_TOOLCHAIN_CALLS': str(tmp_path / 'toolchain-calls.log'),
        'LEAN_TEST_FETCH': 'warm',
        'LEAN_TEST_BUILD': 'clean',
        'LEAN_TEST_ADMIT': 'report',
        'LEAN_TEST_REFUSAL': 'report',
        'LEAN_TEST_CONTROL': 'pass',
        'LEAN_TEST_REPLAY': 'refuse',
        'LEAN_TEST_SOURCES': 'fixture',
        'LEAN_TEST_PINS': 'refuse',
        'LEAN_TEST_LINKS': 'refuse',
        'LEAN_TEST_VERDICT': 'printed',
        'LEAN_TEST_MANIFEST': str(tmp_path / 'printed-manifest.json'),
    }


@pytest.fixture
def lean_project(
    tmp_path: pathlib.Path,
    shell_environment: dict[str, str],
) -> pathlib.Path:
    """Copy the working scripts and create a stamp only for this synthetic project."""
    lean = tmp_path / 'repository' / 'lean'
    source = pathlib.Path(__file__).resolve().parents[1] / 'lean' / 'scripts'
    shutil.copytree(
        source,
        lean / 'scripts',
        ignore=shutil.ignore_patterns('selftest.stamp', 'selftest'),
    )
    for relative, content in {
        '.gitignore': '.lake/\n',
        'lean-toolchain': _TOOLCHAIN,
        'lakefile.toml': _LAKEFILE,
        'lake-manifest.json': _MANIFEST,
        'Audit/Zeta.lean': '-- upper-case audit source\n',
        'Audit/alpha.lean': '-- lower-case audit source\n',
        'Erdos/Basic.lean': '-- first revision\n',
        'scripts/selftest/refusal.lean': '-- EXPECT: fixture refusal\n',
    }.items():
        _write(lean / relative, content)
    _stamp(lean, shell_environment)
    return lean


# ------ gate lifecycle


@pytest.mark.parametrize(
    argnames='cache',
    argvalues=['missing', 'lib/Mathlib.olean', 'lib/lean/Mathlib.olean'],
)
def test_in_place_gate_requires_compiled_dependencies(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    cache: str,
) -> None:
    """Build, audit and replay warm projects, but refuse a source-only Mathlib checkout."""
    _write(lean_project / '.lake/packages/mathlib/Mathlib.lean', '-- source only\n')
    if cache != 'missing':
        _write(lean_project / '.lake/packages/mathlib/.lake/build' / cache, 'object\n')
    result = _run(lean_project, shell_environment)
    calls = _calls(shell_environment)
    if cache == 'missing':
        assert result.returncode != 0
        assert 'binary cache is missing' in result.stdout + result.stderr
        assert calls == []
    else:
        assert result.returncode == 0, result.stdout + result.stderr
        assert calls == [
            f'{command}|{lean_project.resolve()}|-- first revision|4'
            for command in _GATE
        ]


@pytest.mark.parametrize(
    argnames='arguments',
    argvalues=[
        ['--unknown'],
        ['HEAD'],
        ['--clean', '--help'],
        ['--clean', 'HEAD', 'extra'],
        ['--clean', 'missing-revision'],
        ['--clean', 'HEAD^{tree}'],
    ],
    ids=[
        'unknown-option',
        'bare-revision',
        'option-revision',
        'extra',
        'missing',
        'tree',
    ],
)
def test_gate_rejects_invalid_arguments_before_lake(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    arguments: list[str],
) -> None:
    """Invalid syntax and non-commit revisions must fail before any Lake command."""
    _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
    _git(lean_project.parent, shell_environment, 'add', 'lean')
    _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('revision', ['default', 'HEAD^'])
def test_clean_gate_validates_the_selected_archive(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    revision: str,
) -> None:
    """Run the selected commit's launcher, harness, digest, and stamp on its sources."""
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'First fixture revision')
    _write(lean_project / 'Erdos/Basic.lean', '-- second revision\n')
    _write(lean_project / 'Audit/alpha.lean', '-- changed audit source\n')
    _stamp(lean_project, shell_environment)
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Second fixture revision')

    # A working-tree launcher, harness, or digest would fail, and its stamp
    # cannot validate either archive.
    _write(lean_project / 'Erdos/Basic.lean', '-- uncommitted source\n')
    _write(lean_project / 'scripts/selftest.stamp', 'uncommitted stamp\n')
    for script in ('gate.sh', 'audit_selftest.sh', 'selftest_digest.sh'):
        path = lean_project / 'scripts' / script
        _write(path, path.read_text(encoding='utf-8') + '\nexit 97\n')
    arguments = ['--clean'] if revision == 'default' else ['--clean', revision]
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode == 0, result.stdout + result.stderr
    # the verdict names the revision's own lean tree
    named = 'HEAD' if revision == 'default' else revision
    tree = _git(root, shell_environment, 'rev-parse', f'{named}:lean').stdout.strip()
    assert result.stdout.splitlines()[-1] == f'Lean clean gate passed on tree {tree}.'
    calls = [line.split('|') for line in _calls(shell_environment)]
    expected = '-- second revision' if revision == 'default' else '-- first revision'
    assert _commands(shell_environment) == [
        'exe cache get',
        *_GATE,
        _AUDIT_BUILD,
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert {source for _, _, source, _ in calls} == {expected}
    assert {cap for _, _, _, cap in calls} == {'4'}
    directories = {pathlib.Path(cwd).resolve() for _, cwd, _, _ in calls}
    assert len(directories) == 1
    archive = directories.pop()
    assert archive != lean_project.resolve()
    assert not archive.exists()
    assert (lean_project / 'Erdos/Basic.lean').read_text(encoding='utf-8') == (
        '-- uncommitted source\n'
    )
    assert (lean_project / 'scripts/selftest.stamp').read_text(encoding='utf-8') == (
        'uncommitted stamp\n'
    )


def test_clean_gate_rejects_a_fetch_without_compiled_dependencies(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """A successful cache command alone must not authorize a Mathlib source build."""
    _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
    _git(lean_project.parent, shell_environment, 'add', 'lean')
    _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_TEST_FETCH'] = 'empty'
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0
    assert 'binary cache is missing' in result.stdout + result.stderr
    calls = [line.split('|') for line in _calls(shell_environment)]
    assert [(command, cap) for command, _, _, cap in calls] == [('exe cache get', '4')]
    assert not pathlib.Path(calls[0][1]).exists()


def test_gate_rejects_failed_digest_with_empty_stamp(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """A silent digest failure must not match an empty stamp and pass validation."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    _write(stamp, '')
    _write(lean_project / 'scripts/selftest_digest.sh', '#!/bin/sh\nexit 1\n')
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'Lean gate passed.' not in result.stdout
    assert stamp.read_bytes() == b''


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
def test_gate_rejects_a_build_that_uses_sorry(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    mode: str,
) -> None:
    """Fail on a sorry warning, the only trace an example's sorry leaves, before auditing."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    if mode == 'clean':
        _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
        _git(lean_project.parent, shell_environment, 'add', 'lean')
        _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_TEST_BUILD'] = 'sorry'
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'declaration uses `sorry`' in result.stderr
    assert 'Lean gate passed.' not in result.stdout
    commands = _commands(shell_environment)
    assert commands[-1] == 'build'
    assert 'exe audit --check' not in commands


@pytest.mark.parametrize(
    argnames='lakefile',
    argvalues=[
        _LAKEFILE.replace(
            'autoImplicit = false', 'autoImplicit = false\nwarn.sorry = false'
        ),
        _LAKEFILE + '\n[leanOptions.warn]\nsorry = false\n',
        _LAKEFILE.replace(
            'autoImplicit = false', 'autoImplicit = false\ndebug."skipKernelTC" = true'
        ),
        _LAKEFILE.replace('name = "Erdos"\n', 'name = "Erdos"\nbuildDir = "out"\n', 1),
        _LAKEFILE + '\n[[lean_lib]]\nname = "Stray"\n',
        _LAKEFILE.replace(
            'supportInterpreter = true', 'supportInterpreter = true  # why'
        ),
    ],
    ids=[
        'option',
        'nested-table',
        'quoted-key',
        'build-folder',
        'library',
        'inline-comment',
    ],
)
def test_gate_refuses_any_lakefile_but_the_admitted_text(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    lakefile: str,
) -> None:
    """Refuse a lakefile that sets an option, a build folder or a library, before Lake runs."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(lean_project / 'lakefile.toml', lakefile)
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert _CONFIGURED in result.stderr
    assert _commands(shell_environment) == []


def test_gate_stops_at_a_refusing_source_pass(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Build the audit alone, and compile no corpus file once its source pass refuses."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_SOURCES'] = 'corpus'
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'FAIL corpus source refusal' in result.stdout
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == [_AUDIT_BUILD, _SOURCES]


def test_gate_admits_the_lakefile_with_another_commit_and_comments(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Admit the lakefile's one text whatever commit it pins and however it is commented."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    moved = re.sub('rev = "[0-9a-f]{40}"', f'rev = "{"0" * 40}"', _LAKEFILE)
    assert moved != _LAKEFILE
    _write(lean_project / 'lakefile.toml', '# another comment\n\n' + moved)
    _stamp(lean_project, shell_environment)
    result = _run(lean_project, shell_environment)
    assert result.returncode == 0, result.stdout + result.stderr
    commands = _commands(shell_environment)
    assert commands == _GATE


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    'planted',
    [
        'lakefile.lean',
        '.lake/build/lib/lean/Stray.olean',
        '.LAKE/packages/mathlib/.lake/build/lib/lean/Stray.olean',
    ],
    ids=['lakefile', 'tracked', 'tracked-other-case'],
)
def test_gate_refuses_a_second_lakefile_and_tracked_build_files(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    planted: str,
    mode: str,
) -> None:
    """Refuse a lakefile the stamp does not bind, and a built file that is tracked.

    Lake prefers ``lakefile.lean`` when both lakefiles exist. A tracked file
    under ``.lake`` would stand in for a built module that neither the audit
    nor the kernel replay checks, in a checkout and in a clean archive alike;
    on a disk that ignores case, a tracked ``.LAKE`` is written into ``.lake``.
    The list of admitted names closes both; these rules give the nearer
    message, and clean mode refuses from the revision's listing before it
    fetches anything.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _write(lean_project / planted, 'planted\n')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'add', '-f', f'lean/{planted}')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    if planted == 'lakefile.lean':
        assert 'lakefile.lean is refused' in result.stderr
    else:
        assert 'under lean/.lake' in result.stderr
        assert 'built files are never committed' in result.stderr
    assert 'not one of the names the gate admits' not in result.stderr
    assert 'Lean gate passed.' not in result.stdout
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    argnames=('link', 'target'),
    argvalues=[
        ('Erdos/Sub', '../scripts/hidden'),
        ('Erdos/Pin.lean', '../scripts/hidden/Pin.lean'),
        ('scripts/linked.sh', 'gate.sh'),
    ],
    ids=['corpus-folder', 'corpus-file', 'scripts-file'],
)
def test_gate_refuses_a_symbolic_link_in_the_project(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    link: str,
    target: str,
    mode: str,
) -> None:
    """Refuse a symbolic link anywhere under ``lean/`` before any rule or build.

    The gate reads sources as files: a link's target can lie outside what a
    reviewer reads, and Lake and the audit follow one, so a false example
    behind a linked folder or file under ``Erdos/`` would otherwise be built
    unread. Clean mode refuses the unpacked archive before it fetches anything.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/hidden/Pin.lean',
        'set_option debug.skipKernelTC true in\n'
        'example : False := absurd (by decide +kernel : (1 : Nat) + 1 = 3)'
        ' (by decide)\n',
    )
    (lean_project / link).symlink_to(target)
    if mode == 'clean':
        root = lean_project.parent
        _git(root, shell_environment, 'init', '-b', 'main')
        _git(root, shell_environment, 'add', 'lean')
        _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'Error: lean/ holds a symbolic link ({link}); the gate reads sources as'
        ' files and refuses links.'
    ) in result.stderr
    assert 'Lean gate passed.' not in result.stdout
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize('name', ['Erdos', 'lakefile.toml'])
def test_gate_refuses_an_admitted_name_that_is_a_link(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    name: str,
    mode: str,
) -> None:
    """Refuse one of the admitted names when it is itself a symbolic link.

    The list of names admits ``Erdos`` or ``lakefile.toml`` by its name; the
    link rule refuses it as a link, before the archive's cache is fetched.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    outside = lean_project.parent / 'outside'
    outside.mkdir()
    shutil.move(lean_project / name, outside / name)
    (lean_project / name).symlink_to(f'../outside/{name}')
    if mode == 'clean':
        root = lean_project.parent
        _git(root, shell_environment, 'init', '-b', 'main')
        _git(root, shell_environment, 'add', 'lean')
        _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'Error: lean/ holds a symbolic link ({name}); the gate reads sources as'
        ' files and refuses links.'
    ) in result.stderr
    assert 'not one of the names the gate admits' not in result.stderr
    assert _calls(shell_environment) == []


def test_gate_passes_links_inside_the_build_folder(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    tmp_path: pathlib.Path,
) -> None:
    """Pass a build folder that is a link, and links inside package checkouts."""
    elsewhere = tmp_path / 'lake'
    _write(
        elsewhere / 'packages/mathlib/.lake/build/lib/lean/Mathlib.olean', 'object\n'
    )
    (elsewhere / 'packages/mathlib/README').symlink_to('README.md')
    (lean_project / '.lake').symlink_to(elsewhere)
    result = _run(lean_project, shell_environment)
    assert result.returncode == 0, result.stdout + result.stderr
    commands = _commands(shell_environment)
    assert commands == _GATE


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    'name',
    ['.la\N{KELVIN SIGN}e', 'Hidden', 'ERDOS'],
    ids=['kelvin-sign', 'unlisted', 'case-variant'],
)
def test_gate_refuses_a_tracked_name_outside_the_admitted_list(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    name: str,
    mode: str,
) -> None:
    """Refuse a tracked name at the top of ``lean/`` that is not one of the nine.

    The names are compared byte for byte, so ``.la`` + KELVIN SIGN + ``e``,
    which a disk that folds Unicode case writes into ``.lake``, and ``ERDOS``,
    which such a disk writes into ``Erdos``, are refused like any other
    unlisted name. Git's index holds the path, so no disk folds it in the
    test; clean mode reads the revision's own listing before it unpacks or
    fetches anything.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _track(root, shell_environment, f'lean/{name}/Erdos/L1.lean', 'planted\n')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'Error: lean/{name} is not one of the names the gate admits at the top'
        ' of lean/.'
    ) in result.stderr
    assert 'Lean gate passed.' not in result.stdout
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    argnames=('paths', 'refusal'),
    argvalues=[
        (
            ['Erdos/L1.lean', 'Erdos/l1.lean'],
            'Error: lean/Erdos/L1.lean and lean/Erdos/l1.lean differ only in case.',
        ),
        (
            ['Erdos/.la\N{KELVIN SIGN}e/L1.olean'],
            'Error: lean/Erdos/.la\N{KELVIN SIGN}e/L1.olean has a byte outside'
            ' A-Z a-z 0-9 . _ / - in its name.',
        ),
        (
            ['scripts/a b.lean'],
            'Error: lean/scripts/a b.lean has a byte outside A-Z a-z 0-9 . _ / -'
            ' in its name.',
        ),
        (
            ['Erdos/L\n1.lean'],
            'Error: lean/Erdos/L\n1.lean has a byte outside A-Z a-z 0-9 . _ / -'
            ' in its name.',
        ),
    ],
    ids=['case-pair', 'kelvin-below-the-top', 'space', 'line-break'],
)
def test_gate_refuses_tracked_paths_a_disk_could_merge(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    paths: list[str],
    refusal: str,
    mode: str,
) -> None:
    """Refuse, below the top too, a path of other bytes or two paths equal but for case.

    A disk that folds case keeps one file of two such paths, so the text a
    reader sees at one path is not the text compiled; a byte outside the set
    can be folded the same way. Git's index holds the paths, so no disk folds
    them in the test; clean mode reads the revision's own recursive listing
    before it unpacks or fetches anything.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    for path in paths:
        _track(root, shell_environment, f'lean/{path}', f'-- {path}\n')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert refusal in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _calls(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('attributes', 'text', 'refusal'),
    argvalues=[
        (
            ('lean/Erdos/.gitattributes', 'Basic.lean export-subst\n'),
            '-- $Format:%H$\n',
            'Error: lean/Erdos/Basic.lean in the clean copy is not the committed text.',
        ),
        (
            ('lean/Erdos/.gitattributes', 'Basic.lean export-ignore\n'),
            '-- first revision\n',
            'Error: lean/Erdos/Basic.lean in the clean copy is not the committed text.',
        ),
        (
            ('.gitattributes', 'lean/Erdos/Basic.lean export-subst\n'),
            '-- $Format:%H$\n',
            'Error: lean/Erdos/Basic.lean in the clean copy is not the committed text.',
        ),
    ],
    ids=['substituted', 'left-out', 'substituted-from-the-root'],
)
def test_clean_gate_refuses_a_copy_that_is_not_the_committed_text(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    attributes: tuple[str, str],
    text: str,
    refusal: str,
) -> None:
    """Refuse a clean copy that git's archive changed by an attribute.

    ``export-subst`` expands a ``$Format:…$`` in the copy and ``export-ignore``
    leaves a file out, from an attribute file under ``lean/`` or at the
    repository's root; each copied file must hash, without filters, to its
    blob before the cache is fetched.
    """
    root = lean_project.parent
    _write(lean_project / 'Erdos/Basic.lean', text)
    _write(root / attributes[0], attributes[1])
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', '.')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0, result.stdout + result.stderr
    assert refusal in result.stderr
    assert 'Lean clean gate passed.' not in result.stdout
    assert _calls(shell_environment) == []


def test_clean_gate_refuses_a_tracked_entry_other_than_a_regular_file(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse a gitlink in a revision, which leaves a folder and no file to judge."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    head = _git(root, shell_environment, 'rev-parse', 'HEAD').stdout.strip()
    _git(
        root,
        shell_environment,
        'update-index',
        '--add',
        '--cacheinfo',
        f'160000,{head},lean/Erdos/sub',
    )
    _git(root, shell_environment, 'commit', '-m', 'Gitlink')
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'Error: lean/Erdos/sub is tracked as something other than a regular file.'
        in result.stderr
    )
    assert _calls(shell_environment) == []


def test_clean_gate_refuses_a_copy_with_a_file_the_revision_does_not_track(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse a clean copy that holds a file its revision does not track.

    Every tracked file of the copy is the committed text, so only the count of
    the copy's files sees the extra one; a stand-in for ``tar`` plants it in
    the unpacked copy, as an archive's attributes or a disk could.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    tracked = _git(root, shell_environment, 'ls-tree', '-r', '--name-only', 'HEAD')
    count = len(tracked.stdout.splitlines())
    tar = pathlib.Path(shell_environment['PATH'].split(os.pathsep)[0]) / 'tar'
    _write(
        tar,
        '#!/bin/sh\n'
        'PATH=/usr/bin:/bin tar "$@" || exit\n'
        'if [ "$1" = -xf ]; then\n'
        '  printf "theorem u : True := trivial\\n" > "$4/Erdos/Extra.lean"\n'
        'fi\n',
    )
    tar.chmod(0o755)
    result = _run(lean_project, shell_environment, '--clean')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'Error: the clean copy of lean/ holds {count + 1} files where the'
        f' revision tracks {count}.'
    ) in result.stderr
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('entry', ['link', 'gitlink'])
def test_gate_refuses_a_tracked_entry_other_than_a_regular_file(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    entry: str,
) -> None:
    """Refuse, in a checkout, an index entry whose mode is not a regular file's.

    With ``core.symlinks false`` Git writes a tracked link to disk as a plain
    file holding its target, so the rule on links sees none; a gitlink leaves
    no file to judge. The launcher reads each entry's mode before any hash.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'config', 'core.symlinks', 'false')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    if entry == 'link':
        path = 'lean/Erdos/Linked.lean'
        blob = _git(
            root, shell_environment, 'hash-object', '-w', '--stdin', input='Basic.lean'
        )
        oid = blob.stdout.strip()
        _git(
            root,
            shell_environment,
            'update-index',
            '--add',
            '--cacheinfo',
            f'120000,{oid},{path}',
        )
        _git(root, shell_environment, 'commit', '-m', 'Link')
        _git(root, shell_environment, 'checkout', '--', path)
        # the link is a plain file on disk, which the rule on links passes
        assert not (root / path).is_symlink()
        assert (root / path).read_text(encoding='utf-8') == 'Basic.lean'
    else:
        path = 'lean/Erdos/sub'
        head = _git(root, shell_environment, 'rev-parse', 'HEAD').stdout.strip()
        _git(
            root,
            shell_environment,
            'update-index',
            '--add',
            '--cacheinfo',
            f'160000,{head},{path}',
        )
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'Error: {path} is tracked as something other than a regular file.'
        in result.stderr
    )
    assert 'Lean gate passed' not in result.stdout
    assert _calls(shell_environment) == []


def _checkout_afresh(
    root: pathlib.Path, environment: dict[str, str], path: str
) -> None:
    """Remove a tracked file and check it out again, under its attributes."""
    (root / path).unlink()
    _git(root, environment, 'checkout', '--', path)


@pytest.mark.parametrize(
    argnames=('attributes', 'stored', 'refusal'),
    argvalues=[
        (
            'Basic.lean ident\n',
            '-- $Id$\n',
            'Error: lean/Erdos/Basic.lean is not the text git tracks, though git'
            ' reports it unmodified.',
        ),
        (
            'Basic.lean ident\n',
            '-- $Id: x $\n',
            'Error: lean/Erdos/Basic.lean is neither the text git tracks nor what'
            ' git would store for it; an attribute or a setting converts it.',
        ),
        (
            'Basic.lean text eol=crlf\n',
            '-- one\n-- two\n',
            'Error: lean/Erdos/Basic.lean is not the text git tracks, though git'
            ' reports it unmodified.',
        ),
    ],
    ids=['ident', 'ident-expanded-in-the-blob', 'line-ends'],
)
def test_gate_refuses_a_checkout_that_is_not_the_tracked_text(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    attributes: str,
    stored: str,
    refusal: str,
) -> None:
    """Refuse a checked-out file an attribute made other than its blob.

    ``ident`` expands a keyword and ``eol=crlf`` converts line ends on
    checkout, while git reports the file unmodified (case 2); a blob that
    already holds an expanded keyword is checked out as bytes that are neither
    the blob nor what git would store (case 3). The blobs are stored without
    filters, as a crafted tree would hold them.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _write(lean_project / 'Erdos/.gitattributes', attributes)
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    blob = _git(
        root,
        shell_environment,
        'hash-object',
        '-w',
        '--no-filters',
        '--stdin',
        input=stored,
    )
    _git(
        root,
        shell_environment,
        'update-index',
        '--cacheinfo',
        f'100644,{blob.stdout.strip()},lean/Erdos/Basic.lean',
    )
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    _checkout_afresh(root, shell_environment, 'lean/Erdos/Basic.lean')
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert refusal in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _calls(shell_environment) == []


@pytest.mark.parametrize(
    argnames=('change', 'verdict'),
    argvalues=[
        ('none', None),
        ('staged', None),
        (
            'edited',
            'Lean gate passed, not on the tracked text: 1 tracked files edited,'
            ' 0 untracked.',
        ),
        (
            'untracked',
            'Lean gate passed, not on the tracked text: 0 tracked files edited,'
            ' 1 untracked.',
        ),
        (
            'ignored',
            'Lean gate passed, not on the tracked text: 0 tracked files edited,'
            ' 1 untracked.',
        ),
        (
            'assume-unchanged',
            'Lean gate passed, not on the tracked text: 1 tracked files edited,'
            ' 0 untracked.',
        ),
        (
            'skip-worktree',
            'Lean gate passed, not on the tracked text: 1 tracked files edited,'
            ' 0 untracked.',
        ),
        (
            'removed',
            'Lean gate passed, not on the tracked text: 1 tracked files edited,'
            ' 0 untracked.',
        ),
    ],
)
def test_gate_verdict_counts_what_is_not_the_tracked_text(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    change: str,
    verdict: str | None,
) -> None:
    """Pass, and say in the last line which tree was judged, or what besides it.

    On the tracked text the line names the tree of ``lean/`` in the index,
    staged work no commit has included.

    An edit not yet staged and a removed file are counted as edited, whatever
    git's assume-unchanged or skip-worktree bit says, since each file is judged
    by its content; a file git does not track is counted as untracked, an
    ignored one included, since Lake compiles it all the same. None is refused.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _write(root / '.gitignore', 'lean/Erdos/Ignored.lean\n')
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', '.')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    basic = lean_project / 'Erdos/Basic.lean'
    head = _git(root, shell_environment, 'rev-parse', 'HEAD:lean').stdout.strip()
    if change == 'none':
        verdict = f'Lean gate passed on tree {head}.'
    elif change == 'staged':
        # staged work no commit has: the tracked text is the index's
        _write(basic, '-- staged, not committed\n')
        _git(root, shell_environment, 'add', 'lean/Erdos/Basic.lean')
        tree = _git(
            root, shell_environment, 'write-tree', '--prefix=lean/'
        ).stdout.strip()
        assert tree != head
        verdict = f'Lean gate passed on tree {tree}.'
    elif change == 'edited':
        _write(basic, '-- an edit not yet staged\n')
    elif change == 'untracked':
        _write(lean_project / 'Erdos/New.lean', '-- a new source\n')
    elif change == 'ignored':
        _write(lean_project / 'Erdos/Ignored.lean', '-- an ignored source\n')
    elif change in ('assume-unchanged', 'skip-worktree'):
        _git(
            root,
            shell_environment,
            'update-index',
            f'--{change}',
            'lean/Erdos/Basic.lean',
        )
        _write(basic, '-- an edit git is told not to see\n')
    elif change == 'removed':
        _git(
            root,
            shell_environment,
            'update-index',
            '--skip-worktree',
            'lean/Erdos/Basic.lean',
        )
        basic.unlink()
    result = _run(lean_project, shell_environment)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[-1] == verdict
    commands = _commands(shell_environment)
    assert commands == _GATE


def test_gate_refuses_an_index_with_unmerged_entries(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse before any build when the index names no tree for ``lean/``."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    blob = _git(root, shell_environment, 'rev-parse', 'HEAD:lean/Erdos/Basic.lean')
    oid = blob.stdout.strip()
    path = 'lean/Erdos/Basic.lean'
    _git(
        root,
        shell_environment,
        'update-index',
        '--index-info',
        input=f'0 {"0" * 40}\t{path}\n'
        + ''.join(f'100644 {oid} {stage}\t{path}\n' for stage in (1, 2, 3)),
    )
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'Error: the index has unmerged entries under lean/; the gate names the tree'
        ' it judges and cannot.'
    ) in result.stderr
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    argnames=('entry', 'folder'),
    argvalues=[('.git', False), ('Erdos/.GIT', True)],
    ids=['file', 'folder-in-another-case'],
)
def test_gate_refuses_a_git_entry_under_lean(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    entry: str,
    folder: bool,
    mode: str,
) -> None:
    """Refuse a ``.git`` file or folder under ``lean/``, in any case, before git is asked.

    A ``.git`` file naming no repository would have the launcher take the
    checkout for no checkout and judge no tracked file. Git neither tracks nor
    archives such a path, so in clean mode a stand-in for ``tar`` plants the
    entry in the unpacked copy.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    if folder:
        plant = f'mkdir -p "$1/{entry}" && printf "x\\n" > "$1/{entry}/x"'
    else:
        plant = f'printf "gitdir: /nonexistent\\n" > "$1/{entry}"'
    arguments = []
    if mode == 'clean':
        tar = pathlib.Path(shell_environment['PATH'].split(os.pathsep)[0]) / 'tar'
        _write(
            tar,
            '#!/bin/sh\n'
            'PATH=/usr/bin:/bin tar "$@" || exit\n'
            'if [ "$1" = -xf ]; then\n'
            '  set -- "$4"\n'
            f'  {plant}\n'
            'fi\n',
        )
        tar.chmod(0o755)
        arguments = ['--clean']
    else:
        subprocess.run(['sh', '-c', plant, 'sh', str(lean_project)], check=True)
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'Error: lean/ holds a .git entry ({entry}); nothing under lean/ is a'
        ' repository of its own.'
    ) in result.stderr
    assert _calls(shell_environment) == []


def test_gate_refuses_a_tree_that_leaves_out_a_listed_file(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse the tree when it holds fewer files than the index lists.

    An empty file added with intent to add is in the index and, being empty, is
    its own blob, so nothing counts it as edited; ``git write-tree`` leaves it
    out of the tree, which then does not hold the text compiled.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    listing = _git(root, shell_environment, 'ls-files', '-z', '--', 'lean')
    held = listing.stdout.count('\0')
    _write(lean_project / 'Erdos/E.lean', '')
    _git(root, shell_environment, 'add', '-N', 'lean/Erdos/E.lean')
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f'Error: the tree of lean/ holds {held} files where the index lists'
        f' {held + 1}; the gate names the tree it judges and cannot.'
    ) in result.stderr
    assert _calls(shell_environment) == []


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    argnames=('path', 'content', 'refusal'),
    argvalues=[
        ('lean-toolchain', _TOOLCHAIN + 'second line\n', _TOOLCHAIN_REFUSED),
        ('lean-toolchain', _TOOLCHAIN.rstrip('\n') + ' \n', _TOOLCHAIN_REFUSED),
        ('lean-toolchain', 'someone/lean4:v4.34.1\n', _TOOLCHAIN_REFUSED),
        ('lean-toolchain', _TOOLCHAIN.rstrip('\n'), _TOOLCHAIN_REFUSED),
        (
            'lake-manifest.json',
            _MANIFEST.replace('"rev": "d', '"rev": "e', 1),
            _MANIFEST_REFUSED,
        ),
        (
            'lake-manifest.json',
            _MANIFEST.replace(
                ' "packages":\n [',
                ' "packages":\n [{"type": "path", "scope": "", "name": "local",'
                ' "manifestFile": "lake-manifest.json", "inherited": false,'
                ' "dir": "../local", "configFile": "lakefile.toml"},\n  ',
                1,
            ),
            _MANIFEST_REFUSED,
        ),
        ('lakefile.toml', _LAKEFILE + '\n[[lean_lib]]\nname = "Stray"\n', _CONFIGURED),
    ],
    ids=[
        'toolchain-second-line',
        'toolchain-trailing-space',
        'toolchain-other-origin',
        'toolchain-no-line-break',
        'manifest-one-byte',
        'manifest-local-folder',
        'lakefile-library',
    ],
)
def test_gate_admits_only_its_own_configuration(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    path: str,
    content: str,
    refusal: str,
    mode: str,
) -> None:
    """Refuse another toolchain file, manifest or lakefile before any call of Lake.

    The toolchain file is admitted by its bytes, the manifest by its digest and
    the lakefile by its text. In clean mode they are judged on the unpacked
    copy before the cache is fetched, so neither Lake nor the toolchain runs.
    """
    assert (
        content
        != {
            'lean-toolchain': _TOOLCHAIN,
            'lake-manifest.json': _MANIFEST,
            'lakefile.toml': _LAKEFILE,
        }[path]
    )
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(lean_project / path, content)
    _stamp(lean_project, shell_environment)
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    result = _run(lean_project, shell_environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert refusal in result.stderr
    assert _calls(shell_environment) == []
    assert not pathlib.Path(shell_environment['LEAN_TEST_TOOLCHAIN_CALLS']).exists()


@pytest.mark.parametrize('mode', ['in-place', 'clean'])
@pytest.mark.parametrize(
    'value', ['leanprover/lean4:v4.33.0', ''], ids=['another-name', 'empty']
)
def test_gate_refuses_a_caller_toolchain_other_than_the_admitted_one(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    value: str,
    mode: str,
) -> None:
    """Refuse an ``ELAN_TOOLCHAIN`` that is set to another name, or set and empty.

    elan takes the variable over the toolchain file, so it is held to the
    admitted name before any call of Lake or of the toolchain.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    arguments = ['--clean'] if mode == 'clean' else []
    environment = {**shell_environment, 'ELAN_TOOLCHAIN': value}
    result = _run(lean_project, environment, *arguments)
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        f"Error: ELAN_TOOLCHAIN is set to '{value}', not the toolchain the gate"
        f' admits ({_TOOLCHAIN.strip()}).'
    ) in result.stderr
    assert _calls(shell_environment) == []
    assert not pathlib.Path(shell_environment['LEAN_TEST_TOOLCHAIN_CALLS']).exists()


def test_gate_admits_a_caller_toolchain_set_to_the_admitted_name(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Pass with ``ELAN_TOOLCHAIN`` set to the admitted name, as inside ``lake env``."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    root = lean_project.parent
    _git(root, shell_environment, 'init', '-b', 'main')
    _git(root, shell_environment, 'add', 'lean')
    _git(root, shell_environment, 'commit', '-m', 'Fixture')
    head = _git(root, shell_environment, 'rev-parse', 'HEAD:lean').stdout.strip()
    environment = {**shell_environment, 'ELAN_TOOLCHAIN': _TOOLCHAIN.strip()}
    result = _run(lean_project, environment)
    assert result.returncode == 0, result.stdout + result.stderr
    assert result.stdout.splitlines()[-1] == f'Lean gate passed on tree {head}.'


@pytest.mark.parametrize(
    argnames=('silenced', 'message', 'calls'),
    argvalues=[
        (
            'no-sources',
            "the audit's source pass ended without its verdict line",
            [_AUDIT_BUILD, _SOURCES],
        ),
        (
            'short-sources',
            "the audit's source pass ended without its verdict line",
            [_AUDIT_BUILD, _SOURCES],
        ),
        (
            'no-audit',
            'the audit ended without its verdict line',
            [_AUDIT_BUILD, _SOURCES, 'build', 'exe audit --check'],
        ),
    ],
    ids=['source-pass', 'source-pass-short', 'audit'],
)
def test_gate_requires_each_audit_pass_to_end_with_its_verdict(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    silenced: str,
    message: str,
    calls: list[str],
) -> None:
    """Fail when an audit pass exits zero without its whole verdict line.

    A source pass that says it read fewer sources than it counted has not
    given its verdict either.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_VERDICT'] = silenced
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert message in result.stderr
    assert 'Lean gate passed' not in result.stdout
    assert _commands(shell_environment) == calls


def test_gate_rejects_a_failed_kernel_replay(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail when the kernel replay refuses a corpus that built and passed the audit."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_REPLAY'] = 'corpus'
    result = _run(lean_project, shell_environment)
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'corpus replay error' in result.stdout
    assert 'Lean gate passed.' not in result.stdout
    commands = _commands(shell_environment)
    assert commands == _GATE


# ------ self-test safety and freshness


@pytest.mark.parametrize('kind', ['regular', 'symlink', 'dangling'])
def test_selftest_preserves_existing_probe_paths(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    kind: str,
) -> None:
    """Refuse owned probe paths without touching their bytes, targets, or stamp."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    probe = lean_project / 'Erdos/AuditSelfTestProbe.lean'
    target = lean_project.parent / 'owned-source.lean'
    content = b'owned probe\x00\n'
    if kind == 'regular':
        probe.write_bytes(content)
    else:
        if kind == 'symlink':
            target.write_bytes(content)
        probe.symlink_to(target)
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0
    assert 'refusing to replace existing probe path' in result.stdout + result.stderr
    assert _calls(shell_environment) == []
    assert stamp.read_bytes() == original_stamp
    if kind == 'regular':
        assert not probe.is_symlink()
        assert probe.read_bytes() == content
    else:
        assert probe.is_symlink()
        assert probe.readlink() == target
        if kind == 'symlink':
            assert target.read_bytes() == content
        else:
            assert not target.exists()


def test_cold_selftest_creates_no_probe_or_stamp(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse a cold self-test before creating a probe or claiming a fresh stamp."""
    stamp = lean_project / 'scripts/selftest.stamp'
    stamp.unlink()
    _write(lean_project / '.lake/packages/mathlib/Mathlib.lean', '-- source only\n')
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0
    assert 'binary cache is missing' in result.stdout + result.stderr
    assert _calls(shell_environment) == []
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()
    assert not stamp.exists()


@pytest.mark.parametrize(
    argnames='header',
    argvalues=[
        '',
        '-- EXEPCT: fixture refusal\n',
        '-- EXPECT: \n',
        '-- EXPECT: fixture refusal\n-- EXPECT: \n',
    ],
    ids=['missing', 'mistyped', 'empty', 'empty-second'],
)
def test_selftest_rejects_missing_expect(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    header: str,
) -> None:
    """Reject malformed fixture expectations before building a probe or stamping."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(lean_project / 'scripts/selftest/refusal.lean', header + '-- fixture\n')
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'selftest FAIL refusal: missing EXPECT' in result.stdout
    assert 'SELFTEST PASS' not in result.stdout
    assert _commands(shell_environment) == [_AUDIT_BUILD, *_CONTROL]
    assert {
        line.split('|', 1)[1] for line in _calls(shell_environment) if '|' in line
    } == {f'{lean_project.resolve()}|-- first revision|4'}
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()
    assert stamp.read_bytes() == original_stamp


@pytest.mark.parametrize(
    argnames=('audit', 'diagnostic'),
    argvalues=[
        ('report', None),
        ('refuse', 'audit refused an admitted corpus'),
        ('silent', "audit passed without expected report 'fixture admitted'"),
    ],
    ids=['admitted', 'refused', 'unreported'],
)
def test_selftest_admit_fixture_needs_pass_and_report(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    audit: str,
    diagnostic: str | None,
) -> None:
    """Pass an admit fixture only when the audit exits zero and prints its report."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/admit.lean',
        '-- EXPECT: fixture admitted\n-- MODE: admit\n',
    )
    shell_environment['LEAN_TEST_ADMIT'] = audit
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   admit' in result.stdout
        assert 'selftest ok   refusal' in result.stdout
        assert 'SELFTEST PASS (stamp written)' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert f'selftest FAIL admit: {diagnostic}' in result.stdout
        assert 'SELFTEST PASS' not in result.stdout
        assert stamp.read_bytes() == original_stamp
    # the kernel replay runs only on a probe the audit admitted with its report
    replayed = [_PROBE_REPLAY] if audit == 'report' else []
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        *replayed,
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()


def test_selftest_admit_fixture_must_pass_the_kernel_replay(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail an admit fixture that the audit admits and the kernel replay refuses."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/admit.lean',
        '-- EXPECT: fixture admitted\n-- MODE: admit\n',
    )
    shell_environment['LEAN_TEST_REPLAY'] = 'admit'
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'selftest FAIL admit: kernel replay refused an admitted corpus' in result.stdout
    )
    assert 'admitted replay error' in result.stdout
    assert 'SELFTEST PASS' not in result.stdout
    assert stamp.read_bytes() == original_stamp


def test_selftest_runs_check_fixtures_under_check(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Route a check fixture to `audit --check`, the only mode that refuses it."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/stale.lean',
        '-- EXPECT: fixture stale\n-- MODE: check\n',
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'selftest ok   stale' in result.stdout
    assert 'SELFTEST PASS (stamp written)' in result.stdout
    assert stamp.read_bytes() != original_stamp
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        'build',
        'exe audit --check',
        *_CONTROL,
    ]
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()


@pytest.mark.parametrize(
    argnames=('replay', 'diagnostic'),
    argvalues=[
        ('refuse', None),
        ('audit', 'audit refused a fixture meant for the replay'),
        ('pass', 'replay passed on an unchecked declaration'),
        ('mismatch', "replay failed without expected message 'fixture replay refusal'"),
    ],
    ids=['refused', 'audit-refused', 'replayed', 'mismatched'],
)
def test_selftest_replay_fixture_needs_audit_pass_and_kernel_refusal(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    replay: str,
    diagnostic: str | None,
) -> None:
    """Pass a replay fixture only when the audit passes it and the replay refuses it.

    Whatever the verdict, the probe's built module is removed and no other
    built module is: the launcher replays every built module, so a refused
    probe left built would fail the next gate.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/unchecked.lean',
        '-- EXPECT: fixture replay refusal\n-- MODE: replay\n',
    )
    built = lean_project / '.lake/build/lib/lean/Erdos/Basic.olean'
    _write(built, 'object\n')
    shell_environment['LEAN_TEST_REPLAY'] = replay
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   unchecked' in result.stdout
        assert 'SELFTEST PASS (stamp written)' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert f'selftest FAIL unchecked: {diagnostic}' in result.stdout
        assert 'SELFTEST PASS' not in result.stdout
        assert stamp.read_bytes() == original_stamp
    replayed = [] if replay == 'audit' else [_PROBE_REPLAY]
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        'build',
        'exe audit',
        *replayed,
        *_CONTROL,
    ]
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()
    assert not (lean_project / _BUILT_PROBE).exists()
    assert built.exists()


@pytest.mark.parametrize(
    argnames=('sources', 'pins', 'diagnostic'),
    argvalues=[
        ('fixture', 'refuse', None),
        (
            'pass',
            'refuse',
            'selftest FAIL sourced: source pass passed on a refused source',
        ),
        (
            'mismatch',
            'refuse',
            'selftest FAIL sourced: source pass failed without expected message '
            "'fixture source refusal'",
        ),
        ('fixture', 'pass', 'selftest FAIL pins: source pass passed on other pins'),
        ('corpus', 'refuse', 'selftest FAIL control: clean corpus does not pass'),
    ],
    ids=['refused', 'passed', 'other-message', 'pins-passed', 'corpus-refused'],
)
def test_selftest_source_fixture_is_refused_and_never_built(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    sources: str,
    pins: str,
    diagnostic: str | None,
) -> None:
    """Read a source fixture in the scratch project alone, and check the pins and the corpus."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/sourced.lean',
        '-- EXPECT: fixture source refusal\n-- MODE: sources\n',
    )
    shell_environment['LEAN_TEST_SOURCES'] = sources
    shell_environment['LEAN_TEST_PINS'] = pins
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   sourced' in result.stdout
        assert 'selftest ok   pins (other pins are refused)' in result.stdout
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert diagnostic in result.stdout
        assert 'SELFTEST PASS' not in result.stdout
    # the other fixture is built and audited; the source fixture is only read
    control = [_SCRATCH, _SCRATCH, _SOURCES] if sources == 'corpus' else _CONTROL
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        _SCRATCH,
        *control,
    ]
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()


@pytest.mark.parametrize(
    argnames=('named', 'module'),
    argvalues=[('', 'AuditSelfTestStray'), (' Qq', 'Qq')],
    ids=['the-usual-module', 'a-named-module'],
)
def test_selftest_plants_a_stray_module_for_a_source_fixture(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    named: str,
    module: str,
) -> None:
    """Compile the stray module before the source pass reads the fixture, and remove it after.

    A fixture may name the module after the folder, so that the planted file
    stands under a real package's module name ahead of that package.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    scripts = lean_project.resolve() / 'scripts'
    source = scripts / f'selftest/stray/{module}.lean'
    _write(source, '-- stray source\n')
    folder = '.lake/packages/mathlib/.lake/build/lib/lean'
    _write(
        lean_project / 'scripts/selftest/sourced.lean',
        '-- EXPECT: fixture source refusal\n-- MODE: sources\n'
        f'-- STRAY: {folder}{named}\n',
    )
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'selftest ok   sourced' in result.stdout
    planted = lean_project.resolve() / folder / module
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        f'env lean -R {source.parent} -o {planted}.olean -i {planted}.ilean {source}',
        _SCRATCH,
        *_CONTROL,
    ]
    assert not planted.with_suffix('.olean').exists()
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()


def test_selftest_never_replaces_a_built_file_with_a_stray_module(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail a fixture whose stray module would land on a built file, and leave the file."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(lean_project / 'scripts/selftest/stray/Qq.lean', '-- stray source\n')
    folder = '.lake/packages/Qq/.lake/build/lib/lean'
    built = lean_project / folder / 'Qq.olean'
    _write(built, 'the real built file\n')
    _write(
        lean_project / 'scripts/selftest/sourced.lean',
        f'-- EXPECT: fixture source refusal\n-- MODE: sources\n-- STRAY: {folder} Qq\n',
    )
    stamp = (lean_project / 'scripts/selftest.stamp').read_text(encoding='utf-8')
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert (
        'selftest FAIL sourced: a built file stands where the stray module would go'
        in result.stdout
    )
    assert built.read_text(encoding='utf-8') == 'the real built file\n'
    assert not any(
        command.startswith('env lean -R ') for command in _commands(shell_environment)
    )
    assert (lean_project / 'scripts/selftest.stamp').read_text(
        encoding='utf-8'
    ) == stamp


def test_selftest_refuses_a_linked_source_in_the_scratch_project(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Fail when the source pass passes a symbolic link among the scratch project's sources."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment['LEAN_TEST_LINKS'] = 'pass'
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'selftest FAIL links: source pass passed on a linked source' in result.stdout
    assert 'SELFTEST PASS' not in result.stdout


def test_selftest_plants_a_stray_module_and_removes_it(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Compile a fixture's stray module where the fixture names, and remove it after."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    scripts = lean_project.resolve() / 'scripts'
    source = scripts / 'selftest/stray/AuditSelfTestStray.lean'
    _write(source, '-- stray source\n')
    _write(
        lean_project / 'scripts/selftest/strayed.lean',
        '-- EXPECT: fixture refusal\n-- STRAY: .lake/build/lib/lean\n',
    )
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'selftest ok   strayed' in result.stdout
    planted = lean_project.resolve() / '.lake/build/lib/lean/AuditSelfTestStray'
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        f'env lean -R {source.parent} -o {planted}.olean -i {planted}.ilean {source}',
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not planted.with_suffix('.olean').exists()
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()


def test_selftest_plants_a_shadow_of_the_corpus_and_removes_it(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Copy every built corpus module into the folder a fixture's shadow line names.

    The copies lie in a package's build folder, ahead of the project's own on
    the search path, while the audit runs. On exit they go, and so do the
    folders they made, which left behind would turn every corpus module to the
    package's build folder; the project's own built modules stay.
    """
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    built = lean_project / '.lake/build/lib/lean/Erdos/Basic.olean'
    _write(built, 'object\n')
    _write(
        lean_project / 'scripts/selftest/shadowed.lean',
        '-- EXPECT: shadow planted\n'
        '-- EXPECT: shadow holds the corpus\n'
        '-- SHADOW: .lake/packages/mathlib/.lake/build/lib/lean\n',
    )
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    assert 'selftest ok   shadowed' in result.stdout
    assert 'selftest ok   refusal' in result.stdout
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not (
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Erdos'
    ).exists()
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()
    assert built.exists()


@pytest.mark.parametrize(
    argnames=('setting', 'value', 'diagnostic', 'output'),
    argvalues=[
        (
            'LEAN_TEST_BUILD',
            'probe-error',
            'refusal: fixture does not build',
            'fixture build error',
        ),
        (
            'LEAN_TEST_REFUSAL',
            'pass',
            'refusal: audit passed on a violating corpus',
            'fixture audit passed',
        ),
        (
            'LEAN_TEST_REFUSAL',
            'mismatch',
            "refusal: audit failed without expected message 'fixture refusal'",
            'FAIL another refusal',
        ),
        (
            'LEAN_TEST_CONTROL',
            'fail',
            'control: clean corpus does not pass',
            'FAIL control audit error',
        ),
        (
            'LEAN_TEST_BUILD',
            'edit',
            "inputs: the stamp's inputs changed during the run",
            None,
        ),
    ],
    ids=['unbuilt', 'passed', 'mismatched', 'control', 'edited'],
)
def test_selftest_failures_print_output_and_keep_the_stamp(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    setting: str,
    value: str,
    diagnostic: str,
    output: str | None,
) -> None:
    """Fail each broken verdict with its diagnostic, never stamping or leaving a probe."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    shell_environment[setting] = value
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert f'selftest FAIL {diagnostic}' in result.stdout
    if output is not None:
        assert output in result.stdout
    assert 'SELFTEST PASS' not in result.stdout
    assert stamp.read_bytes() == original_stamp
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()


@pytest.mark.parametrize(
    argnames=('fragments', 'missing'),
    argvalues=[
        (['fixture refusal', 'FAIL fixture'], None),
        (['fixture refusal', 'absent fragment'], 'absent fragment'),
        (['absent fragment', 'fixture refusal'], 'absent fragment'),
    ],
    ids=['all', 'second-missing', 'first-missing'],
)
def test_selftest_requires_every_expected_fragment(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    fragments: list[str],
    missing: str | None,
) -> None:
    """Pass a fixture only when the audit output holds every one of its fragments."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/refusal.lean',
        ''.join(f'-- EXPECT: {fragment}\n' for fragment in fragments),
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if missing is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   refusal' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert (
            f"selftest FAIL refusal: audit failed without expected message '{missing}'"
            in result.stdout
        )
        assert stamp.read_bytes() == original_stamp


@pytest.mark.parametrize(
    argnames=('placement', 'diagnostic'),
    argvalues=[
        ('placed', None),
        ('unlisted', "L9994 records [], not ['Erdos.L9995.claim']"),
        (
            'extra',
            "top records ['Erdos.L9994.claim', 'Erdos.L9995.claim'],"
            " not ['Erdos.L9995.claim']",
        ),
        ('foreign', 'L9995 records a declaration of Erdos.Elsewhere'),
        ('unlisted-axiom', f'L9995 records {_MINTED} outside its axioms'),
        ('detached', 'L9995 records a record the top-level array lacks'),
        ('leaked', 'L1 records a probe declaration that no RECORD line places'),
        ('unprinted', 'no manifest in the audit output'),
    ],
)
def test_selftest_places_compiler_records_by_structure(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    placement: str,
    diagnostic: str | None,
) -> None:
    """Read a print fixture's manifest and find each compiler record where its rows say."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/record.lean',
        '-- EXPECT: fixture admitted\n'
        '-- MODE: print\n'
        '-- RECORD: L9995 Erdos.L9995.claim\n'
        '-- RECORD: L9994 Erdos.L9995.claim\n'
        '-- RECORD: top Erdos.L9995.claim\n',
    )
    record = {
        'axiom': _MINTED,
        'declaration': 'Erdos.L9995.claim',
        'module': 'Erdos.AuditSelfTestProbe',
    }
    manifest = {
        'compiler': [record],
        'claims': [
            {'id': 'L9994', 'axioms': [_MINTED], 'compiler': [record]},
            {'id': 'L9995', 'axioms': [_MINTED], 'compiler': [record]},
        ],
    }
    if placement == 'unlisted':
        manifest['claims'][0]['compiler'] = []
    elif placement == 'extra':
        manifest['compiler'] = [
            record,
            {**record, 'declaration': 'Erdos.L9994.claim'},
        ]
    elif placement == 'foreign':
        record['module'] = 'Erdos.Elsewhere'
    elif placement == 'unlisted-axiom':
        manifest['claims'][1]['axioms'] = []
    elif placement == 'detached':
        manifest['compiler'] = [{**record, 'axiom': 'Erdos.other_axiom'}]
    elif placement == 'leaked':
        manifest['claims'].append({'id': 'L1', 'axioms': [], 'compiler': [record]})
    if placement != 'unprinted':
        _write(
            pathlib.Path(shell_environment['LEAN_TEST_MANIFEST']),
            json.dumps(manifest, indent=1) + '\n',
        )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    if diagnostic is None:
        assert result.returncode == 0, result.stdout + result.stderr
        assert 'selftest ok   record' in result.stdout
        assert stamp.read_bytes() != original_stamp
    else:
        assert result.returncode != 0, result.stdout + result.stderr
        assert (
            f'selftest FAIL record: record check failed: {diagnostic}' in result.stdout
        )
        assert stamp.read_bytes() == original_stamp
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit --print',
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert not (lean_project / 'Erdos/AuditSelfTestProbe.lean').exists()


def test_selftest_rejects_a_print_fixture_without_records(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Refuse a print fixture that places no record before building its probe."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    _write(
        lean_project / 'scripts/selftest/record.lean',
        '-- EXPECT: fixture admitted\n-- MODE: print\n',
    )
    stamp = lean_project / 'scripts/selftest.stamp'
    original_stamp = stamp.read_bytes()
    result = _run(lean_project, shell_environment, script='audit_selftest.sh')
    assert result.returncode != 0, result.stdout + result.stderr
    assert 'selftest FAIL record: missing RECORD' in result.stdout
    assert _commands(shell_environment) == [
        _AUDIT_BUILD,
        'build',
        'exe audit',
        *_CONTROL,
    ]
    assert stamp.read_bytes() == original_stamp


def test_digest_is_independent_of_locale(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
) -> None:
    """Hash the same mixed-case source paths identically in C and US UTF-8 locales."""
    locales = subprocess.run(
        ['locale', '-a'],
        env=shell_environment,
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    ).stdout.splitlines()
    english = next(
        (name for name in locales if name.lower().replace('-', '') == 'en_us.utf8'),
        None,
    )
    if english is None:
        pytest.skip('en_US UTF-8 locale is not installed')
    baseline = _run(lean_project, shell_environment, script='selftest_digest.sh')
    shell_environment['LC_ALL'] = english
    localized = _run(lean_project, shell_environment, script='selftest_digest.sh')
    assert baseline.returncode == 0, baseline.stdout + baseline.stderr
    assert localized.returncode == 0, localized.stdout + localized.stderr
    assert baseline.stdout == localized.stdout


@pytest.mark.parametrize(
    argnames=('source', 'invalidates'),
    argvalues=[
        ('Audit/alpha.lean', True),
        ('lean-toolchain', True),
        ('lakefile.toml', True),
        ('lake-manifest.json', True),
        ('scripts/audit_selftest.sh', True),
        ('scripts/selftest/refusal.lean', True),
        ('scripts/gate.sh', False),
        ('scripts/selftest_digest.sh', False),
    ],
)
def test_digest_tracks_only_refusal_inputs(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    source: str,
    invalidates: bool,
) -> None:
    """Hash refusal inputs; gate or helper edits alone need no new self-test stamp."""
    stamp = (lean_project / 'scripts/selftest.stamp').read_text(encoding='utf-8')
    path = lean_project / source
    _write(path, path.read_text(encoding='utf-8') + '\n')
    result = _run(lean_project, shell_environment, script='selftest_digest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    if invalidates:
        assert result.stdout != stamp
    else:
        assert result.stdout == stamp


# ------ thread cap


@pytest.mark.parametrize(
    argnames=('caller', 'threads'),
    argvalues=[('2', '2'), ('', '4')],
    ids=['caller-value', 'empty'],
)
@pytest.mark.parametrize('run', ['in-place', 'clean', 'self-test'])
def test_lake_calls_receive_the_thread_cap(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    run: str,
    caller: str,
    threads: str,
) -> None:
    """Keep a caller's thread cap for every Lake call, and default an empty one to 4."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    if run == 'clean':
        _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
        _git(lean_project.parent, shell_environment, 'add', 'lean')
        _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_NUM_THREADS'] = caller
    arguments = ['--clean'] if run == 'clean' else []
    script = 'audit_selftest.sh' if run == 'self-test' else 'gate.sh'
    result = _run(lean_project, shell_environment, *arguments, script=script)
    assert result.returncode == 0, result.stdout + result.stderr
    calls = [line.split('|') for line in _calls(shell_environment)]
    assert calls
    assert {cap for _, _, _, cap in calls} == {threads}


@pytest.mark.parametrize('threads', ['0', '-1', 'four'])
@pytest.mark.parametrize('run', ['in-place', 'clean', 'self-test'])
def test_invalid_thread_caps_fail_before_lake(
    lean_project: pathlib.Path,
    shell_environment: dict[str, str],
    run: str,
    threads: str,
) -> None:
    """Refuse a thread cap that is not a positive whole number before any Lake call."""
    _write(
        lean_project / '.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean',
        'object\n',
    )
    if run == 'clean':
        _git(lean_project.parent, shell_environment, 'init', '-b', 'main')
        _git(lean_project.parent, shell_environment, 'add', 'lean')
        _git(lean_project.parent, shell_environment, 'commit', '-m', 'Fixture')
    shell_environment['LEAN_NUM_THREADS'] = threads
    arguments = ['--clean'] if run == 'clean' else []
    script = 'audit_selftest.sh' if run == 'self-test' else 'gate.sh'
    result = _run(lean_project, shell_environment, *arguments, script=script)
    assert result.returncode == 2, result.stdout + result.stderr
    assert (
        f"Error: LEAN_NUM_THREADS must be a positive whole number, not '{threads}'."
        in result.stderr
    )
    assert _calls(shell_environment) == []


# ------ helpers


def _write(path: pathlib.Path, content: str) -> None:
    """Write a UTF-8 fixture file and create its parents."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding='utf-8')


def _run(
    lean: pathlib.Path,
    environment: dict[str, str],
    *arguments: str,
    script: str = 'gate.sh',
) -> subprocess.CompletedProcess[str]:
    """Invoke a copied real script from outside the Lean project."""
    return subprocess.run(
        ['bash', str(lean / 'scripts' / script), *arguments],
        cwd=lean.parent,
        env=environment,
        capture_output=True,
        text=True,
        check=False,
        timeout=120,
    )


def _stamp(lean: pathlib.Path, environment: dict[str, str]) -> None:
    """Stamp only a pytest fixture's copied audit surface."""
    result = _run(lean, environment, script='selftest_digest.sh')
    assert result.returncode == 0, result.stdout + result.stderr
    _write(lean / 'scripts/selftest.stamp', result.stdout)


def _calls(environment: dict[str, str]) -> list[str]:
    """Read the fake Lake boundary log, or no calls when the script refused early."""
    path = pathlib.Path(environment['LEAN_TEST_CALLS'])
    return path.read_text(encoding='utf-8').splitlines() if path.exists() else []


def _commands(environment: dict[str, str]) -> list[str]:
    """Return the fake Lake calls by command, a scratch source pass as `_SCRATCH`."""
    commands = [line.split('|')[0] for line in _calls(environment)]
    return [
        _SCRATCH if command.startswith('env bash -c ') else command
        for command in commands
    ]


def _git(
    root: pathlib.Path,
    environment: dict[str, str],
    *arguments: str,
    input: str | None = None,
) -> subprocess.CompletedProcess[str]:
    """Run real Git only in a pytest repository with an isolated author and hooks."""
    return subprocess.run(
        [
            'git',
            '-c',
            'user.name=Lean workflow tests',
            '-c',
            'user.email=lean@example.test',
            '-c',
            'core.hooksPath=/dev/null',
            '-c',
            'commit.gpgsign=false',
            *arguments,
        ],
        cwd=root,
        env=environment,
        input=input,
        capture_output=True,
        text=True,
        check=True,
        timeout=120,
    )


def _track(
    root: pathlib.Path,
    environment: dict[str, str],
    path: str,
    content: str,
) -> None:
    """Track ``path`` through Git's index alone, so no disk folds its name."""
    blob = _git(root, environment, 'hash-object', '-w', '--stdin', input=content)
    _git(
        root,
        environment,
        'update-index',
        '--add',
        '--cacheinfo',
        f'100644,{blob.stdout.strip()},{path}',
    )
