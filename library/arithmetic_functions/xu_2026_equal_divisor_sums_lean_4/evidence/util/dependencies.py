"""Fetch only public, pinned Git objects as data, without checking out a working tree."""

from __future__ import annotations

import gzip
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import tarfile
from pathlib import Path

OAI = "adc7f1241b42e322a6451854ab7e4b4c146bf78a"
PACKAGES = {
    "OAI": ("openai/math", OAI),
    "PrimeNumberTheoremAnd": (
        "AlexKontorovich/PrimeNumberTheoremAnd",
        "c39a751132c88b6e8080b74c74023fd95b3d8be0",
    ),
    "StrongPNT": ("math-inc/strongpnt", "2f5835c322314f55f1026ec2f139d704b7c45c69"),
}


def git(repo: Path, *args: str, data: bytes = b"") -> bytes:
    """Run Git without a checkout, user configuration, hooks or implicit fetches."""
    cmd = [
        "git",
        "--no-optional-locks",
        "-C",
        str(repo),
        "-c",
        "core.hooksPath=/dev/null",
        *args,
    ]
    env = dict(
        os.environ,
        GIT_CONFIG_GLOBAL="",
        GIT_CONFIG_NOSYSTEM="1",
        GIT_TERMINAL_PROMPT="0",
        GIT_LFS_SKIP_SMUDGE="1",
        GIT_NO_LAZY_FETCH="1",
        GIT_ALLOW_PROTOCOL="https" if sys.argv[1] == "fetch" else "",
    )
    # All commands use fixed subcommands and argument lists, with no shell or checkout.
    result = subprocess.run(cmd, input=data, capture_output=True, env=env, check=False)
    if result.returncode:
        raise RuntimeError(
            f"{cmd} failed (exit {result.returncode}): {result.stderr!r}"
        )
    return result.stdout


def listing(repo: Path, *, offline: bool) -> dict[str, str]:
    """Read the pinned tree without requesting unneeded files."""
    project, commit = PACKAGES[repo.name]
    url = f"https://github.com/{project}.git"
    if offline and not (repo / "FETCH_HEAD").is_file():
        raise SystemExit(f"No local store: {repo.name}")
    if not repo.exists():
        repo.mkdir(parents=True)
        git(repo, "init", "--bare", "--quiet", "--template=")
        git(repo, "remote", "add", "origin", url)
        git(repo, "config", "remote.origin.promisor", "true")
        git(repo, "config", "remote.origin.partialclonefilter", "blob:none")
    if git(repo, "remote", "get-url", "origin").decode().strip() != url:
        raise SystemExit(f"Wrong origin for {repo.name}")
    if not offline and (
        not (repo / "FETCH_HEAD").exists() or not (repo / "FETCH_HEAD").stat().st_size
    ):
        git(
            repo,
            "fetch",
            "-q",
            "--filter=blob:none",
            "--depth=1",
            "--no-tags",
            "--no-auto-maintenance",
            "--no-recurse-submodules",
            "origin",
            commit,
        )
    if git(repo, "rev-parse", "FETCH_HEAD").decode().strip() != commit:
        raise SystemExit(f"Wrong commit for {repo.name}")
    tree = {}
    for row in git(repo, "ls-tree", "-rz", commit).split(b"\0")[:-1]:
        meta, name = row.decode().split("\t", 1)
        mode, kind, oid = meta.split()
        if kind == "blob" and mode in ("100644", "100755"):
            tree[name] = oid
    print(repo.name, commit, len(tree), "ordinary files", flush=True)
    return tree


def read(
    repo: Path, tree: dict[str, str], paths: list[str], *, offline: bool
) -> dict[str, bytes]:
    """Batch fetch and verify exact Git blobs, including binary data."""
    oids = sorted({tree[path] for path in paths})
    query = "".join(oid + "\n" for oid in oids).encode()
    check = git(repo, "cat-file", "--batch-check", data=query)
    missing = [
        line.split()[0] for line in check.splitlines() if line.endswith(b" missing")
    ]
    if missing and offline:
        raise SystemExit(f"Missing pinned blobs for {repo.name}")
    if missing:
        print(repo.name, "requesting", len(missing), "blobs", flush=True)
        git(
            repo,
            "-c",
            "fetch.negotiationAlgorithm=noop",
            "fetch",
            "--quiet",
            "--no-tags",
            "--no-write-fetch-head",
            "--no-auto-maintenance",
            "--no-recurse-submodules",
            "--filter=blob:none",
            "origin",
            "--stdin",
            data=b"\n".join(missing) + b"\n",
        )
    raw = git(repo, "cat-file", "--batch", data=query)
    offset = 0
    blobs = {}
    for oid in oids:
        end = raw.index(b"\n", offset)
        actual, kind, size = raw[offset:end].decode().split()
        content = raw[end + 1 : end + 1 + int(size)]
        offset = end + 2 + int(size)
        expected = hashlib.sha1(
            f"blob {len(content)}\0".encode() + content, usedforsecurity=False
        ).hexdigest()
        if actual != oid or expected != oid or kind != "blob":
            raise SystemExit(f"Wrong object for {repo.name}: {oid}")
        blobs[oid] = content
    return {path: blobs[tree[path]] for path in paths}


