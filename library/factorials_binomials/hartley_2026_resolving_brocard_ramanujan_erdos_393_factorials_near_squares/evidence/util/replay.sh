#!/usr/bin/env bash
# Rebuild the Lean development of Jonathan S. Hartley's paper on factorials near squares at its own
# pinned toolchain, check its 18 theorems with Comparator against the tree's own challenge, and
# replay each in the Lean kernel from an empty environment.
#
# The Linux run is recorded in ../verify/replay_receipt_2.md. The macOS run recorded in
# ../verify/replay_receipt.md used the toolchain's own `lake comparator` with Comparator's sandbox
# off. The macOS path with the stand-in has not been run on the proof tree.
# check_replay was also run on sample records: one complete, and
# one each with a forbidden axiom, a missing axiom and a repeated axiom.
#
# usage: replay.sh WORKDIR [fetch|check]
#   WORKDIR  a fresh scratch folder outside the repository. It receives the extracted tree and its
#            build, Comparator and lean4export, and a clone of the source repository for the
#            comparison: about 10 GB beside the Mathlib cache, which lake keeps in its own cache
#            folder. The tree vendors a port of OpenAI's Lean development for Beal's conjecture, so
#            the build is long.
#   fetch    the steps that need the network. Extract ../assets/erdos_393_formalization.tar.gz
#            into a fresh folder; compare it with a fresh `git archive` of the pinned commit,
#            reporting and never refusing a difference; fetch the toolchain, Mathlib and its
#            cache; fetch Comparator and lean4export at the toolchain's tag, with their
#            dependencies. It builds Mathlib's cache tool and no module of the tree, and says so.
#   check    the offline steps. On macOS each command runs under sandbox-exec with ./build.sb: no
#            network, and writes only inside WORKDIR, where TMPDIR points for every command too.
#            On Linux, run in an offline environment. Comparator requires landrun and a user
#            systemd manager. The other commands have no outer sandbox. Check that the source
#            outside the project's .lake folder is still the archive's and that its
#            comparator.json names the targets, definitions and axioms below; build Comparator
#            and lean4export; run Comparator on the tree's own Challenge, Solution and
#            comparator.json before anything else builds Solution, as Comparator requires; run the
#            Conjectures.io card's Replay.lean on each theorem, requiring exactly the three
#            standard axioms in each closure; print the axioms. The tree's comparator.json asks
#            for NanoDa beside Lean's kernel, and Comparator is given the toolchain's own
#            nanoda_bin. Comparator's sandbox, landrun, runs only on Linux; on macOS its own
#            scripts/fake-landrun.sh stands in, and the run relies on build.sb, which does not
#            isolate the checker from the code it builds.
#   With neither, fetch and then check.
# needs: bash, awk, tar, gzip, git, Python 3 and elan, and network access for fetch.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
archive=$here/../assets/erdos_393_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
# the commit the archive was made from
commit=d2b5a0b45561d0caf55f986a0fe3ad4dd3765498
targets=(
    BrocardErdos.brocard_ramanujan
    BrocardErdos.factorial_eq_two_consecutive
    BrocardErdos.factorial_eq_three_consecutive
    BrocardErdos.spread_one
    BrocardErdos.spread_two
    BrocardErdos.spread_eventually_false
    BrocardErdos.f393_div_tendsto_one
    BrocardErdos.f393_le_of_dvd
    BrocardErdos.f393_gap_unbounded
    BrocardErdos.f393_gap_upper
    BrocardErdos.two_adic_window
    BrocardErdos.pow2_window
    BrocardErdos.factorial_mul_factorial_near
    BrocardErdos.factorial_mul_factorial_finite
    BrocardErdos.dabrowski_log
    BrocardErdos.dabrowski_le
    BrocardErdos.large_prime_factorial_add_one
    BrocardErdos.large_prime_factorial_sub_one
)
[ $# -ge 1 ] && [ $# -le 2 ] || {
    echo "usage: replay.sh WORKDIR [fetch|check]" >&2
    exit 2
}
mkdir -p "$1"
# the folder's physical path, since the sandbox profile matches paths with their links resolved
work=$(cd "$1" && pwd -P)
phase=${2:-all}
src=$work/brocard-ramanujan-erdos393
tools=$work/tools
# the tree keeps its Lean project in a folder of its own
project=$src/palomar
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    mkdir "$src"
    tar -xzf "$archive" -C "$src"

    echo "== compare with the source repository at $commit"
    if git clone --quiet https://github.com/jon-hartley/brocard-ramanujan-erdos393.git \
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
    run python3 -I - "$src" "$archive" "$commit" "${targets[@]}" <<'PYTHON'
import json
import stat
import sys
import tarfile
from pathlib import Path

source, archive, commit, *targets = sys.argv[1:]
src = Path(source)
project = src / "palomar"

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
definitions = ["BrocardErdos.SpreadProduct", "BrocardErdos.IsWindow", "BrocardErdos.f393"]
if config["definition_names"] != definitions:
    raise SystemExit("Definitions differ from comparator.json")
if config["permitted_axioms"] != ["propext", "Quot.sound", "Classical.choice"]:
    raise SystemExit("Permitted axioms differ from comparator.json")
# the tree asks for NanoDa beside Lean's kernel, and names no other checker
if config.get("enable_nanoda") is not True or "external_kernels" in config:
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
    # The tree's comparator.json asks for NanoDa, which Comparator runs as the bare command
    # `nanoda_bin` unless it is told where the program is. The toolchain keeps it in its own bin
    # folder, which elan does not put on PATH.
    nanoda=$prefix/bin/nanoda_bin
    for tool in "$landrun" "$nanoda"; do
        [ -x "$tool" ] || {
            echo "$tool is not there to run" >&2
            exit 1
        }
    done
    # Comparator builds Challenge, then Solution and with it the tree's libraries, exports both
    # with lean4export, compares the 18 statements and the three definitions term for term, and
    # checks the export with NanoDa and with Lean's kernel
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
    *)
        echo "usage: replay.sh WORKDIR [fetch|check]" >&2
        exit 2
        ;;
esac
