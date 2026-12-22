"""Check the source, scratch additions, package revisions, and replay records."""

from __future__ import annotations

import json
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
LEAN = "3dc1a088b6d2d8eafe25a7cd7ec7b58d731bd7cc"
EXTRA = b'\n[[lean_lib]]\nname = "Challenge"\n'
COMPARISON = Path(__file__).resolve().parents[1] / "assets/comparator"


def entries(folder: Path, project: Path):
    """Enumerate source paths including directories, excluding Lake's output."""
    for path in folder.iterdir():
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            if path == project / ".lake":
                continue
            yield from entries(path, project)
        elif not stat.S_ISREG(mode):
            raise SystemExit(f"Unexpected source file type: {path}")
        yield path, mode


def validate_source(project: Path, archive: Path, commit: str, compared: bool) -> None:
    """Compare the complete tree, allowing only the specified comparison additions."""
    files = dict(entries(project, project))
    with tarfile.open(archive) as tree:
        if tree.pax_headers.get("comment") != commit:
            raise SystemExit("Archive does not name the pinned commit")
        for item in tree:
            member = Path(item.name)
            if member.is_absolute() or ".." in member.parts or ".lake" in member.parts:
                raise SystemExit(f"Invalid archive path: {item.name}")
            path = project / member
            mode = files.pop(path, 0)
            if item.isdir() and stat.S_ISDIR(mode):
                continue
            if not item.isfile() or not stat.S_ISREG(mode):
                raise SystemExit(f"Missing or wrong source file type: {item.name}")
            if (mode ^ item.mode) & stat.S_IXUSR:
                raise SystemExit(
                    f"Executable bit differs from the archive: {item.name}"
                )
            expected = tree.extractfile(item).read()
            if compared and item.name == "lakefile.toml":
                expected += EXTRA
            if path.read_bytes() != expected:
                raise SystemExit(f"Source differs from the archive: {item.name}")
    if compared:
        for name in ("Challenge.lean", "comparator.json"):
            path = project / name
            expected = (COMPARISON / name).read_bytes()
            if not stat.S_ISREG(files.pop(path, 0)) or path.read_bytes() != expected:
                raise SystemExit(f"Comparison input differs: {name}")
    if files:
        raise SystemExit(f"Unexpected source path: {next(iter(files))}")


def git(path: Path, *args: str) -> str:
    """Read a local checkout without updating its index."""
    cmd = ["git", "--no-optional-locks", "-C", str(path), *args]
    # The caller supplies fixed read-only Git commands and local paths as separate arguments.
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(
            f"{cmd} failed (exit {result.returncode}): {result.stderr!r}"
        )
    return result.stdout.strip()


def validate_packages(project: Path) -> None:
    """Check the package set, origins, revisions and tracked files against the manifest."""
    lock = (project / "lake-manifest.json").read_bytes()
    packages = json.loads(lock)["packages"]
    root = project / ".lake/packages"
    names = {p["name"] for p in packages}
    actual = {p.name for p in root.iterdir()} if root.exists() else set()
    if len(names) != len(packages) or names != actual:
        raise SystemExit(f"Wrong package set for {project}: {actual}")
    for package in packages:
        name = package["name"]
        path = root / name
        if path.is_symlink() or not (path / ".git").is_dir():
            raise SystemExit(f"Unexpected package path: {name}")
        rev = git(path, "rev-parse", "HEAD")
        url = git(path, "remote", "get-url", "origin")
        if rev != package["rev"] or url.removesuffix(".git") != package[
            "url"
        ].removesuffix(".git"):
            raise SystemExit(f"Unexpected dependency: {name} {rev} {url}")
        if git(path, "status", "--porcelain", "--untracked-files=no"):
            raise SystemExit(f"Modified dependency: {name}")
        print(name, rev)


def validate_replay(work: Path, target: str, solution: str) -> None:
    """Require a complete empty-environment replay for exactly this target."""
    preflight = solution == "Init.Core"
    filename = "preflight.replay.log" if preflight else f"{target}.log"
    lines = (work / filename).read_text(encoding="utf-8").splitlines()
    check_reader(lines, target, solution)


