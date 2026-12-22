"""Restore a held source and enforce its complete source, package and log invariants."""

from __future__ import annotations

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
    "number": "883",
    "rev": "7309ba560c2096927bc793d872201b6924f1f811",
    "toolchain": "leanprover/lean4:v4.33.1",
    "solution_module": "Erdos883.Main",
    "challenge_module": "Challenge",
    "targets": ["Erdos883.erdos_883.parts.i", "Erdos883.erdos_883.parts.ii"],
}
WORK = Path(sys.argv[2]).resolve(strict=True)
PROJECT = WORK / "project"
PACKAGES = PROJECT / ".lake/packages"
AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
PNT = "PrimeNumberTheoremAnd"
H = "Erdos824.h occurs in the statement and its universe parameters, type and body agree"
EXTRA = (
    "BombieriVinogradov",
    "Robin1984",
    PNT,
    "leancert",
    "checkdecls",
    "LeanArchitect",
)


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
            GIT_LFS_SKIP_SMUDGE="1",
        ),
    )
    if result.returncode:
        raise SystemExit(f"Failed {command}: {result.stderr!r}")
    return result.stdout.decode().strip()


def archive(path: Path) -> dict[str, tuple[bytes, bool]]:
    files = {}
    with tarfile.open(path) as stream:
        for item in stream:
            name = Path(item.name)
            require(
                not name.is_absolute()
                and not {".lake", ".git", ".."} & set(name.parts)
                and (item.isfile() or item.isdir())
                and str(name) == item.name
                and item.name not in files,
                f"Unsafe archive entry {item.name}",
            )
            if item.isfile():
                files[item.name] = (
                    stream.extractfile(item).read(),
                    bool(item.mode & stat.S_IXUSR),
                )
    return files


def write(path: Path, data: bytes, executable: bool = False) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("xb") as f:
        f.write(data)
    path.chmod(0o755 if executable else 0o644)


def original(info: dict) -> dict:
    path = ASSETS / "erdos_883_formalization.tar.gz"
    with tarfile.open(path) as stream:
        require(
            stream.pax_headers.get("comment") == info["rev"], "Unexpected Git archive"
        )
    files = archive(path)
    require(
        files["lean-toolchain"][0].decode().strip() == info["toolchain"],
        "Wrong project version",
    )
    return files


def scratch(info: dict) -> dict:
    """Determine the entire expected scratch tree without loading installed files."""
    files = original(info)
    n = info["number"]
    if n != "824":
        for name in ("comparator.json", "Challenge.lean"):
            data = (ASSETS / "comparator" / name).read_bytes()
            if n == "971" and name == "Challenge.lean":
                name = "Erdos971/Challenge.lean"
            require(name not in files, "Comparison would replace held source")
            files[name] = (data, False)
    config = json.loads(files["comparator.json"][0])
    require(
        config
        == {
            "challenge_module": info["challenge_module"],
            "solution_module": info["solution_module"],
            "theorem_names": info["targets"],
            "definition_names": ["Erdos824.h"] if n == "824" else [],
            "permitted_axioms": AXIOMS,
            "enable_nanoda": n == "824",
        }
        and config["enable_nanoda"] is (n == "824"),
        "Unexpected comparison policy",
    )
    if n == "824":
        files.pop("lakefile.lean")
        for name in ("lake-manifest.json", "lakefile.toml"):
            files[name] = ((ASSETS / "build_configuration" / name).read_bytes(), False)
        for name, item in archive(WORK / "dependencies.tar.gz").items():
            require(
                name not in files
                and not item[1]
                and name.startswith(
                    ("OAI/", "StrongPNT/", "PrimeNumberTheoremAnd/", "licenses/")
                ),
                f"Unexpected dependency file {name}",
            )
            files[name] = item
    if n == "883":
        data = files["lakefile.toml"][0] + b'\n[[lean_lib]]\nname = "Challenge"\n'
        files["lakefile.toml"] = (data, False)
    return files


def overlay(info: dict) -> dict:
    if info["number"] != "971":
        return {}
    vendor = "vendor/PrimeNumberTheoremAnd-f8f58c7/"
    result = {
        name.removeprefix(vendor): content
        for name, (content, exe) in original(info).items()
        if name.startswith(vendor + PNT + "/") and name.endswith(".lean") and not exe
    }
    require(len(result) == 10, "Expected exactly ten vendor files")
    return result


