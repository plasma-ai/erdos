#!/usr/bin/env bash
set -euo pipefail

# Prepare only the toolchain and dependency cache for Problem 592
# -------------------------------------------------------------
# Usage: seed.sh ABSOLUTE_DIRECTORY ABSOLUTE_MANIFEST
test "$#" = 2
test "$(id -u)" -ne 0
test "${1:0:1}" = /
test "${2:0:1}" = /
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
seed=$1
manifest=$2
mkdir "$seed"
export LEAN_NUM_THREADS=4 ELAN_TOOLCHAIN=leanprover/lean4:v4.37.0 GIT_TERMINAL_PROMPT=0
unset LEAN_PATH LEAN_SRC_PATH LEAN_SYSROOT LAKE_HOME COMPARATOR_BWRAP LAKE_CACHE_DIR
python3 -I -B "$here/validate.py" manifest "$manifest"
cp "$manifest" "$seed/lake-manifest.json"
cp "$here/seed.toml" "$seed/lakefile.toml"
printf '%s\n' "$ELAN_TOOLCHAIN" >"$seed/lean-toolchain"
pushd "$seed"
nice -n 19 elan toolchain install "$ELAN_TOOLCHAIN"
prefix=$(nice -n 19 lean --print-prefix)
export LEAN_SYSROOT="$prefix" PATH="$prefix/bin:/usr/local/bin:/usr/bin:/bin"
for program in lean lake leanexport leanchecker; do
    test "$(command -v "$program")" = "$prefix/bin/$program"
done
nice -n 19 lean --version | tee "$seed/lean.version"
grep -Fq 'Lean (version 4.37.0,' "$seed/lean.version"
grep -Fq 'commit 8ace68f13a4e75a6379035dc8cb6366221ca8c1d,' "$seed/lean.version"
nice -n 19 lake --version | tee "$seed/lake.version"
grep -Fxq 'Lake version 5.0.0-src+8ace68f (Lean version 4.37.0)' "$seed/lake.version"
nice -n 19 lake exe cache get
cmp "$manifest" "$seed/lake-manifest.json"
test ! -e "$seed/.lake/build"
test ! -e "$seed/lakefile.lean"
nice -n 19 python3 -I -B "$here/validate.py" seed "$seed"
echo "Prepared only the Lean toolchain and pinned dependency cache"
popd