def check_reader(lines: list[str], target: str, solution: str) -> None:
    """Use the same strict checks on the guest record and the host's log."""
    preflight = solution == "Init.Core"
    if len(lines) != 9 or [line.split()[0] for line in lines if line] != [
        "lean_version:",
        "imported",
        "closure",
        "unsafe",
        "axioms",
        "kernel",
        "challenge",
        "statement",
        "RESULT:",
    ]:
        raise SystemExit(f"Unexpected reader output: {lines}")

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f"Invalid replay record for {prefix!r}: {matches}")
        return match

    name = re.escape(target)
    record("lean_version:", rf"lean_version: 4\.30\.0-rc2 \({LEAN}\)")
    record(
        "imported ",
        rf"imported {re.escape(solution)} with [1-9][0-9]* constants in [0-9]+ ms",
    )
    record("closure of ", rf"closure of {name}: [1-9][0-9]* constants .*")
    record(
        "unsafe or partial constants",
        r"unsafe or partial constants in closure \(not replayed by Environment.replay\): \[\]",
    )
    names = record("axioms in closure:", r"axioms in closure: #\[(.*)\]").group(1)
    expected = [] if preflight else AXIOMS
    if sorted(names.split(", ") if names else []) != sorted(expected):
        raise SystemExit(f"Unexpected axioms in closure: {names}")
    record(
        "kernel replay into",
        r"kernel replay into an empty environment: OK in [0-9]+ ms",
    )
    record("challenge ", rf"challenge {name} type == solution {name} type: true")
    record(
        "statement closure:",
        r"statement closure: [1-9][0-9]* constants, "
        r"identical in challenge and solution: true #\[\]",
    )
    record("RESULT:", "RESULT: PASS")


def check_comparator(
    log: list[str], calls: list[str], solution: str, targets: list[str]
) -> None:
    """Check the complete exported set and all four sandbox invocations."""
    primitives = [
        "Nat.add",
        "Nat.sub",
        "Nat.mul",
        "Nat.pow",
        "Nat.gcd",
        "Nat.div",
        "Nat.mod",
        "Nat.beq",
        "Nat.ble",
        "Nat.land",
        "Nat.lor",
        "Nat.xor",
        "Nat.shiftLeft",
        "Nat.shiftRight",
        "String.ofList",
    ]
    names = ", ".join([*targets, *AXIOMS, *primitives])
    required = [
        "Building Challenge",
        f"Exporting #[{names}] from Challenge",
        f"Building {solution}",
        f"Exporting #[{names}] from {solution}",
        "Running Lean default kernel on solution.",
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ]
    prefixes = (
        "Building ",
        "Exporting ",
        "Running Lean default kernel",
        "Lean default kernel ",
        "Your solution ",
        "Running nanoda",
    )
    actual = [line for line in log if line.startswith(prefixes)]
    if actual != required:
        raise SystemExit(f"Unexpected Comparator sequence: {actual}")
    jobs = [
        i
        for i, line in enumerate(log)
        if re.fullmatch(r"Build completed successfully \([1-9][0-9]* jobs\)\.", line)
    ]
    if len(jobs) != 2 or not all(
        log.index(required[2 * i]) < job < log.index(required[2 * i + 1])
        for i, job in enumerate(jobs)
    ):
        raise SystemExit("Expected two successful builds before their exports")
    label = "macOS sandbox" if sys.platform == "darwin" else "Strict landrun"
    if calls != [
        f"{label} {command} {module}"
        for module in ("Challenge", solution)
        for command in ("lake", "lean4export")
    ]:
        raise SystemExit(f"Unexpected sandbox calls: {calls}")


