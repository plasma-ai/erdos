#!/usr/bin/env bash
set -euo pipefail

# Reproduce the comparison for Problem 790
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
        Linux)
            ip -4 route show default >"$work/routes"
            ip -6 route show default >>"$work/routes"
            ip -o address show scope global >>"$work/routes"
            test ! -s "$work/routes"
            exec bash "$here/check.sh" "$work" "$repo"
            ;;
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
archive=$here/../assets/erdos_790_formalization.tar.gz
project=$work/project
tools=$work/tools
cache=$(realpath "${MATHLIB_CACHE_TOOL:?Set MATHLIB_CACHE_TOOL to the prepared checkout}")
test "$(git -C "$cache" rev-parse HEAD)" = 0df444a360eaa60ab8c11dca51a86af692955474
git -C "$cache" diff --quiet HEAD --
test -x "$cache/.lake/build/bin/cache"

compare_source() {
    local target=$1 url=$2 rev=$3 file=$4
    shift 4
    git init -q --bare --template= "$target"
    git -C "$target" remote add origin "$url"
    local opts=() archive_opts=()
    if [[ "$url" == */open-math-agents.git ]]; then
        opts+=(--filter=blob:none)
        archive_opts+=(--worktree-attributes)
    fi
    if git -C "$target" fetch -q --no-tags --depth=1 "${opts[@]}" origin "$rev"; then
        test "$(git -C "$target" rev-parse FETCH_HEAD)" = "$rev"
        gzip -dc "$file" >"$target.tar"
        if git -C "$target" archive "${archive_opts[@]}" --format=tar "$rev" -- "$@" \
            | cmp - "$target.tar"; then
            echo "Held paths match git archive $rev"
        else
            echo "WARNING: comparison failed or differed for $rev. Using the held paths." >&2
        fi
    else
        echo "WARNING: upstream unavailable for $rev. Using the held paths." >&2
    fi
}
compare_source "$work/upstream-fc" https://github.com/google-deepmind/formal-conjectures.git \
    9097e2f90e66d2f6244209cb1c07f7120d17ec53 "$here/../assets/formal_conjectures.tar.gz" \
    AUTHORS \
    LICENSE \
    lakefile.toml \
    lean-toolchain \
    lake-manifest.json \
    FormalConjecturesForMathlib.lean \
    FormalConjecturesForMathlib \
    FormalConjecturesUtil.lean \
    FormalConjecturesUtil \
    FormalConjectures/ErdosProblems/790.lean
compare_source "$work/upstream" https://github.com/lefttosolve2/open-math-agents.git \
    b30a2461d03f943f0c574537237cf39e61aa3a4e "$archive" \
    LICENSE \
    NOTICE \
    proofs/Erdos790.erdos_790.parts.iii.lean \
    proofs/Erdos790.erdos_790.variants.upper_bound.lean \
    proofs/Erdos790.erdos_790.parts.ii.lean \
    proofs/Erdos790.erdos_790.variants.near_linear.lean

checkout() {
    local path=$1 url=$2 revision=$3
    git init -q --template= "$path"
    git -C "$path" remote add origin "$url"
    git -C "$path" fetch -q --no-tags --depth=1 origin "$revision"
    git -C "$path" checkout -q --detach FETCH_HEAD
    test "$(git -C "$path" rev-parse HEAD)" = "$revision"
    git -C "$path" diff --quiet HEAD --
}

elan toolchain install leanprover/lean4:v4.33.1
elan toolchain install leanprover/lean4:v4.34.0-rc1
checkout "$tools/comparator" https://github.com/leanprover/comparator.git \
    575674928e239f5bc452aab72d1dd7b0f1326494
checkout "$tools/lean4export" https://github.com/leanprover/lean4export.git \
    15f6055e299ad5b89345e533cc2192f4cc00f659
if [ "$(uname -s)" = Linux ]; then
    checkout "$tools/landrun" https://github.com/Zouuup/landrun.git \
        811cfff51ceaf3d9843708aa6d22e9b84ccac8b4
    go -C "$tools/landrun" mod download
fi
python3 -I -B "$here/validate.py" extract "$work"
test "$(cat "$project/lean-toolchain")" = leanprover/lean4:v4.33.1
for folder in "$project" "$tools/comparator" "$tools/lean4export"; do
    jq -r '.packages[] | [.name,.url,.rev] | @tsv' "$folder/lake-manifest.json" \
        | while read -r name url rev; do
            checkout "$folder/.lake/packages/$name" "$url" "$rev"
        done
done
test "$(git -C "$project/.lake/packages/mathlib" rev-parse HEAD)" = \
    0df444a360eaa60ab8c11dca51a86af692955474
sources=$(jq -r '[.packages[].name | ".lake/packages/" + .] | join(":")' \
    "$project/lake-manifest.json")
env -C "$project" LEAN_SRC_PATH="$sources" "$cache/.lake/build/bin/cache" get
test -s "$project/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean"
python3 -I -B "$here/validate.py" fetched "$work"
echo "Ready for the offline check of Problem 790."
