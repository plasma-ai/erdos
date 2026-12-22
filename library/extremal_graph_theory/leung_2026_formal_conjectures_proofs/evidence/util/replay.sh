#!/usr/bin/env bash
# Verify one of Mira Leung's registered targets on the source's pinned Lean toolchain.
#
# usage: replay.sh WORKDIR PROBLEM [fetch|check]
# Use a fresh work folder outside the repository for each problem.
# PROBLEM is 60, 566, 569, 573, 643 (part i), 706, 911, 996 or 1199.
# Fetch compares the held archive with the source and retrieves dependencies.
# Check runs under build.sb on macOS. On Linux, run check in a network-disabled VM.
# Comparator builds the challenge and solution. Replay.lean then checks the target's
# dependencies in an empty Lean kernel. The script prints the target's axioms.
# With neither phase specified, the script runs fetch and then check.
# needs: bash, awk, tar, gzip, git, Python 3 and elan, and network access for fetch.
# Linux needs landrun and a user systemd manager.
# On macOS the outer profile restricts writes and network access but does
# not isolate the checker from the build.
set -euo pipefail

usage() {
    echo "usage: replay.sh WORKDIR PROBLEM [fetch|check]" >&2
    echo "PROBLEM must be 60, 566, 569, 573, 643, 706, 911, 996 or 1199." >&2
    exit 2
}

[ $# -ge 2 ] && [ $# -le 3 ] || usage
problem=$2
phase=${3:-all}
here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
# Each archive holds the whole source repository at the indicated commit.
case $problem in
    60 | 573 | 706 | 911)
        archive=$here/../assets/erdos_60_formalization.tar.gz
        commit=1c0bc1e398939d7f6bb512efbb0c844a60a33041
        ;;
    566)
        archive=$here/../assets/erdos_566_formalization.tar.gz
        commit=8408bf583121c0af9081233c56d573ab5d8e6ca0
        ;;
    569)
        archive=$here/../assets/erdos_569_formalization.tar.gz
        commit=7cf6c8a74b007417e4252bd9a7b4db1e8b0da5ee
        ;;
    643 | 996)
        archive=$here/../assets/erdos_996_formalization.tar.gz
        commit=e9d5fe02a609187db84fd7e2d27c0199b09d4fd0
        ;;
    1199)
        archive=$here/../assets/erdos_1199_formalization.tar.gz
        commit=fe89b6601e7a779f9a0a9832644ef2b1dbdcad17
        ;;
    *) usage ;;
esac
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
mkdir -p "$1"
# the folder's physical path, since the sandbox profile matches paths with their links resolved
work=$(cd "$1" && pwd -P)
src=$work/src
tools=$work/tools
if [ "$problem" = 643 ]; then
    project=$src/erdos-643-parts-i
    targets=(Erdos643.erdos_643.parts.i)
else
    project=$src/erdos-$problem
    targets=("Erdos$problem.erdos_$problem")
