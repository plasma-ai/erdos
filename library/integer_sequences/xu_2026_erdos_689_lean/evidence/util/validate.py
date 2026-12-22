"""Check the archived source, registered configuration, and replay records."""

from __future__ import annotations

import json
import re
import stat
import sys
import tarfile
from pathlib import Path

TARGET = "Erdos689.Palomar.eventual_double_cover"
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
COMMIT = "54f272582dd71321ab9d458663d675edd3d0a463"
LEAN = "819816b2e0a3bf405af45ae5c7af2491d8f5bee6"


def validate_source(work: Path, archive: Path) -> None:
    src = work / "src"
    project = src / "erdos-689"

    # Only the project's own Lake output and dependency directory may differ.
    def entries(folder: Path):
        for path in folder.iterdir():
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                if path == project / ".lake":
                    continue
                yield from entries(path)
            elif not stat.S_ISREG(mode):
                raise SystemExit(f"Unexpected source file type: {path}")
            yield path, mode

    files = dict(entries(src))
    with tarfile.open(archive) as tree:
        if tree.pax_headers.get("comment") != COMMIT:
            raise SystemExit("Archive does not name the pinned commit")
        for item in tree:
            path = src / item.name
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
    if files:
        raise SystemExit(f"Unexpected source path: {next(iter(files))}")

    config = json.loads((project / "comparator.json").read_bytes())
    expected_config = {
        "challenge_module": "Challenge",
        "solution_module": "Solution",
        "theorem_names": [TARGET],
        "permitted_axioms": AXIOMS,
        "enable_nanoda": True,
    }
    if config != expected_config or config.get("enable_nanoda") is not True:
        raise SystemExit("Comparator configuration differs from the registered one")


def validate_results(work: Path) -> None:
    comparator = (work / "comparator.log").read_text(encoding="utf-8").splitlines()
    for marker in (
        "Building Challenge",
        "Building Solution",
        "nanoda kernel accepts the solution",
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ):
        if comparator.count(marker) != 1:
            raise SystemExit(f"Missing or duplicate Comparator record: {marker}")

    lines = (work / "replay.log").read_text(encoding="utf-8").splitlines()

    def record(prefix: str, pattern: str) -> re.Match[str]:
        matches = [line for line in lines if line.startswith(prefix)]
        if len(matches) != 1 or not (match := re.fullmatch(pattern, matches[0])):
            raise SystemExit(f"Invalid replay record for {prefix!r}: {matches}")
        return match

    target = re.escape(TARGET)
    record("lean_version:", rf"lean_version: 4\.33\.1 \({LEAN}\)")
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
    printed = (work / "axioms.log").read_text(encoding="utf-8").strip()
    match = re.fullmatch(rf"'{target}' depends on axioms: \[([^\]]*)\]", printed)
    if not match or sorted(re.split(r",\s+", match.group(1))) != sorted(AXIOMS):
        raise SystemExit(f"Unexpected printed axioms: {printed}")


if __name__ == "__main__":
    phase, directory, path = sys.argv[1:]
    validate_source(Path(directory), Path(path))
    if phase == "after":
        validate_results(Path(directory))
    elif phase != "before":
        raise SystemExit("Expected before or after")
