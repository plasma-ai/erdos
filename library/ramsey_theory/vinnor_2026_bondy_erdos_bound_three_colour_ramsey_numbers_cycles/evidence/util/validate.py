"""Check the extracted tree, comparison inputs, exact exports and independent replay."""

from __future__ import annotations

import json
import re
import stat
import sys
import tarfile
from pathlib import Path

ASSETS = Path(__file__).resolve().parents[1] / "assets"
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
LEAN = "819816b2e0a3bf405af45ae5c7af2491d8f5bee6"
EXTRA = b'\n[[lean_lib]]\nname = "Challenge"\n'
JOB_LINE = r"^Build completed successfully \(([1-9]\d*) jobs\)\.$"
SUBJECTS = {
    "556": (
        "76eb2acc6d9888f388fe8d6e65523c21ba123f00",
        "erdos/erdos-556/lean",
        "Erdos556.Main",
        "Erdos556.erdos_556",
        40,
    ),
}


def require(condition: object, message: str) -> None:
    if not condition:
        raise SystemExit(f"Validation stopped: {message}")


def once(log: str, marker: str) -> None:
    require(log.splitlines().count(marker) == 1, f"missing or duplicate {marker}")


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


def validate_source(
    folder: Path, project: Path, archive: Path, commit: str, compared: bool
) -> None:
    """Compare the complete tree, allowing only the specified comparison additions."""
    files = dict(entries(folder, project))
    with tarfile.open(archive) as tree:
        if tree.pax_headers.get("comment") != commit:
            raise SystemExit("Archive does not name the pinned commit")
        for item in tree:
            member = Path(item.name)
            if member.is_absolute() or ".." in member.parts or ".lake" in member.parts:
                raise SystemExit(f"Invalid archive path: {item.name}")
            path = folder / member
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
            if compared and path == project / "lakefile.toml":
                expected += EXTRA
            if path.read_bytes() != expected:
                raise SystemExit(f"Source differs from the archive: {item.name}")
    if compared:
        for name in ("Challenge.lean", "comparator.json"):
            path = project / name
            expected = (archive.parent / "comparator" / name).read_bytes()
            if not stat.S_ISREG(files.pop(path, 0)) or path.read_bytes() != expected:
                raise SystemExit(f"Comparison input differs: {name}")
    if files:
        raise SystemExit(f"Unexpected source path: {next(iter(files))}")


def comparison(n: str, output: str) -> list[int]:
    """Require both builds and exports before the Lean kernel verdict."""
    _, _, solution, name, line = SUBJECTS[n]
    challenge = "Challenge"
    require(
        re.findall(r"^Building (.*)$", output, re.MULTILINE) == [challenge, solution],
        "module order",
    )
    exports = re.findall(r"^Exporting #\[(.*)\] from (.*)$", output, re.MULTILINE)
    require([module for values, module in exports] == [challenge, solution], "exports")
    require(exports[0][0] == exports[1][0], "exports differ")
    expected = [
        name,
        *AXIOMS,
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
    ]
    require(exports[0][0].split(", ") == expected, "unexpected exported targets")
    first, second = output.split(f"Building {solution}\n")
    require(first.startswith(f"Building {challenge}\n"), "challenge order")
    jobs = []
    for section, module in ((first, challenge), (second, solution)):
        matches = re.findall(JOB_LINE, section, re.MULTILINE)
        require(len(matches) == 1, f"build jobs {module}")
        jobs.append(int(matches[0]))
        builds = list(
            re.finditer(
                r"^\S+ \[\d+/\d+\] Built " + re.escape(module) + r" \(",
                section,
                re.MULTILINE,
            )
        )
        require(
            len(builds) == 1
            and section.count("Exporting #") == 1
            and builds[0].start()
            < section.index("Build completed successfully")
            < section.index("Exporting #"),
            f"build order {module}",
        )
    warnings = [f"warning: Challenge.lean:{line}:8: declaration uses `sorry`"]
    require(
        [s for s in output.splitlines() if "declaration uses `sorry`" in s] == warnings,
        "placeholder warnings",
    )
    last = second.index("Exporting #")
    for marker in (
        "Running Lean default kernel on solution.",
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ):
        once(second, marker)
        require(second.index(marker) > last, "verdict order")
        last = second.index(marker)
    require(output.endswith("Your solution is okay!\n"), "final verdict")
    require("nanoda" not in output.lower(), "unexpected NanoDa run")
    return jobs