fi
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    mkdir "$src"
    tar -xzf "$archive" -C "$src"

    echo "== compare with the source repository at $commit"
    if git clone --quiet https://github.com/miraleung/formal-conjectures-proofs.git \
        "$work/upstream" && git -C "$work/upstream" cat-file -e "$commit^{commit}"; then
        mkdir "$work/fresh"
        # through a file: macOS tar stops reading at the end-of-archive marker, and the pipe's
        # writer would then die of SIGPIPE under pipefail
        git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit"
        tar -xf "$work/fresh.tar" -C "$work/fresh"
        if git -c core.fileMode=true diff --no-index --quiet -- "$src" "$work/fresh"; then
            echo "the extracted tree matches git archive $commit"
        elif [ "$?" -eq 1 ]; then
            echo "WARNING: the extracted tree differs from git archive $commit" >&2
        else
            echo "WARNING: could not compare the extracted tree with git archive $commit" >&2
        fi
    else
        echo "WARNING: the pinned source is unavailable; the tree was not compared" >&2
    fi

    echo "== $(stamp) toolchain $(cat "$project/lean-toolchain"), Mathlib and its cache"
    # the tree's lakefile.toml is declarative and requires Mathlib alone
    (cd "$project" && lake exe cache get)
    # nothing of the tree is elaborated outside the sandbox: the step above builds Mathlib's cache
    # tool and unpacks Mathlib's prebuilt files, and leaves the tree's own build folder without a
    # file
    built=0
    [ ! -d "$project/.lake/build" ] || built=$(find "$project/.lake/build" -type f | wc -l)
    if [ "$built" -eq 0 ]; then
        echo "the fetch phase built no module of the tree"
    else
        echo "WARNING: the fetch phase left $((built)) files in $project/.lake/build" >&2
    fi

    # Comparator and lean4export at the tag that matches the toolchain
    toolchain=$(cat "$project/lean-toolchain")
    tag=${toolchain#*:}
    echo "== $(stamp) Comparator and lean4export at $tag"
    mkdir "$tools"
    for name in comparator lean4export; do
        git clone --quiet --depth 1 --branch "$tag" "https://github.com/leanprover/$name.git" \
            "$tools/$name"
        echo "$name $tag $(git -C "$tools/$name" rev-parse HEAD)"
        # Lean refuses .olean files that another Lean build wrote, and lean4export reads the tree's
        pinned=$(cat "$tools/$name/lean-toolchain")
        if [ "$pinned" != "$toolchain" ]; then
            echo "$name at $tag pins $pinned, not the tree's $toolchain" >&2
            exit 1
        fi
        # loading the workspace fetches its dependencies at their manifest revisions
        (cd "$tools/$name" && lake env true)
    done
}

run() { # run the command with its temporary files in WORKDIR, under the build sandbox on macOS
    mkdir -p "$work/tmp"
    if [ "$(uname -s)" = Darwin ]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" env TMPDIR="$work/tmp" "$@"
    else
        env TMPDIR="$work/tmp" "$@"
    fi
}

validate_inputs() {
    run python3 -I - "$src" "$archive" "$commit" "$project" "${targets[@]}" <<'PYTHON'
import json
import stat
import sys
import tarfile
from pathlib import Path

source, archive, commit, project, *targets = sys.argv[1:]
src = Path(source)
project = Path(project)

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
        path = src / item.name
        mode = files.pop(path, 0)
        if item.isdir() and stat.S_ISDIR(mode):
            continue
        if not item.isfile() or not stat.S_ISREG(mode):
            raise SystemExit(f"Missing or wrong source file type: {item.name}")
        if (mode ^ item.mode) & stat.S_IXUSR:
            raise SystemExit(f"Executable bit differs from the archive: {item.name}")
        if path.read_bytes() != tree.extractfile(item).read():
            raise SystemExit(f"Source differs from the archive: {item.name}")
if files:
    raise SystemExit(f"Unexpected source path: {next(iter(files))}")

config = json.loads((project / "comparator.json").read_text())
if config["challenge_module"] != "Challenge" or config["solution_module"] != "Solution":
    raise SystemExit("Replay modules differ from comparator.json")
if config["theorem_names"] != targets:
    raise SystemExit("Replay targets differ from comparator.json")
definitions = {
    "erdos-706": ["SimpleGraph.DistancePlaneGraph"],
    "erdos-911": ["SimpleGraph.sizeRamsey"],
}.get(project.name, [])
if config["definition_names"] != definitions:
    raise SystemExit("Definitions differ from comparator.json")
if config["permitted_axioms"] != ["propext", "Quot.sound", "Classical.choice"]:
    raise SystemExit("Permitted axioms differ from comparator.json")
if config.get("enable_nanoda") is not None or "external_kernels" in config:
    raise SystemExit("External kernels differ from comparator.json")
PYTHON
    prefix=$(cd "$project" && run lean --print-prefix)
}

