"""Check the source, scratch additions, package revisions, and replay records."""

from __future__ import annotations

import gzip
import json
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
LEAN = "5045d0056413266e57c625dcd7c365b10e377c52"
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


def modules(work: Path) -> dict[Path, bytes]:
    """Read the selected, unmodified OAI source files from the pinned side archive."""
    index = set(json.loads(Path(__file__).with_name("oai.json").read_bytes()))
    if len(index) != 763 or "lean/LICENSE" not in index:
        raise SystemExit("Invalid OAI manifest")
    files = {}
    revision = "0a7d702ba75db81ba09de7600adeefcd637588c1"
    cmd = [
        "git",
        "--no-optional-locks",
        "-C",
        work / "oai",
        "archive",
        "--worktree-attributes",
        "--format=tar",
        revision,
        "--",
        *sorted(index),
    ]
    bundle = work / "dependencies.tar.gz"
    if gzip.decompress(bundle.read_bytes()) != subprocess.check_output(cmd):
        raise SystemExit("OAI bundle differs from the pinned Git archive")
    with tarfile.open(bundle) as tree:
        if tree.pax_headers.get("comment") != revision:
            raise SystemExit("Unexpected OAI revision")
        for item in tree:
            if item.isdir():
                continue
            if item.name not in index or not item.isfile() or item.mode & 0o111:
                raise SystemExit(f"Invalid OAI member: {item.name}")
            data = tree.extractfile(item).read()
            index.remove(item.name)
            if item.name == "lean/LICENSE":
                continue
            if not re.fullmatch(r"lean/OAI/(?:\w+/)*\w+\.lean", item.name):
                raise SystemExit(f"Invalid OAI source path: {item.name}")
            files[Path(item.name).relative_to("lean")] = data
    if index:
        raise SystemExit("Missing OAI members")
    return files


def validate_source(project: Path, archive: Path, commit: str, compared: bool) -> None:
    """Compare the complete tree, allowing only the specified comparison additions."""
    files = dict(entries(project, project))
    nested = archive.name == "erdos_323_formalization.tar.gz"
    with tarfile.open(archive) as tree:
        if tree.pax_headers.get("comment") != commit:
            raise SystemExit("Archive does not name the pinned commit")
        for item in tree:
            member = Path(item.name)
            if member.is_absolute() or ".." in member.parts or ".lake" in member.parts:
                raise SystemExit(f"Invalid archive path: {item.name}")
            if nested:
                member = member.relative_to("Erdos323")
                if not member.parts and item.isdir():
                    continue
            path = project / member
            mode = files.pop(path, 0)
            if item.isdir() and stat.S_ISDIR(mode):
                continue
            if not item.isfile() or not stat.S_ISREG(mode):
                raise SystemExit(f"Missing or wrong source file type: {item.name}")
            if (mode ^ item.mode) & 0o111:
                raise SystemExit(
                    f"Executable bit differs from the archive: {item.name}"
                )
            expected = tree.extractfile(item).read()
            if compared and member == Path("lakefile.toml"):
                expected += EXTRA
            if path.read_bytes() != expected:
                raise SystemExit(f"Source differs from the archive: {item.name}")
    if compared:
        for name in ("Challenge.lean", "comparator.json"):
            path = project / name
            expected = (COMPARISON / name).read_bytes()
            if not stat.S_ISREG(files.pop(path, 0)) or path.read_bytes() != expected:
                raise SystemExit(f"Comparison input differs: {name}")
        if nested:
            directories = set()
            for name, data in modules(project.parent).items():
                path = project / name
                mode = files.pop(path, 0)
                if not stat.S_ISREG(mode) or mode & 0o111 or path.read_bytes() != data:
                    raise SystemExit(f"Changed OAI file: {name}")
                directories.update(project / p for p in name.parents if p.parts)
            for path in directories:
                if not stat.S_ISDIR(files.pop(path, 0)):
                    raise SystemExit(f"Invalid OAI directory: {path}")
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
    packages = json.loads((project / "lake-manifest.json").read_bytes())["packages"]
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
    if len(lines) != 9:
        raise SystemExit(f"Unexpected reader output: {lines}")

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f"Invalid replay record for {prefix!r}: {matches}")
        return match

    name = re.escape(target)
    record("lean_version:", rf"lean_version: 4\.34\.1 \({LEAN}\)")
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
    if not compared and any(p.is_file() for p in (project / ".lake/build").rglob("*")):
        raise SystemExit("Project outputs exist before Comparator")
    if phase == "source":
        return
    for folder in (project, work / "tools/comparator", work / "tools/lean4export"):
        validate_packages(folder)
    if phase == "fetched":
        cache = project / ".lake/packages/mathlib/.lake/build/lib/lean"
        if not (cache / "Mathlib.olean").stat().st_size:
            raise SystemExit("Missing Mathlib cache")
        print("Mathlib root available")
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
        if Path(path).name == "erdos_323_formalization.tar.gz":
            for name, data in modules(work).items():
                dest = project / name
                dest.parent.mkdir(parents=True, exist_ok=True)
                with dest.open("xb") as out:
                    out.write(data)
            print("Installed 762 pinned OAI source modules")
        for name in ("Challenge.lean", "comparator.json"):
            with (project / name).open("xb") as out:
                out.write((COMPARISON / name).read_bytes())
        with (project / "lakefile.toml").open("ab") as out:
            out.write(EXTRA)
        validate_source(project, Path(path), commit, True)
        return

    log = (work / "comparator.log").read_text(encoding="utf-8").splitlines()
    markers = [
        "Building Challenge",
        "Building " + solution,
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ]
    for marker in markers:
        if log.count(marker) != 1:
            raise SystemExit(f"Missing or duplicate Comparator record: {marker}")
    if [line for line in log if line in markers] != markers:
        raise SystemExit("Unexpected Comparator build order")
    exports = [line for line in log if line.startswith("Exporting #[")]
    if len(exports) != 2:
        raise SystemExit("Expected two Comparator exports")
    for line, module in zip(exports, ["Challenge", solution], strict=True):
        if not line.endswith(f"] from {module}") or not set(targets) <= set(
            line.split("[", 1)[1].split("]", 1)[0].split(", ")
        ):
            raise SystemExit(f"Unexpected export for {module}: {line}")
    if not (
        log.index(markers[0])
        < log.index(exports[0])
        < log.index(markers[1])
        < log.index(exports[1])
        < log.index(markers[2])
    ):
        raise SystemExit("Unexpected Comparator export order")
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
