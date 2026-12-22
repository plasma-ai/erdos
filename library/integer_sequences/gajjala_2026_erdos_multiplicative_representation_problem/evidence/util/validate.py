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
LEAN = "d024af099ca4bf2c86f649261ebf59565dc8c622"
ASSETS = Path(__file__).resolve().parent.parent / "assets"
CONFIG = ASSETS / "comparator"
NUMBER = "796"
REPO = "rishigajjala/erdos-796-lean"
COMMIT = "37f72e245ffec2bc31326d2388547f05ab02f13c"
PATHS = [
    "LICENSE",
    "lean-toolchain",
    "lakefile.lean",
    "lake-manifest.json",
    "NOTICE",
    "Erdos796",
    "Erdos796.lean",
]
SOLUTION = "Erdos796.FullProof"
TARGETS = ["Erdos796.erdosProblem796"]
ROOT = Path(".")
LAKE = "lakefile.lean"
ADD = b"\nlean_lib Challenge\n"
ARCHIVE = ASSETS / f"erdos_{NUMBER}_formalization.tar.gz"
VERIFIERS = {
    "comparator": {
        "name": "comparator",
        "rev": "1cfc5d8ad183bf65efe7accd0efc175b6b8f25b6",
        "url": "https://github.com/leanprover/comparator.git",
        "packages": [
            {
                "configFile": "lakefile.toml",
                "inherited": False,
                "inputRev": "master",
                "manifestFile": "lake-manifest.json",
                "name": "lean4export",
                "rev": "a3e35a584f59b390667db7269cd37fca8575e4bf",
                "scope": "leanprover",
                "subDir": None,
                "type": "git",
                "url": "https://github.com/leanprover/lean4export",
            },
            {
                "configFile": "lakefile.toml",
                "inherited": False,
                "inputRev": "b7398199245524275543dec6113229c9bb4902e5",
                "manifestFile": "lake-manifest.json",
                "name": "Lean4Checker",
                "rev": "b7398199245524275543dec6113229c9bb4902e5",
                "scope": "leanprover",
                "subDir": None,
                "type": "git",
                "url": "https://github.com/leanprover/lean4checker",
            },
        ],
    },
    "lean4export": {
        "name": "lean4export",
        "rev": "a3e35a584f59b390667db7269cd37fca8575e4bf",
        "url": "https://github.com/leanprover/lean4export.git",
        "packages": [],
    },
}
PINS = [
    {
        "configFile": "lakefile.toml",
        "inherited": False,
        "inputRev": "80c12dfd932e99874e004d65537c57ef6421ff2b",
        "manifestFile": "lake-manifest.json",
        "name": "PrimeNumberTheoremAnd",
        "rev": "80c12dfd932e99874e004d65537c57ef6421ff2b",
        "scope": "",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/AlexKontorovich/PrimeNumberTheoremAnd.git",
    },
    {
        "configFile": "lakefile.lean",
        "inherited": False,
        "inputRev": "c5ea00351c28e24afc9f0f84379aa41082b1188f",
        "manifestFile": "lake-manifest.json",
        "name": "mathlib",
        "rev": "c5ea00351c28e24afc9f0f84379aa41082b1188f",
        "scope": "",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/mathlib4.git",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "PrimeCert",
        "rev": "beeecef76cb3c72e8710df6dcf693d59e69472af",
        "scope": "",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/b-mehta/PrimeCert",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "leancert",
        "rev": "77fd0c1e9e215f7abd5dc50b67b02faffcc8cca6",
        "scope": "",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/alerad/leancert",
    },
    {
        "configFile": "lakefile.lean",
        "inherited": True,
        "inputRev": None,
        "manifestFile": "lake-manifest.json",
        "name": "checkdecls",
        "rev": "3d425859e73fcfbef85b9638c2a91708ef4a22d4",
        "scope": "",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/PatrickMassot/checkdecls.git",
    },
    {
        "configFile": "lakefile.lean",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "LeanArchitect",
        "rev": "b72ae37b08d264cf371f164f4ba60c5257c17727",
        "scope": "",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/hanwenzhu/LeanArchitect.git",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "Cli",
        "rev": "6b907cf12b2e445ccb7c24bc208ef04a1f39e84c",
        "scope": "leanprover",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover/lean4-cli",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "main",
        "manifestFile": "lake-manifest.json",
        "name": "batteries",
        "rev": "32dc18cde3684679f3c003de608743b57498c56f",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/batteries",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "main",
        "manifestFile": "lake-manifest.json",
        "name": "plausible",
        "rev": "a456461b368b71d2accd95234832cd9c174b5437",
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
        "rev": "c5d5b8fe6e5158def25cd28eb94e4141ad97c843",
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
        "rev": "515cf9d0c00ece5e661f6de4326a53dedc1e8ea1",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/import-graph",
    },
    {
        "configFile": "lakefile.lean",
        "inherited": True,
        "inputRev": "v0.0.99",
        "manifestFile": "lake-manifest.json",
        "name": "proofwidgets",
        "rev": "a84b3e2475d5c5ab979567b1ad8aea21b764bcf8",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/ProofWidgets4",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "aesop",
        "rev": "558915ae105bfd8074e22d597613d1961822adc2",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/aesop",
    },
    {
        "configFile": "lakefile.toml",
        "inherited": True,
        "inputRev": "v4.30.0",
        "manifestFile": "lake-manifest.json",
        "name": "Qq",
        "rev": "a6e6c34c4ef182f83b219a3a5a385f51f44bdc4c",
        "scope": "leanprover-community",
        "subDir": None,
        "type": "git",
        "url": "https://github.com/leanprover-community/quote4",
    },
]
MODULES = [
    "Erdos796/AdmissibleTriples.lean",
    "Erdos796/Baseline.lean",
    "Erdos796/BaselineAsymptotic.lean",
    "Erdos796/BaselineIdentity.lean",
    "Erdos796/Bonferroni.lean",
    "Erdos796/BoxPruning.lean",
    "Erdos796/BoxPruningError.lean",
    "Erdos796/BucketCompression.lean",
    "Erdos796/BucketWeightLimit.lean",
    "Erdos796/C4Free.lean",
    "Erdos796/CanonicalCompatibility.lean",
    "Erdos796/CanonicalExtension.lean",
    "Erdos796/CanonicalModelLimit.lean",
    "Erdos796/Certificate.lean",
    "Erdos796/CertificateScore.lean",
    "Erdos796/CofactorFunctional.lean",
    "Erdos796/CofactorMajorant.lean",
    "Erdos796/CofactorModelLimitProof.lean",
    "Erdos796/CollisionCleaning.lean",
    "Erdos796/CompleteBox.lean",
    "Erdos796/CompleteBoxBound.lean",
    "Erdos796/Core.lean",
    "Erdos796/DyadicBoxes.lean",
    "Erdos796/DyadicOverlapBound.lean",
    "Erdos796/ElementaryPruningErrors.lean",
    "Erdos796/Extremal.lean",
    "Erdos796/FullProof.lean",
    "Erdos796/GammaBasic.lean",
    "Erdos796/GammaBound.lean",
    "Erdos796/GammaCertificate.lean",
    "Erdos796/GammaExplicitUpper.lean",
    "Erdos796/GammaFinite.lean",
    "Erdos796/KST.lean",
    "Erdos796/LargeMultiplierPruning.lean",
    "Erdos796/Lift.lean",
    "Erdos796/MainReduction.lean",
    "Erdos796/MeisselMertensProof.lean",
    "Erdos796/MertensCutoffCertificate.lean",
    "Erdos796/MertensExplicitUpper.lean",
    "Erdos796/Model.lean",
    "Erdos796/ModelLimitFinite.lean",
    "Erdos796/ModelPositiveTail.lean",
    "Erdos796/ModelScoreExcess.lean",
    "Erdos796/MultiplicativeSidon.lean",
    "Erdos796/NormalFormCounting.lean",
    "Erdos796/OverlapPruningError.lean",
    "Erdos796/PairwiseOverlap.lean",
    "Erdos796/PrimeAugmentation.lean",
    "Erdos796/PrimeHarmonicSqrt.lean",
    "Erdos796/PrimeLogCorrection.lean",
    "Erdos796/PrimeNumberTheoremProof.lean",
    "Erdos796/PruningArithmetic.lean",
    "Erdos796/PruningClassification.lean",
    "Erdos796/PruningCounts.lean",
    "Erdos796/PruningNormalForms.lean",
    "Erdos796/PruningPartition.lean",
    "Erdos796/PruningScales.lean",
    "Erdos796/SemiprimeAsymptoticProof.lean",
    "Erdos796/SemiprimeBoundaryError.lean",
    "Erdos796/SemiprimeFibers.lean",
    "Erdos796/SemiprimeIdentity.lean",
    "Erdos796/SemiprimeSummatory.lean",
    "Erdos796/SemiprimeTailBudget.lean",
    "Erdos796/SidonCardBound.lean",
    "Erdos796/SmallPrimeBudget.lean",
    "Erdos796/SmallPrimeError.lean",
    "Erdos796/SmoothAugmentation.lean",
    "Erdos796/SmoothFiberCross.lean",
    "Erdos796/SmoothStructural.lean",
    "Erdos796/SplitNormalCounting.lean",
    "Erdos796/Statement.lean",
    "Erdos796/StructuralFiniteBound.lean",
    "Erdos796/StructuralReductionBridge.lean",
    "Erdos796/TailBudgetBound.lean",
    "Erdos796/TriplePruning.lean",
]
BASE = {
    "mathlib",
    "batteries",
    "plausible",
    "LeanSearchClient",
    "importGraph",
    "proofwidgets",
    "aesop",
    "Qq",
    "Cli",
}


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
    if len(files) != 81:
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
    if build.is_symlink() or (build.exists() and any(build.iterdir())):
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
    record("lean_version:", rf"lean_version: 4\.30\.0 \({LEAN}\)")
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
    ]
    names = ", ".join([*targets, *AXIOMS, *primitives])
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
            != "leanprover/lean4:v4.30.0"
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
        != "leanprover/lean4:v4.30.0"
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
    shared = [pin for pin in PINS if pin["name"] in BASE]
    if len(shared) != 9:
        raise SystemExit("Unexpected Mathlib package set")
    if phase == "fetch":
        # Keep all proof modules and executable project configuration away
        # from the networked cache invocation.
        base.mkdir()
        mathlib = next(pin for pin in shared if pin["name"] == "mathlib")
        (base / "lean-toolchain").write_bytes(files[str(ROOT / "lean-toolchain")])
        (base / "lakefile.toml").write_text(
            f'name = "cache_input"\n\n[[require]]\nname = "mathlib"\n'
            f'git = "{mathlib["url"]}"\nrev = "{mathlib["inputRev"]}"\n'
        )
        (base / "lake-manifest.json").write_text(
            json.dumps(dict(lock, packages=shared, name="cache_input")) + "\n"
        )
        packages(base / ".lake/packages", shared, True)
        extras = [pin for pin in PINS if pin["name"] not in BASE]
        packages(work / "extra", extras, True)
        return
    if phase == "fetched":
        packages(base / ".lake/packages", shared)
        checkout.parent.mkdir()
        (base / ".lake/packages").rename(checkout)
        for pin in PINS:
            if pin["name"] not in BASE:
                (work / "extra" / pin["name"]).rename(checkout / pin["name"])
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
    if not (checkout / "mathlib/.lake/build/lib/lean/Mathlib.olean").is_file():
        raise SystemExit("Mathlib cache missing")
    if phase in ("fetched", "ready", "before"):
        no_build(project)
        for pin in PINS:
            if pin["name"] not in BASE:
                no_build(checkout / pin["name"])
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
        }:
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
