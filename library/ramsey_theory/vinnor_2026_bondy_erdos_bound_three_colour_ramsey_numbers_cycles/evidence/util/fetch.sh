#!/usr/bin/env bash
set -euo pipefail

# Prepare a clean work folder using a separately prepared Mathlib cache tool.
# The project and its comparison module are built only in the isolated check.
if [ "$#" != 1 ] || [[ $1 != /* ]]; then
    echo "usage: fetch.sh WORKDIR" >&2
    exit 2
fi
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
repo=$(git -C "$here" rev-parse --show-toplevel)
work=$(realpath -m "$1")
case "$work/" in
    "$repo/"*) echo "Use a folder outside the repository." >&2 && exit 1 ;;
esac
mkdir "$work"
exec 8>"$work/lean-build"
flock -n 8
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0 GOTOOLCHAIN=local
commit=76eb2acc6d9888f388fe8d6e65523c21ba123f00
archive=$here/../assets/erdos_556_formalization.tar.gz
project=$work/project/erdos/erdos-556/lean
tools=$work/tools
toolchain=leanprover/lean4:v4.33.1
mathlib=0df444a360eaa60ab8c11dca51a86af692955474
cache=$(realpath "${MATHLIB_CACHE_TOOL:?Point to the prepared Mathlib checkout}")
test "$(git -C "$cache" rev-parse HEAD)" = "$mathlib"
git -C "$cache" diff --quiet HEAD --
test -x "$cache/.lake/build/bin/cache"

checkout() {
    local path=$1 url=$2 revision=$3
    git init -q "$path"
    git -C "$path" remote add origin "$url"
    git -C "$path" fetch -q --no-tags --depth=1 origin "$revision"
    git -C "$path" checkout -q --detach FETCH_HEAD
    test "$(git -C "$path" rev-parse HEAD)" = "$revision"
    git -C "$path" diff --quiet HEAD --
}

git init -q --bare "$work/upstream"
if git -C "$work/upstream" fetch -q --no-tags --depth=1 \
    https://github.com/vinnor/proof-ledger.git "$commit"; then
    test "$(git -C "$work/upstream" rev-parse FETCH_HEAD)" = "$commit"
    gzip -dc "$archive" >"$work/held.tar"
    if git -C "$work/upstream" archive --format=tar "$commit" -- LICENSE erdos/erdos-556/lean \
        | cmp - "$work/held.tar"; then
        echo "The held tree matches git archive $commit"
    else
        echo "WARNING: upstream comparison failed or differed. Using the held archive." >&2
    fi
else
    echo "WARNING: upstream unavailable. Using the held archive." >&2
fi
python3 -I "$here/validate.py" extract "$work" 556
test "$(cat "$project/lean-toolchain")" = "$toolchain"
elan toolchain install "$toolchain"
env -C "$project" lean --version
mkdir "$tools"
checkout "$tools/comparator415" https://github.com/leanprover/comparator.git \
    3927ad383f208ae977c340a91c48ac9b497d2097
checkout "$tools/lean4export" https://github.com/leanprover/lean4export.git \
    15f6055e299ad5b89345e533cc2192f4cc00f659
if [ "$(uname -s)" = Linux ]; then
    checkout "$tools/landrun" https://github.com/Zouuup/landrun.git \
        811cfff51ceaf3d9843708aa6d22e9b84ccac8b4
    go -C "$tools/landrun" mod download
fi
for folder in "$project" "$tools/comparator415" "$tools/lean4export"; do
    jq -r '.packages[] | [.name,.url,.rev] | @tsv' "$folder/lake-manifest.json" \
        | while read -r name url rev; do
            checkout "$folder/.lake/packages/$name" "$url" "$rev"
        done
done
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = "$mathlib"
sources=$(jq -r '[.packages[].name | ".lake/packages/" + .] | join(":")' \
    "$project/lake-manifest.json")
env -C "$project" LEAN_SRC_PATH="$sources" "$cache/.lake/build/bin/cache" get
test -s "$project/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
python3 -I "$here/validate.py" before "$work" 556
echo "Ready for the offline check of Problem 556."
