"""Validate held source bytes, resolved packages and the recorded Lean checks."""

from __future__ import annotations

import json
import re
import stat
import subprocess
import sys
import tarfile
from pathlib import Path

AXIOMS = ["propext", "Quot.sound", "Classical.choice"]
LEAN = "eb6cafb7290e8bd5f2937522d8d804f58f02bafc"
ASSETS = Path(__file__).resolve().parent.parent / "assets"
CONFIG = ASSETS / "comparator"
NUMBER = "1032"
REPO = "1337isnot1337/solved-conjectures"
COMMIT = "4ecd83cc043b250f9fadf2b9595f438f31a23926"
PATHS = [
    "LICENSE",
    "lean/Conjectures/Erdos1032UpperBranch.lean",
    "lean/Conjectures/Erdos1032UpperClosure.lean",
    "lean/Conjectures/Erdos1032UpperCost.lean",
    "lean/Conjectures/Erdos1032UpperDefault.lean",
    "lean/Conjectures/Erdos1032UpperDefs.lean",
    "lean/Conjectures/Erdos1032UpperFinal.lean",
    "lean/Conjectures/Erdos1032UpperFix.lean",
    "lean/Conjectures/Erdos1032UpperInduct.lean",
    "lean/Conjectures/Erdos1032UpperLevel.lean",
    "lean/Conjectures/Erdos1032UpperLog.lean",
    "lean/Conjectures/Erdos1032UpperPalette.lean",
    "lean/Conjectures/Erdos1032UpperPropagation.lean",
    "lean/Conjectures/Erdos1032UpperWitness.lean",
    "lean/Conjectures/Erdos917Edges.lean",
    "lean/Conjectures/Erdos917Forced.lean",
    "lean/Conjectures/Erdos917Grids.lean",
    "lean/lake-manifest.json",
    "lean/lakefile.toml",
    "lean/lean-toolchain",
]
SOLUTION = "Conjectures.Erdos1032UpperFinal"
TARGETS = ["Erdos1032.degree_bound"]
ROOT = Path("lean")
LAKE = "lakefile.toml"
ADD = b'\n[[lean_lib]]\nname = "Challenge"\n'
ARCHIVE = ASSETS / f"erdos_{NUMBER}_formalization.tar.gz"
VERIFIERS = {
    "comparator": {
        "name": "comparator",
        "rev": "e3dcf3083fc53d44b27a4431fabf7d43181583f5",
        "url": "https://github.com/leanprover/comparator.git",
        "packages": [
            {
                "configFile": "lakefile.toml",
                "inherited": False,
                "inputRev": "master",
                "manifestFile": "lake-manifest.json",
                "name": "lean4export",
                "rev": "5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe",
                "scope": "leanprover",
                "subDir": None,
                "type": "git",
                "url": "https://github.com/leanprover/lean4export",
            }
        ],
    },
    "lean4export": {
        "name": "lean4export",
        "rev": "5a9a355dc6c5fd82b69058d433e2ae2e8dfbf8fe",
        "url": "https://github.com/leanprover/lean4export.git",
        "packages": [],
    },
}
PINS = [
    {
        "configFile": "lakefile.lean",
        "inherited": False,
        "inputRev": "v4.35.0",
        "manifestFile": "lake-manifest.json",
        "name": "mathlib",
        "rev": "56a005855ea17e0b0958f73ec801ae140b0a1679",
        "scope": "",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/mathlib4.git",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "main",
        "manifestFile": "lake-manifest.json",
        "name": "plausible",
        "rev": "dfa4f38190d07c37e315953e08b90fe2d95b3c24",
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
        "rev": "d6b4c7be5be75ec4917c873ac50c756dc1436372",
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
        "rev": "a41f0e9a4dea23188ea9cc1c41ac9f8bbafe0b93",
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
        "rev": "df72b022e558978a1c50264cfc4d7fec86fa8e04",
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
        "rev": "4a174c490d8707121c4a9290800489f105d85e07",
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
        "rev": "dce0ad79c486cb1fb504af04f953c3466b0c6db8",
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
        "rev": "66e469188fe07963e5cf666c7d4433f45b8131c5",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/batteries",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.35.0",
        "manifestFile": "lake-manifest.json",
        "name": "Cli",
        "rev": "c24fe6078c630e89b489bffe59b3e20ac30d12c8",
        "scope": "leanprover",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover/lean4-cli",
    },
]
MODULES = [
    "Conjectures/Erdos1032UpperBranch.lean",
    "Conjectures/Erdos1032UpperClosure.lean",
    "Conjectures/Erdos1032UpperCost.lean",
    "Conjectures/Erdos1032UpperDefault.lean",
    "Conjectures/Erdos1032UpperDefs.lean",
    "Conjectures/Erdos1032UpperFinal.lean",
    "Conjectures/Erdos1032UpperFix.lean",
    "Conjectures/Erdos1032UpperInduct.lean",
    "Conjectures/Erdos1032UpperLevel.lean",
    "Conjectures/Erdos1032UpperLog.lean",
    "Conjectures/Erdos1032UpperPalette.lean",
    "Conjectures/Erdos1032UpperPropagation.lean",
    "Conjectures/Erdos1032UpperWitness.lean",
    "Conjectures/Erdos917Edges.lean",
    "Conjectures/Erdos917Forced.lean",
    "Conjectures/Erdos917Grids.lean",
]
MATHLIB = [
    "Mathlib.Algebra.Order.BigOperators.Group.Finset",
    "Mathlib.Analysis.SpecialFunctions.Log.Basic",
    "Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex",
    "Mathlib.Combinatorics.SimpleGraph.DegreeSum",
    "Mathlib.Combinatorics.SimpleGraph.Finite",
    "Mathlib.Combinatorics.SimpleGraph.Maps",
    "Mathlib.Data.Finset.Powerset",
    "Mathlib.Tactic",
    "Mathlib.Tactic.Linarith",
    "Mathlib.Tactic.NormNum",
    "Mathlib.Tactic.Positivity",
]


