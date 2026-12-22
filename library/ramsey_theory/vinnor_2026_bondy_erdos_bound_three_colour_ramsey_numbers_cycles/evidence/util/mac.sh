#!/usr/bin/env bash
set -euo pipefail

# replay.sh starts this check under build.sb on macOS.
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
work=$1
project=$work/project/erdos/erdos-556/lean
tools=$work/tools
solution='Erdos556.Main'
target=Erdos556.erdos_556
export LEAN_NUM_THREADS=4 ELAN_TOOLCHAIN=leanprover/lean4:v4.33.1 GIT_TERMINAL_PROMPT=0
exec 8>"$work/lean-build"
flock -n 8
validate() { python3 -I "$here/validate.py" "$1" "$work" 556; }

validate before
test "$(cat "$project/lean-toolchain")" = "$ELAN_TOOLCHAIN"
prefix=$(env -C "$project" lean --print-prefix)
export PATH="$prefix/bin:$PATH" LEAN_SYSROOT="$prefix"
"$prefix/bin/lean" --version | tee "$work/lean.version"
grep -Fq '819816b2e0a3bf405af45ae5c7af2491d8f5bee6' "$work/lean.version"
test "$(git -C "$tools/comparator415" rev-parse HEAD)" = 3927ad383f208ae977c340a91c48ac9b497d2097
test "$(git -C "$tools/lean4export" rev-parse HEAD)" = 15f6055e299ad5b89345e533cc2192f4cc00f659
for path in "$project" "$tools/comparator415" "$tools/lean4export"; do
    if [ "$path" != "$project" ]; then
        git -C "$path" diff --quiet HEAD --
    fi
    jq -r '.packages[] | [.name,.url,.rev] | @tsv' "$path/lake-manifest.json" \
        | while read -r name url rev; do
            dep=$path/.lake/packages/$name
            test "$(git -C "$dep" rev-parse HEAD)" = "$rev"
            test "$(git -C "$dep" remote get-url origin)" = "$url"
            git -C "$dep" diff --quiet HEAD --
        done
done
env -C "$tools/comparator415" lake build comparator
env -C "$tools/lean4export" lake build lean4export

old='let replayed ← empty\.toKernelEnv\.replay closure'
new='let replayed := (← Lean.Environment.replay closure empty).toKernelEnv'
test "$(grep -c "$old" "$replay")" = 1
sed "s/$old/$new/" "$replay" >"$work/Replay.lean"
validate prepare
env -C "$project" COMPARATOR_LANDRUN="$tools/comparator415/scripts/fake-landrun.sh" \
    COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
    lake env "$tools/comparator415/.lake/build/bin/comparator" "$project/comparator.json" \
    | tee "$work/comparator.log"
validate comparator
env -C "$project" lake env lean --run "$work/Replay.lean" "$solution" Challenge "$target" \
    | tee "$work/$target.replay.log"
printf 'import %s\n\n/-!\n# Axioms of the selected theorem\n-/\n\n#print axioms %s\n' \
    "$solution" "$target" >"$work/PrintAxioms.lean"
env -C "$project" lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false \
    "$work/PrintAxioms.lean" | tee "$work/$target.axioms.log"
validate after
echo "== done"