PATCHES = ("PrimeNumberTheoremAnd", "StrongPNT")
HEADER = re.compile(r"(?:(?:public|private|meta)\s+)*import\s+(?:all\s+)?([\w.\']+)")
INDEX = re.compile(
    r"^diff --git a/([\w./-]+) b/\1\n(?:new file mode 100644\n)?"
    r"(?:index ([0-9a-f]+)\.\.([0-9a-f]+))?",
    re.MULTILINE,
)


def patched(
    repo: Path, patch: bytes, folder: Path, *, offline: bool
) -> dict[str, bytes]:
    """Verify preimages, apply exactly the prescribed patch and verify postimages."""
    tree = listing(repo, offline=offline)
    paths = [
        f
        for f in tree
        if f.endswith(".lean")
        or f in ("LICENSE", "NOTICE", "lakefile.toml", "lean-toolchain")
    ]
    original = read(repo, tree, paths, offline=offline)
    text = patch.decode()
    changes = INDEX.findall(text)
    if len(changes) != text.count("diff --git ") or not changes:
        raise SystemExit(f"Unexpected patch format for {repo.name}")
    for name, before, _ in changes:
        if not tree.get(name, "0000000").startswith(before) or ".." in Path(name).parts:
            raise SystemExit(f"Patch preimage mismatch: {name}")
    if offline and not folder.is_dir():
        raise SystemExit(f"Missing applied patch for {repo.name}")
    if not folder.exists():
        folder.mkdir(parents=True)
        for name, data in original.items():
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
        git(folder, "apply", "--no-index", "--check", "-", data=patch)
        git(folder, "apply", "--no-index", "--whitespace=nowarn", "-", data=patch)
    git(folder, "apply", "--no-index", "--reverse", "--check", "-", data=patch)
    for name, _, after in changes:
        data = (folder / name).read_bytes()
        oid = hashlib.sha1(
            f"blob {len(data)}\0".encode() + data, usedforsecurity=False
        ).hexdigest()
        if name == "StrongPNT/Erdos970/PNT5_Strong.lean":
            # The patch's abbreviated postimage ID is stale. Verify all 5754 added lines.
            added = patch.split(b"@@ -0,0 +1,5754 @@\n", 1)[1].split(b"diff --git ", 1)[
                0
            ]
            lines = added.splitlines(keepends=True)
            if (
                len(lines) != 5754
                or not all(line.startswith(b"+") for line in lines)
                or data != b"".join(line[1:] for line in lines)
            ):
                raise SystemExit(f"Patch contents differ: {name}")
            print("Verified every added line despite a stale index line:", name)
        elif not after:
            # Two final diffs lack an index line. Check all outputs independently below.
            if name not in (
                "PrimeNumberTheoremAnd/IEANTN/Mertens.lean",
                "PrimeNumberTheoremAnd/PerronFormula.lean",
            ):
                raise SystemExit(f"Missing patch index: {name}")
        elif not oid.startswith(after):
            raise SystemExit(f"Patch postimage mismatch: {name} {oid} != {after}")
        original[name] = data
    if original["lean-toolchain"].strip() != b"leanprover/lean4:v4.34.1":
        raise SystemExit(f"Wrong toolchain for {repo.name}")
    print("Applied", repo.name, len(changes), "files", flush=True)
    return original


def imports(data: bytes) -> list[str]:
    """Read the one-import-per-line headers of the pinned sources."""
    names = []
    depth = 0
    for line in data.decode().splitlines():
        if depth or line.lstrip().startswith("/-"):
            depth += line.count("/-") - line.count("-/")
            if depth < 0 or (not depth and line.split("-/")[-1].strip()):
                raise SystemExit(f"Ambiguous comment in header: {line}")
            continue
        line = line.partition("--")[0].strip()
        if line in ("", "module", "prelude"):
            continue
        match = HEADER.fullmatch(line)
        if not match:
            if "import " in line:
                raise SystemExit(f"Unexpected import: {line}")
            break
        names.append(match[1])
    if depth:
        raise SystemExit("Unclosed header comment")
    return names


