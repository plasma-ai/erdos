"""Fetch the pinned OAI files as Git data for the standalone fetch step only."""

import gzip
import json
import subprocess
import sys
from pathlib import Path

PIN = "0a7d702ba75db81ba09de7600adeefcd637588c1"


def main(work: Path) -> None:
    repository = work / "oai"
    repository.mkdir()

    def git(*args: str, data: bytes | None = None) -> bytes:
        return subprocess.check_output(
            ["git", "-C", repository, "-c", "fetch.fsckObjects=true", *args], input=data
        )

    index = json.loads(Path(__file__).with_name("oai.json").read_bytes())
    git("init", "-q", "--bare")
    git("remote", "add", "origin", "https://github.com/openai/math.git")
    git("fetch", "-q", "--no-tags", "--depth=1", "--filter=blob:none", "origin", PIN)
    if git("rev-parse", "FETCH_HEAD").decode().strip() != PIN:
        raise SystemExit("OAI commit mismatch")
    objects = {}
    for line in git("ls-tree", "-rz", PIN, "--", "lean/LICENSE", "lean/OAI").split(
        b"\0"
    )[:-1]:
        info, name = line.decode().split("\t", 1)
        if name in index and info.startswith("100644 blob "):
            objects[name] = info.split()[2]
    if set(objects) != set(index):
        raise SystemExit("OAI path mismatch")
    requested = "".join(oid + "\n" for oid in objects.values()).encode()
    git(
        "fetch",
        "-q",
        "--no-tags",
        "--no-write-fetch-head",
        "--no-recurse-submodules",
        "--stdin",
        "origin",
        data=requested,
    )
    archive = git(
        "archive", "--worktree-attributes", "--format=tar", PIN, "--", *sorted(index)
    )
    with (work / "dependencies.tar.gz").open("xb") as output:
        output.write(gzip.compress(archive, mtime=0))


if __name__ == "__main__":
    main(Path(sys.argv[1]))
