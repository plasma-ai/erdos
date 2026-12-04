"""The helpers that prepare, fill and file a graded review."""

from __future__ import annotations

import json
import pathlib
import subprocess
import sys

import pytest

from ._helpers import run_git

__all__ = [
    'test_prepare_cuts_the_subject_and_fills_the_assignment',
    'test_prepare_fills_the_shipped_assignment_templates',
    'test_prepare_refuses_and_writes_nothing',
    'test_prepare_unknown_commit_exits_two',
    'test_fill_writes_the_filled_template',
    'test_fill_refuses_and_writes_nothing',
    'test_file_record_adds_the_page_metadata',
    'test_file_record_refuses_and_leaves_both_files',
]

_ROOT = pathlib.Path(__file__).resolve().parents[1]
_SCRIPTS = _ROOT / 'scripts' / 'review'
_FROZEN = '2026-01-02T03:04:05Z'
_CARD = 'library/demo/example_2026_demo_theorem/'
_PROBLEM = 'wiki/problems/demo/E0001/_index.md'
_CLAIM = 'wiki/problems/demo/E0001/claims/2026_01_01_example.md'

# rule pages with the headings and paragraph openings the assignment quotes
_VERIFICATION = """# verification

## Report contract — void if any part is missing

The report contract.

## Independent routes and repeated review

If only the proposed proof fails, report **proof defective; statement
unresolved**.

Write **refutation-failed** and **refuted-as-stated** in full wherever verdicts
are carried.

## Audit checklist — the canonical failure modes

- the shared checklist.

## Erdos-specific

### Whole-claim report

The whole-claim report.

### Audit checklist

- the Erdos checklist.

### Durable reports and current standing

Use **refutation-failed** when a proof survives the commissioned attacks under
the full contract.
"""
_AUTHORING = """# lean_authoring

Tier 2 requires a kernel proof and an independent audit of the whole intended
statement.
"""
_PROBLEM_PAGE = """---
status: open
---

**Statement.** Is every $n$ good?

**Status.** Open.
"""
_CLAIM_PAGE = """---
status: claimed
---

**Claim.** Every $n$ is good.

**Covers.** All $n$.

**Who proved what.** Not under review.
"""
_TEMPLATE = """# Assignment (Problem {{NUM}})

{{QUESTION}}

The subject is under `{{ASSETS}}` as of {{FROZEN}}; the report goes to
`{{VERIFY}}review.md`, on the card `{{CARD}}`.

Read these files and no others: {{LEAN_FILES}}.

{{CONTRACT}}

{{CHECKLIST}}

{{ERDOS_REPORT}}

{{ERDOS_CHECKLIST}}

{{FIDELITY}}

{{VERDICT_ONE}}

{{VERDICT_TWO}}

{{VERDICT_THREE}}
"""


def _run(
    script: str, cwd: pathlib.Path, *args: str
) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(_SCRIPTS / script), *args],
        cwd=cwd,
        capture_output=True,
        text=True,
    )


def _repository(
    tmp_path: pathlib.Path, files: dict[str, str]
) -> tuple[pathlib.Path, str]:
    """A repository with ``files`` committed, and its commit id."""
    repo = tmp_path / 'repo'
    repo.mkdir()
    run_git(repo, 'init', '-q', '-b', 'main')
    for path, text in files.items():
        file = repo / path
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_text(text, encoding='utf-8')
    run_git(repo, 'add', '-A')
    run_git(repo, 'commit', '-qm', 'freeze')
    return repo, run_git(repo, 'rev-parse', 'HEAD').stdout.strip()


def _tree(tmp_path: pathlib.Path) -> pathlib.Path:
    """An extracted external tree with its challenge and one statement module."""
    tree = tmp_path / 'tree'
    (tree / 'Demo').mkdir(parents=True)
    (tree / 'Challenge.lean').write_text(
        'theorem demo : True := sorry\n', encoding='utf-8'
    )
    (tree / 'Demo' / 'Statement.lean').write_text(
        'def good (n : Nat) : Prop := True\n', encoding='utf-8'
    )
    return tree


def _spec(**extra: object) -> dict[str, object]:
    return {
        'card': _CARD,
        'pages': [
            {'path': _PROBLEM, 'cuts': [['**Statement.**', '**Status.**']]},
            {'path': _CLAIM, 'cuts': [['**Claim.**', '**Who proved what.**']]},
        ],
        'lean_files': ['Demo/Statement.lean'],
        'num': '1',
        'question': 'Does the target say what the claim says?',
        **extra,
    }


