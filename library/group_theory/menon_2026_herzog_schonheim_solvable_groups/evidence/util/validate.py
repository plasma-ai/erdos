"""Check the complete, unchanged 274 tree and raw output of every verifier."""

from __future__ import annotations

import io
import json
import os
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

PIN = "d701decf37c225a3e5326fade4bd92121b1f93d4"
LEAN = "11acb17ec6b07a8f9e9173e6845197929540936b"
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
TARGETS = [
    "Erdos274.Palomar.herzog_schonheim_solvable",
    "Erdos274.Palomar.erdos_274_solvable",
]
TOOLS = {
    "comparator": "32bd61da1d68fbaa310234964e9b820b03a0f82f",
    "lean4export": "6cea97789dc088ea47fcea15692db85685aedac5",
}
INFO = {
    "targets": TARGETS,
    "placeholders": [67, 76],
    "lean_revision": LEAN,
    "solution_module": "Solution",
    "toolchain": "leanprover/lean4:v4.35.0-rc2",
}
BODIES = [
    "Identical ExactCovering and five-field constructor",
    TARGETS[0]
    + " has matching type and level parameters and uses Erdos274.herzog_schonheim.variants.solvable",
    TARGETS[1]
    + " has matching type and level parameters and uses Erdos274.erdos_274.variants.solvable",
]


def require(valid: bool, reason: str) -> None:
    if not valid:
        raise SystemExit(reason)


def git(path: Path, *args: str, data: bytes = b"") -> str:
    """Run local Git plumbing with no hooks, lazy reads or remote transports."""
    command = [
        "git",
        "--no-optional-locks",
        "-C",
        str(path),
        "-c",
        "core.hooksPath=/dev/null",
        "-c",
        "core.fsmonitor=false",
        *args,
    ]
    result = subprocess.run(
        command,
        input=data,
        capture_output=True,
        check=False,
        env=dict(
            os.environ,
            GIT_ALLOW_PROTOCOL="",
            GIT_NO_LAZY_FETCH="1",
            GIT_CONFIG_GLOBAL="",
            GIT_CONFIG_NOSYSTEM="1",
            GIT_TERMINAL_PROMPT="0",
            GIT_NO_REPLACE_OBJECTS="1",
            GIT_LFS_SKIP_SMUDGE="1",
        ),
    )
    if result.returncode:
        raise SystemExit(f"Failed {command}: {result.stderr!r}")
    return result.stdout.decode().strip()


def unpack(data: bytes) -> dict[str, tuple[bytes, bool]]:
    result = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as tree:
        require(tree.pax_headers.get("comment") == PIN, "Wrong archive revision")
        for item in tree:
            path = Path(item.name)
            require(
                not path.is_absolute()
                and str(path) == item.name
                and not {".git", ".lake", ".."} & set(path.parts)
                and item.name not in result
                and (item.isdir() or item.isfile()),
                "Unexpected archive member " + item.name,
            )
            if item.isfile():
                result[item.name] = (
                    tree.extractfile(item).read(),
                    bool(item.mode & 0o111),
                )
    require(len(result) == 51, "Missing archive member")
    return result


def verify(work: Path, phase: str) -> None:
    here = Path(__file__).resolve().parent
    archive = here.parent / "assets/erdos_274_formalization.tar.gz"
    files = unpack(archive.read_bytes())
    project = work / "src"
    require(project.is_dir() and not project.is_symlink(), "Invalid project")
    for path in [project / ".lake", project / ".lake/packages"]:
        require(path.is_dir() and not path.is_symlink(), "Invalid Lake directory")
    if phase == "before":
        require(not (project / ".lake/build").exists(), "Existing project build")
    packages = json.loads(files["lake-manifest.json"][0])["packages"]

    def walk(folder):
        for path in folder.iterdir():
            if path == project / ".lake":
                continue
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                walk(path)
                continue
            name = path.relative_to(project).as_posix()
            require(
                stat.S_ISREG(mode)
                and files.pop(name, None) == (path.read_bytes(), bool(mode & 0o111)),
                "Changed source " + name,
            )

    walk(project)
    require(not files, "Incomplete source")
    base = project / ".lake/packages"
    require(
        {p.name for p in base.iterdir()} == {p["name"] for p in packages},
        "Package inventory",
    )

    def check(path: Path, rev: str, url: str):
        require(
            not path.is_symlink() and (path / ".git").is_dir(), f"Package link {path}"
        )
        require(
            git(path, "rev-parse", "HEAD") == rev
            and git(path, "remote", "get-url", "origin").removesuffix(".git")
            == url.removesuffix(".git"),
            f"Package identity {path}",
        )
        git(path, "diff", "--quiet", "HEAD", "--")
        print("Pinned", phase, path.relative_to(work), rev)

    for p in packages:
        check(base / p["name"], p["rev"], p["url"])
    tools = work / "tools"
    for name, rev in TOOLS.items():
        path = tools / name
        check(path, rev, "https://github.com/leanprover/" + name)
        require(
            (path / "lean-toolchain").read_text().strip() == INFO["toolchain"],
            "Toolchain drift",
        )
    check(
        tools / "comparator/.lake/packages/lean4export",
        TOOLS["lean4export"],
        "https://github.com/leanprover/lean4export",
    )
    print("Verified unchanged source", phase, PIN)


def placeholders(info: dict) -> list[str]:
    return [
        f"warning: Challenge.lean:{line}:8: declaration uses `sorry`"
        for line in info["placeholders"]
    ]


