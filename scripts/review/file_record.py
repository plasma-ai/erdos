"""Give a filed review and its grade their page metadata.

A graded review is filed under its owner's ``evidence/verify/<record>/`` as the
reviewer's ``review.md`` and the grader's ``grade.md``, first committed as they
were returned (``docs/workflow.md`` "Running a graded review"). Each then takes
the wiki's page metadata: this script puts before each file's first heading a
frontmatter block with the page's ``name`` (its path under its wiki root,
``wiki/`` or ``library/``, without ``.md``), its ``title`` (the heading's text)
and its ``desc``, read from a file, and puts the wiki separator after the
heading. Nothing else in either file changes, and the record's index page lists
these additions; ``wiki update`` then stamps the pages and links them.

Each desc file holds the description as plain text, on one line or several;
the script indents it under ``desc: |``. A file that does not open with one
``# `` heading followed by a blank line, or that already opens with
frontmatter, is refused, and then neither file is written.

Usage, from the repository root:

    python scripts/review/file_record.py <record folder> <review desc file> <grade desc file>

Exit 0 when both files are written, 1 on a refusal, 2 on a usage error (a
record folder outside ``wiki/`` and ``library/``, or a file that cannot be
read).
"""

from __future__ import annotations

import argparse
import json
import pathlib
import sys

__all__ = ['header']

# the wiki roots a record can sit under
_ROOTS = ('wiki', 'library')


def header(text: str, name: str, desc: str) -> str:
    """Return a returned record with its page metadata and separator, or raise ``ValueError``."""
    if text.startswith('---'):
        raise ValueError('it already opens with frontmatter')
    heading, _, rest = text.partition('\n')
    if not heading.startswith('# ') or not rest.startswith('\n'):
        raise ValueError('it does not open with one heading and a blank line')
    lines = desc.strip('\n').split('\n')
    if not desc.strip():
        raise ValueError('its description is empty')
    front = '\n'.join(
        [
            '---',
            f'name: {name}',
            f'title: {json.dumps(heading[2:].strip(), ensure_ascii=False)}',
            'desc: |',
            *(f'  {line.rstrip()}'.rstrip() for line in lines),
            '---',
        ]
    )
    return f'{front}\n\n{heading}\n\n***\n{rest}'


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('record', help='the record folder, evidence/verify/<record>/')
    parser.add_argument('review_desc', help="a file holding the report's description")
    parser.add_argument('grade_desc', help="a file holding the grade's description")
    parser.add_argument(
        '--root',
        default='.',
        help='the repository root (default: the current directory)',
    )
    args = parser.parse_args(argv)
    root = pathlib.Path(args.root).resolve()
    folder = pathlib.Path(args.record)
    parts = folder.parts
    if len(parts) < 2 or parts[0] not in _ROOTS:
        print(
            f'{folder}: a record folder lies under wiki/ or library/', file=sys.stderr
        )
        return 2
    texts = {}
    try:
        for stem, desc_file in (
            ('review', args.review_desc),
            ('grade', args.grade_desc),
        ):
            path = root / folder / f'{stem}.md'
            name = '/'.join([*parts[1:], stem])
            desc = pathlib.Path(desc_file).read_text(encoding='utf-8')
            texts[path] = (path.read_text(encoding='utf-8'), name, desc)
    except OSError as error:
        print(error, file=sys.stderr)
        return 2
    # build both files before writing either, so a refusal leaves both as they were
    written = {}
    for path, (text, name, desc) in texts.items():
        try:
            written[path] = header(text, name, desc)
        except ValueError as refusal:
            print(f'refused: {path.relative_to(root)}: {refusal}', file=sys.stderr)
            return 1
    for path, text in written.items():
        path.write_text(text, encoding='utf-8')
    print(f'filed {folder}: review.md and grade.md')
    return 0


if __name__ == '__main__':
    sys.exit(main())
