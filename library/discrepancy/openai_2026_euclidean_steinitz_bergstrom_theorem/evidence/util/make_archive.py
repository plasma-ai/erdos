"""Make ../assets/openai_math_formalization.tar.gz from a clone of openai/math.

usage: python3 -I make_archive.py CLONE [OUT]

The archive holds part of the `lean/` folder of the release at the pinned commit, with no prefix:
the import closures, inside that folder, of the four solution modules that ../util/replay.sh
checks (the Euclidean Steinitz–Bergström theorem, the two plane-coloring bounds and the weak
pinned planar distance theorem) and of the module that declares the pinned form of the last, the
four challenge files with their Comparator configurations, the toolchain file and the license. It
also holds the release's lakefile and manifest, which the rebuild does not use, as the record of
the package option and the Mathlib revision that the card's own configuration takes from them.
The closures are read from the modules' `import` lines, through `git cat-file`; nothing of the
clone is checked out, built or run. The entries carry the commit's time, so the same clone gives
the same archive.
"""

from __future__ import annotations

# Git and gzip are declared command-line dependencies; all calls use argument lists.
# ruff: noqa: S603, S607
import re
import subprocess
import sys
from pathlib import Path

# the commit of https://github.com/openai/math that the archive is made from
COMMIT = 'adc7f1241b42e322a6451854ab7e4b4c146bf78a'
# the solution modules of the Comparator configurations below, and the module that declares the
# pinned form of the weak pinned planar distance theorem, which imports its solution module
ROOTS = [
    'OAI.Analysis.Steinitz.Main',
    'OAI.Geometry.PlaneColoring.Five',
    'OAI.Geometry.PlaneColoring.Main',
    'OAI.Geometry.PinnedDistances.Pins',
]
CHALLENGES = ['SteinitzBergstrom', 'EuclideanFiveColor', 'PlaneColoring', 'PinnedDistances']
FILES = ['LICENSE', 'lakefile.lean', 'lake-manifest.json', 'lean-toolchain']
IMPORT = re.compile(r'^(?:public\s+|private\s+)?(?:meta\s+)?import\s+(?:all\s+)?(\S+)')

clone = Path(sys.argv[1])
out = Path(sys.argv[2]) if len(sys.argv) > 2 else (
    Path(__file__).resolve().parent.parent / 'assets' / 'openai_math_formalization.tar.gz'
)


def git(*args: str) -> str:
    return subprocess.run(
        ['git', '-C', str(clone), *args], check=True, capture_output=True, text=True
    ).stdout


tree = set(git('ls-tree', '-r', '-z', '--name-only', f'{COMMIT}:lean').split('\0'))
reader = subprocess.Popen(
    ['git', '-C', str(clone), 'cat-file', '--batch'],
    stdin=subprocess.PIPE,
    stdout=subprocess.PIPE,
)


def read(path: str) -> str:
    """The text of `lean/<path>` at the commit."""
    reader.stdin.write(f'{COMMIT}:lean/{path}\n'.encode())
    reader.stdin.flush()
    size = int(reader.stdout.readline().split()[2])
    text = reader.stdout.read(size).decode()
    reader.stdout.read(1)
    return text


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


paths = set(FILES)
for name in CHALLENGES:
    paths.update((f'ComparatorChallenges/{name}.lean', f'ComparatorChallenges/{name}.json'))
todo = list(ROOTS)
seen = set()
while todo:
    module = todo.pop()
    path = module.replace('.', '/') + '.lean'
    # a module outside the folder, such as Mathlib, is fetched by the manifest, not held
    if module in seen or path not in tree:
        continue
    seen.add(module)
    paths.add(path)
    todo.extend(imports(read(path)))
missing = sorted(paths - tree)
if missing:
    raise SystemExit(f'not in lean/ at {COMMIT}: {missing}')

when = git('log', '-1', '--format=%cI', COMMIT).strip()
archive = subprocess.Popen(
    ['git', '-C', str(clone), 'archive', '--format=tar', f'--mtime={when}', f'{COMMIT}:lean', '--',
     *sorted(paths)],
    stdout=subprocess.PIPE,
)
with out.open('wb') as file:
    subprocess.run(['gzip', '-n'], stdin=archive.stdout, stdout=file, check=True)
if archive.wait() != 0:
    raise SystemExit('git archive failed')
lean = [path for path in paths if path.endswith('.lean')]
print(f'{out.name}: {len(paths)} files, {len(lean)} Lean files, {len(seen)} modules of OAI')
