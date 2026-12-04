"""Show how the challenge differs from the Formal Conjectures statement file.

The challenge that Comparator and the kernel replay compare the development
against, ``../assets/comparator/Challenge.lean``, was made from Formal
Conjectures' ``FormalConjectures/ErdosProblems/561.lean`` at the commit the
development pins. A verbatim copy of that file is held beside the challenge as
``FormalConjectures_561.lean``. This program prints every line on which the two
files differ and says what kind of line each is:

- ``header``: a line of the comment block that opens the file, where the
  challenge says what it changed;
- ``import``: an import line;
- ``attribute``: the line of Formal Conjectures' own ``category`` and ``AMS``
  attributes, which the module the challenge does not import defines.

Any other differing line is printed as ``STATEMENT`` and the program exits 1:
the namespace, the notation, the docstrings and the theorem must be the same
text in both files.

Usage, from anywhere:

    python challenge_diff.py [<upstream file> [<challenge file>]]

With no argument it reads the two held files. Give the upstream file's path in
an extracted and fetched tree, such as
``.lake/packages/formal_conjectures/FormalConjectures/ErdosProblems/561.lean``,
to compare the challenge with the file Lake fetched, and both paths to compare
any two copies. Exit 0 when every differing line is of an expected kind.
"""

from __future__ import annotations

import difflib
import pathlib
import sys

__all__ = ['classify', 'main']

HERE = pathlib.Path(__file__).resolve().parent
COMPARATOR = HERE.parent / 'assets' / 'comparator'


def classify(line: str, in_header: bool) -> str:
    """Return the kind of a differing line."""
    stripped = line.strip()
    if in_header:
        return 'header'
    if stripped.startswith(('import ', 'public import ')):
        return 'import'
    if stripped.startswith('@[category '):
        return 'attribute'
    return 'STATEMENT'


def header_length(lines: list[str]) -> int:
    """Return the number of lines of the comment block that opens a file."""
    for index, line in enumerate(lines):
        if line.strip() == '-/':
            return index + 1
    return 0


def main(argv: list[str]) -> int:
    """Print the differing lines of the two files and their kinds."""
    upstream_path = pathlib.Path(argv[1]) if len(argv) > 1 else COMPARATOR / 'FormalConjectures_561.lean'
    challenge_path = pathlib.Path(argv[2]) if len(argv) > 2 else COMPARATOR / 'Challenge.lean'
    upstream = upstream_path.read_text(encoding='utf-8').splitlines()
    challenge = challenge_path.read_text(encoding='utf-8').splitlines()
    ends = {'-': header_length(upstream), '+': header_length(challenge)}
    counts: dict[str, int] = {}
    matcher = difflib.SequenceMatcher(a=upstream, b=challenge, autojunk=False)
    for tag, low_a, high_a, low_b, high_b in matcher.get_opcodes():
        if tag == 'equal':
            continue
        removed = [('-', index, upstream[index]) for index in range(low_a, high_a)]
        added = [('+', index, challenge[index]) for index in range(low_b, high_b)]
        for sign, index, line in removed + added:
            kind = 'blank' if not line.strip() else classify(line, index < ends[sign])
            counts[kind] = counts.get(kind, 0) + 1
            print(f'{sign} {index + 1:>3} {kind:<9} {line}')
    same = sum(high_a - low_a for tag, low_a, high_a, _, _ in matcher.get_opcodes() if tag == 'equal')
    summary = ', '.join(f'{count} {kind}' for kind, count in sorted(counts.items()))
    print(f'upstream {len(upstream)} lines, challenge {len(challenge)} lines, {same} lines the same')
    print(f'differing lines: {summary}')
    if counts.get('STATEMENT'):
        print('RESULT: FAIL (a line outside the header, the imports and the attribute differs)')
        return 1
    print('RESULT: PASS (only the header comment, the imports and the attribute line differ)')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
