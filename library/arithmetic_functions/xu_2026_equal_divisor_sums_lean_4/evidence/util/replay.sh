#!/usr/bin/env bash
set -euo pipefail

# Reproduce the comparison for Problem 824
# -----------------------------------------
# Usage: replay.sh WORKDIR fetch|check
# The evidence index gives prerequisites and isolation requirements.

if [ "$#" != 2 ] || [[ $1 != /* || ($2 != fetch && $2 != check) ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
repo=$(git -C "$here" rev-parse --show-toplevel)
work=$(realpath -m "$1")
case "$work/" in
    "$repo/"*) echo "Use a folder outside the repository." >&2 && exit 1 ;;
esac
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0 GOTOOLCHAIN=local
if [ "$2" = check ]; then
    test -d "$work/tmp"
    export TMPDIR=$work/tmp
    case "$(uname -s)" in
        Linux) exec bash "$here/check.sh" "$work" "$repo" ;;
        Darwin)
            exec sandbox-exec -f "$here/build.sb" -D WORK="$work" \
                bash "$here/check.sh" "$work" "$repo"
            ;;
        *) exit 2 ;;
    esac
fi

mkdir "$work"
mkdir "$work/tmp" "$work/tools"
exec 8>"$work/lean-build"
flock -n 8
archive=$here/../assets/erdos_824_formalization.tar.gz
commit=6280393739de142f3c54160ce7083110ed55f194
project=$work/project
tools=$work/tools
cache=$(realpath "${MATHLIB_CACHE_TOOL:?Set MATHLIB_CACHE_TOOL to the prepared checkout}")
test "$(git -C "$cache" rev-parse HEAD)" = d13f23b723b8a846827a245b89c10fc7d3f11612
git -C "$cache" diff --quiet HEAD --
test -x "$cache/.lake/build/bin/cache"

git init -q --bare "$work/upstream"
if git -C "$work/upstream" fetch -q --no-tags --depth=1 \
    https://github.com/cadamcat/equal-divisor-sums-lean4.git "$commit"; then
    test "$(git -C "$work/upstream" rev-parse FETCH_HEAD)" = "$commit"
    gzip -dc "$archive" >"$work/held.tar"
    if git -C "$work/upstream" archive --format=tar "$commit" | cmp - "$work/held.tar"; then
        echo "The held tree matches git archive $commit"
    else
        echo "WARNING: upstream comparison failed or differed. Using the held archive." >&2
    fi
else
    echo "WARNING: upstream unavailable. Using the held archive." >&2
fi
checkout() {
    local path=$1 url=$2 revision=$3
    git init -q --template= "$path"
    git -C "$path" remote add origin "$url"
    git -C "$path" fetch -q --no-tags --depth=1 origin "$revision"
    git -C "$path" checkout -q --detach FETCH_HEAD
    test "$(git -C "$path" rev-parse HEAD)" = "$revision"
    git -C "$path" diff --quiet HEAD --
}

elan toolchain install leanprover/lean4:v4.34.1

checkout "$tools/comparator" https://github.com/leanprover/comparator.git \
    d03acab154d269c06e60e4de7e4cc85deebff94b
checkout "$tools/lean4export" https://github.com/leanprover/lean4export.git \
    076e8e57707e813375e8f9da8bf989799ace9680
if [ "$(uname -s)" = Linux ]; then
    checkout "$tools/landrun" https://github.com/Zouuup/landrun.git \
        811cfff51ceaf3d9843708aa6d22e9b84ccac8b4
    go -C "$tools/landrun" mod download
fi
checkout "$tools/nanoda" https://github.com/robsimmons/nanoda_lib.git \
    68d5ca9db226849b41a6fff59d796ff19d0a8840
cargo fetch --locked --manifest-path "$tools/nanoda/Cargo.toml"
python3 -I -B "$here/dependencies.py" fetch "$archive" "$work"
python3 -I -B "$here/validate.py" extract "$work"
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.34.1
for folder in "$project" "$tools/comparator" "$tools/lean4export"; do
    jq -r '.packages[] | [.name,.url,.rev] | @tsv' "$folder/lake-manifest.json" \
        | while read -r name url rev; do
            checkout "$folder/.lake/packages/$name" "$url" "$rev"
        done
done
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = \
    d13f23b723b8a846827a245b89c10fc7d3f11612

sources=$(jq -r '[.packages[].name | ".lake/packages/" + .] | join(":")' \
    "$project/lake-manifest.json")
env -C "$project" LEAN_SRC_PATH="$sources" "$cache/.lake/build/bin/cache" get
test -s "$project/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
python3 -I -B "$here/validate.py" fetched "$work"
echo "Ready for the offline check of Problem 824."
