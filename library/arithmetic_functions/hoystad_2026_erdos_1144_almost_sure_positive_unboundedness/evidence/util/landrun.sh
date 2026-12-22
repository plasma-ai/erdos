#!/usr/bin/env bash
set -euo pipefail

# Require the pinned Comparator's sandbox arguments for all four subprocesses
# -------------------------------------------------------------------------
# Usage: landrun.sh LANDRUN_ARGUMENTS...
# Comparator 4.30 resolves this executable by name. On Linux discard the
# compatibility flag and require strict Landlock. On macOS replay.sh puts
# Comparator and all its children under build.sb instead.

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
    command=lean4export
else
    flags=("${build[@]}")
    command=lake
fi
for arg in "${flags[@]}"; do
    test "$1" = "$arg"
    shift
done
test "$1" = "$command"
if [ "$command" = lake ]; then
    test "$#" = 3
    test "$2" = build
    module=$3
    binary=$LEAN_SYSROOT/bin/lake
else
    module=$2
    test "$3" = --
    test "$4" = Erdos.Problem1144.erdos1144
    binary=$EXPORTER
fi
test "$(command -v "$command")" = "$binary"
shift
if [ "$(uname -s)" = Darwin ]; then
    printf 'macOS sandbox %s %s\n' "$command" "$module" >>"$LANDRUN_LOG"
    exec "$binary" "$@"
fi
test "$(uname -s)" = Linux
printf 'Strict landrun %s %s\n' "$command" "$module" >>"$LANDRUN_LOG"
exec "$LANDRUN_REAL" --env LEAN_NUM_THREADS=4 --env "LEAN_SYSROOT=$LEAN_SYSROOT" \
    "${flags[@]}" -- "$binary" "$@"
