"""Restore a held source and enforce its complete source, package and log invariants."""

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

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / "assets"
INFO = {
    "number": "1041",
    "rev": "0ee31b3a99ef93d2b679a427b474b23710597bad",
    "targets": [
        "Erdos1041.Counterexample.erdos1041_counterexample",
        "Erdos1041.Counterexample.erdos1041_counterexample_hausdorff",
        "Erdos1041.Counterexample.erdos1041_hausdorff_answer_false",
    ],
    "toolchain": "leanprover/lean4:v4.29.1",
    "lean_revision": "f72c35b3f637c8c6571d353742168ab66cc22c00",
    "solution_module": "Solution",
    "challenge_module": "Challenge",
    "placeholders": [43, 55, 64],
    "packages": [
        {
            "url": "https://github.com/leanprover-community/mathlib4",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "5e932f97dd25535344f80f9dd8da3aab83df0fe6",
            "name": "mathlib",
            "manifestFile": "lake-manifest.json",
            "inputRev": "v4.29.1",
            "inherited": False,
            "configFile": "lakefile.lean",
        },
        {
            "url": "https://github.com/leanprover-community/plausible",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "83e90935a17ca19ebe4b7893c7f7066e266f50d3",
            "name": "plausible",
            "manifestFile": "lake-manifest.json",
            "inputRev": "main",
            "inherited": True,
            "configFile": "lakefile.toml",
        },
        {
            "url": "https://github.com/leanprover-community/LeanSearchClient",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "c5d5b8fe6e5158def25cd28eb94e4141ad97c843",
            "name": "LeanSearchClient",
            "manifestFile": "lake-manifest.json",
            "inputRev": "main",
            "inherited": True,
            "configFile": "lakefile.toml",
        },
        {
            "url": "https://github.com/leanprover-community/import-graph",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "48d5698bc464786347c1b0d859b18f938420f060",
            "name": "importGraph",
            "manifestFile": "lake-manifest.json",
            "inputRev": "main",
            "inherited": True,
            "configFile": "lakefile.toml",
        },
        {
            "url": "https://github.com/leanprover-community/ProofWidgets4",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "4dd0959c44d1af0462bd604d0f87c5781307d709",
            "name": "proofwidgets",
            "manifestFile": "lake-manifest.json",
            "inputRev": "v0.0.95+lean-v4.29.1",
            "inherited": True,
            "configFile": "lakefile.lean",
        },
        {
            "url": "https://github.com/leanprover-community/aesop",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "7152850e7b216a0d409701617721b6e469d34bf6",
            "name": "aesop",
            "manifestFile": "lake-manifest.json",
            "inputRev": "master",
            "inherited": True,
            "configFile": "lakefile.toml",
        },
        {
            "url": "https://github.com/leanprover-community/quote4",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "707efb56d0696634e9e965523a1bbe9ac6ce141d",
            "name": "Qq",
            "manifestFile": "lake-manifest.json",
            "inputRev": "master",
            "inherited": True,
            "configFile": "lakefile.toml",
        },
        {
            "url": "https://github.com/leanprover-community/batteries",
            "type": "git",
            "subDir": None,
            "scope": "leanprover-community",
            "rev": "756e3321fd3b02a85ffda19fef789916223e578c",
            "name": "batteries",
            "manifestFile": "lake-manifest.json",
            "inputRev": "main",
            "inherited": True,
            "configFile": "lakefile.toml",
        },
        {
            "url": "https://github.com/leanprover/lean4-cli",
            "type": "git",
            "subDir": None,
            "scope": "leanprover",
            "rev": "7802da01beb530bf051ab657443f9cd9bc3e1a29",
            "name": "Cli",
            "manifestFile": "lake-manifest.json",
            "inputRev": "v4.29.0",
            "inherited": True,
            "configFile": "lakefile.toml",
        },
    ],
    "count": 22,
    "assembly": ["Solution.lean", "append.toml"],
    "archives": {
        "source.tar.gz": {
            "rev": "0ee31b3a99ef93d2b679a427b474b23710597bad",
            "file": "erdos_1041_formalization.tar.gz",
            "count": 19,
        }
    },
    "tools": {
        "comparator": "789279735fe44c1c05dc54bb9f46ba4d9b8c7611",
        "lean4export": "6f4e21dd70c3c11d7fbd07d39e3192792c657448",
    },
    "source_paths": [
        "LICENSE",
        "REUSE.toml",
        "lake-manifest.json",
        "lakefile.toml",
        "lean-toolchain",
        "lean/ErdosProblems/Erdos1041/Counterexample/Algebra.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/Assembly.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/BarrierAlgebra.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/BarrierCertificates.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/BarrierGraphs.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/BarrierSigns.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/Bottleneck.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/CatalogueAdapter.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/Components.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/Defs.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/HausdorffLength.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/InstanceBarriers.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/InstanceConnectivity.lean",
        "lean/ErdosProblems/Erdos1041/Counterexample/InstanceCritical.lean",
    ],
}
WORK = Path(sys.argv[2]).resolve(strict=True)
PROJECT = WORK / "project"
PACKAGES = PROJECT / ".lake/packages"
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]

