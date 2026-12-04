#!/usr/bin/env bash
# Rebuild Robert Leshner's Problem 561 formalization at its own pinned toolchain, check its theorem
# with Comparator against the challenge in ../assets/comparator/, and replay it in the Lean kernel
# from an empty environment: the procedure a receipt in ../verify/ records.
#
# This script has not been run. `bash -n` is the only check made on it. A line marked UNTESTED is
# new here and nothing has exercised it. The unmarked lines are those of the corpus's other replay
# scripts, which have run on other trees and toolchains, but never on this tree or on Lean v4.33.1.
#
# usage: replay.sh WORKDIR [fetch|check]
#   WORKDIR  a scratch folder outside the repository. It receives the extracted tree and its build,
#            Comparator and lean4export, and a clone of the source repository for the comparison:
#            several GB beside the Mathlib cache, which lake keeps in its own cache folder.
#   fetch    the steps that need the network. Extract ../assets/erdos_561_formalization.tar.gz
#            into a fresh folder; compare it with a fresh `git archive` of the pinned commit,
#            reporting and never refusing a difference; add the challenge, the solution and
#            Comparator's configuration from ../assets/comparator/, which the tree lacks; fetch
#            the toolchain, Formal Conjectures, Mathlib and its cache; fetch Comparator and
#            lean4export at the toolchain's tag, with their dependencies. It builds Mathlib's cache
#            tool and no module of the tree, the challenge or the solution, and says so.
#   check    the offline steps, under sandbox-exec with ./build.sb on macOS: no network, and writes
#            only inside WORKDIR, where TMPDIR points for every command too. Build Comparator
#            and lean4export; run Comparator with the added comparator.json before anything else
#            builds Solution, as Comparator requires; run the Conjectures.io card's Replay.lean on
#            the theorem, in a copy adapted to Lean v4.33.1; print its axioms. Comparator's
#            sandbox, landrun, runs only on Linux; elsewhere its own scripts/fake-landrun.sh stands
#            in, and the run relies on build.sb.
#   With neither, fetch and then check.
# needs: bash, tar, gzip, git, sed and elan, and network access for fetch.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
assets=$here/../assets
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
# the commit the archive was made from
commit=e295aeb88d59b15a0eeb2036712ea7d074a001fc
targets=(Erdos561.erdos_561)
[ $# -ge 1 ] && [ $# -le 2 ] || {
    echo "usage: replay.sh WORKDIR [fetch|check]" >&2
    exit 2
}
mkdir -p "$1"
# the folder's physical path, since the sandbox profile matches paths with their links resolved
work=$(cd "$1" && pwd -P)
phase=${2:-all}
src=$work/erdos-561
tools=$work/tools
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    rm -rf "$src"
    mkdir -p "$src"
    tar -xzf "$assets/erdos_561_formalization.tar.gz" -C "$src"

    echo "== compare with the source repository at $commit"
    rm -rf "$work/upstream" "$work/fresh"
    if git clone --quiet https://github.com/rleshner/erdos-561.git "$work/upstream"; then
        # UNTESTED: the author has replaced the repository's published history before, so the
        # pinned commit may be gone from a fresh clone; that is reported, not refused
        if git -C "$work/upstream" cat-file -e "$commit^{commit}" 2>/dev/null; then
            mkdir -p "$work/fresh"
            # through a file: macOS tar stops reading at the end-of-archive marker, and the pipe's
            # writer would then die of SIGPIPE under pipefail
            git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit"
            tar -xf "$work/fresh.tar" -C "$work/fresh"
            if diff -r "$src" "$work/fresh" >/dev/null; then
                echo "the extracted tree matches git archive $commit"
            else
                echo "WARNING: the extracted tree differs from git archive $commit" >&2
            fi
        else
            echo "WARNING: $commit is not in the source repository; the tree was not compared" >&2
        fi
    else
        echo "WARNING: the source repository is unreachable; the tree was not compared" >&2
    fi

    # UNTESTED: the tree has no challenge, solution or Comparator configuration of its own. Add the
    # card's, and register Challenge and Solution as libraries at the end of the tree's lakefile,
    # so that lake, and Comparator through it, can build them; the lakefile's own lines stay as
    # they are, and its requirements and manifest are unchanged
    echo "== $(stamp) add the challenge, the solution and comparator.json"
    cp "$assets/comparator/Challenge.lean" "$assets/comparator/Solution.lean" \
        "$assets/comparator/comparator.json" "$src/"
    printf '\n[[lean_lib]]\nname = "Challenge"\n\n[[lean_lib]]\nname = "Solution"\n' \
        >>"$src/lakefile.toml"

    echo "== $(stamp) toolchain $(cat "$src/lean-toolchain"), its dependencies and Mathlib's cache"
    # UNTESTED on this tree: Mathlib comes in through Formal Conjectures, not as a direct
    # requirement; the tree's own scripts/verify.py calls `lake exe cache get` here the same way,
    # with a list of modules
    (cd "$src" && lake exe cache get)
    # nothing of the tree is elaborated outside the sandbox: the step above builds Mathlib's cache
    # tool and unpacks Mathlib's prebuilt files, and leaves the tree's own build folder without a
    # file
    built=0
    [ ! -d "$src/.lake/build" ] || built=$(find "$src/.lake/build" -type f | wc -l)
    if [ "$built" -eq 0 ]; then
        echo "the fetch phase built no module of the tree, the challenge or the solution"
    else
        echo "WARNING: the fetch phase left $((built)) files in $src/.lake/build" >&2
    fi

    # Comparator and lean4export at the tag that matches the toolchain
    toolchain=$(cat "$src/lean-toolchain")
    tag=${toolchain#*:}
    echo "== $(stamp) Comparator and lean4export at $tag"
    rm -rf "$tools"
    mkdir -p "$tools"
    for name in comparator lean4export; do
        # UNTESTED: whether each tool has a tag for the patch release v4.33.1 is not known here;
        # without one, take the tag of the minor release, v4.33.0, and say so
        name_tag=$tag
        if ! git ls-remote --exit-code --tags "https://github.com/leanprover/$name.git" \
            "refs/tags/$tag" >/dev/null; then
            name_tag=${tag%.*}.0
            echo "WARNING: $name has no tag $tag; taking $name_tag" >&2
        fi
        git clone --quiet --depth 1 --branch "$name_tag" "https://github.com/leanprover/$name.git" \
            "$tools/$name"
        echo "$name $name_tag $(git -C "$tools/$name" rev-parse HEAD)"
        # UNTESTED: a tool whose toolchain differs from the tree's is built with the tree's, since
        # Lean refuses .olean files that another Lean build wrote, and lean4export reads the tree's
        pinned=$(cat "$tools/$name/lean-toolchain")
        if [ "$pinned" != "$toolchain" ]; then
            echo "WARNING: $name pins $pinned; building it with $toolchain" >&2
            echo "$toolchain" >"$tools/$name/lean-toolchain"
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

check() {
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        (cd "$tools/$name" && run lake build)
    done
    landrun=$(command -v landrun || echo "$tools/comparator/scripts/fake-landrun.sh")
    # UNTESTED: stop here if the tag taken has no scripts/fake-landrun.sh
    [ -x "$landrun" ] || {
        echo "neither landrun nor $landrun is there to run" >&2
        exit 1
    }
    echo "== $(stamp) Comparator, with $landrun"
    # UNTESTED on this tree: Comparator builds Challenge, then Solution and with it the 396 modules
    # of the author's library, and compares the two statements of Erdos561.erdos_561 term for term
    (cd "$src" && run env COMPARATOR_LANDRUN="$landrun" \
        COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
        lake env "$tools/comparator/.lake/build/bin/comparator" comparator.json)
    # The shared Replay.lean calls Lean.Kernel.Environment.replay, which Lean v4.34.0 introduced.
    # At v4.33.1 the function is Lean.Environment.replay: it takes the Environment itself and
    # returns one wrapped around the replayed kernel environment, and only that kernel environment
    # shows the replayed constants to a lookup. The copy the run uses changes that one line and
    # nothing else: it replays with the v4.33.1 function and keeps the kernel environment of the
    # result, so that the lookups after it are the kernel's own, as on later versions.
    old='let replayed ← empty\.toKernelEnv\.replay closure'
    new='let replayed := (← Lean.Environment.replay closure empty).toKernelEnv'
    sed "s/$old/$new/" "$replay" >"$work/Replay.lean"
    grep -qF "$new" "$work/Replay.lean" || {
        echo "the line to adapt for Lean v4.33.1 is not in $replay" >&2
        exit 1
    }
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        (cd "$src" && run lake env lean --run "$work/Replay.lean" Solution Challenge "$target")
    done
    {
        echo 'import Solution'
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    (cd "$src" && run lake env lean "$work/PrintAxioms.lean")
    echo "== $(stamp) done"
}

case $phase in
    fetch) fetch ;;
    check) check ;;
    all) fetch && check ;;
    *)
        echo "usage: replay.sh WORKDIR [fetch|check]" >&2
        exit 2
        ;;
esac
