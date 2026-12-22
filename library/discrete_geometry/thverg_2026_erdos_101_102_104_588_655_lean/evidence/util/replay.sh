#!/usr/bin/env bash
set -euo pipefail

# Check one of the three plane geometry problems on Lean 4.33.1
# ------------------------------------------------------------
# Usage: replay.sh WORKDIR fetch 98|102|104
#        replay.sh WORKDIR check 98|102|104
# Use a fresh absolute folder per problem, outside the repository. Run as
# an unprivileged user with elan, Git, jq, Python 3.12+, Go 1.24.0 and
# Rust 1.92.0 on Linux. Fetch uses a separately prepared Mathlib cache tool:
# set MATHLIB_CACHE_TOOL to a fresh absolute path and prepare it once with
#   git clone -q --depth 1 --branch v4.33.1 https://github.com/leanprover-community/mathlib4 \
#       "$MATHLIB_CACHE_TOOL"
#   test "$(git -C "$MATHLIB_CACHE_TOOL" rev-parse HEAD)" = \
#       0df444a360eaa60ab8c11dca51a86af692955474
#   env -C "$MATHLIB_CACHE_TOOL" LEAN_NUM_THREADS=4 nice -n 19 lake build cache
# No project code runs at fetch.
# Check needs a network-disabled VM, a systemd user manager and strict Landlock.

