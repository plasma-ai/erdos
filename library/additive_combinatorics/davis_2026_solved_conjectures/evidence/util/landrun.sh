#!/usr/bin/env bash
set -euo pipefail

# Require the pinned Comparator's sandbox arguments for all four subprocesses
# -------------------------------------------------------------------------
# Usage: landrun.sh LANDRUN_ARGUMENTS...
# The caller fixes PATH and provides the real binary and a log outside the
# project. Drop the leading compatibility flag to require strict Landlock.

test "$1" = --best-effort
shift
test "$LEAN_ABORT_ON_PANIC" = 1
common=(--ro / --rw /dev -ldd -add-exec --env PATH --env HOME)
build=("${common[@]}" --env LEAN_ABORT_ON_PANIC --ro "$PWD" --rwx "$PWD/.lake"
    --rox "$LEAN_SYSROOT" --rox "$(command -v git)")
export_flags=("${common[@]}" --env LEAN_PATH --env LEAN_ABORT_ON_PANIC --ro "$PWD"
    --ro "$PWD/.lake" --rox "$LEAN_SYSROOT")

# Compare arguments individually, including any spaces in the paths.
if [ "${12}" = LEAN_PATH ]; then
    flags=("${export_flags[@]}")
    command=$EXPORTER
else
    flags=("${build[@]}")
    command=lake
fi
for arg in "${flags[@]}"; do
    test "$1" = "$arg"
    shift
done
test "$1" = --
shift
test "$1" = "$command"
if [ "$command" = lake ]; then
    test "$#" = 3
    test "$2" = build
    module=$3
    binary=$LEAN_SYSROOT/bin/lake
else
    module=$2
    test "$3" = --
    primitives=(Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land
        Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List eagerReduce
        Nat String String.mk Char optParam autoParam semiOutParam outParam)
    expected=$(jq -er '.theorem_names[],.permitted_axioms[]' "$COMPARISON")
    test "$(printf '%s\n' "${@:4}")" = "$(printf '%s\n' Quot Quot.mk Quot.lift Quot.ind "$expected" "${primitives[@]}")"
    test "$#" = "$((3 + 4 + 3 + ${#primitives[@]} + TARGET_COUNT))"
    binary=$EXPORTER
fi
test "$(command -v "$command")" = "$binary"
shift
test "$module" = Challenge || test "$module" = "$SOLUTION"
guard="Strict landrun"
if [ "$(uname -s)" = Darwin ]; then guard="Stand-in"; fi
printf '%s %s %s\n' "$guard" "${command##*/}" "$module" >>"$LANDRUN_LOG"
exec "$LANDRUN_REAL" --env LEAN_NUM_THREADS=4 --env "LEAN_SYSROOT=$LEAN_SYSROOT" \
    "${flags[@]}" -- "$binary" "$@"
