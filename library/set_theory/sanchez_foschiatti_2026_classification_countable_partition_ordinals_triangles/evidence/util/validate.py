"""Check the Problem 592 archive, the comparison inputs and the separate kernel replay records."""

from __future__ import annotations

import hashlib
import json
import os
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
LEAN = "8ace68f13a4e75a6379035dc8cb6366221ca8c1d"
SOLUTION = "Solution"
TARGETS = ["Erdos592.erdos_592"]


def entries(folder: Path, project: Path, built: bool):
    """Enumerate every input except the build output created by Comparator."""
    for path in folder.iterdir():
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            if path == project / ".lake":
                if not built and any(p.name == "build" for p in path.iterdir()):
                    raise SystemExit("Existing project build before comparison")
                continue
            yield from entries(path, project, built)
        elif not stat.S_ISREG(mode):
            raise SystemExit(f"Unexpected source file type: {path}")
        yield path, mode


def validate_source(src: Path, archive: Path, commit: str, built: bool) -> None:
    """Match archive contents, executable bits and scratch additions to the held files."""
    project = src
    files = dict(entries(src, project, built))
    files_initial = list(files)
    with tarfile.open(archive) as tree:
        if tree.pax_headers.get("comment") != commit:
            raise SystemExit("Archive does not name the pinned commit")
        for item in tree:
            member = Path(item.name)
            if (
                member.as_posix() != item.name
                or member.is_absolute()
                or set(member.parts) & {"..", ".git", ".lake"}
                or not re.fullmatch(r"[a-zA-Z0-9_./-]+", item.name)
            ):
                raise SystemExit(f"Invalid archive path: {item.name}")
            path = src / member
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
            if mode & 0o7111 or path.stat().st_nlink != 1:
                raise SystemExit(f"Executable or hard-linked source: {path}")
            if path.read_bytes() != expected:
                raise SystemExit(f"Source differs from the archive: {item.name}")
    if files:
        raise SystemExit(f"Unexpected source path: {next(iter(files))}")
    if built:
        library = src / ".lake/build/lib/lean"
        names = {
            str(p.relative_to(project).with_suffix(".olean"))
            for p in files_initial
            if p.suffix == ".lean" and p.name != "lakefile.lean"
        }
        objects = {str(p.relative_to(library)) for p in library.rglob("*.olean")}
        if (
            len(names) != 527
            or objects != names
            or any((library / name).is_symlink() for name in objects)
        ):
            raise SystemExit(f"Wrong set of compiled modules: {objects ^ names}")
        print("Checked all 527 compiled project modules")
        verify_tables(project)


def verify_tables(project: Path):
    manifest = (project / "generator/expected.sha256").read_bytes()
    base = project / ".lake/build/certificates"
    tables = base / "datos"
    expected = {
        line.split()[1]: line.split()[0] for line in manifest.decode().splitlines()
    }
    if (
        base.is_symlink()
        or tables.is_symlink()
        or (base / "ready").is_symlink()
        or (base / "ready").read_text() != hashlib.sha256(manifest).hexdigest() + "\n"
    ):
        raise SystemExit("Missing or changed certificate marker")
    if len(expected) != 1821 or set(expected) != {
        str(p.relative_to(base)) for p in tables.iterdir()
    }:
        raise SystemExit("Certificate files missing or added")
    total = 0
    for key, value in expected.items():
        path = base / key
        if path.is_symlink() or not path.is_file() or path.stat().st_nlink != 1:
            raise SystemExit(f"Invalid certificate file {key}")
        with path.open("rb") as stream:
            if hashlib.file_digest(stream, "sha256").hexdigest() != value:
                raise SystemExit(f"Certificate digest mismatch {key}")
        total += path.stat().st_size
    print(f"Verified all 1821 certificate files ({total} bytes)")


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
    if (
        root.is_symlink()
        or len(names) != 9
        or len(names) != len(packages)
        or names != actual
    ):
        raise SystemExit(f"Wrong package set for {project}: {actual}")
    for package in packages:
        name = package["name"]
        path = root / name
        if path.is_symlink() or not (path / ".git").is_dir():
            raise SystemExit(f"Unexpected package directory: {path}")
        rev = git(path, "rev-parse", "HEAD")
        url = git(path, "remote", "get-url", "origin")
        if rev != package["rev"] or url.removesuffix(".git") != package[
            "url"
        ].removesuffix(".git"):
            raise SystemExit(f"Unexpected dependency: {name} {rev} {url}")
        if git(path, "status", "--porcelain", "--untracked-files=no"):
            raise SystemExit(f"Modified dependency: {name}")
        print(name, rev)
    modules = [
        "Mathlib",
        "Mathlib.Combinatorics.SimpleGraph.Clique",
        "Mathlib.Data.Fintype.Option",
        "Mathlib.Data.Fintype.Pi",
        "Mathlib.Data.Fintype.Powerset",
        "Mathlib.Data.Fintype.Prod",
        "Mathlib.Data.Fintype.Sigma",
        "Mathlib.Data.Fintype.Sum",
        "Mathlib.Data.List.Sort",
        "Mathlib.Data.Nat.Pairing",
        "Mathlib.Order.Filter.Ultrafilter.Basic",
        "Mathlib.SetTheory.Cardinal.Ordinal",
        "Mathlib.SetTheory.Ordinal.Exponential",
        "Mathlib.SetTheory.Ordinal.Principal",
    ]
    for module in modules:
        obj = (
            root
            / "mathlib/.lake/build/lib/lean"
            / (module.replace(".", "/") + ".olean")
        )
        if obj.is_symlink() or not obj.is_file() or not obj.stat().st_size:
            raise SystemExit(f"Missing cached import {module}")
    print("Verified Mathlib root and 13 imports")