def replay(n: str, kernel: str, printed: str) -> dict:
    """Check one independent kernel record and the second invocation's axiom print."""
    _, _, solution, name, _ = SUBJECTS[n]
    target = re.escape(name)
    matched = re.fullmatch(
        rf"lean_version: 4\.33\.1 \({LEAN}\)\n"
        rf"imported {re.escape(solution)} with ([1-9]\d*) constants in (\d+) ms\n"
        rf"closure of {target}: ([1-9]\d*) constants \[(.+)\]\n"
        r"unsafe or partial constants in closure \(not replayed by Environment\.replay\): \[\]\n"
        r"axioms in closure: #\[([^\]]+)\]\n"
        r"kernel replay into an empty environment: OK in (\d+) ms\n"
        rf"challenge {target} type == solution {target} type: true\n"
        r"statement closure: ([1-9]\d*) constants, "
        r"identical in challenge and solution: true #\[\]\n"
        r"RESULT: PASS\n",
        kernel,
    )
    require(matched, f"missing, duplicate or negative kernel record {n} {name}")
    imported, load_ms, proof, counts, axioms, ms, statement = matched.groups()
    kinds = re.findall(r"\(([a-z]+), ([1-9]\d*)\)", counts)
    require(", ".join(f"({k}, {v})" for k, v in kinds) == counts, "closure detail")
    require(len(dict(kinds)) == len(kinds), "duplicate constant kind")
    require(
        dict(kinds).keys()
        <= {"def", "theorem", "opaque", "inductive", "ctor", "rec", "quot", "axiom"}
        and dict(kinds).get("axiom") == "3"
        and "theorem" in dict(kinds),
        "closure kinds and axiom count",
    )
    require(
        sum(int(v) for k, v in kinds) == int(proof) <= int(imported), "closure size"
    )
    require(0 < int(statement) <= int(proof), "statement size")
    require(sorted(axioms.split(", ")) == sorted(AXIOMS), "closure axioms")
    report = re.fullmatch(rf"'{target}' depends on axioms: \[([^\]\n]+)\]\n", printed)
    require(
        report and sorted(report[1].split(", ")) == sorted(AXIOMS),
        "exact printed axioms",
    )
    return {
        "target": name,
        "proof": int(proof),
        "statement": int(statement),
        "ms": int(ms),
        "imported": int(imported),
        "import_ms": int(load_ms),
    }


def preflight(kernel: str) -> None:
    """Require a successful replay of the known core theorem."""
    require(
        re.fullmatch(
            rf"lean_version: 4\.33\.1 \({LEAN}\)\n"
            r"imported Init\.Core with [1-9]\d* constants in \d+ ms\n"
            r"closure of Nat\.add_zero: [1-9]\d* constants \[[^\n]+\]\n"
            r"unsafe or partial constants in closure \(not replayed by Environment\.replay\): \[\]\n"
            r"axioms in closure: #\[\]\n"
            r"kernel replay into an empty environment: OK in \d+ ms\n"
            r"challenge Nat\.add_zero type == solution Nat\.add_zero type: true\n"
            r"statement closure: [1-9]\d* constants, identical in challenge and solution: true #\[\]\n"
            r"RESULT: PASS\n",
            kernel,
        ),
        "kernel",
    )


def validate(phase: str, work: Path, number: str, assets: Path = ASSETS) -> None:
    """Check each transition without writing any file in the held source."""
    require(number in SUBJECTS, "unexpected problem")
    commit, root, solution, target, _ = SUBJECTS[number]
    archive = assets / f"erdos_{number}_formalization.tar.gz"
    comparison_dir = assets / "comparator"
    folder = work / "project"
    project = folder / root
    if phase == "preflight":
        preflight((work / "preflight.replay.log").read_bytes().decode())
        return
    require(
        phase in ("extract", "before", "prepare", "comparator", "after"),
        "unexpected phase",
    )
    if phase == "extract":
        folder.mkdir()
        with tarfile.open(archive) as tree:
            require(tree.pax_headers.get("comment") == commit, "archive commit")
            for item in tree:
                p = Path(item.name)
                require(
                    (item.isdir() or item.isfile())
                    and not p.is_absolute()
                    and not {".git", ".lake", ".."}.intersection(p.parts),
                    item.name,
                )
            tree.extractall(folder, filter="data")
    compared = phase in ("comparator", "after")
    validate_source(folder, project, archive, commit, compared)
    print(f"Sources match the held archive of {commit}")
    if not compared:
        require(
            not any(not path.is_dir() for path in (project / ".lake/build").rglob("*")),
            "project build before Comparator",
        )
    if phase != "extract":
        manifest = json.loads((project / "lake-manifest.json").read_bytes())
        names = {p["name"] for p in manifest["packages"]}
        actual = {p.name for p in (project / ".lake/packages").iterdir()}
        require(len(names) == 9 and names == actual, "project package inventory")
    config = json.loads((comparison_dir / "comparator.json").read_bytes())
    expected = {
        "challenge_module": "Challenge",
        "solution_module": solution,
        "theorem_names": [target],
        "definition_names": [],
        "permitted_axioms": AXIOMS,
        "enable_nanoda": False,
    }
    require(
        config == expected and config["enable_nanoda"] is False,
        "unexpected Comparator configuration",
    )
    require(
        (comparison_dir / "LICENSE").read_bytes() == (folder / "LICENSE").read_bytes(),
        "license",
    )
    if phase == "prepare":
        for name in ("Challenge.lean", "comparator.json"):
            with (project / name).open("xb") as out:
                out.write((comparison_dir / name).read_bytes())
        with (project / "lakefile.toml").open("ab") as out:
            out.write(EXTRA)
        validate_source(folder, project, archive, commit, True)
        print(f"Sources match the held archive of {commit}")
    if compared:
        comparison(number, (work / "comparator.log").read_bytes().decode())
    if phase == "after":
        replay(
            number,
            (work / f"{target}.replay.log").read_bytes().decode(),
            (work / f"{target}.axioms.log").read_bytes().decode(),
        )
        print(f"Validated replay and printed axioms for {solution} / {target}")


if __name__ == "__main__":
    step, directory, problem = sys.argv[1:]
    validate(step, Path(directory), problem)