PREFIX = "Erdos1041.Counterexample."
SCALARS = ["f", "ρ", "ε", "a", "b", "c", "A", "B", "Cconst", "s", "t"]
DEFINITIONS = [["pathLength", *SCALARS], ["Omega", *SCALARS], ["fcLength"]]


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


def unpack(meta: dict, data: bytes) -> dict[str, bytes]:
    files = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as stream:
        require(stream.pax_headers["comment"] == meta["rev"], "Wrong archive revision")
        for item in stream:
            name = Path(item.name)
            require(
                not name.is_absolute()
                and str(name) == item.name
                and not {".git", ".lake", ".."} & set(name.parts)
                and (item.isdir() or (item.isfile() and not item.mode & 0o111))
                and item.name not in files,
                f"Unsafe source path {name}",
            )
            if item.isfile():
                files[item.name] = stream.extractfile(item).read()
    require(len(files) == meta["count"], "Wrong source count")
    return files


def assemble(info: dict, held: dict[str, bytes]) -> dict[str, bytes]:
    """Rebuild a source-only project in memory. Use the held archives and assembly inputs."""
    files = unpack(info["archives"]["source.tar.gz"], held["source.tar.gz"])
    require(
        files["LICENSE"] == (ASSETS / "comparator/LICENSE").read_bytes(),
        "License mismatch",
    )
    require(
        (ASSETS / "comparator/LICENSE-FormalConjectures").is_file(), "Missing FC terms"
    )
    require(sorted(files) == info["source_paths"], "Source paths differ")
    files["lakefile.toml"] += held["append.toml"]
    files["Solution.lean"] = held["Solution.lean"]
    for name in ("Challenge.lean", "comparator.json"):
        files[name] = held[name]
    require(len(files) == info["count"], "Wrong assembled project size")
    require(
        files["lean-toolchain"].decode().strip() == info["toolchain"], "Wrong toolchain"
    )
    manifest = json.loads(files["lake-manifest.json"])
    require(
        manifest["packages"] == info["packages"] and len(info["packages"]) == 9,
        "Changed package records",
    )
    config = json.loads(files["comparator.json"])
    require(
        config
        == {
            "challenge_module": "Challenge",
            "solution_module": "Solution",
            "theorem_names": info["targets"],
            "definition_names": [],
            "permitted_axioms": AXIOMS,
            "enable_nanoda": False,
        }
        and config["enable_nanoda"] is False,
        "Unexpected comparison policy",
    )
    return files


def rows(folder: Path) -> dict:
    packages = json.loads((folder / "lake-manifest.json").read_bytes())["packages"]
    data = {p["name"]: p for p in packages}
    require(len(data) == len(packages), "Duplicate package name")
    return data


