#!/usr/bin/env bash
set -euo pipefail

# Check the two Problem 18 targets against the corpus statements
# -------------------------------------------------------------
# Usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh scratch directory outside the repository. Run check under
# the Lean build lock, at the lowest priority, in a network-disabled
# Linux VM with bubblewrap or under the supplied macOS build profile.
# On macOS the checker shares the build's write boundary.

if [ "$#" != 2 ] || [[ $2 != fetch && $2 != check ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
assets=$here/../assets
archive=$assets/erdos_18_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
commit=92de2ab5d5025fc5bb20edaa04705f958e517d11
solution=Erdos18.PrimeFieldMain
targets=(
    Erdos18.erdos18_alpha3_loglog1
    Erdos18.erdos18_alpha5
)
toolchain=leanprover/lean4:v4.36.0
lean=611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9
mkdir -p "$1"
work=$(realpath "$1")
case "$work/" in
    "$repo/"*) echo "Use a work folder outside the repository." >&2 && exit 1 ;;
esac
phase=$2
src=$work/src
project=$src/erdos18_lean
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0 ELAN_TOOLCHAIN="$toolchain"
unset LEAN_PATH LEAN_SRC_PATH LAKE_HOME LEAN_SYSROOT COMPARATOR_BWRAP
unset XDG_CACHE_HOME LAKE_CACHE_DIR
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

run() {
    if [[ ${wrapper[0]} == bwrap ]]; then
        env TMPDIR="$work/tmp" nice -n 19 "${wrapper[@]}" --chdir "$PWD" -- "$@"
    else
        env TMPDIR="$work/tmp" nice -n 19 "${wrapper[@]}" "$@"
    fi
}

validate() {
    run python3 -I "$here/validate.py" "$1" "$work" "$archive" "$commit" "$solution" \
        "${targets[@]}"
}

verify_tools() {
    test "$(cat "$project/lean-toolchain")" = "$toolchain"
    prefix=$(run lean --print-prefix)
    export LEAN_SYSROOT="$prefix" PATH="$prefix/bin:/usr/local/bin:/usr/bin:/bin"
    test "$(run lean --print-prefix)" = "$prefix"
    echo "Direct Lean toolchain $LEAN_SYSROOT"
    for program in lean lake leanchecker leanexport; do
        test -x "$prefix/bin/$program"
        test "$(command -v "$program")" = "$prefix/bin/$program"
    done
    run lean --version | tee "$work/lean.version"
    grep -Fq "Lean (version 4.36.0," "$work/lean.version"
    grep -Fq "commit $lean," "$work/lean.version"
    run lake --version | tee "$work/lake.version"
    grep -Fxq "Lake version 5.0.0-src+611c117 (Lean version 4.36.0)" "$work/lake.version"
    echo "Comparator and leanexport bundled with $toolchain at $lean"
}

fetch() {
    wrapper=(env)
    echo "== $(stamp) extract"
    mkdir "$src" "$work/tmp"
    tar -xzf "$archive" -C "$src"
    validate source

    # Compare only the licensed selection. A fresh upstream discrepancy
    # is reported separately from the checks on the held material.
    echo "== compare with the source repository at $commit"
    git init -q --bare "$work/upstream"
    if git -C "$work/upstream" fetch -q --no-tags --depth=1 \
        https://github.com/vinnor/erdos-18.git "$commit" \
        && test "$(git -C "$work/upstream" rev-parse FETCH_HEAD)" = "$commit" \
        && git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit" -- LICENSE erdos18_lean; then
        mkdir "$work/fresh"
        tar -xf "$work/fresh.tar" -C "$work/fresh"
        if git -c core.fileMode=true diff --no-index --quiet -- "$src" "$work/fresh"; then
            echo "the extracted tree matches git archive $commit"
        elif [ "$?" -eq 1 ]; then
            echo "WARNING: the extracted tree differs from git archive $commit" >&2
        else
            echo "WARNING: could not compare the extracted tree with git archive $commit" >&2
        fi
    else
        echo "WARNING: the pinned source is unavailable. The tree was not compared." >&2
    fi

    # Lean 4.36 ships the comparator, exporter and kernel checker together.
    elan toolchain install "$toolchain"
    verify_tools
    pushd "$project"
    run lake exe cache get
    popd
    validate fetched
    echo "the fetch phase built no module of the tree"
}

check() {
    test -f "$replay"
    test -d "$work/tmp"
    pushd "$work"
    case $(uname -s) in
        Darwin)
            wrapper=(sandbox-exec -f "$here/build.sb" -D WORK="$work")
            comparator=(lake comparator --config comparator.json --inadvisably-no-sandbox)
            ;;
        Linux)
            bwrap --version
            test -x "$here/bwrap.sh"
            # The outer sandbox also covers replay and axiom printing.
            wrapper=(bwrap --unshare-all --die-with-parent --new-session
                --ro-bind / / --proc /proc --dev /dev --tmpfs /tmp
                --ro-bind "$repo" "$repo" --bind "$work" "$work")
            comparator=(env COMPARATOR_BWRAP="$here/bwrap.sh"
                lake comparator --config comparator.json)
            ;;
        *)
            echo "The replay supports macOS and Linux." >&2
            exit 1
            ;;
    esac
    verify_tools
    mkdir "$work/check-home"
    export HOME="$work/check-home"
    # Comparator builds Challenge first. Only the pinned package cache
    # may be present, never a previous project build.
    validate prepare
    pushd "$project"
    echo "== $(stamp) Comparator"
    run "${comparator[@]}" 2>&1 | tee "$work/comparator.log"
    validate comparator
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        run lake env lean --root="$(dirname "$replay")" --run "$replay" \
            "$solution" Challenge "$target" 2>&1 | tee "$work/$target.log"
        run python3 -I "$here/validate.py" replay "$work" "$target"
    done
    echo "== axioms"
    run lake env lean --root="$here" "$here/PrintAxioms.lean" 2>&1 | tee "$work/axioms.log"
    echo "== end axioms"
    popd
    validate after
    popd
    echo "== $(stamp) done"
}

"$phase"
