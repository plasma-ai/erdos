"""Fill the fields of a review template and write the result.

The templates under ``scripts/review/templates/`` mark each field the user
fills as ``{{NAME}}``. This script replaces each field named on the command
line by its value, in one pass, and writes the result. It refuses, and writes
nothing, when a name is not a field of the template or when a field is left
unfilled, so a filled task never reaches a reviewer or a grader with a hole in
it. The reviewer's operating instructions and the grader's task name paths on
one machine and the freeze commit, so they are written outside the repository;
only the assignment is filed (``docs/workflow.md`` "Running a graded review").

Usage:

    python scripts/review/fill_template.py <template> <output> NAME=value ...

Exit 0 when the output is written, 1 on a refusal, 2 on a usage error (an
argument that is not ``NAME=value`` or a template that cannot be read).
"""

from __future__ import annotations

import argparse
import pathlib
import re
import sys

__all__ = ['fill']

_FIELD = re.compile(r'\{\{([A-Z_]+)\}\}')


def fill(template: str, values: dict[str, str]) -> str:
    """Return the template with every field filled, or raise ``ValueError`` naming what is wrong."""
    fields = set(_FIELD.findall(template))
    unknown = sorted(values.keys() - fields)
    if unknown:
        raise ValueError(f'the template has no field {", ".join(unknown)}')
    left = sorted(fields - values.keys())
    if left:
        raise ValueError(f'fields left unfilled: {", ".join(left)}')
    return _FIELD.sub(lambda match: values[match.group(1)], template)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split('\n\n')[0])
    parser.add_argument('template', help='the template to fill')
    parser.add_argument('output', help='the file to write')
    parser.add_argument(
        'pairs', nargs='*', metavar='NAME=value', help='a field and its value'
    )
    args = parser.parse_args(argv)
    values = {}
    for pair in args.pairs:
        name, equals, value = pair.partition('=')
        if not equals or not re.fullmatch(r'[A-Z_]+', name):
            print(f'{pair!r} is not NAME=value', file=sys.stderr)
            return 2
        values[name] = value
    try:
        template = pathlib.Path(args.template).read_text(encoding='utf-8')
    except OSError as error:
        print(error, file=sys.stderr)
        return 2
    try:
        text = fill(template, values)
    except ValueError as refusal:
        print(f'refused: {refusal}', file=sys.stderr)
        return 1
    pathlib.Path(args.output).write_text(text, encoding='utf-8')
    print(f'wrote {args.output}: {len(text.splitlines())} lines')
    return 0


if __name__ == '__main__':
    sys.exit(main())
