#!/usr/bin/env bash
set -euo pipefail

# Verify the registered theorem for Problem 689 on Lean 4.33.1
# ------------------------------------------------------------
# Usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh absolute work folder outside the repository on Linux. Fetch
# retrieves the toolchains, dependencies, and Mathlib cache. Run check in
# a separate network-disabled VM as an unprivileged user with systemd,
# landlock, elan, Go, Rust, git, jq and Python available.

if [ "$#" != 2 ] || [[ $1 != /* || ($2 != fetch && $2 != check) ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
test "$(uname -s)" = Linux
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
archive=$here/../assets/erdos_689_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
commit=54f272582dd71321ab9d458663d675edd3d0a463
target=Erdos689.Palomar.eventual_double_cover
toolchain=leanprover/lean4:v4.33.1
lean=819816b2e0a3bf405af45ae5c7af2491d8f5bee6
comparator_lean=3447a668783dbce1a8fdb97101dd067687b2b418
mkdir -p "$1"
work=$(realpath "$1")
src=$work/src
project=$src/erdos-689
tools=$work/tools
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0 GOTOOLCHAIN=local
exec 8>"$work/lean-build"
flock -n 8
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

# Fetch exactly the verifier revisions in PALOMAR-2026-09-20-000002-v1.
tool() {
    local name=$1 upstream=$2 revision=$3
    local path=$tools/$name
    if [ "$phase" = fetch ]; then
        git init -q "$path"
        git -C "$path" fetch -q --no-tags --depth=1 "https://github.com/$upstream.git" "$revision"
        git -C "$path" checkout -q --detach FETCH_HEAD
    fi
    test "$(git -C "$path" rev-parse HEAD)" = "$revision"
    git -C "$path" diff --quiet HEAD --
    echo "$name $revision"
}

verify_tools() {
    tool comparator leanprover/comparator 575674928e239f5bc452aab72d1dd7b0f1326494
    tool lean4export leanprover/lean4export 15f6055e299ad5b89345e533cc2192f4cc00f659
    tool nanoda robsimmons/nanoda_lib 68d5ca9db226849b41a6fff59d796ff19d0a8840
    tool landrun Zouuup/landrun 811cfff51ceaf3d9843708aa6d22e9b84ccac8b4
    test "$(cat "$project/lean-toolchain")" = "$toolchain"
    test "$(cat "$tools/comparator/lean-toolchain")" = leanprover/lean4:v4.34.0-rc1
    test "$(cat "$tools/lean4export/lean-toolchain")" = leanprover/lean4:v4.33.0
    env -C "$project" lean --version | tee "$work/lean.version"
    grep -Fq "$lean" "$work/lean.version"
    env -C "$project" lake --version
    env -C "$tools/comparator" lean --version | tee "$work/comparator.version"
    grep -Fq "$comparator_lean" "$work/comparator.version"
    env -C "$tools/lean4export" ELAN_TOOLCHAIN="$toolchain" lean --version \
        | tee "$work/export.version"
    cmp "$work/lean.version" "$work/export.version"
}

verify_packages() {
    local path name rev actual
    for path in "$project" "$tools/comparator" "$tools/lean4export"; do
        echo "$path"
        jq -r '.packages[] | [.name,.rev] | @tsv' "$path/lake-manifest.json" \
            | while read -r name rev; do
                actual=$(git -C "$path/.lake/packages/$name" rev-parse HEAD)
                echo "$name $actual"
                test "$actual" = "$rev"
            done
    done
    if [ -d "$project/.lake/build" ]; then
        test -z "$(find "$project/.lake/build" -type f -print -quit)"
    fi
    python3 -I "$here/validate.py" before "$work" "$archive"
}

fetch() {
    echo "== $(stamp) extract"
    mkdir "$src" "$tools"
    tar -xzf "$archive" -C "$src"
    echo "== compare with the source repository at $commit"
    git init -q --bare "$work/upstream"
    if git -C "$work/upstream" fetch -q --no-tags --depth=1 \
        https://github.com/linrock/math-proofs.git "$commit"; then
        test "$(git -C "$work/upstream" rev-parse FETCH_HEAD)" = "$commit"
        mkdir "$work/fresh"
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
        echo "WARNING: the pinned source is unavailable. The tree was not compared." >&2
    fi

    echo "== $(stamp) toolchains, Mathlib cache and verifier dependencies"
    verify_tools
    # The declarative lakefile requires only Mathlib.
    env -C "$project" lake exe cache get
    env -C "$tools/comparator" lake env true
    env -C "$tools/lean4export" ELAN_TOOLCHAIN="$toolchain" lake env true
    cargo fetch --locked --manifest-path "$tools/nanoda/Cargo.toml"
    go -C "$tools/landrun" mod download
    verify_packages
    echo "the fetch phase built no module of the tree"
}

check() {
    verify_tools
    verify_packages
    mkdir "$work/tmp"
    export TMPDIR=$work/tmp
    echo "== $(stamp) build the pinned verifiers"
    env -C "$tools/comparator" lake build comparator
    # Palomar permits the patch-zero exporter on this stable patch release.
    # Build it with the submission's Lean so it can read the project's modules.
    env -C "$tools/lean4export" ELAN_TOOLCHAIN="$toolchain" lake build lean4export
    cargo build --release --frozen --jobs 4 --manifest-path "$tools/nanoda/Cargo.toml"
    export GOPROXY=off
    go -C "$tools/landrun" mod verify
    CGO_ENABLED=0 go -C "$tools/landrun" build -p 4 -mod=readonly \
        -o "$tools/landrun-bin" ./cmd/landrun
    go version -m "$tools/landrun-bin"
    comparator=$tools/comparator/.lake/build/bin/comparator
    exporter=$tools/lean4export/.lake/build/bin/lean4export
    nanoda=$tools/nanoda/target/release/nanoda_bin
    landrun=$tools/landrun-bin
    for path in "$comparator" "$exporter" "$nanoda" "$landrun" "$here/landrun.sh"; do
        test -x "$path"
    done
    sha256sum "$comparator" "$exporter" "$nanoda" "$landrun" >"$work/verifiers.sha256"
    cat "$work/verifiers.sha256"

    # Comparator must be the first command that builds Challenge and Solution.
    echo "== $(stamp) Comparator, with $landrun and $nanoda"
    systemd-run --user --wait --pipe --property=RestrictAddressFamilies=~AF_UNIX \
        --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp" \
        LEAN_NUM_THREADS=4 LANDRUN_REAL="$landrun" COMPARATOR_LANDRUN="$here/landrun.sh" \
        COMPARATOR_LEAN4EXPORT="$exporter" COMPARATOR_NANODA="$nanoda" \
        lake env "$comparator" comparator.json | tee "$work/comparator.log"
    sha256sum -c "$work/verifiers.sha256"

    # Lean 4.33.1 replays into an Environment and returns a wrapper around
    # the checked kernel environment. Look up the result in the kernel itself.
    old='let replayed ← empty\.toKernelEnv\.replay closure'
    new='let replayed := (← Lean.Environment.replay closure empty).toKernelEnv'
    test "$(grep -c "$old" "$replay")" = 1
    sed "s/$old/$new/" "$replay" >"$work/Replay.lean"
    test "$(grep -Fc "$new" "$work/Replay.lean")" = 1
    echo "== $(stamp) kernel replay of $target"
    env -C "$project" lake env lean --run "$work/Replay.lean" Solution Challenge "$target" \
        | tee "$work/replay.log"
    printf 'import Solution\n#print axioms %s\n' "$target" >"$work/PrintAxioms.lean"
    echo "== axioms"
    env -C "$project" lake env lean "$work/PrintAxioms.lean" | tee "$work/axioms.log"
    python3 -I "$here/validate.py" after "$work" "$archive"
    echo "== $(stamp) done"
}

phase=$2
"$phase"
