#!/usr/bin/env bash
set -euo pipefail

# Called by replay.sh inside a network-disabled Linux VM or the macOS sandbox
# ---------------------------------------------------------------------------

test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
work=$1
library=$2/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
tools=$work/tools
project=$work/project
packages=$project/.lake/packages
config=$project/comparator.json
solution=Erdos824
challenge=Challenge
toolchain=leanprover/lean4:v4.34.1
export LEAN_NUM_THREADS=4 GOTOOLCHAIN=local GOPROXY=off CARGO_NET_OFFLINE=true
exec 8>"$work/lean-build"
flock -n 8
mkdir "$work/binaries"
validate() { python3 -I -B "$here/validate.py" "$1" "$work"; }
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }
tool() {
    test "$(git -C "$tools/$1" rev-parse HEAD)" = "$2"
    git -C "$tools/$1" diff --quiet HEAD --
    echo "$1 $2"
}

archive=$here/../assets/erdos_824_formalization.tar.gz
python3 -I -B "$here/dependencies.py" check "$archive" "$work"
test "$(cat "$project/lean-toolchain")" = "$toolchain"
test -s "$packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
tool comparator d03acab154d269c06e60e4de7e4cc85deebff94b
tool lean4export 076e8e57707e813375e8f9da8bf989799ace9680
validate fetched
comparator=$tools/comparator/.lake/build/bin/comparator
exporter=$tools/lean4export/.lake/build/bin/lean4export
test ! -e "$comparator"
test ! -e "$exporter"
env -C "$project" lean --version | tee "$work/lean.version"
grep -Fq 5045d0056413266e57c625dcd7c365b10e377c52 "$work/lean.version"
env -C "$tools/comparator" ELAN_TOOLCHAIN=leanprover/lean4:v4.34.1 lean --version \
    | tee "$work/comparator.version"
grep -Fq 5045d0056413266e57c625dcd7c365b10e377c52 "$work/comparator.version"
env -C "$tools/lean4export" ELAN_TOOLCHAIN="$toolchain" lean --version \
    | cmp - "$work/lean.version"
env -C "$tools/comparator" ELAN_TOOLCHAIN=leanprover/lean4:v4.34.1 lake build comparator
env -C "$tools/lean4export" ELAN_TOOLCHAIN="$toolchain" lake build lean4export
prefix=$(env -C "$project" lean --print-prefix)
"$prefix/bin/lean" --version | cmp - "$work/lean.version"
lean_path=$project/.lake/build/lib/lean
jq -r '.packages[].name' "$project/lake-manifest.json" >"$work/packages.txt"
while read -r package; do
    test -d "$packages/$package"
    lean_path="$lean_path:$packages/$package/.lake/build/lib/lean"
done <"$work/packages.txt"
lean_path="$lean_path:$prefix/lib/lean"
external=()
binaries=("$comparator" "$exporter")
tool nanoda 68d5ca9db226849b41a6fff59d796ff19d0a8840
rustc --version | grep -F 'rustc 1.92.0 '
cargo --version | grep -F 'cargo 1.92.0 '
cargo build --release --frozen --jobs 4 --manifest-path "$tools/nanoda/Cargo.toml"
nanoda=$tools/nanoda/target/release/nanoda_bin
binaries+=("$nanoda")
external+=("COMPARATOR_NANODA=$nanoda")
case "$(uname -s)" in
    Linux)
        ip -4 route show default >"$work/routes"
        ip -6 route show default >>"$work/routes"
        ip -o address show scope global >>"$work/routes"
        test ! -s "$work/routes"
        tool landrun 811cfff51ceaf3d9843708aa6d22e9b84ccac8b4
        landrun=$tools/landrun-bin
        go version | grep -Fx 'go version go1.24.0 linux/amd64'
        go -C "$tools/landrun" mod verify
        CGO_ENABLED=0 go -C "$tools/landrun" build -p 4 -mod=readonly \
            -o "$landrun" ./cmd/landrun
        wrapper=$here/landrun.sh
        binaries+=("$landrun")
        restricted=(systemd-run --user --wait --pipe --property=Nice=19
            --property=NoNewPrivileges=yes
            "--property=RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6 AF_VSOCK"
            --working-directory="$project" -- env PATH="$prefix/bin:/usr/bin:/bin"
            TMPDIR="$work/tmp" LEAN_NUM_THREADS=4 LEAN_SYSROOT="$prefix"
            LEAN_PATH="$lean_path" LANDRUN_REAL="$landrun")
        reader=("${restricted[@]}" "$landrun" --ro / --rw /dev --rox "$prefix" -ldd -add-exec
            --env LEAN_PATH --env LEAN_NUM_THREADS=4 --env "LEAN_SYSROOT=$prefix"
            --env "PATH=$prefix/bin" --env HOME -- "$prefix/bin/lean")
        ;;
    Darwin)
        wrapper=$tools/comparator/scripts/fake-landrun.sh
        restricted=(env -C "$project" PATH="$prefix/bin:$PATH" LEAN_NUM_THREADS=4
            LEAN_SYSROOT="$prefix" LEAN_PATH="$lean_path")
        reader=("${restricted[@]}" "$prefix/bin/lean")
        ;;
    *) exit 2 ;;
esac
binaries+=("$wrapper")
for path in "${binaries[@]}"; do
    test -x "$path"
    cp "$path" "$work/binaries/"
done

verify_binaries() {
    local file
    for file in "${binaries[@]}"; do
        cmp "$file" "$work/binaries/${file##*/}"
    done

}
print_axioms() {
    local module=$1 target=$2
    printf 'import %s\n\n/-!\n# Axioms of the selected theorem\n-/\n\n#print axioms %s\n' \
        "$module" "$target" >"$work/PrintAxioms.lean"
    "${reader[@]}" -DautoImplicit=false -DrelaxedAutoImplicit=false "$work/PrintAxioms.lean"
}

check_printer() {
    local module=$1
    print_axioms "$module" Nat.add_zero | tee "$work/$module.preflight.log" \
        | sed -u 's/^/PREFLIGHT PRINT /'
    printf "'Nat.add_zero' does not depend on any axioms\n" \
        | cmp - "$work/$module.preflight.log"
    echo "Exact axiom output with $module"
}

echo "== $(stamp) reader preflight"
"${reader[@]}" --run "$replay" Init.Core Init.Core Nat.add_zero \
    | tee "$work/preflight.log" | sed -u 's/^/PREFLIGHT /'
check_printer Mathlib
validate before
verify_binaries
echo "== $(stamp) Comparator"
"${restricted[@]}" COMPARATOR_LANDRUN="$wrapper" \
    COMPARATOR_LEAN4EXPORT="$exporter" "${external[@]}" "$comparator" "$config" \
    | tee "$work/comparator.log" | sed -u 's/^/COMPARATOR /'
validate comparator
verify_binaries
check_printer "$solution"
"${reader[@]}" --run "$here/CompareH.lean" | tee "$work/h.log" | sed -u 's/^/BODY /'
jq -r '.theorem_names[]' "$config" >"$work/targets"
mapfile -t targets <"$work/targets"
for target in "${targets[@]}"; do
    echo "== $(stamp) kernel replay of $target"
    "${reader[@]}" --run "$replay" "$solution" "$challenge" "$target" \
        | tee "$work/$target.replay.log" | sed -u "s/^/REPLAY $target /"
    print_axioms "$solution" "$target" | tee "$work/$target.axioms.log" | sed -u 's/^/PRINT /'
done
validate after
verify_binaries
echo "== $(stamp) done"
