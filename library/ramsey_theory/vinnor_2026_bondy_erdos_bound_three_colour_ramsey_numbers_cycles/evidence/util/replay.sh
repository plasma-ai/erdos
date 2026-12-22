#!/usr/bin/env bash
set -euo pipefail

# Use a fresh absolute work folder for the two phases, outside the repository.
if [ "$#" != 2 ] || [[ $1 != /* || ($2 != fetch && $2 != check) ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
if [ "$2" = fetch ]; then
    exec bash "$here/fetch.sh" "$1"
fi
if [ "$(uname -s)" = Darwin ]; then
    test "$(id -u)" -ne 0
    repo=$(git -C "$here" rev-parse --show-toplevel)
    work=$(realpath "$1")
    case "$work/" in
        "$repo/"*) echo "Use a work folder outside the repository." >&2 && exit 1 ;;
    esac
    mkdir "$work/tmp"
    exec sandbox-exec -f "$here/build.sb" -D WORK="$work" \
        env TMPDIR="$work/tmp" bash "$here/mac.sh" "$work"
fi
test "$(uname -s)" = Linux
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
number=556
work=$(realpath "$1")
case "$work/" in
    "$repo/"*) echo "Use a work folder outside the repository." >&2 && exit 1 ;;
esac
project=$work/project/erdos/erdos-556/lean
solution='Erdos556.Main'
challenge=Challenge
config=$project/comparator.json
toolchain=leanprover/lean4:v4.33.1
lean=819816b2e0a3bf405af45ae5c7af2491d8f5bee6
mathlib=0df444a360eaa60ab8c11dca51a86af692955474
packages=$project/.lake/packages
tools=$work/tools
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0 GOTOOLCHAIN=local
exec 8>"$work/lean-build"
flock -n 8
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }
validate() { python3 -I "$here/validate.py" "$1" "$work" "$number"; }

tool() {
    local name=$1 revision=$2
    local path=$tools/$name
    test "$(git -C "$path" rev-parse HEAD)" = "$revision"
    git -C "$path" diff --quiet HEAD --
    echo "$name $revision"
}

verify_tools() {
    tool comparator415 3927ad383f208ae977c340a91c48ac9b497d2097
    tool lean4export 15f6055e299ad5b89345e533cc2192f4cc00f659
    tool landrun 811cfff51ceaf3d9843708aa6d22e9b84ccac8b4
    test "$(cat "$project/lean-toolchain")" = "$toolchain"
    test "$(cat "$tools/comparator415/lean-toolchain")" = leanprover/lean4:v4.33.0
    test "$(cat "$tools/lean4export/lean-toolchain")" = leanprover/lean4:v4.33.0
    env -C "$project" lean --version | tee "$work/lean.version"
    grep -Fq "$lean" "$work/lean.version"
    prefix=$(env -C "$project" lean --print-prefix)
    test -x "$prefix/bin/lean"
    test -x "$prefix/bin/lake"
    "$prefix/bin/lean" --version | cmp - "$work/lean.version"
    export PATH="$prefix/bin:$PATH" LEAN_SYSROOT="$prefix" ELAN_TOOLCHAIN="$toolchain"
    test "$(command -v lake)" = "$prefix/bin/lake"
    test "$(command -v lean)" = "$prefix/bin/lean"
    echo "Direct Lean and Lake in $prefix/bin with LEAN_SYSROOT=$prefix"
    env -C "$project" lake --version
    env -C "$tools/comparator415" lean --version | tee "$work/comparator.version"
    cmp "$work/lean.version" "$work/comparator.version"
    env -C "$tools/lean4export" lean --version | tee "$work/export.version"
    cmp "$work/lean.version" "$work/export.version"
    go version | tee "$work/go.version"
    grep -Fq 'go version go1.24.0 ' "$work/go.version"
}

verify_packages() {
    local path name url rev actual origin
    for path in "$project" "$tools/comparator415" "$tools/lean4export"; do
        if [ "$path" != "$project" ]; then
            git -C "$path" diff --quiet HEAD --
        fi
        echo "$path"
        jq -r '.packages[] | [.name,.url,.rev] | @tsv' "$path/lake-manifest.json" \
            | while read -r name url rev; do
                local dep=$path/.lake/packages/$name
                test -d "$dep/.git"
                test ! -L "$dep"
                actual=$(git -C "$dep" rev-parse HEAD)
                origin=$(git -C "$dep" remote get-url origin)
                echo "$name $actual $origin"
                test "$actual" = "$rev"
                test "$origin" = "$url"
                git -C "$dep" diff --quiet HEAD --
            done
    done
    test "$(git -C "$packages/mathlib" rev-parse HEAD)" = "$mathlib"
    cmp "$here/../assets/comparator/LICENSE" "$work/project/LICENSE"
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
    env -C "$tools/comparator415" lake build comparator
    env -C "$tools/lean4export" lake build lean4export
    export GOPROXY=off
    go -C "$tools/landrun" mod verify
    CGO_ENABLED=0 go -C "$tools/landrun" build -p 4 -mod=readonly \
        -o "$tools/landrun-bin" ./cmd/landrun
    go version -m "$tools/landrun-bin"
    comparator=$tools/comparator415/.lake/build/bin/comparator
    exporter=$tools/lean4export/.lake/build/bin/lean4export
    landrun=$tools/landrun-bin
    binaries=("$comparator" "$exporter" "$landrun" "$here/landrun.sh")
    for path in "${binaries[@]}"; do
        test -x "$path"
        cp "$path" "$work/binaries/"
    done

    # Assemble the search path before loading any module of the project.
    lean_path=$(env -C "$project" lake env printenv LEAN_PATH)
    test -n "$lean_path"
    restricted=(systemd-run --user --wait --pipe --property=Nice=19
        --property=NoNewPrivileges=yes
        "--property=RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6 AF_VSOCK"
        --working-directory="$project" -- env PATH="$PATH" LEAN_SYSROOT="$prefix"
        TMPDIR="$work/tmp"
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
    validate preflight
    check_printer Mathlib
    echo "Restricted reader preflight complete"

    validate prepare
    test "$(jq -r '.solution_module' "$config")" = "$solution"
    echo "== $(stamp) Comparator with strict Landlock"
    "${restricted[@]}" LANDRUN_REAL="$landrun" COMPARATOR_LANDRUN="$here/landrun.sh" \
        COMPARATOR_LEAN4EXPORT="$exporter" lake env "$comparator" "$config" \
        | tee "$work/comparator.log"
    validate comparator
    verify_packages
    for path in "${binaries[@]}"; do
        cmp "$path" "$work/binaries/${path##*/}"
    done
    sed "s/$old/$new/" "$replay" | cmp - "$work/Replay.lean"
    check_printer "$solution"
    target=$(jq -er '.theorem_names[0]' "$config")
    echo "== $(stamp) kernel replay of $solution / $target"
    "${reader[@]}" --run "$work/Replay.lean" "$solution" "$challenge" "$target" \
        | tee "$work/$target.replay.log"
    echo "== axioms of $target"
    print_axioms "$solution" "$target" | tee "$work/$target.axioms.log"
    validate after
    verify_packages
    echo "== $(stamp) done"
}

check
