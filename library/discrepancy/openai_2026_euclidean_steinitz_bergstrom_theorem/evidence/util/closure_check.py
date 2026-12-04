"""Show that the import closures of the checked modules stay inside the held files and Mathlib.

usage: python3 -I closure_check.py

The program reads ../assets/openai_math_formalization.tar.gz and the challenge of the weak pinned
planar distance theorem's card, PinsChallenge.lean, which the rebuild adds to the tree. It takes
the challenge and solution modules from the Comparator configurations: the release's four in the
archive's ComparatorChallenges/ and that card's PinsChallenge.json. For each module it follows the
`import` lines of the header, prints the size of its import closure among the held files, and
confirms that every import is either a module whose file is held or a module of Mathlib, which
the card's manifest fetches at the release's revision. Mathlib is the only library outside the held
files that any of them imports: every import line of the held files that names no held module is
`import Mathlib`, and none names Lean's own libraries (Init, Std, Lean, Lake) or another package, so
no other prefix is accepted. Its last line is `RESULT: PASS` or `RESULT: FAIL`, and it exits
non-zero on a failure. Nothing is built or run.
"""

from __future__ import annotations

import json
import re
import sys
import tarfile
from pathlib import Path

ACCEPTED = 'Mathlib'
UTIL = Path(__file__).resolve().parent
ARCHIVE = UTIL.parent / 'assets' / 'openai_math_formalization.tar.gz'
PINS_CARD = (
    UTIL.parents[3] / 'distance_problems' / 'openai_2026_weak_pinned_planar_distance_theorem'
    / 'evidence' / 'assets' / 'comparator'
)
IMPORT = re.compile(r'^(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)')


def imports(text: str) -> list[str]:
    """The modules that the header's `import` lines name; the header ends at its first command."""
    names = []
    depth = 0
    for raw in text.splitlines():
        line = raw.strip()
        if depth:
            depth += line.count('/-') - line.count('-/')
            continue
        if line.startswith('/-'):
            depth = line.count('/-') - line.count('-/')
            continue
        if not line or line.startswith('--') or line in ('module', 'prelude'):
            continue
        match = IMPORT.match(line)
        if match is None:
            break
        names.append(match.group(1).replace('«', '').replace('»', ''))
    return names


held = {}
configurations = []
with tarfile.open(ARCHIVE) as archive:
    for member in archive.getmembers():
        if not member.isfile():
            continue
        text = archive.extractfile(member).read().decode()
        if member.name.endswith('.lean') and member.name != 'lakefile.lean':
            held[member.name[:-len('.lean')].replace('/', '.')] = (member.name, text)
        elif member.name.startswith('ComparatorChallenges/') and member.name.endswith('.json'):
            configurations.append((member.name, json.loads(text)))
held['PinsChallenge'] = ('PinsChallenge.lean', (PINS_CARD / 'PinsChallenge.lean').read_text())
configurations.append(
    ('PinsChallenge.json', json.loads((PINS_CARD / 'PinsChallenge.json').read_text()))
)

failures = 0
for name, configuration in sorted(configurations):
    for role in ('challenge_module', 'solution_module'):
        root = configuration[role]
        if root not in held:
            failures += 1
            print(f'FAIL {name} {role} {root}: its file is not held')
            continue
        seen = set()
        outside = set()
        todo = [root]
        while todo:
            module = todo.pop()
            if module in seen or module in outside:
                continue
            if module in held:
                seen.add(module)
                todo.extend(imports(held[module][1]))
            elif module == ACCEPTED or module.startswith(ACCEPTED + '.'):
                outside.add(module)
            else:
                outside.add(module)
                failures += 1
                print(f'FAIL {root}: imports {module}, which is neither held nor Mathlib')
        lines = sum(held[module][1].count('\n') for module in seen)
        print(f'{name} {role} {root}: {len(seen)} held files, {lines} lines; '
              f'outside them: {", ".join(sorted(outside)) or "nothing"}')

print(f'RESULT: {"PASS" if failures == 0 else "FAIL"} ({failures} imports outside the held files '
      f'and {ACCEPTED})')
sys.exit(1 if failures else 0)
