"""Check the held tree, independent challenge, and each replay record."""

from __future__ import annotations

import json
import re
import stat
import sys
import tarfile
from collections.abc import Iterator
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
ARCHIVE = ASSETS / "thverg_formalization.tar.gz"
COMMIT = "00f18792b3c6700af903d51ef5d4102b4d655fd7"
LEAN = "819816b2e0a3bf405af45ae5c7af2491d8f5bee6"
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
TARGETS = {
    "98": ["OMA.solution", "NY.Lnd.G6"],
    "102": ["OMA.solution"],
    "104": ["OMA.solution"],
}


def validate_source(project: Path, number: str, *, installed: bool) -> None:
    """Allow only Lake's output directory and one independent statement file."""
    inputs = ASSETS / "comparator" / number
    challenge = project / "Checks" / f"Challenge{number}.lean"
    config = json.loads((inputs / "comparator.json").read_bytes())
    expected = {
        "challenge_module": f"Checks.Challenge{number}",
        "solution_module": f"Proofs.Erdos{number}",
        "theorem_names": TARGETS[number],
        "permitted_axioms": AXIOMS,
        "enable_nanoda": True,
    }
    if config != expected or config["enable_nanoda"] is not True:
        raise SystemExit("Unexpected Comparator configuration")

    def entries(folder: Path) -> Iterator[tuple[Path, int]]:
        for path in folder.iterdir():
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                if path == project / ".lake":
                    continue
                yield from entries(path)
            elif not stat.S_ISREG(mode):
                raise SystemExit(f"Unexpected source file type: {path}")
            yield path, mode

    files = dict(entries(project))
    with tarfile.open(ARCHIVE) as tree:
        if tree.pax_headers.get("comment") != COMMIT:
            raise SystemExit("Archive does not name the pinned commit")
        for item in tree:
            path = project / item.name
            mode = files.pop(path, 0)
            if item.isdir() and stat.S_ISDIR(mode):
                continue
            if not item.isfile() or not stat.S_ISREG(mode):
                raise SystemExit(f"Missing or wrong source file type: {item.name}")
            if (mode ^ item.mode) & stat.S_IXUSR:
                raise SystemExit(
                    f"Executable bit differs from the archive: {item.name}"
                )
            if path.read_bytes() != tree.extractfile(item).read():
                raise SystemExit(f"Source differs from the archive: {item.name}")
    if installed:
        if not stat.S_ISREG(files.pop(challenge, 0)):
            raise SystemExit(f"Missing independent challenge: {challenge}")
        if challenge.read_bytes() != (inputs / "Challenge.lean").read_bytes():
            raise SystemExit("Challenge differs from the independent statement file")
    if files:
        raise SystemExit(f"Unexpected source path: {next(iter(files))}")
    print(f"Sources match the held archive of {COMMIT}")


def validate_comparator(work: Path, number: str) -> None:
    """Require the configured targets in both exports and both kernel verdicts."""
    lines = (work / "comparator.log").read_text(encoding="utf-8").splitlines()
    last = -1
    for module in (f"Checks.Challenge{number}", f"Proofs.Erdos{number}"):
        marker = f"Building {module}"
        exports = [
            line
            for line in lines
            if line.startswith("Exporting #[") and line.endswith(f"] from {module}")
        ]
        if lines.count(marker) != 1 or len(exports) != 1:
            raise SystemExit(f"Missing or duplicate build or export: {module}")
        names = exports[0].split("#[", 1)[1].split("]", 1)[0].split(", ")
        if not last < lines.index(marker) < lines.index(exports[0]):
            raise SystemExit(f"Unexpected build order: {module}")
        last = lines.index(exports[0])
        for name in TARGETS[number] + AXIOMS:
            if names.count(name) != 1:
                raise SystemExit(f"Unexpected export for {name} from {module}")
    for marker in (
        "nanoda kernel accepts the solution",
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ):
        if lines.count(marker) != 1 or lines.index(marker) <= last:
            raise SystemExit(f"Missing or duplicate Comparator record: {marker}")
        last = lines.index(marker)


def validate_replay(work: Path, number: str, name: str) -> None:
    """Require complete, unambiguous proof, statement, and axiom records."""
    lines = (work / f"{name}.replay.log").read_text(encoding="utf-8").splitlines()

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f"Invalid replay record for {prefix!r}: {matches}")
        return match

    target = re.escape(name)
    record("lean_version:", rf"lean_version: 4\.33\.1 \({LEAN}\)")
    record(
        "imported ",
        rf"imported Proofs\.Erdos{number} with [1-9]\d* constants in \d+ ms",
    )
    record("closure of ", rf"closure of {target}: [1-9][0-9]* constants .*")
    record(
        "unsafe or partial constants",
        r"unsafe or partial constants in closure \(not replayed by Environment.replay\): \[\]",
    )
    names = record("axioms in closure:", r"axioms in closure: #\[(.*)\]").group(1)
    if sorted(names.split(", ")) != sorted(AXIOMS):
        raise SystemExit(f"Unexpected axioms in closure: {names}")
    record(
        "kernel replay into",
        r"kernel replay into an empty environment: OK in [0-9]+ ms",
    )
    record("challenge ", rf"challenge {target} type == solution {target} type: true")
    record(
        "statement closure:",
        r"statement closure: [1-9][0-9]* constants, "
        r"identical in challenge and solution: true #\[\]",
    )
    record("RESULT:", "RESULT: PASS")
    printed = (work / f"{name}.axioms.log").read_text(encoding="utf-8").strip()
    match = re.fullmatch(rf"'{target}' depends on axioms: \[([^\]]*)\]", printed)
    if not match or sorted(re.split(r",\s+", match.group(1))) != sorted(AXIOMS):
        raise SystemExit(f"Unexpected printed axioms: {printed}")
    print(f"Validated replay and printed axioms for Proofs.Erdos{number} / {name}")


def main() -> None:
    """Check the inputs before execution and after each stage."""
    phase, directory, number = sys.argv[1:]
    work = Path(directory)
    project = work / "project"
    if number not in TARGETS or phase not in (
        "extract",
        "before",
        "prepare",
        "comparator",
        "after",
    ):
        raise SystemExit("Unexpected problem or validation phase")
    if phase == "extract":
        project.mkdir()
        with tarfile.open(ARCHIVE) as tree:
            for item in tree:
                if (
                    not (item.isdir() or item.isfile())
                    or ".lake" in Path(item.name).parts
                ):
                    raise SystemExit(f"Unexpected archive entry: {item.name}")
            tree.extractall(project, filter="data")
    validate_source(project, number, installed=phase in ("comparator", "after"))
    if phase in ("extract", "before", "prepare"):
        for path in (project, project / ".lake/packages/formal_conjectures"):
            if any(not entry.is_dir() for entry in (path / ".lake/build").rglob("*")):
                raise SystemExit(f"Pre-existing build in {path}")
    if phase == "prepare":
        challenge = ASSETS / "comparator" / number / "Challenge.lean"
        with (project / "Checks" / f"Challenge{number}.lean").open("xb") as file:
            file.write(challenge.read_bytes())
        validate_source(project, number, installed=True)
    if phase in ("comparator", "after"):
        validate_comparator(work, number)
    if phase == "after":
        for name in TARGETS[number]:
            validate_replay(work, number, name)


if __name__ == "__main__":
    main()
