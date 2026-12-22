#!/usr/bin/env bash
set -euo pipefail

# Reproduce the held check of Problem 506
# --------------------------------------------
# Usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Start with a fresh absolute folder outside the checkout on a dedicated
# non-root host. Fetch uses the network. Run check on an offline machine.
# Linux requires Landrun and a systemd user manager. On macOS the sandbox
# confines writes and denies networking but the Landrun stand-in does neither.

if [[ $# != 2 || ($2 != fetch && $2 != check) || $1 != /* ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "$0")")
repo=$(git -C "$here" rev-parse --show-toplevel)
work=$(realpath "$1")
case "$work/" in
    "$repo/"* | *:*) echo "Use an absolute work folder outside the repository without colons." >&2 && exit 1 ;;
esac
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0 GIT_NO_REPLACE_OBJECTS=1
export ELAN_TOOLCHAIN=leanprover/lean4:v4.30.0
if [ "$2" = fetch ]; then
    mkdir -p "$work"
    mkdir "$work/tmp"
    export TMPDIR="$work/tmp"
    python3 -I -B "$here/validate.py" fetch "$work"
    elan toolchain install "$ELAN_TOOLCHAIN"
    lean --version | tee "$work/lean.version"
    grep -Fq "Lean (version 4.30.0," "$work/lean.version"
    grep -Fq d024af099ca4bf2c86f649261ebf59565dc8c622 "$work/lean.version"
    pushd "$work/cache"
    lake exe cache get
    popd
    python3 -I -B "$here/validate.py" fetched "$work"
    echo "Cache and dependency fetch complete. Disconnect the network before check."
    exit 0
fi
test -d "$work/tmp"
reader="$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean"
export TMPDIR="$work/tmp" GIT_ALLOW_PROTOCOL="" GOPROXY=off GOTOOLCHAIN=local
case "$(uname -s)" in
    Darwin) exec sandbox-exec -f "$here/build.sb" -D WORK="$work" /bin/bash "$here/check.sh" "$work" "$reader" ;;
    Linux) exec /bin/bash "$here/check.sh" "$work" "$reader" ;;
    *) echo "Expected Linux or macOS." >&2 && exit 1 ;;
esac
