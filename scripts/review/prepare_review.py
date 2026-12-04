"""Freeze the subject of a statement review of a separate Lean formalization.

A separate Lean formalization is accepted on its replay receipt and a graded
statement review (``docs/verification.md`` "A separate Lean formalization").
This script prepares that review from the commit of the pages under review, the
freeze: it cuts the reviewer's subject from the pages as they stand at that
commit, by paragraph markers and without changing a byte of what it keeps,
copies the external tree's ``Challenge.lean`` beside it, and writes the
reviewer's assignment from a template, copying the rule sections the template
quotes from the rule pages at the same commit, so that they are verbatim.
``docs/workflow.md`` "Running a graded review" describes the route.

The spec is a JSON object. ``card`` is the folder that owns the record, with
its trailing slash (``library/<subject>/<slug>/``), and ``record`` the record's
role name (default ``statement_fidelity``): the three files go to
``<card>evidence/assets/<record>/``, and the assignment names
``<card>evidence/verify/<record>/`` as the report's home. ``pages`` lists the
pages to cut, each ``{"path": <page>, "cuts": [[<opening>, <until>], ...]}``: a
cut keeps the lines from the one line that opens with ``<opening>`` up to, and
not including, the next line that opens with ``<until>``. ``lean_files`` lists
the files of the external tree, besides ``Challenge.lean``, that the reviewer
may read. Every other key fills the template's field of the same name in
capitals: ``"question"`` fills ``{{QUESTION}}``.

The script fills the remaining fields itself: ``{{FROZEN}}`` (the freeze
time), ``{{CARD}}``, ``{{ASSETS}}``, ``{{VERIFY}}``, ``{{LEAN_FILES}}`` (the
reviewer's Lean files, listed within a sentence so that rewrapping the template
cannot break the list), and each rule section the template
holds (``{{CONTRACT}}``, ``{{CHECKLIST}}``, ``{{ERDOS_REPORT}}``,
``{{ERDOS_CHECKLIST}}``, ``{{FIDELITY}}``, ``{{VERDICT_ONE}}``,
``{{VERDICT_TWO}}``, ``{{VERDICT_THREE}}``), which must occur in it once. It
refuses, and writes nothing, when a cut's opening is not on exactly one line or
has no ``<until>`` after it, when a rule section's markers are missing, when the
tree lacks a listed file, when a spec key names no field of the template, or
when a field is left unfilled. The corpus commit given on the command line is
never written into a file: the records name the freeze time instead
(``AGENTS.md`` convention 9).

Usage, from the repository root, in the project environment:

    uv run --no-sync python scripts/review/prepare_review.py <commit> <freeze time, UTC> <spec.json> <template> <extracted tree>

Exit 0 when the three files are written, 1 on a refusal, 2 on a usage error (a
spec or template that cannot be read, or a commit or page that Git cannot
show).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import re
import shutil
import subprocess
import sys
from typing import Any

__all__ = ['Refusal', 'section', 'paragraph', 'cut', 'prepare']

# the rule sections a template may quote: field -> (page, first marker, closing marker)
# a closing marker of None takes the one paragraph that opens with the first marker
_RULES: dict[str, tuple[str, str, str | None]] = {
    'CONTRACT': (
        'docs/verification.md',
        '## Report contract — void if any part is missing',
        '## Independent routes and repeated review',
    ),
    'CHECKLIST': (
        'docs/verification.md',
        '## Audit checklist — the canonical failure modes',
        '## Erdos-specific',
    ),
    'ERDOS_REPORT': (
        'docs/verification.md',
        '### Whole-claim report',
        '### Audit checklist',
    ),
    'ERDOS_CHECKLIST': (
        'docs/verification.md',
        '### Audit checklist',
        '### Durable reports and current standing',
    ),
    'FIDELITY': (
        'docs/lean_authoring.md',
        'Tier 2 requires a kernel proof and an independent audit of the whole intended',
        None,
    ),
    'VERDICT_ONE': (
        'docs/verification.md',
        'If only the proposed proof fails, report',
        None,
    ),
    'VERDICT_TWO': (
        'docs/verification.md',
        'Write **refutation-failed** and **refuted-as-stated** in full wherever verdicts',
        None,
    ),
    'VERDICT_THREE': (
        'docs/verification.md',
        'Use **refutation-failed** when a proof survives the commissioned attacks under',
        None,
    ),
}
# the spec keys that shape the files rather than fill a field
_STRUCTURE = frozenset({'card', 'record', 'pages', 'lean_files'})
_FIELD = re.compile(r'\{\{([A-Z_]+)\}\}')


class Refusal(Exception):
    """A spec, a template, a page or a tree that the script will not turn into files."""


def section(lines: list[str], heading: str, until: str) -> str:
    """Return the text between a heading line and the next given heading, without either."""
    if heading not in lines:
        raise Refusal(f'no line {heading!r}')
    start = lines.index(heading)
    if until not in lines[start + 1 :]:
        raise Refusal(f'no line {until!r} after {heading!r}')
    end = lines.index(until, start + 1)
    return '\n'.join(lines[start + 1 : end]).strip('\n')


def paragraph(lines: list[str], opening: str) -> str:
    """Return the one paragraph that opens with the given words."""
    starts = [number for number, line in enumerate(lines) if line.startswith(opening)]
    if len(starts) != 1:
        raise Refusal(
            f'expected one paragraph opening {opening!r}, found {len(starts)}'
        )
    end = starts[0]
    while end < len(lines) and lines[end] != '':
        end += 1
    return '\n'.join(lines[starts[0] : end])


def cut(lines: list[str], opening: str, until: str) -> str:
    """Return the lines from the one opening with ``opening`` up to the next opening with ``until``."""
    starts = [number for number, line in enumerate(lines) if line.startswith(opening)]
    if len(starts) != 1:
        raise Refusal(f'expected one line opening {opening!r}, found {len(starts)}')
    ends = [
        number
        for number, line in enumerate(lines)
        if line.startswith(until) and number > starts[0]
    ]
    if not ends:
        raise Refusal(f'no line opening {until!r} after {opening!r}')
    return '\n'.join(lines[starts[0] : ends[0]]).strip('\n')


def _show(root: pathlib.Path, commit: str, path: str) -> list[str]:
    """Return the lines of a page as it stands at a commit."""
    # git is called with the page path as one argument, never through a shell
    shown = subprocess.run(  # noqa: S603
        ['git', 'show', f'{commit}:{path}'],  # noqa: S607
        cwd=root,
        check=True,
        capture_output=True,
        text=True,
    )
    return shown.stdout.split('\n')


def prepare(
    root: pathlib.Path,
    commit: str,
    frozen: str,
    spec: dict[str, Any],
    template: str,
    tree: pathlib.Path,
) -> tuple[str, dict[str, str]]:
    """Return the assets folder and the subject and assignment texts by file name, or refuse."""
    # read the shape of the record from the spec
    for key in ('card', 'pages'):
        if key not in spec:
            raise Refusal(f'the spec has no {key!r}')
    card = str(spec['card'])
    if not card.endswith('/'):
        raise Refusal(f'the card {card!r} must end with a slash')
    record = str(spec.get('record', 'statement_fidelity'))
    assets = f'{card}evidence/assets/{record}/'
    verify = f'{card}evidence/verify/{record}/'
    lean_files = [str(name) for name in spec.get('lean_files', [])]
    # cut the mathematical subject from the pages at the freeze commit
    blocks = ['# Mathematical subject', '', f'Frozen {frozen}.']
    for item in spec['pages']:
        if not isinstance(item, dict) or 'path' not in item or 'cuts' not in item:
            raise Refusal(f'a page entry needs a path and its cuts: {item!r}')
        lines = _show(root, commit, item['path'])
        blocks += ['', f'## {item["path"]}']
        for opening, until in item['cuts']:
            blocks += ['', cut(lines, opening, until)]
    # check the external tree holds every file the reviewer is to read
    for name in ['Challenge.lean', *lean_files]:
        if not (tree / name).is_file():
            raise Refusal(f'the extracted tree has no {name}')
    # fill the template: rule sections read at the freeze commit, then the values
    fields = set(_FIELD.findall(template))
    names = [f'`{name}`' for name in ['Challenge.lean', *lean_files]]
    values = {
        'FROZEN': frozen,
        'CARD': card,
        'ASSETS': assets,
        'VERIFY': verify,
        'LEAN_FILES': (
            names[0] if len(names) == 1 else ', '.join(names[:-1]) + ' and ' + names[-1]
        ),
    }
    for field, (page, marker, until) in _RULES.items():
        if field not in fields:
            continue
        if template.count('{{' + field + '}}') != 1:
            raise Refusal(f'the template holds {field} more than once')
        lines = _show(root, commit, page)
        values[field] = (
            paragraph(lines, marker) if until is None else section(lines, marker, until)
        )
    for key, value in spec.items():
        if key in _STRUCTURE:
            continue
        field = key.upper()
        if field not in fields:
            raise Refusal(f'the template has no field {field} for the spec key {key!r}')
        values[field] = str(value)
    left = sorted(fields - values.keys())
    if left:
        raise Refusal(f'fields left unfilled: {", ".join(left)}')
    assignment = _FIELD.sub(lambda match: values[match.group(1)], template)
    return assets, {
        'mathematical_subject.md': '\n'.join(blocks) + '\n',
        'assignment.md': assignment,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('commit', help='the freeze commit of the pages under review')
    parser.add_argument('frozen', help='the freeze time, UTC (YYYY-MM-DDTHH:MM:SSZ)')
    parser.add_argument('spec', help='the JSON spec of the review')
    parser.add_argument('template', help='the assignment template')
    parser.add_argument('tree', help='the extracted external Lean tree')
    parser.add_argument(
        '--root',
        default='.',
        help='the repository root (default: the current directory)',
    )
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root).resolve()
    tree = pathlib.Path(args.tree).resolve()
    try:
        spec = json.loads(pathlib.Path(args.spec).read_text(encoding='utf-8'))
        template = pathlib.Path(args.template).read_text(encoding='utf-8')
    except (OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 2
    if not isinstance(spec, dict):
        print(f'{args.spec}: the spec must be a JSON object', file=sys.stderr)
        return 2
    try:
        assets, texts = prepare(root, args.commit, args.frozen, spec, template, tree)
    except Refusal as refusal:
        print(f'refused: {refusal}', file=sys.stderr)
        return 1
    except subprocess.CalledProcessError as error:
        print(' '.join(error.stderr.split()) or 'git failed', file=sys.stderr)
        return 2
    except OSError as error:
        print(error, file=sys.stderr)
        return 2
    # write the three files only once every check has passed
    target = root / assets
    target.mkdir(parents=True, exist_ok=True)
    for name, text in texts.items():
        (target / name).write_text(text, encoding='utf-8')
    shutil.copyfile(tree / 'Challenge.lean', target / 'Challenge.lean')
    print(
        f'wrote {assets}: mathematical_subject.md, Challenge.lean, assignment.md'
        f' ({len(texts["assignment.md"].splitlines())} lines)'
    )
    return 0


if __name__ == '__main__':
    sys.exit(main())