# Replay.lean prints skipped declarations and axioms without including them in its verdict.
# Keep the output for the receipt and require one complete record for this target.
check_replay() {
    awk -v target="$1" '
        function record(field, valid) {
            if (++seen[field] != 1 || !valid) {
                print "Invalid or duplicate " field " for " target > "/dev/stderr"
                failed = 1
            }
        }
        # the closure must hold exactly the three standard axioms, each once and in any order
        function standard(line,    list, names, count, i, found) {
            list = line
            if (sub(/^axioms in closure: #\[/, "", list) != 1 || sub(/\]$/, "", list) != 1) return 0
            count = split(list, names, ", ")
            if (count != 3) return 0
            for (i = 1; i <= count; i++) {
                if (names[i] != "propext" && names[i] != "Classical.choice" &&
                    names[i] != "Quot.sound") return 0
                if (++found[names[i]] != 1) return 0
            }
            return 1
        }
        { print }
        /^closure of / {
            record("closure", $3 == target ":" && $4 ~ /^[1-9][0-9]*$/ && $5 == "constants")
        }
        /^unsafe or partial constants/ {
            record("skips", $0 == "unsafe or partial constants in closure (not replayed by Environment.replay): []")
        }
        /^axioms in closure:/ { record("axioms", standard($0)) }
        /^kernel replay into/ {
            record("replay", $0 ~ /^kernel replay into an empty environment: OK in [0-9]+ ms$/)
        }
        /^challenge / {
            record("type", $0 == "challenge " target " type == solution " target " type: true")
        }
        /^statement closure:/ {
            record("statement", $0 ~ /^statement closure: [1-9][0-9]* constants, identical in challenge and solution: true #\[\]$/)
        }
        /^RESULT:/ { record("verdict", $0 == "RESULT: PASS") }
        END {
            if (failed) exit 1
            if (!seen["closure"] || !seen["skips"] || !seen["axioms"] || !seen["replay"] ||
                !seen["type"] || !seen["statement"] || !seen["verdict"]) {
                print "Incomplete replay for " target > "/dev/stderr"
                exit 1
            }
        }'
}

check() {
    if [ -e "$project/.lake/build/lib/lean/Solution.olean" ]; then
        echo "Solution has already been built. Run fetch in a fresh work folder." >&2
        exit 1
    fi
    # The stand-in depends on the outer macOS sandbox.
    case $(uname -s) in
        Darwin)
            landrun=$tools/comparator/scripts/fake-landrun.sh
            wrapper=(env)
            ;;
        Linux)
            landrun=$(command -v landrun) || {
                echo "Comparator requires landrun on Linux." >&2
                exit 1
            }
            command -v systemd-run >/dev/null || {
                echo "Comparator requires systemd-run on Linux." >&2
                exit 1
            }
            # Use the address-family restriction in the pinned Comparator README.
            wrapper=(systemd-run --user --wait --pipe --property=RestrictAddressFamilies=~AF_UNIX
                --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp")
            ;;
        *)
            echo "The replay supports macOS and Linux." >&2
            exit 1
            ;;
    esac
    validate_inputs
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        (cd "$tools/$name" && run lake build)
    done
    # Make the toolchain's NanoDa available to Comparator.
    nanoda=$prefix/bin/nanoda_bin
    for tool in "$landrun" "$nanoda"; do
        [ -x "$tool" ] || {
            echo "$tool is not there to run" >&2
            exit 1
        }
    done
    echo "== $(stamp) Comparator, with $landrun and $nanoda"
    (cd "$project" && run "${wrapper[@]}" COMPARATOR_LANDRUN="$landrun" \
        COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
        COMPARATOR_NANODA="$nanoda" \
        lake env "$tools/comparator/.lake/build/bin/comparator" comparator.json)
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        (cd "$project" && run lake env lean --run "$replay" Solution Challenge "$target") \
            | check_replay "$target" || {
            # An interrupted replay also leaves an incomplete record. Keep its exit code.
            codes=("${PIPESTATUS[@]}")
            if [ "${codes[0]}" -ne 0 ]; then exit "${codes[0]}"; fi
            exit "${codes[1]}"
        }
    done
    {
        echo 'import Solution'
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    (cd "$project" && run lake env lean "$work/PrintAxioms.lean")
    echo "== $(stamp) done"
}

case $phase in
    fetch) fetch ;;
    check) check ;;
    all)
        fetch
        check
        ;;
    *) usage ;;
esac
