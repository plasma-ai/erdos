"""Check the Problem 18 archive, the comparison inputs and the separate kernel replay records."""

from __future__ import annotations

import json
import os
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

AXIOMS = ['propext', 'Quot.sound', 'Classical.choice']
LEAN = '611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9'
COMPARISON = Path(__file__).resolve().parents[1] / 'assets/comparator'
LICENSES = ('LICENSE',)
EXTRA = b'\n[[lean_lib]]\nname = "Challenge"\n'
ADDITIONS = ('Challenge.lean', 'comparator.json')


def entries(folder: Path, project: Path, built: bool):
    """Enumerate every input except the build output created by Comparator."""
    for path in folder.iterdir():
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            if path == project / '.lake':
                if not built and any(p.name == 'build' for p in path.iterdir()):
                    raise SystemExit('Existing project build before comparison')
                continue
            yield from entries(path, project, built)
        elif not stat.S_ISREG(mode):
            raise SystemExit(f'Unexpected source file type: {path}')
        yield path, mode


def validate_source(
    src: Path, archive: Path, commit: str, added: bool, built: bool
) -> None:
    """Match archive contents, executable bits and scratch additions to the held files."""
    project = src / 'erdos18_lean'
    files = dict(entries(src, project, built))
    with tarfile.open(archive) as tree:
        if tree.pax_headers.get('comment') != commit:
            raise SystemExit('Archive does not name the pinned commit')
        for item in tree:
            member = Path(item.name)
            if (
                member.as_posix() != item.name
                or member.is_absolute()
                or set(member.parts) & {'..', '.git', '.lake'}
                or (member.parts[0] != 'erdos18_lean' and item.name not in LICENSES)
            ):
                raise SystemExit(f'Invalid archive path: {item.name}')
            path = src / member
            mode = files.pop(path, 0)
            if item.isdir() and stat.S_ISDIR(mode):
                continue
            if not item.isfile() or not stat.S_ISREG(mode):
                raise SystemExit(f'Missing or wrong source file type: {item.name}')
            if (mode ^ item.mode) & stat.S_IXUSR:
                raise SystemExit(
                    f'Executable bit differs from the archive: {item.name}'
                )
            expected = tree.extractfile(item).read()
            if added and item.name == 'erdos18_lean/lakefile.toml':
                expected += EXTRA
            if path.read_bytes() != expected:
                raise SystemExit(f'Source differs from the archive: {item.name}')
    for name in LICENSES:
        if (COMPARISON / name).read_bytes() != (src / name).read_bytes():
            raise SystemExit(f'License differs from the archive: {name}')
    if added:
        for name in ADDITIONS:
            path = project / name
            expected = (COMPARISON / name).read_bytes()
            if not stat.S_ISREG(files.pop(path, 0)) or path.read_bytes() != expected:
                raise SystemExit(f'Comparison input differs: {name}')
    if files:
        raise SystemExit(f'Unexpected source path: {next(iter(files))}')
    if built:
        for name in ['Challenge', 'Erdos18.PrimeFieldMain', 'Erdos18.MainTheorem']:
            path = (
                project / '.lake/build/lib/lean' / (name.replace('.', '/') + '.olean')
            )
            if not path.is_file() or path.is_symlink():
                raise SystemExit(f'Missing or invalid compiled module: {name}')


def git(path: Path, *args: str) -> str:
    """Read a local checkout without updating its index."""
    cmd = ['git', '--no-optional-locks', '-C', str(path), *args]
    # The caller supplies fixed read-only Git commands and local paths as separate arguments.
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)  # noqa: S603
    if result.returncode:
        raise RuntimeError(
            f'{cmd} failed (exit {result.returncode}): {result.stderr!r}'
        )
    return result.stdout.strip()


