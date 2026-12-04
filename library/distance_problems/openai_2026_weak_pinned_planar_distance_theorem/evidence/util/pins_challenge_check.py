"""Show that ../assets/comparator/PinsChallenge.lean is the release's text.

usage: python3 -I pins_challenge_check.py CLONE

CLONE is a clone of https://github.com/openai/math. The program reads three files of its `lean/`
folder at the pinned commit with `git show` and compares, with the card's challenge:

- the release's challenge `ComparatorChallenges/PinnedDistances.lean` up to its theorem, line for
  line, and its closing lines after the theorem;
- each definition of the card's challenge with the definition of the same name in the release's
  challenge or, for the four that it does not contain, in `OAI/Geometry/PinnedDistances/Model.lean`,
  character for character apart from surrounding whitespace;
- each theorem statement, up to `:=`, with the statement of the same name in
  `OAI/Geometry/PinnedDistances/Pins.lean`, and its proof with `sorry`.

It prints each compared item with `same` or the difference, then `RESULT: PASS` or `RESULT: FAIL`,
and exits non-zero on a failure. Nothing of the clone is built or run.
"""

from __future__ import annotations

# Git is a declared command-line dependency; all calls use argument lists.
# ruff: noqa: S603, S607
import re
import subprocess
import sys
from pathlib import Path

# the commit of https://github.com/openai/math whose files the challenge is made from
COMMIT = 'adc7f1241b42e322a6451854ab7e4b4c146bf78a'
RELEASE_CHALLENGE = 'ComparatorChallenges/PinnedDistances.lean'
MODEL = 'OAI/Geometry/PinnedDistances/Model.lean'
PINS = 'OAI/Geometry/PinnedDistances/Pins.lean'
THEOREMS = ['pins', 'exists_pin_eventually']
CHALLENGE = Path(__file__).resolve().parent.parent / 'assets' / 'comparator' / 'PinsChallenge.lean'
DECLARATION = re.compile(r'^(def|abbrev|theorem) (\S+)')

clone = sys.argv[1]
failures = 0


def release(path: str) -> list[str]:
    """The lines of `lean/<path>` at the commit."""
    return subprocess.run(
        ['git', '-C', clone, 'show', f'{COMMIT}:lean/{path}'],
        check=True, capture_output=True, text=True,
    ).stdout.splitlines()


def blocks(lines: list[str]) -> dict[str, tuple[str, int, int, str]]:
    """Each declaration by name: its keyword, first and last line (from 1) and text.

    A declaration runs from its keyword at the start of a line to the line before the next blank
    line or the next line that starts at the left margin.
    """
    found = {}
    for start, line in enumerate(lines):
        match = DECLARATION.match(line)
        if match is None:
            continue
        end = start + 1
        while end < len(lines) and lines[end].strip() and lines[end][0].isspace():
            end += 1
        text = '\n'.join(part.rstrip() for part in lines[start:end]).strip()
        found[match.group(2)] = (match.group(1), start + 1, end, text)
    return found


def report(item: str, ok: bool, detail: str) -> None:
    global failures
    print(f'{item}: {"same" if ok else "DIFFERENT"} {detail}')
    if not ok:
        failures += 1


card = CHALLENGE.read_text().splitlines()
release_challenge = release(RELEASE_CHALLENGE)
sources = {RELEASE_CHALLENGE: blocks(release_challenge), MODEL: blocks(release(MODEL))}
pins = blocks(release(PINS))
ours = blocks(card)

# the release's challenge before its theorem, and after it, as contiguous runs of the card's lines
theorem_line = next(i for i, line in enumerate(release_challenge) if line.startswith('theorem '))
after_theorem = theorem_line
while release_challenge[after_theorem].strip():
    after_theorem += 1
head = release_challenge[:theorem_line]
tail = release_challenge[after_theorem:]
start = card.index(head[0])
report(
    f'{RELEASE_CHALLENGE} lines 1-{theorem_line}', card[start:start + len(head)] == head,
    f'as the card\'s lines {start + 1}-{start + len(head)}',
)
report(
    f'{RELEASE_CHALLENGE} lines {after_theorem + 1}-{len(release_challenge)}',
    card[-len(tail):] == tail, 'as the card\'s last lines',
)

for name, (kind, first, last, text) in ours.items():
    if kind == 'theorem':
        continue
    origin = next((path for path, found in sources.items() if name in found), None)
    if origin is None:
        report(f'{kind} {name} (card lines {first}-{last})', False, 'is in no release file read')
        continue
    _, their_first, their_last, theirs = sources[origin][name]
    report(
        f'{kind} {name} (card lines {first}-{last})', text == theirs,
        f'as {origin} lines {their_first}-{their_last}'
        + ('' if text == theirs else f'\n  card:    {text!r}\n  release: {theirs!r}'),
    )

stated = sorted(name for name, (kind, *_) in ours.items() if kind == 'theorem')
report('theorems of the card', stated == sorted(THEOREMS), f'{stated}, expected {sorted(THEOREMS)}')
for name in THEOREMS:
    if name not in ours or name not in pins:
        report(f'theorem {name}', False, 'is missing from the card or from the release')
        continue
    _, first, last, text = ours[name]
    _, their_first, their_last, theirs = pins[name]
    statement, _, proof = text.partition(':=')
    their_statement = theirs.partition(':=')[0]
    report(
        f'theorem {name} up to := (card lines {first}-{last})',
        statement.strip() == their_statement.strip(),
        f'as {PINS} lines {their_first}-{their_first + their_statement.count(chr(10))}'
        + ('' if statement.strip() == their_statement.strip()
           else f'\n  card:    {statement.strip()!r}\n  release: {their_statement.strip()!r}'),
    )
    report(f'theorem {name} proof', proof.split() == ['by', 'sorry'], f'{proof.strip()!r}')

print(f'RESULT: {"PASS" if failures == 0 else "FAIL"} ({failures} differences)')
sys.exit(1 if failures else 0)