def validate_comparator(text: str, solution: str, targets: list[str]) -> list[int]:
    """Require both fresh builds and both exports for the configured targets."""
    lines = text.splitlines()
    markers = [
        "Resolving dependencies",
        "Building Challenge",
        "Building " + solution,
        "Running Lean default kernel on solution",
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ]
    for module in ("Challenge", solution):
        exports = [
            line
            for line in lines
            if line.startswith("Exporting ") and line.endswith(" from " + module)
        ]
        if len(exports) != 1:
            raise SystemExit(f"Expected one export from {module}")
        exported = (
            exports[0].removeprefix("Exporting #[").split("] from ")[0].split(", ")
        )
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
            "Char.ofNat",
            "List",
            "eagerReduce",
            "Nat",
            "String",
            "String.mk",
            "Char",
            "optParam",
            "autoParam",
            "semiOutParam",
            "outParam",
        ]
        if exported != [
            "Quot",
            "Quot.mk",
            "Quot.lift",
            "Quot.ind",
            *targets,
            *AXIOMS,
            *primitives,
        ]:
            raise SystemExit(f"Unexpected targets or axioms in export from {module}")
        if len(exported) != len(set(exported)):
            raise SystemExit(f"Duplicate export from {module}")
        markers.insert(markers.index("Building " + module) + 1, exports[0])
    prefixes = (
        "Resolving dependencies",
        "Building ",
        "Exporting ",
        "Running ",
        "Lean default kernel ",
        "Your solution ",
    )
    if [line for line in lines if line.startswith(prefixes)] != markers:
        raise SystemExit("Missing, duplicate or out-of-order Comparator records")
    jobs = re.findall(
        r"^Build completed successfully \((\d+) jobs?\)\.$", text, re.MULTILINE
    )
    if len(jobs) != 2 or min(map(int, jobs)) < 1:
        raise SystemExit("Missing Comparator build counts")
    for module in ("Challenge", solution):
        start = lines.index("Building " + module)
        end = lines.index(markers[markers.index("Building " + module) + 1])
        if (
            sum(
                line.startswith("Build completed successfully")
                for line in lines[start:end]
            )
            != 1
        ):
            raise SystemExit(f"Expected a single successful build of {module}")
    if solution != SOLUTION or targets != TARGETS:
        raise SystemExit("Different upstream targets")
    holes = [
        line
        for line in lines
        if re.search(
            r"\b(?:sorry|sorryAx|native_decide|ofReduceBool|ofReduceNat|skipKernelTC)\b",
            line,
        )
    ]
    if holes != [
        "warning: Challenge.lean:62:8: declaration uses `sorry`"
    ] or not lines.index("Building Challenge") < lines.index(holes[0]) < lines.index(
        markers[2]
    ):
        raise SystemExit(f"Unexpected placeholder or compiler warning: {holes}")
    if sys.platform != "darwin" and "sandbox disabled" in text.lower():
        raise SystemExit("Comparator sandbox disabled")
    if re.search(
        r"(?mi)^(?:error:|fatal:|panic|✖|.*: error:)|kernel reject|uncaught exception",
        text,
    ):
        raise SystemExit("Failure diagnostic")
    return list(map(int, jobs))