def validate_packages(project: Path) -> None:
    """Check the package set, origins, revisions and tracked files against the manifest."""
    packages = json.loads((project / 'lake-manifest.json').read_bytes())['packages']
    root = project / '.lake/packages'
    names = {p['name'] for p in packages}
    actual = {p.name for p in root.iterdir()} if root.exists() else set()
    if (
        root.is_symlink()
        or len(names) != 9
        or len(names) != len(packages)
        or names != actual
    ):
        raise SystemExit(f'Wrong package set for {project}: {actual}')
    for package in packages:
        name = package['name']
        path = root / name
        if path.is_symlink() or not (path / '.git').is_dir():
            raise SystemExit(f'Unexpected package directory: {path}')
        rev = git(path, 'rev-parse', 'HEAD')
        url = git(path, 'remote', 'get-url', 'origin')
        if rev != package['rev'] or url.removesuffix('.git') != package[
            'url'
        ].removesuffix('.git'):
            raise SystemExit(f'Unexpected dependency: {name} {rev} {url}')
        if git(path, 'status', '--porcelain', '--untracked-files=no'):
            raise SystemExit(f'Modified dependency: {name}')
        print(name, rev)


def validate_comparator(text: str, solution: str, targets: list[str]) -> list[int]:
    """Require both fresh builds and both exports for the configured targets."""
    lines = text.splitlines()
    markers = [
        'Resolving dependencies',
        'Building Challenge',
        'Building ' + solution,
        'Running Lean default kernel on solution',
        'Lean default kernel accepts the solution',
        'Your solution is okay!',
    ]
    for module in ('Challenge', solution):
        exports = [
            line
            for line in lines
            if line.startswith('Exporting ') and line.endswith(' from ' + module)
        ]
        if len(exports) != 1:
            raise SystemExit(f'Expected one export from {module}')
        exported = (
            exports[0].removeprefix('Exporting #[').split('] from ')[0].split(', ')
        )
        if exported[:4] != ['Quot', 'Quot.mk', 'Quot.lift', 'Quot.ind'] or exported[
            4 : 7 + len(targets)
        ] != [*targets, *AXIOMS]:
            raise SystemExit(f'Unexpected targets or axioms in export from {module}')
        if len(exported) != len(set(exported)):
            raise SystemExit(f'Duplicate export from {module}')
        markers.insert(markers.index('Building ' + module) + 1, exports[0])
    prefixes = (
        'Resolving dependencies',
        'Building ',
        'Exporting ',
        'Running ',
        'Lean default kernel ',
        'Your solution ',
    )
    if [line for line in lines if line.startswith(prefixes)] != markers:
        raise SystemExit('Missing, duplicate or out-of-order Comparator records')
    jobs = re.findall(
        r'^Build completed successfully \((\d+) jobs?\)\.$', text, re.MULTILINE
    )
    if len(jobs) != 2 or min(map(int, jobs)) < 1:
        raise SystemExit('Missing Comparator build counts')
    for module in ('Challenge', solution):
        start = lines.index('Building ' + module)
        end = lines.index(markers[markers.index('Building ' + module) + 1])
        if (
            sum(
                line.startswith('Build completed successfully')
                for line in lines[start:end]
            )
            != 1
        ):
            raise SystemExit(f'Expected a single successful build of {module}')
    return list(map(int, jobs))


def validate_replay(text: str, target: str) -> dict:
    """Require a complete empty-environment replay for exactly this target."""
    lines = text.splitlines()

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f'Invalid replay record for {prefix!r}: {matches}')
        return match

    name = re.escape(target)
    record('lean_version:', rf'lean_version: 4\.36\.0 \({LEAN}\)')
    record(
        'imported ',
        r'imported Erdos18\.PrimeFieldMain with [1-9]\d* constants in \d+ ms',
    )
    proof = record('closure of ', rf'closure of {name}: ([1-9]\d*) constants .*')
    record(
        'unsafe or partial constants',
        r'unsafe or partial constants in closure \(not replayed by Environment.replay\): \[\]',
    )
    names = record('axioms in closure:', r'axioms in closure: #\[(.*)\]').group(1)
    if sorted(names.split(', ')) != sorted(AXIOMS):
        raise SystemExit(f'Unexpected axioms in closure: {names}')
    replay = record(
        'kernel replay into',
        r'kernel replay into an empty environment: OK in (\d+) ms',
    )
    record('challenge ', rf'challenge {name} type == solution {name} type: true')
    statement = record(
        'statement closure:',
        r'statement closure: ([1-9]\d*) constants, '
        r'identical in challenge and solution: true #\[\]',
    )
    record('RESULT:', 'RESULT: PASS')
    if int(statement.group(1)) > int(proof.group(1)):
        raise SystemExit('Statement closure is larger than proof closure')
    if lines[-1] != 'RESULT: PASS':
        raise SystemExit(f'Unexpected trailing replay output for {target}')
    return {
        'target': target,
        'proof': int(proof.group(1)),
        'statement': int(statement.group(1)),
        'ms': int(replay.group(1)),
    }