if [ "$#" != 3 ] || [[ $1 != /* || ($2 != fetch && $2 != check) ||
    ($3 != 98 && $3 != 102 && $3 != 104) ]]; then
    echo "usage: replay.sh WORKDIR fetch|check 98|102|104" >&2
    exit 2
fi
test "$(uname -s)" = Linux
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
phase=$2
number=$3
config=$here/../assets/comparator/$number/comparator.json
challenge=Checks.Challenge$number
solution=Proofs.Erdos$number
commit=00f18792b3c6700af903d51ef5d4102b4d655fd7
upstream=https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean.git
toolchain=leanprover/lean4:v4.33.1
lean=819816b2e0a3bf405af45ae5c7af2491d8f5bee6
mathlib=0df444a360eaa60ab8c11dca51a86af692955474
formal=9097e2f90e66d2f6244209cb1c07f7120d17ec53
comparator_lean=3447a668783dbce1a8fdb97101dd067687b2b418
work=$(realpath -m "$1")
case "$work/" in
    "$repo/"*) echo "Use a work folder outside the repository." >&2 && exit 1 ;;
esac
mkdir -p "$work"
project=$work/project
packages=$project/.lake/packages
tools=$work/tools
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0 GOTOOLCHAIN=local
exec 8>"$work/lean-build"
flock -n 8
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }
validate() { python3 -I "$here/validate.py" "$1" "$work" "$number"; }

checkout() {
    local path=$1 url=$2 revision=$3
    git init -q "$path"
    git -C "$path" remote add origin "$url"
    git -C "$path" fetch -q --no-tags --depth=1 origin "$revision"
    git -C "$path" checkout -q --detach FETCH_HEAD
}

tool() {
    local name=$1 upstream=$2 revision=$3
    local path=$tools/$name
    if [ "$phase" = fetch ]; then
        checkout "$path" "https://github.com/$upstream.git" "$revision"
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
    go version | tee "$work/go.version"
    grep -Fq 'go version go1.24.0 ' "$work/go.version"
    rustc --version | tee "$work/rust.version"
    cargo --version | tee "$work/cargo.version"
    grep -Fq 'rustc 1.92.0 ' "$work/rust.version"
    grep -Fq 'cargo 1.92.0 ' "$work/cargo.version"
}

verify_packages() {
    local path name url rev actual origin
    for path in "$project" "$tools/comparator" "$tools/lean4export"; do
        echo "$path"
        jq -r '.packages[] | [.name,.url,.rev] | @tsv' "$path/lake-manifest.json" \
            | while read -r name url rev; do
                local dep=$path/.lake/packages/$name
                if [ "$phase" = fetch ] && [ ! -d "$dep" ]; then
                    checkout "$dep" "$url" "$rev"
                fi
                test -d "$dep/.git"
                test ! -L "$dep"
                actual=$(git -C "$dep" rev-parse HEAD)
                origin=$(git -C "$dep" remote get-url origin)
                echo "$name $actual $origin"
                test "$actual" = "$rev"
                test "${origin%.git}" = "${url%.git}"
                git -C "$dep" diff --quiet HEAD --
            done
    done
    test "$(git -C "$packages/mathlib" rev-parse HEAD)" = "$mathlib"
    test "$(git -C "$packages/formal_conjectures" rev-parse HEAD)" = "$formal"
    cmp "$project/lean-toolchain" "$packages/formal_conjectures/lean-toolchain"
    cmp "$here/../assets/comparator/LICENSE" "$packages/formal_conjectures/LICENSE"
    cmp "$here/../assets/comparator/LICENSE" "$project/LICENSE"
}

fetch() {
    echo "== $(stamp) extract the held source"
    validate extract
    echo "== compare with the source repository at $commit"
    git init -q --bare "$work/upstream"
    if git -C "$work/upstream" fetch -q --no-tags --depth=1 "$upstream" "$commit"; then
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

    echo "== $(stamp) toolchains, verifier dependencies and Mathlib cache"
    mkdir "$tools"
    verify_tools
    verify_packages
    cargo fetch --locked --manifest-path "$tools/nanoda/Cargo.toml"
    go -C "$tools/landrun" mod download

    # Use the prebuilt cache utility directly to avoid compiling even the
    # project's Lake configuration or Mathlib's cache utility during fetch.
    local cache sources
    cache=$(realpath "${MATHLIB_CACHE_TOOL:?Point to the prepared Mathlib checkout}")
    test "$(git -C "$cache" rev-parse HEAD)" = "$mathlib"
    git -C "$cache" diff --quiet HEAD --
    sources=$(jq -r '[.packages[].name | ".lake/packages/" + .] | join(":")' \
        "$project/lake-manifest.json")
    env -C "$project" LEAN_SRC_PATH="$sources" "$cache/.lake/build/bin/cache" get
    test -s "$packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
    validate before
    echo "the fetch phase built no module of the tree"
}

print_axioms() {
    local module=$1 target=$2
    printf 'import %s\n\n/-!\n# Axioms of the selected theorem\n-/\n\n#print axioms %s\n' \
        "$module" "$target" >"$work/PrintAxioms.lean"
    "${reader[@]}" -DautoImplicit=false -DrelaxedAutoImplicit=false "$work/PrintAxioms.lean"
}

check_printer() {
    local module=$1
    echo "== axiom preflight with $module"
    print_axioms "$module" Nat.add_zero \
        | tee "$work/$module.preflight.log" | sed -u 's/^/preflight /'
    printf "'Nat.add_zero' does not depend on any axioms\n" \
        | cmp - "$work/$module.preflight.log"
    echo "Exact axiom output with $module"
}

check() {
    ip -4 route show default >"$work/routes"
    ip -6 route show default >>"$work/routes"
    ip -o address show scope global >>"$work/routes"
    test ! -s "$work/routes"
    validate before
    verify_tools
    verify_packages
    test -s "$packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
    mkdir "$work/tmp" "$work/binaries"
    export TMPDIR=$work/tmp
    echo "== $(stamp) build the pinned verifiers"
    env -C "$tools/comparator" lake build comparator
    # The patch-zero exporter must read modules produced by the project's Lean.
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
    binaries=("$comparator" "$exporter" "$nanoda" "$landrun" "$here/landrun.sh")
    for path in "${binaries[@]}"; do
        test -x "$path"
        cp "$path" "$work/binaries/"
    done

    # Set up the search path before loading any module of the development.
    prefix=$(env -C "$project" lean --print-prefix)
    test -x "$prefix/bin/lean"
    "$prefix/bin/lean" --version | cmp - "$work/lean.version"
    lean_path=$(env -C "$project" lake env printenv LEAN_PATH)
    test -n "$lean_path"
    restricted=(systemd-run --user --wait --pipe --property=Nice=19
        --property=NoNewPrivileges=yes
        "--property=RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6 AF_VSOCK"
        --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp"
        LEAN_NUM_THREADS=4)

    # Lean 4.33.1 returns a wrapper around the checked kernel environment.
    old='let replayed ← empty\.toKernelEnv\.replay closure'
    new='let replayed := (← Lean.Environment.replay closure empty).toKernelEnv'
    test "$(grep -c "$old" "$replay")" = 1
    sed "s/$old/$new/" "$replay" >"$work/Replay.lean"
    test "$(grep -Fc "$new" "$work/Replay.lean")" = 1

    # findSysroot otherwise spawns lean by name through the elan shim.
    # Keep all executable permissions unchanged and use only this toolchain.
    reader=("${restricted[@]}" LEAN_PATH="$lean_path" "$landrun" --ro / --rw /dev
        --rox "$prefix" -ldd -add-exec --env LEAN_PATH --env LEAN_NUM_THREADS=4
        --env "LEAN_SYSROOT=$prefix" --env "PATH=$prefix/bin" --env HOME
        -- "$prefix/bin/lean")
    echo "== $(stamp) restricted reader preflight"
    "${reader[@]}" --run "$work/Replay.lean" Init.Core Init.Core Nat.add_zero \
        | tee "$work/preflight.replay.log" | sed -u 's/^/preflight /'
    grep -Fxq 'RESULT: PASS' "$work/preflight.replay.log"
    check_printer Mathlib
    echo "Restricted reader preflight complete"

    validate prepare
    echo "== $(stamp) Comparator, with $landrun and $nanoda"
    "${restricted[@]}" LANDRUN_REAL="$landrun" COMPARATOR_LANDRUN="$here/landrun.sh" \
        COMPARATOR_LEAN4EXPORT="$exporter" COMPARATOR_NANODA="$nanoda" \
        lake env "$comparator" "$config" | tee "$work/comparator.log"
    validate comparator
    verify_packages
    for path in "${binaries[@]}"; do
        cmp "$path" "$work/binaries/${path##*/}"
    done

    sed "s/$old/$new/" "$replay" | cmp - "$work/Replay.lean"
    # The solution imports the Formal Conjectures linters, which Mathlib lacks.
    check_printer "$solution"
    jq -r '.theorem_names[]' "$config" >"$work/targets"
    mapfile -t targets <"$work/targets"
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $solution / $target"
        "${reader[@]}" --run "$work/Replay.lean" "$solution" "$challenge" "$target" \
            | tee "$work/$target.replay.log"
        echo "== axioms of $target"
        print_axioms "$solution" "$target" | tee "$work/$target.axioms.log"
        printf "'%s' depends on axioms: [propext, Classical.choice, Quot.sound]\n" "$target" \
            | cmp - "$work/$target.axioms.log"
    done
    validate after
    verify_packages
    echo "== $(stamp) done"
}

"$phase"