def read_archive(path: Path) -> dict[str, bytes]:
    files = {}
    seen = set()
    with tarfile.open(path) as tree:
        if tree.pax_headers.get("comment") != COMMIT:
            raise SystemExit("Wrong archive commit")
        for entry in tree:
            name = entry.name
            p = Path(name)
            if (
                name.casefold() in seen
                or p.is_absolute()
                or str(p) != name
                or not re.fullmatch(r"[a-zA-Z0-9_./-]+", name)
                or {".git", ".lake", ".."} & set(p.parts)
            ):
                raise SystemExit(f"Unsafe path {name}")
            seen.add(name.casefold())
            if entry.isdir():
                continue
            if not entry.isfile() or entry.mode & 0o7111:
                raise SystemExit(f"Unexpected file {name}")
            files[name] = tree.extractfile(entry).read()
    if len(files) != 20 or sorted(files) != PATHS:
        raise SystemExit("Wrong archive size")
    return files


def compare(work: Path, files: dict) -> None:
    upstream = work / "upstream"
    subprocess.run(
        ["git", "init", "-q", "--bare", "--template=", str(upstream)], check=True
    )
    try:
        git(
            upstream,
            "fetch",
            "-q",
            "--depth=1",
            "--no-tags",
            "--no-recurse-submodules",
            f"https://github.com/{REPO}.git",
            COMMIT,
        )
        if git(upstream, "rev-parse", "FETCH_HEAD") != COMMIT:
            raise RuntimeError("Wrong commit")
        fresh = work / "fresh.tar"
        git(upstream, "archive", "--format=tar", "-o", str(fresh), COMMIT, "--", *PATHS)
        if read_archive(fresh) != files:
            raise RuntimeError("File contents differ")
    except (SystemExit, OSError, tarfile.TarError, RuntimeError) as error:
        print(f"WARNING: fresh comparison of {COMMIT} failed: {error}", file=sys.stderr)
    else:
        print(f"Held files match git archive {COMMIT}")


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


def git(path: Path, *args: str) -> str:
    """Run a fixed Git command against the scratch repository."""
    cmd = ["git", "--no-optional-locks", "-C", str(path), *args]
    result = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(
            f"{cmd} failed (exit {result.returncode}): {result.stderr!r}"
        )
    return result.stdout.strip()


def package(path: Path, pin: dict, fetch: bool = False) -> None:
    url, rev = pin["url"], pin["rev"]
    if fetch:
        subprocess.run(["git", "init", "-q", "--template=", str(path)], check=True)
        git(path, "remote", "add", "origin", url)
        git(
            path,
            "fetch",
            "-q",
            "--no-tags",
            "--depth=1",
            "--no-recurse-submodules",
            "origin",
            rev,
        )
        git(path, "checkout", "-q", "--detach", "FETCH_HEAD")
    if (
        path.is_symlink()
        or not (path / ".git").is_dir()
        or git(path, "rev-parse", "HEAD") != rev
        or git(path, "remote", "get-url", "origin") != url
        or git(path, "status", "--porcelain", "--untracked-files=no")
    ):
        raise SystemExit(f"Changed dependency {path}")


