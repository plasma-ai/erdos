"""Assemble Problem 1101 from the submission, verifier and task files in scratch."""

from __future__ import annotations

import argparse
import subprocess
import tempfile
from pathlib import Path

_RAW = "https://raw.githubusercontent.com"
_FC = f"{_RAW}/google-deepmind/formal-conjectures/7d1a8c9912747679d0093f6d1216420c33ee5ffa"
_TASKS = (
    f"{_RAW}/conjectures-io/conjectures-tasks/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8"
)
_VALIDATOR = f"{_RAW}/conjectures-io/conjectures-validator/ed73f229f81fb42ed1c3a4a8682fd73b381f57e2"
_VERSION = f"{_TASKS}/versions/fc-v2-parts-i-ce5f715cbdd820595e48bd98-counterexample"
_RESULT = "https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d"
_PROBLEM = "FormalConjectures/ErdosProblems/1101.lean"
_ANSWER = "FormalConjecturesUtil/Answer"
_ASSETS = Path(__file__).resolve().parents[1] / "assets/comparator"
_DOWNLOADS = {
    "Main.lean": f"{_RESULT}/solution/download",
    "SolutionHeader.lean.txt": f"{_VERSION}/SolutionHeader.lean.txt",
    "SolutionFooter.lean.txt": f"{_VERSION}/SolutionFooter.lean.txt",
    "audit-fixes.patch": f"{_TASKS}/tiers/tier-1/formal-conjectures-audit-fixes.patch",
    "1101.lean": f"{_FC}/{_PROBLEM}",
    "Answer.lean": f"{_FC}/{_ANSWER}.lean",
    "Syntax.lean": f"{_FC}/{_ANSWER}/Syntax.lean",
    "TaskSupport.lean": f"{_VALIDATOR}/lean/TaskSupport.lean",
}


def fetch(inputs: Path) -> None:
    """Read source files into a new folder outside the checkout."""
    inputs.mkdir(mode=0o700)
    for name, url in _DOWNLOADS.items():
        print(f"Fetching {url}", flush=True)
        subprocess.run(["curl", "-fsSL", "-o", inputs / name, url], check=True)


def project_files(inputs: Path) -> dict[str, bytes]:
    """Apply the task audit hunk, retaining both questions and the original submission."""
    raw = {name: (inputs / name).read_bytes() for name in _DOWNLOADS}
    with tempfile.TemporaryDirectory() as scratch:
        source = Path(scratch) / _PROBLEM
        source.parent.mkdir(parents=True)
        source.write_bytes(raw["1101.lean"])
        subprocess.run(
            ["git", "apply", "--no-index", f"--include={_PROBLEM}", "-"],
            cwd=scratch,
            input=raw["audit-fixes.patch"],
            check=True,
        )
        audited = source.read_text()

    # Import only Mathlib and the answer notation, omitting the catalog attributes.
    lean = audited.replace(
        "import FormalConjecturesUtil\n",
        "-- Apply the task audit patch, narrow the imports and omit category tags.\n"
        "import Mathlib\nimport FormalConjecturesUtil.Answer\n",
    ).replace("@[category research open, AMS 11]\n", "")
    if "theorem erdos_1101.parts.i : answer(sorry) ↔" not in lean:
        raise ValueError("Missing the audited first question.")

    # Concatenate the three byte streams just as the verifier wraps the submission.
    solution = (
        raw["SolutionHeader.lean.txt"]
        + raw["Main.lean"]
        + raw["SolutionFooter.lean.txt"]
    )
    project = {
        _PROBLEM: lean.encode(),
        f"{_ANSWER}.lean": raw["Answer.lean"],
        f"{_ANSWER}/Syntax.lean": raw["Syntax.lean"],
        "TaskSupport.lean": raw["TaskSupport.lean"],
        "Solution.lean": solution,
    }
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
                raise ValueError(
                    f"Project file differs from the assembled inputs: {name}"
                )
        print(f"Matched {len(files)} project files to the inputs")


if __name__ == "__main__":
    main()
