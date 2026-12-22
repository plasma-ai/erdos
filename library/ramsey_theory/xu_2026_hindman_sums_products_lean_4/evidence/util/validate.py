"""Check the source, scratch additions, package revisions, and replay records."""

from __future__ import annotations

import json
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

AXIOMS = ['propext', 'Quot.sound', 'Classical.choice']
LEAN = '5045d0056413266e57c625dcd7c365b10e377c52'
CONFIG = Path(__file__).resolve().parents[1] / 'assets/build_configuration'
HELD = ('lakefile.lean', 'lake-manifest.json')
SCRATCH = ('lakefile.toml', 'lake-manifest.json')


def entries(folder: Path, project: Path):
    """Enumerate source paths including directories, excluding Lake's output."""
    for path in folder.iterdir():
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            if path == project / '.lake':
                continue
            yield from entries(path, project)
        elif not stat.S_ISREG(mode):
            raise SystemExit(f'Unexpected source file type: {path}')
        yield path, mode


def validate_source(project: Path, archive: Path, commit: str, phase: str) -> None:
    """Compare the entire tree to the archive, declarative configuration and import closure."""
    work = project.parent
    kept = work / 'original-configuration'
    files = dict(entries(project, project))
    with tarfile.open(archive) as tree:
        if tree.pax_headers.get('comment') != commit:
            raise SystemExit('Archive does not name the pinned commit')
        for item in tree:
            member = Path(item.name)
            if (
                member.is_absolute()
                or '..' in member.parts
                or {'.lake', '.git'} & set(member.parts)
            ):
                raise SystemExit(f'Invalid archive path: {item.name}')
            if phase != 'source' and item.name in HELD:
                path = kept / member
                mode = path.lstat().st_mode
            else:
                path = project / member
                mode = files.pop(path, 0)
            if item.isdir() and stat.S_ISDIR(mode):
                continue
            if not item.isfile() or not stat.S_ISREG(mode):
                raise SystemExit(f'Missing or wrong source file type: {item.name}')
            if (mode ^ item.mode) & stat.S_IXUSR:
                raise SystemExit(
                    f'Executable bit differs from the archive: {item.name}'
                )
            if path.read_bytes() != tree.extractfile(item).read():
                raise SystemExit(f'Source differs from the archive: {item.name}')

    if phase != 'source':
        for name in SCRATCH:
            path = project / name
            if (
                not stat.S_ISREG(files.pop(path, 0))
                or path.read_bytes() != (CONFIG / name).read_bytes()
            ):
                raise SystemExit(f'Wrong scratch configuration: {name}')
    if phase in ('comparator', 'after', 'installed'):
        with tarfile.open(work / 'dependencies.tar.gz') as tar:
            for item in tar:
                path = project / item.name
                mode = files.pop(path, 0)
                if not item.isfile() or not stat.S_ISREG(mode) or mode & 0o111:
                    raise SystemExit(f'Wrong dependency type: {item.name}')
                if path.read_bytes() != tar.extractfile(item).read():
                    raise SystemExit(f'Wrong dependency source: {item.name}')
                for parent in path.relative_to(project).parents:
                    if parent != Path('.'):
                        files.pop(project / parent, None)
    if files:
        raise SystemExit(f'Unexpected source path: {next(iter(files))}')

    if phase == 'source':
        # Make Mathlib a direct requirement. Retain every other field of
        # its record and of the eight inherited packages unchanged.
        full = json.loads((project / 'lake-manifest.json').read_bytes())
        reduced = json.loads((CONFIG / 'lake-manifest.json').read_bytes())
        pins = {p['name']: p for p in full['packages']}
        if len(pins) != 43 or len(reduced['packages']) != 9:
            raise SystemExit('Unexpected manifest size')
        pins['mathlib']['inherited'] = False
        if reduced != dict(
            full, packages=[pins[p['name']] for p in reduced['packages']]
        ):
            raise SystemExit('The scratch manifest changed a dependency record')
        kept.mkdir()
        for name in HELD:
            (project / name).rename(kept / name)
        for name in SCRATCH:
            with (project / name).open('xb') as out:
                out.write((CONFIG / name).read_bytes())
        print('Installed the declarative configuration and nine-package manifest')
    if phase == 'prepare':
        with tarfile.open(work / 'dependencies.tar.gz') as tar:
            for item in tar:
                member = Path(item.name)
                if (
                    not item.isfile()
                    or member.is_absolute()
                    or '..' in member.parts
                    or member.parts[0]
                    not in (
                        'licenses',
                        'OAI',
                        'FixedPointTheorems',
                        'PrimeNumberTheoremAnd',
                        'StrongPNT',
                    )
                    or (member.parts[0] != 'licenses' and member.suffix != '.lean')
                ):
                    raise SystemExit(f'Unexpected dependency path: {member}')
                path = project / member
                path.parent.mkdir(parents=True, exist_ok=True)
                with path.open('xb') as out:
                    out.write(tar.extractfile(item).read())
        validate_source(project, archive, commit, 'installed')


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
    if len(names) != len(packages) or names != actual:
        raise SystemExit(f'Wrong package set for {project}: {actual}')
    for package in packages:
        name = package['name']
        path = root / name
        rev = git(path, 'rev-parse', 'HEAD')
        url = git(path, 'remote', 'get-url', 'origin')
        if rev != package['rev'] or url.removesuffix('.git') != package[
            'url'
        ].removesuffix('.git'):
            raise SystemExit(f'Unexpected dependency: {name} {rev} {url}')
        if git(path, 'status', '--porcelain', '--untracked-files=no'):
            raise SystemExit(f'Modified dependency: {name}')
        print(name, rev)