def restore(info: dict) -> None:
    files = assemble(info, read_held(info))
    PROJECT.mkdir()
    for name, content in files.items():
        path = PROJECT / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as f:
            f.write(content)
    print("Verified assembled inventory", len(files), info["rev"])
    PACKAGES.mkdir(parents=True)


def read_held(info: dict) -> dict[str, bytes]:
    sources = {
        name: (ASSETS / meta["file"]).read_bytes()
        for name, meta in info["archives"].items()
    }
    for name in info["assembly"]:
        sources[name] = (ASSETS / "assembly" / name).read_bytes()
    for name in ("Challenge.lean", "comparator.json"):
        sources[name] = (ASSETS / "comparator" / name).read_bytes()
    return sources


def verify_packages(folder: Path, info: dict, phase: str) -> None:
    root = folder / ".lake/packages"
    packages = rows(folder)
    actual = {p.name for p in root.iterdir()} if root.exists() else set()
    require(actual == packages.keys(), f"Wrong package set {folder}")
    for name, row in packages.items():
        path = root / name
        require(
            not path.is_symlink() and (path / ".git").is_dir(),
            f"Wrong package type {path}",
        )
        head = git(path, "rev-parse", "HEAD")
        origin = git(path, "remote", "get-url", "origin")
        require(
            head == row["rev"]
            and origin.removesuffix(".git") == row["url"].removesuffix(".git"),
            f"Package identity mismatch {path}",
        )
        git(path, "diff", "--quiet", "HEAD", "--")
        if folder == PROJECT:
            require(
                (path / "LICENSE").is_file(),
                f"Package license differs {name}",
            )
        elif folder.name == "comparator":
            require(
                name == "lean4export"
                and head == "9fb131bb100eb32ccf6836f14e4f8328d13b6792",
                "Unexpected Comparator parser dependency",
            )
        print("Package", phase, folder.name, name, head)


def verify_tree(info: dict, phase: str) -> None:
    expected = assemble(info, read_held(info))

    def walk(folder: Path) -> None:
        for path in folder.iterdir():
            mode = path.lstat().st_mode
            if stat.S_ISDIR(mode):
                if path != PROJECT / ".lake":
                    walk(path)
            else:
                name = path.relative_to(PROJECT).as_posix()
                require(
                    stat.S_ISREG(mode)
                    and not mode & 0o111
                    and expected.pop(name, None) == path.read_bytes(),
                    f"Source changed {path}",
                )

    walk(PROJECT)
    require(not expected and (PROJECT / ".lake").is_dir(), "Missing source files")
    if phase in ("fetched", "before"):
        require(not (PROJECT / ".lake/build").exists(), "Existing project build")
    for folder in (PROJECT, WORK / "tools/comparator", WORK / "tools/lean4export"):
        if folder != PROJECT:
            require(
                git(folder, "rev-parse", "HEAD") == info["tools"][folder.name],
                "Wrong tool pin",
            )
            git(folder, "diff", "--quiet", "HEAD", "--")
            require((folder / "LICENSE").is_file(), "Missing tool license")
        verify_packages(folder, info, phase)
    print("Source and dependency integrity", phase, info["rev"])


def bodies(info: dict) -> list[str]:
    return [
        f"{target} reaches {name} with identical universe parameters, type and body"
        for target, names in zip(info["targets"], DEFINITIONS, strict=True)
        for name in [PREFIX + field for field in names]
    ]


def placeholders(info: dict) -> list[str]:
    return [
        f"warning: Challenge.lean:{line}:8: declaration uses `sorry`"
        for line in info["placeholders"]
    ]


