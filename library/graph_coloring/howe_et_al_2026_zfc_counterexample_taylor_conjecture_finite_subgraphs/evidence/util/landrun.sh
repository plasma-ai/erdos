#!/usr/bin/env bash
set -euo pipefail

# Run each Comparator command under strict Landlock with four Lean threads
# -----------------------------------------------------------------------
# Usage: landrun.sh LANDRUN_ARGUMENTS...
# Environment: LANDRUN_REAL names the pinned binary.
# Comparator adds a leading compatibility flag for older kernels. Require
# the full ABI and keep its remaining arguments, including both delimiters.

test "$1" = --best-effort
shift
exec "$LANDRUN_REAL" --env LEAN_NUM_THREADS=4 --env "LEAN_SYSROOT=$LEAN_SYSROOT" "$@"