def packages(folder: Path, pins: list[dict], fetch: bool = False) -> None:
    if fetch:
        folder.mkdir(parents=True)
    for pin in pins:
        package(folder / pin["name"], pin, fetch)
    if (
        folder.is_symlink()
        or len({p["name"] for p in pins}) != len(pins)
        or {path.name for path in folder.iterdir()} != {p["name"] for p in pins}
    ):
        raise SystemExit(f"Unexpected dependency set {folder}")


def no_build(project: Path) -> None:
    build = project / ".lake/build"
    if build.is_symlink() or (
        build.exists()
        and (
            not build.is_dir()
            or any(p.is_symlink() or not p.is_dir() for p in build.rglob("*"))
        )
    ):
        raise SystemExit(f"Outputs before build {project}")


def compare_tree(root: Path, project: Path, expected: dict[str, bytes]) -> None:
    """Allow only tracked files plus the specified scratch additions, outside .lake."""
    files = {}
    if root.is_symlink() or not root.is_dir():
        raise SystemExit(f"Invalid project root {root}")
    for path, mode in entries(root, project):
        if stat.S_ISREG(mode):
            if mode & 0o7111 or path.stat().st_nlink != 1:
                raise SystemExit(f"Unexpected mode or hard link {path}")
            files[str(path.relative_to(root))] = path.read_bytes()
    if files != expected:
        raise SystemExit(f"Changed source or configuration in {project}")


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
    record("lean_version:", rf"lean_version: 4\.35\.0 \({LEAN}\)")
    record(
        "imported ",
        rf"imported {re.escape(solution)} with [1-9][0-9]* constants in [0-9]+ ms",
    )
    closure = record(
        "closure of ", rf"closure of {name}: ([1-9][0-9]*) constants \[(.*)\]"
    )
    parts = re.findall(
        r"\((axiom|def|theorem|opaque|quot|inductive|ctor|rec), ([1-9][0-9]*)\)",
        closure.group(2),
    )
    counts = {kind: int(n) for kind, n in parts}
    if (
        len(parts) != len(counts)
        or sum(counts.values()) != int(closure.group(1))
        or counts.get("axiom", 0) != (0 if preflight else len(AXIOMS))
        or not counts.get("theorem")
        or ", ".join(f"({kind}, {n})" for kind, n in parts) != closure.group(2)
    ):
        raise SystemExit("Inconsistent closure counts")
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
    """Check the complete exported set and the four strict Landlock invocations."""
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
    names = ", ".join(
        ["Quot", "Quot.mk", "Quot.lift", "Quot.ind", *targets, *AXIOMS, *primitives]
    )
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
    warnings = [
        line
        for line in log
        if re.search(
            r"sorry|native_decide|ofReduceBool|ofReduceNat", line, re.IGNORECASE
        )
    ]
    if warnings != ["warning: Challenge.lean:41:8: declaration uses `sorry`"]:
        raise SystemExit("Missing or unexpected placeholder or native proof dependency")
    if not log.index(required[0]) < log.index(warnings[0]) < log.index(required[1]):
        raise SystemExit("Placeholder outside the challenge build")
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
    guard = "Stand-in" if sys.platform == "darwin" else "Strict landrun"
    if calls != [
        f"{guard} {command} {module}"
        for module in ("Challenge", solution)
        for command in ("lake", "lean4export")
    ]:
        raise SystemExit(f"Unexpected landrun calls: {calls}")


def check_print(lines: list[str], target: str) -> None:
    printed = "\n".join(lines)
    match = re.fullmatch(
        rf"'{re.escape(target)}' depends on axioms: \[([^\]]+)\]", printed
    )
    if not match or sorted(re.split(r",\s+", match.group(1))) != sorted(AXIOMS):
        raise SystemExit(f"Wrong printed axioms for {target}: {printed}")


def verify_tools(work: Path, phase: str) -> None:
    fetch = phase == "fetch"
    for name, pin in VERIFIERS.items():
        path = work / "tools" / name
        package(path, pin, fetch)
        lock = json.loads((path / "lake-manifest.json").read_bytes())
        if (
            lock["packages"] != pin["packages"]
            or (path / "lean-toolchain").read_text().strip()
            != "leanprover/lean4:v4.35.0"
        ):
            raise SystemExit("Verifier lock or toolchain mismatch")
        if pin["packages"] or (path / ".lake/packages").exists():
            packages(path / ".lake/packages", pin["packages"], fetch)
        if phase in ("fetch", "fetched", "ready"):
            no_build(path)
            for dependency in pin["packages"]:
                no_build(path / ".lake/packages" / dependency["name"])