def comparator(info: dict, lines: list[str]) -> None:
    """Check the complete ordered exports including the pinned Comparator's primitives."""
    names = ", ".join(info["targets"] + AXIOMS)
    terms = (
        names + ", Nat.add, Nat.sub, Nat.mul, Nat.pow, Nat.gcd, Nat.div, Nat.mod, "
        "Nat.beq, Nat.ble, Nat.land, Nat.lor, Nat.xor, Nat.shiftLeft, Nat.shiftRight, "
        "String.ofList, Char.ofNat, List, eagerReduce"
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
                r"kernel rejected|^error:|^panic:|^fatal:",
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


def raw(lines: list[str], targets: list[str]) -> list[str]:
    if sum(bool(re.fullmatch(r"== \S+ done", line)) for line in lines) != 1:
        raise SystemExit("Check did not reach the end")
    fatal = re.compile(
        r"panic|backtrace|stack trace|traceback|exception|fatal|\berror\b|"
        r"\bfail(?:ed|ure)?\b|segmentation fault|\bkilled\b|assertion failed|"
        r"\babort(?:ed)?\b|permission denied|command not found|"
        r"timed out|operation not permitted|kernel rejected|"
        r"duplicate normalized declaration name|no such recursor|"
        r"no such constructor|sorryAx|unsafe or partial constants in closure .*: \[[^]]+",
        re.IGNORECASE,
    )
    batches = []
    allowed = [
        "Checked statement closure and excluded sorryAx and all other unauthorized axioms "
        + t
        for t in targets
    ]
    if [s for s in lines if s in allowed] != allowed:
        raise SystemExit("Missing axiom checks")
    for i, line in enumerate(lines, 1):
        if line in allowed:
            continue
        if fatal.search(line) or re.search(r"[\x00-\x08\x0b-\x1f\x7f]", line):
            raise SystemExit(f"Unexpected diagnostic on line {i}")
        if line.startswith("Batch coverage "):
            batches.append(line.removeprefix("Batch coverage "))
    if len(batches) != 5 or batches[:2] != [
        "Nat.add_zero 31 in 1 calls",
        "Probe 45 in 5 calls",
    ]:
        raise SystemExit("Unexpected replay coverage")
    for record, target, (proof, statement) in zip(
        batches[2:], targets, [(52300, 3337), (52563, 3388), (52680, 3706)], strict=True
    ):
        m = re.fullmatch(rf"{re.escape(target)} {proof} in ([1-9]\d*) calls", record)
        if m is None or int(m[1]) < 4:
            raise SystemExit(f"Wrong batch coverage for {target}")
        prefix = f"REPLAY {target} "
        rows = [s.removeprefix(prefix) for s in lines if s.startswith(prefix)]
        if (
            len(rows) != 9
            or not rows[2].startswith(f"closure of {target}: {proof} constants [")
            or rows[7]
            != f"statement closure: {statement} constants, identical in challenge and solution: true #[]"
        ):
            raise SystemExit(f"Wrong proof or statement closure for {target}")
    return batches


def main() -> None:
    phase, _ = sys.argv[1:]
    require(
        phase in ("extract", "fetched", "before", "comparator", "after", "transcript")
        and os.getuid() != 0,
        "Unexpected execution context",
    )
    info = INFO
    if phase == "transcript":
        lines = (WORK / "check.log").read_text().splitlines()
        require(
            lines and re.fullmatch(r"== \S+ done", lines[-1]), "Missing final marker"
        )
        if sys.platform != "darwin":
            require(
                not any("THIS IS NOT REAL LANDRUN" in s.upper() for s in lines),
                "Expected real Landrun",
            )
        raw(lines, info["targets"])
        return
    if phase == "extract":
        restore(info)
        return
    verify_tree(info, phase)
    if phase != "fetched":
        replay(info, "Nat.add_zero", (WORK / "preflight.log").read_text().splitlines())
    if phase in ("comparator", "after"):
        comparator(info, (WORK / "comparator.log").read_text().splitlines())
    if phase == "after":
        require(
            (WORK / "definitions.log").read_text().splitlines() == bodies(info),
            "Wrong definition checks",
        )
        for target in info["targets"]:
            replay(
                info, target, (WORK / (target + ".replay.log")).read_text().splitlines()
            )
            axioms(target, (WORK / (target + ".axioms.log")).read_text().splitlines())
            print(
                "Checked statement closure and excluded sorryAx and all other unauthorized axioms",
                target,
            )


if __name__ == "__main__":
    main()
