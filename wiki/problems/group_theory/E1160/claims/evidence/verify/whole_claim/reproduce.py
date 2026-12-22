"""Run the three independent checks of Heugh v5.

Run nice -n 19 python3 -IB reproduce.py for the complete calculation.
To compare its numerical inputs with the original archives, append paths
to v1.7.0.tar.gz and Erdos-1160-v5-supplement.zip in that order.

Only the Python standard library is needed. The archives supply data, never
executable code. See the review index for sources, scope and expected results.
"""

import argparse
import re
import subprocess
import sys
import tarfile
import tempfile
import zipfile
from pathlib import Path


def prepare_inputs(directory: Path, smallgrp: Path, supplement: Path) -> None:
    """Restore the list, rank and comparison files read by the reviewer."""
    with tarfile.open(smallgrp, 'r:gz') as archive:
        for member in archive:
            name = member.name.removeprefix('smallgrp-1.7.0/')
            if re.fullmatch(r'small[25]/(?:col|sml)[0-9]+\.z', name):
                base = directory
            elif name in ('small2/sml864.a', 'small2/sml864.b', 'small7/smlgp7.g'):
                base = directory / 'extra'
            else:
                continue
            if not member.isreg():
                raise ValueError(f'Expected a regular file for {name}')
            path = base / 'catalogue' / 'smallgrp' / f'{name}.txt'
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open('xb') as output:
                output.write(archive.extractfile(member).read())
    if not (directory / 'catalogue').is_dir():
        raise ValueError('No SmallGrp lists found')

    with zipfile.ZipFile(supplement) as archive:
        lines = archive.read('arithmetic-replay.txt').splitlines(keepends=True)
    path = directory / 'supplement' / 'arithmetic-replay.txt'
    path.parent.mkdir()
    path.write_bytes(b''.join(line for line in lines if b'passed' not in line.lower()))


def main() -> None:
    """Run all legs in isolated interpreters with assertions enabled."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('smallgrp', type=Path, nargs='?')
    parser.add_argument('supplement', type=Path, nargs='?')
    args = parser.parse_args()
    if args.smallgrp and not args.supplement:
        parser.error('Supply both archives or neither')
    checks = Path(__file__).resolve().parent
    with tempfile.TemporaryDirectory() as directory:
        if args.smallgrp:
            prepare_inputs(Path(directory), args.smallgrp, args.supplement)
        for command in (
            [checks / 'inventory.py'],
            [checks / 'bounds.py'],
            [checks / 'cofactors.py', 'early', 'bridge', '5', '7', '11', '13', '9', '15'],
        ):
            subprocess.run([sys.executable, '-IB', *command], cwd=directory, check=True)


if __name__ == '__main__':
    main()