def _prepare(
    tmp_path: pathlib.Path,
    repo: pathlib.Path,
    commit: str,
    spec: dict[str, object],
    template: str,
) -> subprocess.CompletedProcess[str]:
    (tmp_path / 'spec.json').write_text(json.dumps(spec), encoding='utf-8')
    (tmp_path / 'template.md').write_text(template, encoding='utf-8')
    return _run(
        'prepare_review.py',
        repo,
        commit,
        _FROZEN,
        str(tmp_path / 'spec.json'),
        str(tmp_path / 'template.md'),
        str(_tree(tmp_path)),
    )


def test_prepare_cuts_the_subject_and_fills_the_assignment(
    tmp_path: pathlib.Path,
) -> None:
    """The subject is the cut pages unchanged, and the assignment quotes the rule pages verbatim and names no commit."""
    repo, commit = _repository(
        tmp_path,
        {
            'docs/verification.md': _VERIFICATION,
            'docs/lean_authoring.md': _AUTHORING,
            _PROBLEM: _PROBLEM_PAGE,
            _CLAIM: _CLAIM_PAGE,
        },
    )
    # the working tree moves on after the freeze; the subject is read at the commit
    (repo / _CLAIM).write_text(
        _CLAIM_PAGE.replace('Every', 'Almost every'), encoding='utf-8'
    )
    result = _prepare(tmp_path, repo, commit, _spec(), _TEMPLATE)
    assert result.returncode == 0, result.stdout + result.stderr
    assets = repo / _CARD / 'evidence' / 'assets' / 'statement_fidelity'
    assert sorted(path.name for path in assets.iterdir()) == [
        'Challenge.lean',
        'assignment.md',
        'mathematical_subject.md',
    ]
    assert (assets / 'mathematical_subject.md').read_text(
        encoding='utf-8'
    ) == '\n'.join(
        [
            '# Mathematical subject',
            '',
            f'Frozen {_FROZEN}.',
            '',
            f'## {_PROBLEM}',
            '',
            '**Statement.** Is every $n$ good?',
            '',
            f'## {_CLAIM}',
            '',
            '**Claim.** Every $n$ is good.',
            '',
            '**Covers.** All $n$.',
            '',
        ]
    )
    assert (assets / 'Challenge.lean').read_bytes() == (
        tmp_path / 'tree' / 'Challenge.lean'
    ).read_bytes()
    assignment = (assets / 'assignment.md').read_text(encoding='utf-8')
    assert '{{' not in assignment
    assert commit not in assignment
    assert f'`{_CARD}evidence/assets/statement_fidelity/` as of {_FROZEN}' in assignment
    assert f'`{_CARD}evidence/verify/statement_fidelity/review.md`' in assignment
    assert 'and no others: `Challenge.lean` and `Demo/Statement.lean`.' in assignment
    for text in (
        'The report contract.',
        '- the shared checklist.',
        'The whole-claim report.',
        '- the Erdos checklist.',
        'Tier 2 requires a kernel proof and an independent audit of the whole intended\nstatement.',
        'If only the proposed proof fails, report **proof defective; statement\nunresolved**.',
        'Use **refutation-failed** when a proof survives the commissioned attacks under\nthe full contract.',
    ):
        assert text in assignment


@pytest.mark.parametrize(
    ('template', 'extra'),
    [
        ('assignment_statement_fidelity.md', {}),
        (
            'assignment_second_cycle.md',
            {
                'first_cycle_attacks': '- the first attack.',
                'first_cycle_subject': 'Its subject was the same.',
            },
        ),
    ],
)
def test_prepare_fills_the_shipped_assignment_templates(
    tmp_path: pathlib.Path, template: str, extra: dict[str, str]
) -> None:
    """Each shipped assignment template fills completely against the repository's own rule pages."""
    repo, commit = _repository(
        tmp_path,
        {
            'docs/verification.md': (_ROOT / 'docs' / 'verification.md').read_text(
                encoding='utf-8'
            ),
            'docs/lean_authoring.md': (_ROOT / 'docs' / 'lean_authoring.md').read_text(
                encoding='utf-8'
            ),
            _PROBLEM: _PROBLEM_PAGE,
            _CLAIM: _CLAIM_PAGE,
        },
    )
    spec = _spec(
        claim_rows='| Part | Target |\n| --- | --- |\n| All $n$ | `Demo.good_all` |',
        not_claim='Who proved it first.',
        subject_extra='',
        repo='example/demo',
        commit='0' * 40,
        toolchain='v4.0.0',
        **extra,
    )
    text = (_SCRIPTS / 'templates' / template).read_text(encoding='utf-8')
    result = _prepare(tmp_path, repo, commit, spec, text)
    assert result.returncode == 0, result.stdout + result.stderr
    assignment = (
        repo / _CARD / 'evidence' / 'assets' / 'statement_fidelity' / 'assignment.md'
    ).read_text(encoding='utf-8')
    assert '{{' not in assignment
    assert commit not in assignment


