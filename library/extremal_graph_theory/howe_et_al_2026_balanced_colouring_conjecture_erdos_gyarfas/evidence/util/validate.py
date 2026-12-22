"""Check the held tree and the exact scratch additions for Comparator."""

import json
import stat
import sys
import tarfile
from pathlib import Path

source, archive, commit, stage, *targets = sys.argv[1:]
src = Path(source)
project = src / "Lean"
comparison = Path(__file__).resolve().parents[1] / "assets/comparator"
extra = b'\n[[lean_lib]]\nname = "Challenge"\n'


# Lake creates its build and dependency tree at the project root.
def entries(folder):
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
    if tree.pax_headers.get("comment") != commit:
        raise SystemExit("Archive does not name the pinned commit")
    for item in tree:
        member = Path(item.name)
        if member.parts[0] != "Lean" or ".." in member.parts:
            raise SystemExit(f"Archive path outside Lean: {item.name}")
        path = src / member
        mode = files.pop(path, 0)
        if item.isdir() and stat.S_ISDIR(mode):
            continue
        if not item.isfile() or not stat.S_ISREG(mode):
            raise SystemExit(f"Missing or wrong source file type: {item.name}")
        if (mode ^ item.mode) & stat.S_IXUSR:
            raise SystemExit(f"Executable bit differs from the archive: {item.name}")
        expected = tree.extractfile(item).read()
        if stage == "compared" and path == project / "lakefile.toml":
            expected += extra
        if path.read_bytes() != expected:
            raise SystemExit(f"Source differs from the archive: {item.name}")
if stage == "compared":
    for name in ("Challenge.lean", "comparator.json"):
        path = project / name
        expected = (comparison / name).read_bytes()
        if not stat.S_ISREG(files.pop(path, 0)) or path.read_bytes() != expected:
            raise SystemExit(f"Comparison input differs: {name}")
if files:
    raise SystemExit(f"Unexpected source path: {next(iter(files))}")

config = json.loads((comparison / "comparator.json").read_bytes())
if (
    config
    != {
        "challenge_module": "Challenge",
        "solution_module": "Erdos617",
        "theorem_names": targets,
        "definition_names": [],
        "permitted_axioms": ["propext", "Quot.sound", "Classical.choice"],
        "enable_nanoda": True,
    }
    or config["enable_nanoda"] is not True
):
    raise SystemExit("Unexpected Comparator configuration")
if stage == "prepare":
    print(f"Verified the Lean subtree at {commit} before adding the comparison inputs")
    for name in ("Challenge.lean", "comparator.json"):
        with (project / name).open("xb") as out:
            out.write((comparison / name).read_bytes())
    with (project / "lakefile.toml").open("ab") as out:
        out.write(extra)