def main() -> None:
    """Validate the inputs and outputs required at the current step."""
    if sys.argv[1] == "preflight":
        validate_replay(Path(sys.argv[2]), "Nat.add_zero", "Init.Core")
        return
    if sys.argv[1] == "replay":
        validate_replay(Path(sys.argv[2]), sys.argv[3], sys.argv[4])
        return
    phase, directory, path, commit, solution, *targets = sys.argv[1:]
    work = Path(directory)
    project = work / "src"
    compared = phase in ("comparator", "after")
    validate_source(project, Path(path), commit, compared)
    if (
        not compared
        and (project / ".lake/build").exists()
        and any((project / ".lake/build").iterdir())
    ):
        raise SystemExit("Project outputs exist before Comparator")
    if phase == "source":
        return
    validate_packages(project)
    for name, rev in [
        (
            "comparator",
            "95e46e658f5955ba1b01596d4ac668630476008c",
        ),
        (
            "lean4export",
            "12581a6b680d8478175596338eb2d53383a323e3",
        ),
    ]:
        folder = work / "tools" / name
        if (
            git(folder, "rev-parse", "HEAD") != rev
            or git(folder, "remote", "get-url", "origin")
            != f"https://github.com/leanprover/{name}.git"
            or git(folder, "status", "--porcelain", "--untracked-files=no")
        ):
            raise SystemExit(f"Changed verifier: {name}")
        if phase == "fetched" and any(
            p.is_file() for p in (folder / ".lake/build").rglob("*")
        ):
            raise SystemExit(f"Unexpected verifier outputs: {name}")
        validate_packages(folder)
    if phase == "fetched":
        cache = project / ".lake/packages/mathlib/.lake/build/lib/lean"
        sources = [
            *(project / "Erdos").rglob("*.lean"),
            *project.glob("*.lean"),
            COMPARISON / "Challenge.lean",
        ]
        modules = {
            module
            for source in sources
            for module in re.findall(
                r"^import (Mathlib(?:\.\S+)?)$", source.read_text(), re.MULTILINE
            )
        }
        if len(modules) != 170 or "Mathlib" not in modules:
            raise SystemExit("Unexpected Mathlib import list")
        for module in sorted(modules):
            path = cache / (module.replace(".", "/") + ".olean")
            if not path.is_file() or not path.stat().st_size:
                raise SystemExit(f"Missing cached module: {module}")
        print("All 170 Mathlib imports available, including the root")
        return

    config = json.loads((COMPARISON / "comparator.json").read_bytes())
    expected = {
        "challenge_module": "Challenge",
        "solution_module": solution,
        "theorem_names": targets,
        "definition_names": [],
        "permitted_axioms": AXIOMS,
        "enable_nanoda": False,
    }
    if not targets or config != expected or config.get("enable_nanoda") is not False:
        raise SystemExit("Unexpected Comparator configuration")
    if phase == "prepare":
        print(f"Verified the tree at {commit} before adding the comparison inputs")
        for name in ("Challenge.lean", "comparator.json"):
            with (project / name).open("xb") as out:
                out.write((COMPARISON / name).read_bytes())
        with (project / "lakefile.toml").open("ab") as out:
            out.write(EXTRA)
        validate_source(project, Path(path), commit, True)
        return

    log = (work / "comparator.log").read_text(encoding="utf-8").splitlines()
    calls = (work / "landrun.log").read_text().splitlines()
    check_comparator(log, calls, solution, targets)
    if phase == "comparator":
        return
    if phase != "after":
        raise SystemExit("Unexpected validation phase")
    for target in targets:
        validate_replay(work, target, solution)
    printed = (work / "axioms.log").read_text(encoding="utf-8").strip()
    matches = re.findall(r"'([^']+)' depends on axioms: \[([^\]]*)\]", printed)
    if [name for name, _ in matches] != targets or printed != "\n".join(
        f"'{name}' depends on axioms: [{names}]" for name, names in matches
    ):
        raise SystemExit(f"Unexpected axiom report: {printed}")
    for target, names in matches:
        if sorted(re.split(r",\s+", names)) != sorted(AXIOMS):
            raise SystemExit(f"Unexpected printed axioms for {target}: {names}")


if __name__ == "__main__":
    main()
