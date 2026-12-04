"""Compare every file of ../assets/openai_math_formalization.tar.gz with the release.

usage: python3 -I held_files_check.py CLONE

CLONE is a clone of https://github.com/openai/math. For every file in the held archive, the
program compares its bytes with `git show <commit>:lean/<path>` in the clone, at the commit the
archive was made from, and prints how many files it compared and every one that differs or that
the release does not have. Its last line is `RESULT: PASS` or `RESULT: FAIL`, and it exits non-zero
on a failure. Nothing of the clone is built or run.
"""

from __future__ import annotations

# Git is a declared command-line dependency; all calls use argument lists.
# ruff: noqa: S603, S607
import subprocess
import sys
import tarfile
from pathlib import Path

# the commit of https://github.com/openai/math that the archive was made from
COMMIT = 'adc7f1241b42e322a6451854ab7e4b4c146bf78a'
ARCHIVE = Path(__file__).resolve().parent.parent / 'assets' / 'openai_math_formalization.tar.gz'

clone = sys.argv[1]
compared = 0
failures = []
with tarfile.open(ARCHIVE) as archive:
    for member in archive.getmembers():
        if member.isdir():
            continue
        compared += 1
        if not member.isfile():
            failures.append(f'{member.name}: not a regular file in the archive')
            continue
        held = archive.extractfile(member).read()
        release = subprocess.run(
            ['git', '-C', clone, 'show', f'{COMMIT}:lean/{member.name}'], capture_output=True
        )
        if release.returncode != 0:
            failures.append(f'{member.name}: not in lean/ at {COMMIT}')
        elif release.stdout != held:
            failures.append(f'{member.name}: differs ({len(held)} bytes held, '
                            f'{len(release.stdout)} in the release)')

for failure in failures:
    print(failure)
print(f'compared {compared} files of {ARCHIVE.name} with lean/ at {COMMIT}: '
      f'{compared - len(failures)} identical byte for byte, {len(failures)} not')
print(f'RESULT: {"PASS" if not failures else "FAIL"}')
sys.exit(1 if failures else 0)