@pytest.mark.parametrize(
    ('change', 'message'),
    [
        ('two openings', "expected one line opening '**Claim.**', found 2"),
        ('missing lean file', 'the extracted tree has no Demo/Missing.lean'),
        (
            'unknown spec key',
            "the template has no field EXTRA for the spec key 'extra'",
        ),
        ('field left', 'fields left unfilled: UNKNOWN'),
    ],
)
def test_prepare_refuses_and_writes_nothing(
    tmp_path: pathlib.Path, change: str, message: str
) -> None:
    """A refusal exits 1 with one line on stderr and leaves no assets folder behind."""
    claim = (
        _CLAIM_PAGE + '\n**Claim.** A second claim paragraph.\n'
        if change == 'two openings'
        else _CLAIM_PAGE
    )
    repo, commit = _repository(
        tmp_path,
        {
            'docs/verification.md': _VERIFICATION,
            'docs/lean_authoring.md': _AUTHORING,
            _PROBLEM: _PROBLEM_PAGE,
            _CLAIM: claim,
        },
    )
    spec = _spec()
    if change == 'missing lean file':
        spec['lean_files'] = ['Demo/Missing.lean']
    if change == 'unknown spec key':
        spec['extra'] = 'a value no field takes'
    template = _TEMPLATE + '{{UNKNOWN}}\n' if change == 'field left' else _TEMPLATE
    result = _prepare(tmp_path, repo, commit, spec, template)
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stderr.strip() == f'refused: {message}'
    assert not (repo / _CARD).exists()


def test_prepare_unknown_commit_exits_two(tmp_path: pathlib.Path) -> None:
    """A commit Git cannot show is a usage error, with one line on stderr."""
    repo, _ = _repository(tmp_path, {_PROBLEM: _PROBLEM_PAGE, _CLAIM: _CLAIM_PAGE})
    result = _prepare(tmp_path, repo, 'no-such-commit', _spec(), _TEMPLATE)
    assert result.returncode == 2, result.stdout + result.stderr
    assert len(result.stderr.strip().splitlines()) == 1, result.stderr
    assert not (repo / _CARD).exists()