def dependencies(
    archive: Path, stores: Path, patches: Path, *, offline: bool = False
) -> dict[str, bytes]:
    """Follow the actual solution imports from Xu through the patched libraries."""
    with tarfile.open(archive) as tar:
        config = json.load(tar.extractfile("comparator.json"))
        manifest = json.load(tar.extractfile("lake-manifest.json"))
        local = {
            f.name: tar.extractfile(f).read()
            for f in tar
            if f.isfile() and f.name.endswith(".lean")
        }
    project = manifest["name"]
    packages = tuple(PATCHES)
    supplied = {p["name"].strip("«»"): p for p in manifest["packages"]}
    for name in ("OAI", *packages):
        row = supplied[name]
        url, pin = PACKAGES[name]
        if (
            row["rev"] != pin
            or row["url"].removesuffix(".git") != "https://github.com/" + url
        ):
            raise SystemExit(f"Wrong project pin: {name}")
    repo = stores / "OAI"
    tree = listing(repo, offline=offline)
    paths = [f"lean/patches/{name}-lean4341.patch" for name in packages]
    upstream = read(
        repo,
        tree,
        ["lean/LICENSE", "lean/lakefile.lean", "lean/lake-manifest.json", *paths],
        offline=offline,
    )

    def coordinates(p: dict) -> tuple[str, str, str, str | None]:
        return p["name"], p["url"].removesuffix(".git"), p["rev"], p["subDir"]

    original = json.loads(upstream["lean/lake-manifest.json"])["packages"]
    if (
        len(original) != 42
        or len(supplied) != 43
        or supplied["OAI"]["subDir"] != "lean"
        or {coordinates(p) for p in original}
        != {coordinates(p) for n, p in supplied.items() if n != "OAI"}
    ):
        raise SystemExit("The project dependencies differ from the upstream pins")
    libs = {}
    output = {"licenses/OAI/LICENSE": upstream["lean/LICENSE"]}
    for name, path in zip(packages, paths, strict=True):
        files = patched(stores / name, upstream[path], patches / name, offline=offline)
        for filename, content in files.items():
            if filename.endswith(".lean"):
                libs[filename] = content
            elif Path(filename).name.startswith(("LICENSE", "NOTICE")):
                output[f"licenses/{name}/{filename}"] = content

    pending = {config["solution_module"]}
    seen = set()
    while pending:
        batch = sorted(pending)
        seen.update(pending)
        pending.clear()
        paths = [
            "lean/" + m.replace(".", "/") + ".lean"
            for m in batch
            if m.startswith("OAI.")
        ]
        if paths:
            fetched = read(repo, tree, paths, offline=offline)
            libs.update(
                {path.removeprefix("lean/"): data for path, data in fetched.items()}
            )
        for module in batch:
            path = module.replace(".", "/") + ".lean"
            if path in local:
                data = local[path]
            elif path in libs:
                data = libs[path]
                output[path] = data
            elif module.split(".")[0] in (
                "Batteries",
                "Mathlib",
                "Lean",
                "Std",
                "Init",
            ):
                continue
            else:
                raise SystemExit(f"Unresolved import: {module}")
            if module == "Challenge":
                raise SystemExit("The solution imports the challenge")
            pending.update(m for m in imports(data) if m not in seen)
    counts = {}
    for name in seen:
        key = name.split(".")[0]
        counts[key] = counts.get(key, 0) + 1
    print(project, sorted(counts.items()), flush=True)
    if (counts.get(project), counts.get("Erdos821")) != (161, 826):
        raise SystemExit("The imported module counts differ from the pinned project")
    if (
        counts.get("OAI", 0) < 12
        or "PrimeNumberTheoremAnd/Erdos970/MertensClassical.lean" not in output
    ):
        raise SystemExit("Missing OAI imports or patched Mertens source")
    if any(
        p.startswith("StrongPNT/") and not p.startswith("StrongPNT/Erdos970/")
        for p in output
    ):
        raise SystemExit("Unexpected StrongPNT root")
    return output


def bundle(files: dict[str, bytes]) -> bytes:
    """Package the import closure and licenses, keeping the tools and stores separate."""
    buf = io.BytesIO()
    with tarfile.open(fileobj=buf, mode="w") as tar:
        for name, content in sorted(files.items()):
            info = tarfile.TarInfo(name)
            info.size = len(content)
            tar.addfile(info, io.BytesIO(content))
    return gzip.compress(buf.getvalue(), compresslevel=6, mtime=0)


if __name__ == "__main__":
    phase, archive, directory = sys.argv[1:]
    if phase not in ("fetch", "check"):
        raise SystemExit("Expected fetch or check")
    work = Path(directory)
    files = dependencies(Path(archive), work / "stores", work / "patched", offline=phase == "check")
    data = bundle(files)
    destination = work / "dependencies.tar.gz"
    if phase == "fetch":
        with destination.open("xb") as output:
            output.write(data)
    elif gzip.decompress(data) != gzip.decompress(destination.read_bytes()):
        raise SystemExit("The import closure changed")