def validate_replay(work: Path, target: str) -> None:
    """Require a complete empty-environment replay for exactly this target."""
    lines = (work / f'{target}.log').read_text(encoding='utf-8').splitlines()

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f'Invalid replay record for {prefix!r}: {matches}')
        return match

    name = re.escape(target)
    record('lean_version:', rf'lean_version: 4\.34\.1 \({LEAN}\)')
    record('closure of ', rf'closure of {name}: [1-9][0-9]* constants .*')
    record(
        'unsafe or partial constants',
        r'unsafe or partial constants in closure \(not replayed by Environment.replay\): \[\]',
    )
    names = record('axioms in closure:', r'axioms in closure: #\[(.*)\]').group(1)
    if sorted(names.split(', ')) != sorted(AXIOMS):
        raise SystemExit(f'Unexpected axioms in closure: {names}')
    record(
        'kernel replay into',
        r'kernel replay into an empty environment: OK in [0-9]+ ms',
    )
    record('challenge ', rf'challenge {name} type == solution {name} type: true')
    record(
        'statement closure:',
        r'statement closure: [1-9][0-9]* constants, '
        r'identical in challenge and solution: true #\[\]',
    )
    record('RESULT:', 'RESULT: PASS')


def main() -> None:
    """Validate the inputs and outputs required at the current step."""
    if sys.argv[1] == 'replay':
        validate_replay(Path(sys.argv[2]), sys.argv[3])
        return
    phase, directory, path, commit, solution, *targets = sys.argv[1:]
    work = Path(directory)
    project = work / 'src'
    validate_source(project, Path(path), commit, phase)
    if phase not in ('comparator', 'after') and any(
        p.is_file() for p in (project / '.lake/build').rglob('*')
    ):
        raise SystemExit('Project outputs exist before Comparator')
    if phase == 'source':
        return
    for folder in (project, work / 'tools/comparator', work / 'tools/lean4export'):
        validate_packages(folder)
    if phase == 'fetched':
        return

    config = json.loads((project / 'Challenge.json').read_bytes())
    expected = {
        'challenge_module': 'Challenge',
        'solution_module': solution,
        'theorem_names': targets,
        'definition_names': [],
        'permitted_axioms': AXIOMS,
        'enable_nanoda': False,
    }
    if not targets or config != expected or config.get('enable_nanoda') is not False:
        raise SystemExit('Unexpected Comparator configuration')
    if phase == 'prepare':
        print(
            f'Verified the tree at {commit} with the held challenge and pinned dependencies'
        )
        return

    log = (work / 'comparator.log').read_text(encoding='utf-8').splitlines()
    markers = [
        'Building Challenge',
        'Building ' + solution,
        'Lean default kernel accepts the solution',
        'Your solution is okay!',
    ]
    for marker in markers:
        if log.count(marker) != 1:
            raise SystemExit(f'Missing or duplicate Comparator record: {marker}')
    if [line for line in log if line in markers] != markers:
        raise SystemExit('Unexpected Comparator build order')
    if phase == 'comparator':
        return
    if phase != 'after':
        raise SystemExit('Unexpected validation phase')
    for target in targets:
        validate_replay(work, target)
    printed = (work / 'axioms.log').read_text(encoding='utf-8').strip()
    matches = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", printed)
    if [name for name, _ in matches] != targets:
        raise SystemExit(f'Unexpected axiom report: {printed}')
    for target, names in matches:
        if sorted(re.split(r',\s+', names)) != sorted(AXIOMS):
            raise SystemExit(f'Unexpected printed axioms for {target}: {names}')


if __name__ == '__main__':
    main()
