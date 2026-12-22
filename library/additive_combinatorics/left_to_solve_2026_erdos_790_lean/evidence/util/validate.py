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
    "number": "790",
    "rev": "b30a2461d03f943f0c574537237cf39e61aa3a4e",
    "targets": [
        "Erdos790Short.lower",
        "OMA.disproof",
        "OMA.E790.main",
        "OMA.ratio",
        "OMA.near_linear",
    ],
    "toolchain": "leanprover/lean4:v4.33.1",
    "lean_revision": "819816b2e0a3bf405af45ae5c7af2491d8f5bee6",
    "solution_module": "Solution",
    "challenge_module": "Challenge",
    "placeholders": [44, 48, 53, 56, 60],
    "solution_files": [
        "proofs/Erdos790.erdos_790.parts.iii.lean",
        "proofs/Erdos790.erdos_790.variants.upper_bound.lean",
        "proofs/Erdos790.erdos_790.parts.ii.lean",
        "proofs/Erdos790.erdos_790.variants.near_linear.lean",
    ],
    "packages": [
        {
            "configFile": "lakefile.lean",
            "inherited": False,
            "inputRev": "v4.33.1",
            "manifestFile": "lake-manifest.json",
            "name": "mathlib",
            "rev": "0df444a360eaa60ab8c11dca51a86af692955474",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/mathlib4",
        },
        {
            "configFile": "lakefile.toml",
            "inherited": True,
            "inputRev": "main",
            "manifestFile": "lake-manifest.json",
            "name": "plausible",
            "rev": "b7eb3304aeae834b12dda98993a37f6a41f6f0bb",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/plausible",
        },
        {
            "configFile": "lakefile.toml",
            "inherited": True,
            "inputRev": "main",
            "manifestFile": "lake-manifest.json",
            "name": "LeanSearchClient",
            "rev": "5f4d51b81cbd3f6b32b156bfad9056621a040404",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/LeanSearchClient",
        },
        {
            "configFile": "lakefile.toml",
            "inherited": True,
            "inputRev": "main",
            "manifestFile": "lake-manifest.json",
            "name": "importGraph",
            "rev": "16f02aa7642864af59f1ff0e384a015994db9118",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/import-graph",
        },
        {
            "configFile": "lakefile.lean",
            "inherited": True,
            "inputRev": "main",
            "manifestFile": "lake-manifest.json",
            "name": "proofwidgets",
            "rev": "4be2e3d5087eeb272cf5a8853b8f9dd025ef5957",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/ProofWidgets4",
        },
        {
            "configFile": "lakefile.toml",
            "inherited": True,
            "inputRev": "master",
            "manifestFile": "lake-manifest.json",
            "name": "aesop",
            "rev": "3448c0bcc5ce01b2d1546e483ec3620e32df3d0e",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/aesop",
        },
        {
            "configFile": "lakefile.toml",
            "inherited": True,
            "inputRev": "master",
            "manifestFile": "lake-manifest.json",
            "name": "Qq",
            "rev": "92c15be17b7caf78c2ad767ec40f89052d908d81",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/quote4",
        },
        {
            "configFile": "lakefile.toml",
            "inherited": True,
            "inputRev": "main",
            "manifestFile": "lake-manifest.json",
            "name": "batteries",
            "rev": "4488d40d070b9700d4d5a6aa342f0d40c31b2a2d",
            "scope": "leanprover-community",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover-community/batteries",
        },
        {
            "configFile": "lakefile.toml",
            "inherited": True,
            "inputRev": "v4.33.0",
            "manifestFile": "lake-manifest.json",
            "name": "Cli",
            "rev": "6130a47896ce867c6a4a55373441e59e565bad0f",
            "scope": "leanprover",
            "subDir": None,
            "type": "git",
            "url": "https://github.com/leanprover/lean4-cli",
        },
    ],
    "count": 300,
    "assembly": [
        "ATTRIBUTION",
        "LowerSuffix.lean",
        "NOTICE-He",
        "Solution.lean",
        "append.toml",
    ],
    "archives": {
        "fc.tar.gz": {
            "rev": "9097e2f90e66d2f6244209cb1c07f7120d17ec53",
            "file": "formal_conjectures.tar.gz",
            "count": 292,
        },
        "source.tar.gz": {
            "rev": "b30a2461d03f943f0c574537237cf39e61aa3a4e",
            "file": "erdos_790_formalization.tar.gz",
            "count": 6,
        },
    },
}
WORK = Path(sys.argv[2]).resolve(strict=True)
PROJECT = WORK / "project"
PACKAGES = PROJECT / ".lake/packages"
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]

DEFINITIONS = {
    "790": ["Erdos790.l", "Erdos790.Guarantees", "Erdos790.DistinctSubsetSumFree"],
}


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
    n = info["number"]
    source = unpack(info["archives"]["source.tar.gz"], held["source.tar.gz"])
    names = info["solution_files"]
    if n == "789":
        files = source.copy()
    else:
        files = unpack(info["archives"]["fc.tar.gz"], held["fc.tar.gz"])
        require(files["LICENSE"] == source["LICENSE"], "License mismatch")
        files["NOTICE"] = source["NOTICE"]
    files["lakefile.toml"] += held["append.toml"]
    files["Solution.lean"] = held["Solution.lean"]
    if n == "790":
        lower = source[names[0]]
        suffix = held["LowerSuffix.lean"]
        require(
            suffix.count(b"Erdos790Short.l_lower_log_sq n hn") == 1,
            "Missing lower alias",
        )
        for name, new in zip(
            names[2:], [b"OMA.ratio", b"OMA.near_linear"], strict=True
        ):
            lines = source[name].splitlines(keepends=True)
            proof = b"".join(lines[337:])
            require(
                lines[3:337] == lower.splitlines(keepends=True)[3:337]
                and proof.startswith(b"theorem OMA.solution :")
                and suffix.count(proof.replace(b"OMA.solution", new, 1)) == 1,
                f"Changed shared proof or alias {name}",
            )
        files["Solution/Lower.lean"] = lower + suffix
        files["Solution/Upper.lean"] = source[names[1]]
        for name in ("ATTRIBUTION", "NOTICE-He"):
            files[name] = held[name]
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
                and head == "b18d673bd29b476466a51a3be1012df2ed322b10",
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
        verify_packages(folder, info, phase)
    print("Source and dependency integrity", phase, info["rev"])


def bodies(info: dict) -> list[str]:
    return [
        f"{target} reaches {name} with identical universe parameters, type and body"
        for target in info["targets"]
        for name in DEFINITIONS[info["number"]]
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
        "Nat, String, String.mk, Char, Quot, Quot.mk, Quot.lift, Quot.ind, "
        + names
        + ", Nat.add, Nat.sub, Nat.mul, Nat.pow, Nat.gcd, Nat.div, Nat.mod, "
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
                r"THIS IS NOT REAL LANDRUN|kernel rejected|^error:|^panic:|^fatal:",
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
    phase, _ = sys.argv[1:]
    require(
        phase in ("extract", "fetched", "before", "comparator", "after")
        and os.getuid() != 0,
        "Unexpected execution context",
    )
    info = INFO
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