def rows(folder: Path) -> dict:
    packages = json.loads((folder / "lake-manifest.json").read_bytes())["packages"]
    data = {p["name"]: p for p in packages}
    require(len(data) == len(packages), "Duplicate package name")
    return data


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
        if name == PNT and info["number"] == "971" and folder == PROJECT:
            files = overlay(info)
            for location, data in files.items():
                p = path / location
                require(
                    p.is_file()
                    and not p.is_symlink()
                    and p.read_bytes() == data
                    and not p.stat().st_mode & stat.S_IXUSR,
                    f"Vendor mismatch {p}",
                )
            tracked = set(git(path, "diff", "--name-only", "HEAD", "--").splitlines())
            extra = set(
                git(path, "ls-files", "--others", "--exclude=.lake/").splitlines()
            )
            require(
                len(tracked) == 4
                and len(extra) == 6
                and tracked | extra == files.keys(),
                f"Incorrect vendor overlay {tracked} {extra}",
            )
        else:
            git(path, "diff", "--quiet", "HEAD", "--")
            if name in EXTRA:
                require(
                    not git(path, "ls-files", "--others", "--exclude=.lake/"),
                    "Unexpected file",
                )
        if phase in ("fetched", "before") and name in EXTRA:
            require(not (path / ".lake/build").exists(), f"Prebuilt package {name}")
        print("Package", phase, folder.name, name, head)


def verify_tree(info: dict, phase: str) -> None:
    expected = scratch(info)
    for path, item in original(info).items():
        if expected.get(path) != item:
            require(
                (WORK / "original" / path).read_bytes() == item[0],
                "Changed held configuration",
            )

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
                    and expected.pop(name, None)
                    == (path.read_bytes(), bool(mode & stat.S_IXUSR)),
                    f"Source changed {path}",
                )

    walk(PROJECT)
    require(not expected and (PROJECT / ".lake").is_dir(), "Missing source files")
    if phase in ("fetched", "before"):
        require(not (PROJECT / ".lake/build").exists(), "Existing project build")
    for folder in (PROJECT, WORK / "tools/comparator", WORK / "tools/lean4export"):
        verify_packages(folder, info, phase)
    print("Source and dependency integrity", phase, info["rev"])


def comparator(info: dict, lines: list[str]) -> None:
    """Require precisely two ordered exports, their full target sets and kernel verdicts."""
    markers = []
    names = info["targets"] + AXIOMS
    if info["number"] == "824":
        names = names + ["Erdos824.h"]
    for module in (info["challenge_module"], info["solution_module"]):
        exports = [
            line
            for line in lines
            if line.startswith("Exporting #[") and line.endswith("] from " + module)
        ]
        require(len(exports) == 1, f"Wrong exports {module}")
        exported = exports[0].split("#[", 1)[1].split("]", 1)[0].split(", ")
        require(all(exported.count(t) == 1 for t in names), f"Missing export {module}")
        markers += ["Building " + module, exports[0]]
    if info["number"] == "824":
        markers += [
            "Running nanoda kernel on solution",
            "nanoda kernel accepts the solution",
        ]
    markers += [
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
                "Exporting #[",
                "Running nanoda",
                "nanoda kernel ",
                "Running Lean default kernel",
                "Lean default kernel ",
                "Your solution ",
            )
        )
    ]
    require(actual == markers, "Incorrect or incomplete Comparator transcript")
    require(
        not any(
            re.search(
                r"THIS IS NOT REAL LANDRUN|kernel rejected|^error:|^panic:|^fatal:",
                line,
                re.IGNORECASE,
            )
            for line in lines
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
    phase = sys.argv[1]
    info = INFO
    require(os.getuid() != 0 and phase in (
        "extract", "overlay", "fetched", "before", "comparator", "after"
    ), "Invalid check phase")
    if phase == "extract":
        PROJECT.mkdir()
        files = scratch(info)
        for name, item in original(info).items():
            if files.get(name) != item:
                require(name in ("lakefile.lean", "lakefile.toml", "lake-manifest.json"),
                        "Unexpected solution edit")
                write(WORK / "original" / name, *item)
        for name, item in files.items():
            write(PROJECT / name, *item)
        return
    if phase == "overlay":
        require(info["number"] == "971", "Unexpected dependency overlay")
        replaced = 0
        for name, data in overlay(info).items():
            path = PACKAGES / PNT / name
            if path.exists():
                require(path.is_file() and not path.is_symlink(), "Invalid overlay path")
                path.write_bytes(data)
                replaced += 1
            else:
                write(path, data)
        require(replaced == 4, "Unexpected vendor preimages")
        return
    verify_tree(info, phase)
    if phase != "fetched":
        replay(info, "Nat.add_zero", (WORK / "preflight.log").read_text().splitlines())
    if phase in ("comparator", "after"):
        comparator(info, (WORK / "comparator.log").read_text().splitlines())
    if phase == "after":
        if info["number"] == "824":
            require((WORK / "h.log").read_text() == H + "\n", "Erdos824.h differs")
        for target in info["targets"]:
            replay(info, target, (WORK / (target + ".replay.log")).read_text().splitlines())
            axioms(target, (WORK / (target + ".axioms.log")).read_text().splitlines())
            print(f"Checked the statement closure and excluded sorryAx for {target}")


if __name__ == "__main__":
    main()