def verify(work: Path, phase: str) -> None:
    files = read_archive(ARCHIVE)
    src = work / "src"
    project = src / ROOT
    lock = json.loads(files[str(ROOT / "lake-manifest.json")])
    if lock["packages"] != PINS or lock["packagesDir"] != ".lake/packages":
        raise SystemExit("Changed manifest")
    if (
        files[str(ROOT / "lean-toolchain")].decode().strip()
        != "leanprover/lean4:v4.35.0"
    ):
        raise SystemExit("Unexpected toolchain")
    if files["LICENSE"] != (CONFIG / "LICENSE").read_bytes():
        raise SystemExit("License mismatch")
    expected = {
        "challenge_module": "Challenge",
        "solution_module": SOLUTION,
        "theorem_names": TARGETS,
        "definition_names": [],
        "permitted_axioms": AXIOMS,
        "enable_nanoda": False,
    }
    if json.loads((CONFIG / "comparator.json").read_bytes()) != expected:
        raise SystemExit("Unexpected comparison")
    if phase == "fetch":
        src.mkdir()
        for name, data in files.items():
            path = src / name
            path.parent.mkdir(parents=True, exist_ok=True)
            with path.open("xb") as out:
                out.write(data)
        compare_tree(src, project, files)
        compare(work, files)
    verify_tools(work, phase)
    base = work / "cache"
    checkout = project / ".lake/packages"
    if phase == "fetch":
        # Keep all proof modules and executable project configuration away
        # from the networked cache invocation.
        base.mkdir()
        mathlib = next(pin for pin in PINS if pin["name"] == "mathlib")
        (base / "lean-toolchain").write_bytes(files[str(ROOT / "lean-toolchain")])
        (base / "lakefile.toml").write_text(
            f'name = "cache_input"\n\n[[require]]\nname = "mathlib"\n'
            f'git = "{mathlib["url"]}"\nrev = "{mathlib["inputRev"]}"\n'
        )
        (base / "lake-manifest.json").write_text(
            json.dumps(dict(lock, name="cache_input")) + "\n"
        )
        packages(base / ".lake/packages", PINS, True)
        return
    if phase == "fetched":
        packages(base / ".lake/packages", PINS)
        checkout.parent.mkdir()
        (base / ".lake/packages").rename(checkout)
        compare_tree(src, project, files)
        with (project / LAKE).open("ab") as out:
            out.write(ADD)
        for name in ("Challenge.lean", "comparator.json"):
            with (project / name).open("xb") as out:
                out.write((CONFIG / name).read_bytes())
    files[str(ROOT / LAKE)] += ADD
    for name in ("Challenge.lean", "comparator.json"):
        files[str(ROOT / name)] = (CONFIG / name).read_bytes()
    compare_tree(src, project, files)
    packages(checkout, PINS)
    for module in ["Mathlib", *MATHLIB]:
        path = (
            checkout
            / "mathlib/.lake/build/lib/lean"
            / (module.replace(".", "/") + ".olean")
        )
        if not path.is_file() or not path.stat().st_size:
            raise SystemExit(f"Missing cache entry {module}")
    if phase in ("fetched", "ready", "before"):
        no_build(project)
    if phase in ("before", "comparator", "after"):
        check_reader(
            (work / "preflight.log").read_text().splitlines(),
            "Nat.add_zero",
            "Init.Core",
        )
    if phase in ("comparator", "after"):
        lean = project / ".lake/build/lib/lean"
        outputs = {str(p.relative_to(lean)) for p in lean.rglob("*.olean")}
        if outputs != {str(Path(name).with_suffix(".olean")) for name in MODULES} | {
            "Challenge.olean"
        } or any((lean / p).is_symlink() for p in outputs):
            raise SystemExit("Unexpected project module set")
        check_comparator(
            (work / "comparator.log").read_text().splitlines(),
            (work / "landrun.log").read_text().splitlines(),
            SOLUTION,
            TARGETS,
        )
    if phase == "after":
        for target in TARGETS:
            check_reader(
                (work / f"{target}.replay.log").read_text().splitlines(),
                target,
                SOLUTION,
            )
            check_print(
                (work / f"{target}.axioms.log").read_text().splitlines(), target
            )


if __name__ == "__main__":
    stage, folder = sys.argv[1:]
    if stage not in ("fetch", "fetched", "ready", "before", "comparator", "after"):
        raise SystemExit("Unexpected stage")
    verify(Path(folder), stage)