def validate_replay(text: str, target: str) -> dict:
    """Require a complete empty-environment replay for exactly this target."""
    lines = text.splitlines()

    if [line.split()[0] if line else "" for line in lines] != [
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
        raise SystemExit("Unexpected reader transcript")

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f"Invalid replay record for {prefix!r}: {matches}")
        return match

    name = re.escape(target)
    record("lean_version:", rf"lean_version: 4\.37\.0 \({LEAN}\)")
    record(
        "imported ",
        r"imported Solution with [1-9]\d* constants in \d+ ms",
    )
    proof = record("closure of ", rf"closure of {name}: ([1-9]\d*) constants .*")
    counts = proof[0].split(" constants ", 1)[1]
    parts = re.findall(
        r"\((axiom|def|theorem|opaque|quot|inductive|ctor|rec), ([1-9][0-9]*)\)", counts
    )
    table = {k: int(v) for k, v in parts}
    if (
        len(table) != len(parts)
        or table.get("axiom") != 3
        or not table.get("theorem")
        or sum(table.values()) != int(proof[1])
        or counts != "[" + ", ".join(f"({k}, {v})" for k, v in parts) + "]"
    ):
        raise SystemExit("Inconsistent proof closure")
    record(
        "unsafe or partial constants",
        r"unsafe or partial constants in closure \(not replayed by Environment.replay\): \[\]",
    )
    names = record("axioms in closure:", r"axioms in closure: #\[(.*)\]").group(1)
    if sorted(names.split(", ")) != sorted(AXIOMS):
        raise SystemExit(f"Unexpected axioms in closure: {names}")
    replay = record(
        "kernel replay into",
        r"kernel replay into an empty environment: OK in (\d+) ms",
    )
    record("challenge ", rf"challenge {name} type == solution {name} type: true")
    statement = record(
        "statement closure:",
        r"statement closure: ([1-9]\d*) constants, "
        r"identical in challenge and solution: true #\[\]",
    )
    record("RESULT:", "RESULT: PASS")
    if int(statement.group(1)) > int(proof.group(1)):
        raise SystemExit("Statement closure is larger than proof closure")
    if lines[-1] != "RESULT: PASS":
        raise SystemExit(f"Unexpected trailing replay output for {target}")
    return {
        "target": target,
        "proof": int(proof.group(1)),
        "statement": int(statement.group(1)),
        "ms": int(replay.group(1)),
    }


def validate_prints(text: str, targets: list[str]) -> None:
    """Check the axiom prints independently."""
    matches = re.findall(
        r"^'([^']+)' depends on axioms: \[([^\]]*)\]$", text, re.MULTILINE
    )
    if [
        name for name, _ in matches
    ] != targets or "does not depend on any axioms" in text:
        raise SystemExit("Missing, duplicate or unexpected axiom report")
    for target, names in matches:
        if sorted(re.split(r",\s+", names)) != sorted(AXIOMS):
            raise SystemExit(f"Unexpected printed axioms for {target}: {names}")
    if text.strip() != "\n".join(
        f"'{name}' depends on axioms: [{names}]" for name, names in matches
    ):
        raise SystemExit("Unexpected axiom output")
    if text.count("depends on axioms:") != len(targets):
        raise SystemExit("Unexpected additional axiom output")


def main() -> None:
    """Check the records available after each step and stop on the first difference."""
    if sys.argv[1] == "manifest":
        assets = Path(__file__).resolve().parent.parent / "assets"
        archive = assets / "erdos_592_formalization.tar.gz"
        with tarfile.open(archive) as tree:
            expected = tree.extractfile("lake-manifest.json").read()
        if Path(sys.argv[2]).read_bytes() != expected:
            raise SystemExit("Lake manifest differs from the held archive")
        return
    if sys.argv[1] == "seed":
        validate_packages(Path(sys.argv[2]))
        return
    phase, directory, path, commit, solution, *targets = sys.argv[1:]
    work = Path(directory)
    src = work / "src"
    project = src
    built = phase in ("comparator", "after")
    validate_source(src, Path(path), commit, built)
    config = json.loads((project / "comparator.json").read_bytes())
    expected = {
        "challenge_module": "Challenge",
        "solution_module": solution,
        "theorem_names": targets,
        "definition_names": [],
        "permitted_axioms": AXIOMS,
    }
    if targets != TARGETS or solution != SOLUTION or config != expected:
        raise SystemExit("Unexpected Comparator configuration")
    challenge = (project / "Challenge.lean").read_text()
    if (
        len(re.findall(r"^public import Mathlib\.[\w.]+$", challenge, re.MULTILINE))
        != 2
        or challenge.count("  sorry\n") != 1
    ):
        raise SystemExit("Unexpected challenge imports or placeholders")
    if phase == "source":
        if (project / ".lake").exists():
            raise SystemExit("Preexisting Lake files in archive")
        return
    if phase in ("fetched", "prepare", "after"):
        validate_packages(project)
    if phase == "fetched":
        return
    if phase == "prepare":
        print(
            "uid",
            os.getuid(),
            "nice",
            os.nice(0),
            "threads",
            os.getenv("LEAN_NUM_THREADS"),
        )
        if os.getuid() == 0 or os.nice(0) < 19 or os.getenv("LEAN_NUM_THREADS") != "4":
            raise SystemExit("Unexpected checker environment")
        if os.environ["PATH"].split(":")[0] != os.environ["LEAN_SYSROOT"] + "/bin":
            raise SystemExit("Expected the direct Lean toolchain first")
        print(f"Verified the unmodified upstream tree at {commit}")
        return
    validate_comparator((work / "comparator.log").read_text(), solution, targets)
    if phase == "comparator":
        return
    if phase != "after":
        raise SystemExit("Unexpected validation phase")
    for target in targets:
        validate_replay((work / f"{target}.log").read_text(), target)
    validate_prints((work / "axioms.log").read_text(), targets)
    print(
        "Rechecked source, comparison files, certificates, nine dependencies and replay"
    )


if __name__ == "__main__":
    main()
