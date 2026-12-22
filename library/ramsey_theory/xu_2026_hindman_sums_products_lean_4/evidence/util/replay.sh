#!/usr/bin/env bash
set -euo pipefail

# Check Problem 172 against the held challenge
# ---------------------------------------------------------
# Usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh work folder outside the repository. Fetch requires the
# network. Run check offline in a network-disabled Linux VM with landrun
# and a systemd user manager, or on macOS under the supplied build.sb.
# The macOS profile restricts writes and network access, but does not
# isolate the checker from the build.

if [ "$#" != 2 ] || [[ $2 != fetch && $2 != check ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
archive=$here/../assets/erdos_172_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
commit=3064cac5f9133a968482886ab1c7a1d69c16207f
solution=HindmanSumsProducts.Main
targets=(
    HindmanSumsProducts.hindman_finite_sums_products
)
toolchain=leanprover/lean4:v4.34.1
lean=5045d0056413266e57c625dcd7c365b10e377c52
mkdir -p "$1"
work=$(realpath "$1")
case "$work/" in
    "$repo/"*) echo "Use a work folder outside the repository." >&2 && exit 1 ;;
esac
phase=$2
project=$work/src
tools=$work/tools
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

run() {
    if [ "$phase" = check ] && [ "$(uname -s)" = Darwin ]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" env TMPDIR="$work/tmp" "$@"
    else
        env TMPDIR="$work/tmp" "$@"
    fi
}

validate() {
    run python3 -I "$here/validate.py" "$1" "$work" "$archive" "$commit" "$solution" \
        "${targets[@]}"
}

# Neither verifier has a v4.34.1 tag. Build both v4.34.0 releases with
# the project's Lean so that the exporter can read the project's modules.
tool() {
    local name=$1 revision=$2
    local path=$tools/$name
    if [ "$phase" = fetch ]; then
        git clone --quiet --depth 1 --branch v4.34.0 "https://github.com/leanprover/$name.git" \
            "$path"
    fi
    test "$(run git -C "$path" rev-parse HEAD)" = "$revision"
    test "$(cat "$path/lean-toolchain")" = leanprover/lean4:v4.34.0
    status=$(run git --no-optional-locks -C "$path" status --porcelain --untracked-files=no)
    test -z "$status"
    echo "$name v4.34.0 $revision"
    pushd "$path" >/dev/null
    if [ "$phase" = fetch ]; then
        run lake env true
    fi
    run lean --version | cmp "$work/lean.version" -
    popd >/dev/null
}

verify_tools() {
    test "$(cat "$project/lean-toolchain")" = "$toolchain"
    export ELAN_TOOLCHAIN="$toolchain"
    pushd "$project" >/dev/null
    run lean --version | tee "$work/lean.version"
    grep -Fq "$lean" "$work/lean.version"
    run lake --version
    popd >/dev/null
    tool comparator d03acab154d269c06e60e4de7e4cc85deebff94b
    tool lean4export 076e8e57707e813375e8f9da8bf989799ace9680
}

fetch() {
    echo "== $(stamp) extract"
    mkdir "$project" "$tools" "$work/tmp"
    tar -xzf "$archive" -C "$project"
    echo "== compare with the source repository at $commit"
    git init -q --bare "$work/upstream"
    if git -C "$work/upstream" fetch -q --no-tags --depth=1 \
        https://github.com/cadamcat/hindman-sums-products-lean4.git "$commit"; then
        test "$(git -C "$work/upstream" rev-parse FETCH_HEAD)" = "$commit"
        mkdir "$work/fresh"
        git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit"
        tar -xf "$work/fresh.tar" -C "$work/fresh"
        if git -c core.fileMode=true diff --no-index --quiet -- "$project" "$work/fresh"; then
            echo "the extracted tree matches git archive $commit"
        elif [ "$?" -eq 1 ]; then
            echo "WARNING: the extracted tree differs from git archive $commit" >&2
        else
            echo "WARNING: could not compare the extracted tree with git archive $commit" >&2
        fi
    else
        echo "WARNING: the pinned source is unavailable. The tree was not compared." >&2
    fi

    echo "== $(stamp) toolchain, verifier dependencies and Mathlib cache"
    validate source
    # The held package requires an executable fetch-and-patch hook. Read
    # the public sources as data and apply only the needed pinned patches.
    run python3 -I "$here/dependencies.py" "$archive" "$work"
    elan toolchain install "$toolchain"
    verify_tools
    # The declarative project requires only Mathlib. Do not build the proof.
    pushd "$project" >/dev/null
    run lake exe cache get
    popd >/dev/null
    validate fetched
    echo "the fetch phase built no module of the tree"
}

check() {
    case $(uname -s) in
        Darwin)
            landrun=$tools/comparator/scripts/fake-landrun.sh
            wrapper=(env)
            ;;
        Linux)
            export LANDRUN_REAL
            LANDRUN_REAL=$(command -v landrun)
            test -x "$LANDRUN_REAL"
            landrun=$here/landrun.sh
            wrapper=(systemd-run --user --wait --pipe --property=RestrictAddressFamilies=~AF_UNIX
                --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp"
                LANDRUN_REAL="$LANDRUN_REAL" LEAN_NUM_THREADS=4 ELAN_TOOLCHAIN="$toolchain")
            ;;
        *)
            echo "The replay supports macOS and Linux." >&2
            exit 1
            ;;
    esac
    test -x "$landrun"
    validate fetched
    verify_tools
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        pushd "$tools/$name" >/dev/null
        run lake build "$name"
        popd >/dev/null
    done

    # Comparator must build the challenge and the solution first.
    validate prepare
    pushd "$project" >/dev/null
    echo "== $(stamp) Comparator, with $landrun"
    run "${wrapper[@]}" COMPARATOR_LANDRUN="$landrun" \
        COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
        lake env "$tools/comparator/.lake/build/bin/comparator" Challenge.json \
        | tee "$work/comparator.log"
    validate comparator
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        run lake env lean --run "$replay" "$solution" Challenge "$target" \
            | tee "$work/$target.log"
        run python3 -I "$here/validate.py" replay "$work" "$target"
    done
    {
        echo "import $solution"
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    run lake env lean "$work/PrintAxioms.lean" | tee "$work/axioms.log"
    popd >/dev/null
    validate after
    echo "== $(stamp) done"
}

"$phase"