def validate_prints(text: str, targets: list[str]) -> None:
    """Check the axiom prints independently."""
    matches = re.findall(
        r"^'([^']+)' depends on axioms: \[([^\]]*)\]$", text, re.MULTILINE
    )
    if [
        name for name, _ in matches
    ] != targets or 'does not depend on any axioms' in text:
        raise SystemExit('Missing, duplicate or unexpected axiom report')
    for target, names in matches:
        if sorted(re.split(r',\s+', names)) != sorted(AXIOMS):
            raise SystemExit(f'Unexpected printed axioms for {target}: {names}')
    if text.count('depends on axioms:') != len(targets):
        raise SystemExit('Unexpected additional axiom output')


def main() -> None:
    """Check the records available after each step and stop on the first difference."""
    if sys.argv[1] == 'replay':
        target = sys.argv[3]
        validate_replay((Path(sys.argv[2]) / f'{target}.log').read_text(), target)
        return
    phase, directory, path, commit, solution, *targets = sys.argv[1:]
    work = Path(directory)
    src = work / 'src'
    project = src / 'erdos18_lean'
    built = phase in ('comparator', 'after')
    validate_source(src, Path(path), commit, built, built)
    config = json.loads((COMPARISON / 'comparator.json').read_bytes())
    expected = {
        'challenge_module': 'Challenge',
        'solution_module': solution,
        'theorem_names': targets,
        'definition_names': [],
        'permitted_axioms': AXIOMS,
    }
    if len(set(targets)) != 2 or len(targets) != 2 or config != expected:
        raise SystemExit('Unexpected Comparator configuration')
    challenge = (COMPARISON / 'Challenge.lean').read_text()
    if re.findall(r'^import (.*)$', challenge, re.MULTILINE) != [
        'Mathlib.Analysis.SpecialFunctions.Log.Basic',
        'Mathlib.Data.Nat.Factorial.Basic',
        'Mathlib.Algebra.BigOperators.Group.Finset.Basic',
    ] or challenge.count('  sorry\n') != len(targets):
        raise SystemExit('Unexpected challenge imports or placeholders')
    if phase == 'source':
        if (project / '.lake').exists():
            raise SystemExit('Preexisting Lake files in archive')
        return
    if phase in ('fetched', 'prepare', 'after'):
        validate_packages(project)
    if phase == 'fetched':
        return
    if phase == 'prepare':
        print(
            'uid',
            os.getuid(),
            'nice',
            os.nice(0),
            'threads',
            os.getenv('LEAN_NUM_THREADS'),
        )
        if os.getuid() == 0 or os.nice(0) < 19 or os.getenv('LEAN_NUM_THREADS') != '4':
            raise SystemExit('Unexpected checker environment')
        if os.environ['PATH'].split(':')[0] != os.environ['LEAN_SYSROOT'] + '/bin':
            raise SystemExit('Expected the direct Lean toolchain first')
        print(f'Verified the tree at {commit} before adding the comparison inputs')
        for name in ADDITIONS:
            with (project / name).open('xb') as out:
                out.write((COMPARISON / name).read_bytes())
        with (project / 'lakefile.toml').open('ab') as out:
            out.write(EXTRA)
        validate_source(src, Path(path), commit, True, False)
        return
    validate_comparator((work / 'comparator.log').read_text(), solution, targets)
    if phase == 'comparator':
        return
    if phase != 'after':
        raise SystemExit('Unexpected validation phase')
    for target in targets:
        validate_replay((work / f'{target}.log').read_text(), target)
    validate_prints((work / 'axioms.log').read_text(), targets)
    print('Rechecked source, comparison files, nine dependencies and both replays')


if __name__ == '__main__':
    main()
