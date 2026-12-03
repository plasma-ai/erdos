#!/usr/bin/env bash
# Check that the fixed-base sunflower theorem inside the built Problem 535 tree is the theorem of
# the OpenAI release's own challenge file, and that it lies in the dependency closures of the five
# Problem 535 theorems: the procedure the target record in ../verify/ records.
#
# usage: target_check.sh WORKDIR
#   WORKDIR  the scratch folder that replay.sh was given, after its build: it holds the built tree
#            erdos-535. This script adds a folder sunflower beside it.
# The steps run under sandbox-exec with ./build.sb on macOS, as the check phase of replay.sh does.
# It compiles ../assets/sunflower_fidelity/Challenge.lean over Mathlib and runs TargetCheck.lean.
# It replays nothing in the kernel.
# needs: bash and elan.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
[ $# -eq 1 ] || {
    echo "usage: target_check.sh WORKDIR" >&2
    exit 2
}
work=$(cd "$1" && pwd)
src=$work/erdos-535
out=$work/sunflower
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

run() { # run the command, under the build sandbox on macOS
    if [ "$(uname -s)" = Darwin ]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" -D HOME="$HOME" "$@"
    else
        "$@"
    fi
}

# the challenge file keeps its module name, ComparatorChallenges.Sunflower
mkdir -p "$out/ComparatorChallenges"
cp "$here/../assets/sunflower_fidelity/Challenge.lean" "$out/ComparatorChallenges/Sunflower.lean"
echo "== $(stamp) compile the challenge file over Mathlib"
(cd "$src" && run lake env lean --root="$out" -o "$out/ComparatorChallenges/Sunflower.olean" \
    "$out/ComparatorChallenges/Sunflower.lean")
echo "== $(stamp) target check"
# shellcheck disable=SC2016
(cd "$src" && run lake env sh -c 'LEAN_PATH="$1:$LEAN_PATH" exec lean --run "$2" Solution \
    ComparatorChallenges.Sunflower OAI.Combinatorics.Sunflower.erdosRadoSunflower \
    Erdos535.erdos_535 Erdos535.erdos_535_sharp Erdos535.erdos_535.variants.sunflower_strong \
    Erdos535.erdos_535_strong_sharp Erdos535.erdos_535_strong_explicit' sh "$out" "$here/TargetCheck.lean")
echo "== $(stamp) done"
