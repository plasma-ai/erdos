#!/usr/bin/env bash
# Rebuild three developments of OpenAI's Lean formalizations at their own pinned toolchain: the
# Euclidean Steinitz–Bergström theorem, the plane-coloring bounds of "The Euclidean plane is not
# five-colorable" and the weak pinned planar distance theorem. Check each theorem with Comparator
# against its challenge, and replay it in the Lean kernel from an empty environment: the procedure
# the receipts in the three cards' evidence/verify/ folders record.
#
# usage: replay.sh WORKDIR [fetch|check] [steinitz|five_color|pinned|all]
#   WORKDIR  a scratch folder outside the repository. It receives the extracted tree and its build,
#            Mathlib and its dependencies, Comparator and lean4export, and a partial clone of the
#            source repository for the comparison: several GB beside the Mathlib cache, which
#            Mathlib's cache tool keeps in its own cache folder.
#   fetch    the steps that need the network, once for the three developments. Extract
#            ../assets/openai_math_formalization.tar.gz into a fresh folder; compare it with the
#            same files of a fresh `git archive` of the pinned commit, reporting and never refusing
#            a difference; set the release's lakefile.lean and lake-manifest.json aside, where Lake
#            does not look, and put the card's declarative ../assets/build_configuration/ in their
#            place, with the weak pinned distances card's own challenge for two declarations; fetch
#            the toolchain, Mathlib and its dependencies, and Mathlib's cache; fetch Comparator and
#            lean4export at the toolchain's tag, with their dependencies. It builds Mathlib's cache
#            tool and no module of the tree, and says so.
#   check    the offline steps, under sandbox-exec with ./build.sb on macOS: no network, and writes
#            only inside WORKDIR, where TMPDIR points for every command too. Build Comparator and
#            lean4export; then, for each Comparator configuration of the chosen development, run
#            Comparator before anything else builds its solution module, as Comparator requires,
#            run the Conjectures.io card's Replay.lean on each target, and print the targets'
#            axioms. Comparator's sandbox, landrun, runs only on Linux; elsewhere its own
#            scripts/fake-landrun.sh stands in, and the run relies on build.sb.
#   steinitz|five_color|pinned|all  the development that check runs, all three by default;
#            fetch takes no development.
#   With no phase, fetch and then check.
# needs: bash, tar, gzip, git, sed and elan, and network access for fetch.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
assets=$here/../assets
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
pins=$repo/library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/evidence/assets/comparator
# the commit the archive was made from; it holds files of that commit's lean/ folder
commit=adc7f1241b42e322a6451854ab7e4b4c146bf78a
usage() {
    echo "usage: replay.sh WORKDIR [fetch|check] [steinitz|five_color|pinned|all]" >&2
    exit 2
}
[ $# -ge 1 ] && [ $# -le 3 ] || usage
mkdir -p "$1"
# the folder's physical path, since the sandbox profile matches paths with their links resolved
work=$(cd "$1" && pwd -P)
phase=${2:-all}
development=${3:-all}
src=$work/openai-math-lean
tools=$work/tools
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    rm -rf "$src"
    mkdir -p "$src"
    tar -xzf "$assets/openai_math_formalization.tar.gz" -C "$src"

    echo "== compare with the source repository at $commit"
    rm -rf "$work/upstream" "$work/fresh"
    # a partial clone, which fetches the commits and trees and only the files read; the
    # repository's full history holds every manuscript of the release and is over a gigabyte
    if git clone --quiet --filter=blob:none --no-checkout https://github.com/openai/math.git \
        "$work/upstream"; then
        if git -C "$work/upstream" cat-file -e "$commit^{commit}" 2>/dev/null; then
            mkdir -p "$work/fresh"
            # the archive holds part of the commit's lean/ folder, so the fresh one
            # takes the same files, listed from the archive itself
            (cd "$src" && find . -type f | sed 's|^\./||' | LC_ALL=C sort) >"$work/held.txt"
            # through a file: macOS tar stops reading at the end-of-archive marker, and the pipe's
            # writer would then die of SIGPIPE under pipefail
            xargs git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit:lean" -- \
                <"$work/held.txt"
            tar -xf "$work/fresh.tar" -C "$work/fresh"
            if diff -r "$src" "$work/fresh" >/dev/null; then
                echo "the extracted tree matches git archive $commit:lean for its files"
            else
                echo "WARNING: the extracted tree differs from git archive $commit:lean" >&2
            fi
        else
            echo "WARNING: $commit is not in the source repository; the tree was not compared" >&2
        fi
    else
        echo "WARNING: the source repository is unreachable; the tree was not compared" >&2
    fi

    # the release's lakefile.lean is a program that Lake runs whenever it loads the
    # workspace, and it fetches and patches 41 packages that the three developments do not
    # import. It and the release's manifest go aside, where Lake does not look, and the card's
    # declarative configuration takes their place: the release's package option and Mathlib at
    # the release's revision, nothing else. The weak pinned distances card's own challenge for
    # pins and exists_pin_eventually, which the release's challenge does not state, goes in too
    echo "== $(stamp) the card's configuration in place of the release's"
    mkdir -p "$src/release_configuration"
    mv "$src/lakefile.lean" "$src/lake-manifest.json" "$src/release_configuration/"
    cp "$assets/build_configuration/lakefile.toml" "$assets/build_configuration/lake-manifest.json" \
        "$src/"
    cp "$pins/PinsChallenge.lean" "$pins/PinsChallenge.json" "$src/"

    echo "== $(stamp) toolchain $(cat "$src/lean-toolchain"), Mathlib and its dependencies and Mathlib's cache"
    # with a declarative lakefile, loading the workspace runs only Mathlib's
    # and its dependencies' own configuration code
    (cd "$src" && lake exe cache get)
    # the packages the manifest pins, and nothing else
    echo "packages: $(cd "$src/.lake/packages" && printf '%s ' *)"
    # nothing of the tree is elaborated outside the sandbox: the step above builds Mathlib's cache
    # tool and unpacks Mathlib's prebuilt files, and leaves the tree's own build folder without a
    # file
    built=0
    [ ! -d "$src/.lake/build" ] || built=$(find "$src/.lake/build" -type f | wc -l)
    if [ "$built" -eq 0 ]; then
        echo "the fetch phase built no module of the tree"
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
        # neither tool has a tag for the patch release v4.34.1; take the tag of the minor
        # release, v4.34.0, and say so
        name_tag=$tag
        if ! git ls-remote --exit-code --tags "https://github.com/leanprover/$name.git" \
            "refs/tags/$tag" >/dev/null; then
            name_tag=${tag%.*}.0
            echo "WARNING: $name has no tag $tag; taking $name_tag" >&2
        fi
        git clone --quiet --depth 1 --branch "$name_tag" "https://github.com/leanprover/$name.git" \
            "$tools/$name"
        echo "$name $name_tag $(git -C "$tools/$name" rev-parse HEAD)"
        # a tool whose toolchain differs from the tree's is built with the tree's, since Lean
        # refuses .olean files that another Lean build wrote, and lean4export reads the tree's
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

# verify CONFIG SOLUTION CHALLENGE TARGET...: run Comparator with CONFIG, replay each TARGET of
# SOLUTION against CHALLENGE, and print the axioms of the targets
verify() {
    local config=$1 solution=$2 challenge=$3 target
    shift 3
    # Comparator builds the challenge, then the solution module and with it
    # the modules of its closure, and compares the statements of the targets term for term. The
    # closures of the four solution modules share no file, so no configuration's solution module
    # is built before its own Comparator run
    echo "== $(stamp) Comparator with $config, with $landrun"
    (cd "$src" && run env COMPARATOR_LANDRUN="$landrun" \
        COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
        lake env "$tools/comparator/.lake/build/bin/comparator" "$config")
    # The shared Replay.lean calls Lean.Kernel.Environment.replay, which Lean v4.34.1 has, so the
    # run uses it unchanged
    for target in "$@"; do
        echo "== $(stamp) kernel replay of $target"
        (cd "$src" && run lake env lean --run "$replay" "$solution" "$challenge" "$target")
    done
    {
        echo "import $solution"
        for target in "$@"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    (cd "$src" && run lake env lean "$work/PrintAxioms.lean")
}

check() {
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        (cd "$tools/$name" && run lake build)
    done
    landrun=$(command -v landrun || echo "$tools/comparator/scripts/fake-landrun.sh")
    # stop here if the tag taken has no scripts/fake-landrun.sh
    [ -x "$landrun" ] || {
        echo "neither landrun nor $landrun is there to run" >&2
        exit 1
    }
    # the developments one after another, each with the release's own Comparator
    # configuration for it, under ComparatorChallenges/
    if [ "$development" = steinitz ] || [ "$development" = all ]; then
        verify ComparatorChallenges/SteinitzBergstrom.json OAI.Analysis.Steinitz.Main \
            ComparatorChallenges.SteinitzBergstrom OAI.EuclideanSteinitzBergstrom.main
    fi
    if [ "$development" = five_color ] || [ "$development" = all ]; then
        verify ComparatorChallenges/EuclideanFiveColor.json OAI.Geometry.PlaneColoring.Five \
            ComparatorChallenges.EuclideanFiveColor OAI.EuclideanFiveColor.no_proper_five_coloring
        verify ComparatorChallenges/PlaneColoring.json OAI.Geometry.PlaneColoring.Main \
            ComparatorChallenges.PlaneColoring OAI.Problem160.properColoring_seven
    fi
    if [ "$development" = pinned ] || [ "$development" = all ]; then
        verify ComparatorChallenges/PinnedDistances.json OAI.Geometry.PinnedDistances.Main \
            ComparatorChallenges.PinnedDistances OAI.WeakPinned.main
        # the release's challenge does not state pins and exists_pin_eventually, which
        # Pins.lean declares; the card's own PinsChallenge.lean states them with the release's
        # definitions, and nothing has built OAI.Geometry.PinnedDistances.Pins before this run
        echo "the release's challenge does not state OAI.WeakPinned.pins and" \
            "OAI.WeakPinned.exists_pin_eventually: they are checked against the card's own" \
            "challenge, PinsChallenge.lean"
        verify PinsChallenge.json OAI.Geometry.PinnedDistances.Pins PinsChallenge \
            OAI.WeakPinned.pins OAI.WeakPinned.exists_pin_eventually
    fi
    echo "== $(stamp) done"
}

case $development in
    steinitz | five_color | pinned | all) ;;
    *) usage ;;
esac
case $phase in
    fetch) fetch ;;
    check) check ;;
    all) fetch && check ;;
    *) usage ;;
esac
