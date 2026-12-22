#!/usr/bin/env bash
set -euo pipefail

# Offline phase of replay.sh for Problem 776
# ------------------------------------------------
# Use replay.sh WORKDIR check to establish the required sandbox.

work=$1
reader_file=$2
here=$(dirname "$(realpath "$0")")
inputs=$here/../assets/comparator
config=$inputs/comparator.json
solution=Erdos776.Uniform.LowerWindow.PhaseAssembly
challenge=Challenge
targets=(Erdos776.Uniform.isErdosThreshold_of_ge_378 Erdos776.Uniform.extremalOccupiedLevels_eq_middle_iff)
project=$work/src
packages=$project/.lake/packages
tools=$work/tools
comparator=$tools/comparator/.lake/build/bin/comparator
exporter=$tools/lean4export/.lake/build/bin/lean4export
platform=$(uname -s)
validate() { python3 -I -B "$here/validate.py" "$1" "$work"; }
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

if [ "$platform" = Linux ]; then
    ip -4 route show default >"$work/routes"
    ip -6 route show default >>"$work/routes"
    ip -o address show scope global >>"$work/routes"
    test ! -s "$work/routes"
    exec 8>"$work/lean-build"
    flock -n 8
fi
mkdir "$work/binaries"
validate ready
prefix=$(lean --print-prefix)
export LEAN_SYSROOT="$prefix" PATH="$prefix/bin:$PATH"
lean --version | cmp - "$work/lean.version"
grep -Fq 'Lean (version 4.30.0,' "$work/lean.version"
grep -Fq d024af099ca4bf2c86f649261ebf59565dc8c622 "$work/lean.version"
for name in comparator lean4export; do
    pushd "$tools/$name"
    lake build "$name"
    popd
done
if [ "$platform" = Linux ]; then
    landrun=$(command -v landrun)
else
    landrun=$tools/comparator/scripts/fake-landrun.sh
    echo "The macOS profile is active. Comparator uses its stand-in without Landrun isolation."
fi
binaries=("$comparator" "$exporter" "$landrun" "$here/landrun.sh")
for path in "${binaries[@]}"; do
    test -x "$path"
    cp "$path" "$work/binaries/"
done
lean_path=$project/.lake/build/lib/lean
jq -r '.packages[].name' "$project/lake-manifest.json" >"$work/packages.txt"
while read -r package; do
    test -d "$packages/$package"
    lean_path="$lean_path:$packages/$package/.lake/build/lib/lean"
done <"$work/packages.txt"
lean_path="$lean_path:$prefix/lib/lean"
pushd "$project"
if [ "$platform" = Darwin ]; then
    restricted=(env LEAN_PATH="$lean_path")
    reader=(env LEAN_PATH="$lean_path" "$prefix/bin/lean")
else
    restricted=(systemd-run --user --wait --pipe --property=Nice=19
        --property=NoNewPrivileges=yes
        "--property=RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6 AF_VSOCK"
        --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp"
        LEAN_NUM_THREADS=4 LEAN_SYSROOT="$prefix" LEAN_PATH="$lean_path")
    reader=("${restricted[@]}" "$landrun" --ro / --rw /dev --rox "$prefix" -ldd -add-exec
        --env LEAN_PATH --env LEAN_NUM_THREADS=4 --env "LEAN_SYSROOT=$prefix"
        --env "PATH=$prefix/bin" --env HOME -- "$prefix/bin/lean")

fi
replay=$reader_file
old='let replayed ← empty\.toKernelEnv\.replay closure'
new='let replayed := (← Lean.Environment.replay closure empty).toKernelEnv'
test "$(grep -c "$old" "$replay")" = 1
sed "s/$old/$new/" "$replay" >"$work/Replay.lean"
test "$(grep -Fc "$new" "$work/Replay.lean")" = 1
replay=$work/Replay.lean
verify_binaries() {
    local file
    for file in "${binaries[@]}"; do
        cmp "$file" "$work/binaries/${file##*/}"
    done
    sed "s/$old/$new/" "$reader_file" | cmp - "$replay"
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
        | sed 's/^/PREFLIGHT PRINT /'
    printf "'Nat.add_zero' does not depend on any axioms\n" \
        | cmp - "$work/$module.preflight.log"
    echo "Exact axiom output with $module"
}

echo "== $(stamp) reader preflight"
"${reader[@]}" --run "$replay" Init.Core Init.Core Nat.add_zero \
    | tee "$work/preflight.log" | sed 's/^/PREFLIGHT /'
check_printer Mathlib
validate before
verify_binaries
echo "== $(stamp) Comparator"
test ! -e "$work/landrun.log"
"${restricted[@]}" LANDRUN_REAL="$landrun" COMPARISON="$config" COMPARATOR_LANDRUN="$here/landrun.sh" \
    COMPARATOR_LEAN4EXPORT="$exporter" EXPORTER="$exporter" LANDRUN_LOG="$work/landrun.log" \
    SOLUTION="$solution" TARGET_COUNT="$(jq -er '.theorem_names | length' "$config")" "$comparator" "$config" \
    | tee "$work/comparator.log" | sed 's/^/COMPARATOR /'
validate comparator
cat "$work/landrun.log"
verify_binaries
check_printer "$solution"
for target in "${targets[@]}"; do
    echo "== $(stamp) kernel replay of $target"
    "${reader[@]}" --run "$replay" "$solution" "$challenge" "$target" \
        | tee "$work/$target.replay.log" | sed "s/^/REPLAY $target /"
    print_axioms "$solution" "$target" | tee "$work/$target.axioms.log" | sed "s/^/PRINT $target /"
done
validate after
verify_binaries
popd
echo "== $(stamp) done"