def test_fill_writes_the_filled_template(tmp_path: pathlib.Path) -> None:
    """Every field is replaced by its value, once, and a value is not read as a field."""
    template = tmp_path / 'task.md'
    template.write_text(
        'Grade `{{VERIFY}}review.md`, frozen {{FROZEN}}; {{VERIFY}}.\n',
        encoding='utf-8',
    )
    output = tmp_path / 'filled.md'
    result = _run(
        'fill_template.py',
        tmp_path,
        str(template),
        str(output),
        f'VERIFY={_CARD}evidence/verify/statement_fidelity/',
        'FROZEN={{FROZEN}} at ' + _FROZEN,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert output.read_text(encoding='utf-8') == (
        f'Grade `{_CARD}evidence/verify/statement_fidelity/review.md`, frozen {{{{FROZEN}}}} at {_FROZEN};'
        f' {_CARD}evidence/verify/statement_fidelity/.\n'
    )


@pytest.mark.parametrize(
    ('pairs', 'code', 'message'),
    [
        (
            ['FROZEN=x', 'VERIFY=y', 'EXTRA=z'],
            1,
            'refused: the template has no field EXTRA',
        ),
        (['FROZEN=x'], 1, 'refused: fields left unfilled: VERIFY'),
        (['FROZEN'], 2, "'FROZEN' is not NAME=value"),
    ],
)
def test_fill_refuses_and_writes_nothing(
    tmp_path: pathlib.Path, pairs: list[str], code: int, message: str
) -> None:
    """An unknown name or an unfilled field is refused, and a malformed pair is a usage error."""
    template = tmp_path / 'task.md'
    template.write_text('{{VERIFY}} {{FROZEN}}\n', encoding='utf-8')
    output = tmp_path / 'filled.md'
    result = _run('fill_template.py', tmp_path, str(template), str(output), *pairs)
    assert result.returncode == code, result.stdout + result.stderr
    assert result.stderr.strip() == message
    assert not output.exists()


def _record(
    tmp_path: pathlib.Path, folder: str, review: str, grade: str
) -> pathlib.Path:
    """A repository root holding a returned report and grade, and their two desc files."""
    record = tmp_path / folder
    record.mkdir(parents=True)
    (record / 'review.md').write_text(review, encoding='utf-8')
    (record / 'grade.md').write_text(grade, encoding='utf-8')
    (tmp_path / 'review_desc.txt').write_text(
        "The reviewer's report on the demo targets: verdict\nrefutation-failed.\n",
        encoding='utf-8',
    )
    (tmp_path / 'grade_desc.txt').write_text(
        'Pass for the report on the demo targets.\n', encoding='utf-8'
    )
    return record


@pytest.mark.parametrize(
    ('folder', 'name'),
    [
        (
            'library/demo/example_2026_demo_theorem/evidence/verify/statement_fidelity',
            'demo/example_2026_demo_theorem/evidence/verify/statement_fidelity',
        ),
        (
            'wiki/problems/demo/E0001/claims/evidence/verify/source_account',
            'problems/demo/E0001/claims/evidence/verify/source_account',
        ),
    ],
)
def test_file_record_adds_the_page_metadata(
    tmp_path: pathlib.Path, folder: str, name: str
) -> None:
    """Each file gains its name, its heading as title and its desc before the heading, and the separator after it."""
    review = '# Statement-fidelity review of the "demo" targets\n\n## Subject and independence\n\nText.\n'
    grade = (
        '# Grade: statement-fidelity review of the demo targets\n\n## Grade\n\nPass.\n'
    )
    record = _record(tmp_path, folder, review, grade)
    result = _run(
        'file_record.py', tmp_path, folder, 'review_desc.txt', 'grade_desc.txt'
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert (record / 'review.md').read_text(encoding='utf-8') == '\n'.join(
        [
            '---',
            f'name: {name}/review',
            'title: "Statement-fidelity review of the \\"demo\\" targets"',
            'desc: |',
            "  The reviewer's report on the demo targets: verdict",
            '  refutation-failed.',
            '---',
            '',
            '# Statement-fidelity review of the "demo" targets',
            '',
            '***',
            '',
            '## Subject and independence',
            '',
            'Text.',
            '',
        ]
    )
    assert (
        (record / 'grade.md')
        .read_text(encoding='utf-8')
        .startswith(
            f'---\nname: {name}/grade\ntitle: "Grade: statement-fidelity review of the demo targets"\n'
            'desc: |\n  Pass for the report on the demo targets.\n---\n\n'
            '# Grade: statement-fidelity review of the demo targets\n\n***\n\n## Grade\n'
        )
    )


@pytest.mark.parametrize(
    ('grade', 'reason'),
    [
        ('# Grade\n## Grade\n', 'it does not open with one heading and a blank line'),
        (
            '---\nname: x\n---\n\n# Grade\n\nPass.\n',
            'it already opens with frontmatter',
        ),
    ],
)
def test_file_record_refuses_and_leaves_both_files(
    tmp_path: pathlib.Path, grade: str, reason: str
) -> None:
    """A grade that cannot take the metadata is refused, and the report is not written either."""
    folder = 'library/demo/example_2026_demo_theorem/evidence/verify/statement_fidelity'
    review = '# Review\n\nText.\n'
    record = _record(tmp_path, folder, review, grade)
    result = _run(
        'file_record.py', tmp_path, folder, 'review_desc.txt', 'grade_desc.txt'
    )
    assert result.returncode == 1, result.stdout + result.stderr
    assert result.stderr.strip() == f'refused: {folder}/grade.md: {reason}'
    assert (record / 'review.md').read_text(encoding='utf-8') == review
    assert (record / 'grade.md').read_text(encoding='utf-8') == grade