def comparator(info: dict, lines: list[str]) -> None:
    """Check the complete ordered exports including the pinned Comparator's primitives."""
    names = ", ".join(info["targets"] + AXIOMS)
    terms = (
        "Quot, Quot.mk, Quot.lift, Quot.ind, "
        + names
        + ", Nat.add, Nat.sub, Nat.mul, Nat.pow, Nat.gcd, Nat.div, Nat.mod, "
        "Nat.beq, Nat.ble, Nat.land, Nat.lor, Nat.xor, Nat.shiftLeft, Nat.shiftRight, "
        "String.ofList, Char.ofNat, List, eagerReduce, Nat, String, "
        "String.mk, Char, optParam, autoParam, semiOutParam, outParam"
    )
    jobs = [
        s
        for s in lines
        if re.fullmatch(r"Build completed successfully \([1-9]\d* jobs\)\.", s)
    ]
    require(len(jobs) == 2, "Missing successful build counts")
    for module in ("Challenge", "Solution"):
        built = [
            i for i, s in enumerate(lines) if re.search(rf"\] Built {module} \(", s)
        ]
        start = "Building " + module
        export = f"Exporting #[{terms}] from {module}"
        require(
            len(built) == 1
            and start in lines
            and export in lines
            and lines.index(start) < built[0] < lines.index(export),
            f"Missing fresh build of {module}",
        )
    markers = [
        "Building Challenge",
        *placeholders(info),
        jobs[0],
        f"Exporting #[{terms}] from Challenge",
        "Building Solution",
        jobs[1],
        f"Exporting #[{terms}] from Solution",
        "Running Lean default kernel on solution.",
        "Lean default kernel accepts the solution",
        "Your solution is okay!",
    ]
    actual = [
        line
        for line in lines
        if line.startswith(
            (
                "Building ",
                "Build completed",
                "Exporting ",
                "Running nanoda",
                "nanoda kernel ",
                "Running Lean default kernel",
                "Lean default kernel ",
                "Your solution ",
            )
        )
        or "sorry" in line.casefold()
    ]
    require(actual == markers, "Incorrect exports, verdicts or placeholder warnings")
    require(
        not any(
            re.search(
                r"THIS IS NOT REAL LANDRUN|kernel reject|^error:|^panic\b|^fatal:",
                s,
                re.IGNORECASE,
            )
            for s in lines
        ),
        "Comparator reported a failure",
    )


def replay(info: dict, name: str, lines: list[str]) -> dict:
    """Parse every reader line. Never infer closure safety from a success marker alone."""
    test = name == "Nat.add_zero"
    solution = "Init.Core" if test else info["solution_module"]
    version = info["toolchain"].split(":v")[1]
    target = re.escape(name)
    patterns = [
        re.escape(f"lean_version: {version} ({info['lean_revision']})"),
        rf"imported {re.escape(solution)} with [1-9]\d* constants in \d+ ms",
        rf"closure of {target}: ([1-9]\d*) constants \[(.*)\]",
        re.escape(
            "unsafe or partial constants in closure (not replayed by Environment.replay): []"
        ),
        r"axioms in closure: #\[(.*)\]",
        r"kernel replay into an empty environment: OK in (\d+) ms",
        rf"challenge {target} type == solution {target} type: true",
        r"statement closure: ([1-9]\d*) constants, identical in challenge and solution: true #\[\]",
        "RESULT: PASS",
    ]
    require(len(lines) == len(patterns), f"Unexpected replay length {name}")
    captures = []
    for line, pattern in zip(lines, patterns, strict=True):
        require("sorry" not in line.casefold(), "sorryAx in proof closure")
        m = re.fullmatch(pattern, line)
        require(m is not None, f"Invalid replay {line}")
        captures.extend(m.groups())
    proof, kinds, axioms, ms, statement = captures
    counts = re.findall(r"\((\w+), (\d+)\)", kinds)
    require(
        ", ".join(f"({k}, {n})" for k, n in counts) == kinds
        and set(dict(counts))
        <= {"inductive", "opaque", "axiom", "ctor", "def", "theorem", "rec", "quot"}
        and len(dict(counts)) == len(counts)
        and sum(int(n) for _, n in counts) == int(proof)
        and int(dict(counts).get("axiom", 0)) == (0 if test else 3),
        "Wrong closure counts",
    )
    require(
        (not axioms) if test else sorted(axioms.split(", ")) == sorted(AXIOMS),
        f"Unexpected closure axioms {axioms}",
    )
    return {
        "target": name,
        "proof": int(proof),
        "statement": int(statement),
        "ms": int(ms),
    }


def axioms(name: str, lines: list[str]) -> None:
    require(len(lines) == 1, "Unexpected axiom output length")
    m = re.fullmatch(rf"'{re.escape(name)}' depends on axioms: \[([^\]]*)\]", lines[0])
    require(
        m is not None
        and sorted(m[1].split(", ")) == sorted(AXIOMS)
        and "sorry" not in lines[0].casefold(),
        f"Unexpected printed axioms {lines}",
    )


def main() -> None:
    directory, phase = sys.argv[1:]
    require(phase in ("before", "comparison", "after"), "Bad phase")
    work = Path(directory)
    verify(work, phase)

    def lines(name):
        return (work / (name + ".log")).read_text().splitlines()

    if phase != "before":
        comparator(INFO, lines("comparator"))
    if phase == "after":
        replay(INFO, "Nat.add_zero", lines("preflight"))
        require(lines("types") == BODIES, "Header comparison")
        reports = lines("axioms")
        for name, report in zip(TARGETS, reports, strict=True):
            replay(INFO, name, lines(name))
            axioms(name, [report])
            print("Checked full replay and separate axiom print", name)


if __name__ == "__main__":
    main()
