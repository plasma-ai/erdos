"""Assemble Problem 517 from the submission, verifier and task files in scratch."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

_RAW = "https://raw.githubusercontent.com"
_FC = f"{_RAW}/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa"
_TASKS = f"{_RAW}/conjectures-io/conjectures-tasks/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8"
_VALIDATOR = (
    f"{_RAW}/conjectures-io/conjectures-validator/ed73f229f81fb42ed1c3a4a8682fd73b381f57e2"
)
_VERSION = f"{_TASKS}/versions/fc-v2-erdos517-erdos-517-5b7e704464aa1fe19e91041d-formalized"
_RESULT = "https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c"
_PROBLEM = "FormalConjectures/ErdosProblems/517.lean"
_GAPS = "FormalConjecturesForMathlib/Analysis/HasGaps.lean"
_ANSWER = "FormalConjecturesUtil/Answer"
_ASSETS = Path(__file__).resolve().parents[1] / "assets/comparator"
_DOWNLOADS = {
    "Main.lean": f"{_RESULT}/solution/download",
    "SolutionHeader.lean.txt": f"{_VERSION}/SolutionHeader.lean.txt",
    "SolutionFooter.lean.txt": f"{_VERSION}/SolutionFooter.lean.txt",
    "audit-fixes.patch": f"{_TASKS}/tiers/tier-1/formal-conjectures-audit-fixes.patch",
    "517.lean": f"{_FC}/{_PROBLEM}",
    "HasGaps.lean": f"{_FC}/{_GAPS}",
    "Answer.lean": f"{_FC}/{_ANSWER}.lean",
    "Syntax.lean": f"{_FC}/{_ANSWER}/Syntax.lean",
    "TaskSupport.lean": f"{_VALIDATOR}/lean/TaskSupport.lean",
}


def fetch(inputs: Path) -> None:
    """Read source files into a new folder outside the checkout."""
    inputs.mkdir(mode=0o700)
    for name, url in _DOWNLOADS.items():
        print(f"Fetching {url}", flush=True)
        subprocess.run(
            ["curl", "-qfsSL", "--proto", "=https", "-o", inputs / name, url], check=True
        )


def project_files(inputs: Path) -> dict[str, bytes]:
    """Check the patch scope and assemble the two comparison modules in scratch."""
    raw = {name: (inputs / name).read_bytes() for name in _DOWNLOADS}
    # This version of the task patch has no hunks for the imported sources.
    for path in (_PROBLEM, _GAPS, f"{_ANSWER}.lean", f"{_ANSWER}/Syntax.lean"):
        if f"diff --git a/{path} b/{path}".encode() in raw["audit-fixes.patch"]:
            raise ValueError(f"Unexpected audit patch for {path}")
    lean = (
        raw["517.lean"]
        .decode()
        .replace(
            "import FormalConjecturesUtil\n",
            "-- Narrow imports and omit catalog tags for the standalone comparison.\n"
            "import Mathlib\nimport FormalConjecturesUtil.Answer\n"
            "import FormalConjecturesForMathlib.Analysis.HasGaps\n",
        )
        .replace("@[category research open, AMS 30]\n", "")
        .replace("@[category research solved, AMS 30]\n", "")
    )
    if "theorem erdos_517 : answer(sorry) ↔" not in lean or "@[category" in lean:
        raise ValueError("Unexpected catalog statement or annotations.")

    # Concatenate the three byte streams just as the verifier wraps the submission.
    solution = (
        raw["SolutionHeader.lean.txt"] + raw["Main.lean"] + raw["SolutionFooter.lean.txt"]
    )
    project = {
        _PROBLEM: lean.encode(),
        f"{_ANSWER}.lean": raw["Answer.lean"],
        f"{_ANSWER}/Syntax.lean": raw["Syntax.lean"],
        "TaskSupport.lean": raw["TaskSupport.lean"],
        "Solution.lean": solution,
    }
    gaps = raw["HasGaps.lean"].decode()
    notice = gaps.split("\nmodule\n", 1)[0]
    definitions = gaps[
        gaps.index("open Set Filter Topology") : gaps.index("theorem HasFejerGaps.hasFabryGaps")
    ]
    project[_GAPS] = (
        notice + "\n\n-- Use Mathlib directly and retain only the two gap definitions.\n"
        "import Mathlib\n\n" + definitions.rstrip() + "\n"
    ).encode()
    for name in (
        "Challenge.lean",
        "comparator.json",
        "lean-toolchain",
        "lakefile.toml",
        "lake-manifest.json",
        "LICENSE",
    ):
        project[name] = (_ASSETS / name).read_bytes()
    return project


def main() -> None:
    """Fetch inputs, prepare a fresh workspace or compare the assembled project."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("fetch", "prepare", "compare"))
    parser.add_argument("work", type=Path)
    args = parser.parse_args()
    inputs = args.work / "inputs"
    project = args.work / "src"
    if args.phase == "fetch":
        fetch(inputs)
        return
    files = project_files(inputs)
    if args.phase == "prepare":
        project.mkdir(mode=0o700)
        for name, data in files.items():
            path = project / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        print(f"Prepared {len(files)} files in {project}")
    else:
        for name, data in files.items():
            if (project / name).read_bytes() != data:
                raise ValueError(f"Project file differs from the assembled inputs: {name}")
        print(f"Matched {len(files)} project files to the inputs")


if __name__ == "__main__":
    main()
