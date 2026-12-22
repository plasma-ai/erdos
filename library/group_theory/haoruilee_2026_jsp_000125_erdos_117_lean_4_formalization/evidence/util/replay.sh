#!/usr/bin/env bash
set -euo pipefail

# Check Problem 117 against the standalone corpus statements
# ---------------------------------------------------------
# Usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh work folder outside the repository. Fetch requires the
# network. Run check offline in a network-disabled Linux VM with landrun
# and a systemd user manager, or on macOS under the supplied build.sb.
# The macOS profile restricts writes and network access, but does not
# isolate the checker from the build.

if [ "$#" != 2 ] || [[ $2 != fetch && $2 != check ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
test "$(id -u)" -ne 0
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
archive=$here/../assets/erdos_117_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
commit=717fd3a8716e3e853f0637217368984ce554594b
solution=JSP000125.Main
targets=(
    JSP000125.erdos_117_sharp_asymptotic
    JSP000125.erdos_117_root_limit
    JSP000125.erdos117H_isLeast
    JSP000125.erdos117H_univ_eq
)
toolchain=leanprover/lean4:v4.34.1
lean=5045d0056413266e57c625dcd7c365b10e377c52
mkdir -p "$1"
work=$(realpath "$1")
case "$work/" in
    "$repo/"*) echo "Use a work folder outside the repository." >&2 && exit 1 ;;
esac
phase=$2
project=$work/src
tools=$work/tools
export LEAN_NUM_THREADS=4 GIT_TERMINAL_PROMPT=0
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

run() {
    if [ "$phase" = check ] && [ "$(uname -s)" = Darwin ]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" env TMPDIR="$work/tmp" "$@"
    else
        env TMPDIR="$work/tmp" "$@"
    fi
}

validate() {
    run python3 -I "$here/validate.py" "$1" "$work" "$archive" "$commit" "$solution" \
        "${targets[@]}"
}

# Build the pinned v4.34.0 tools with the project's v4.34.1 toolchain.
tool() {
    local name=$1 revision=$2
    local path=$tools/$name
    if [ "$phase" = fetch ]; then
        git clone --quiet --depth 1 --branch v4.34.0 "https://github.com/leanprover/$name.git" \
            "$path"
    fi
    test "$(run git -C "$path" rev-parse HEAD)" = "$revision"
    test "$(cat "$path/lean-toolchain")" = leanprover/lean4:v4.34.0
    status=$(run git --no-optional-locks -C "$path" status --porcelain --untracked-files=no)
    test -z "$status"
    echo "$name v4.34.0 $revision"
    pushd "$path" >/dev/null
    if [ "$phase" = fetch ]; then
        run lake env true
    fi
    run lean --version | cmp "$work/lean.version" -
    popd >/dev/null
}

verify_tools() {
    test "$(cat "$project/lean-toolchain")" = "$toolchain"
    export ELAN_TOOLCHAIN="$toolchain"
    pushd "$project" >/dev/null
    run lean --version | tee "$work/lean.version"
    grep -Fq "$lean" "$work/lean.version"
    prefix=$(run lean --print-prefix)
    test -x "$prefix/bin/lean"
    test -x "$prefix/bin/lake"
    export LEAN_SYSROOT="$prefix" PATH="$prefix/bin:$PATH"
    test "$(command -v lean)" = "$prefix/bin/lean"
    test "$(command -v lake)" = "$prefix/bin/lake"
    run "$prefix/bin/lean" --version | cmp "$work/lean.version" -
    echo "Direct toolchain prefix $prefix"
    run lake --version
    popd >/dev/null
    tool comparator d03acab154d269c06e60e4de7e4cc85deebff94b
    tool lean4export 076e8e57707e813375e8f9da8bf989799ace9680
}

fetch() {
    echo "== $(stamp) extract"
    mkdir "$project" "$tools" "$work/tmp"
    tar -xzf "$archive" -C "$project"
    echo "== compare with the source repository at $commit"
    git init -q --bare "$work/upstream"
    if git -C "$work/upstream" fetch -q --no-tags --depth=1 \
        https://github.com/haoruilee/jsp-000125-lean.git "$commit"; then
        test "$(git -C "$work/upstream" rev-parse FETCH_HEAD)" = "$commit"
        mkdir "$work/fresh"
        git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit"
        tar -xf "$work/fresh.tar" -C "$work/fresh"
        if git -c core.fileMode=true diff --no-index --quiet -- "$project" "$work/fresh"; then
            echo "the extracted tree matches git archive $commit"
        elif [ "$?" -eq 1 ]; then
            echo "WARNING: the extracted tree differs from git archive $commit" >&2
        else
            echo "WARNING: could not compare the extracted tree with git archive $commit" >&2
        fi
    else
        echo "WARNING: the pinned source is unavailable. The tree was not compared." >&2
    fi

    echo "== $(stamp) toolchain, verifier dependencies and Mathlib cache"
    validate source
    elan toolchain install "$toolchain"
    verify_tools
    # The declarative project requires only Mathlib. Do not build the proof.
    pushd "$project" >/dev/null
    run lake exe cache get
    popd >/dev/null
    validate fetched
    echo "the fetch phase built no module of the tree"
}

check() {
    validate fetched
    verify_tools
    case $(uname -s) in
        Darwin)
            landrun=$tools/comparator/scripts/fake-landrun.sh
            wrapper=(env)
            reader=(lake env "$prefix/bin/lean")
            ;;
        Linux)
            export LANDRUN_REAL
            LANDRUN_REAL=$(command -v landrun)
            test -x "$LANDRUN_REAL"
            landrun=$here/landrun.sh
            restricted=(systemd-run --user --wait --pipe --property=Nice=19
                --property=NoNewPrivileges=yes
                "--property=RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6 AF_VSOCK"
                --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp"
                LEAN_SYSROOT="$prefix" LEAN_NUM_THREADS=4 ELAN_TOOLCHAIN="$toolchain")
            wrapper=("${restricted[@]}" LANDRUN_REAL="$LANDRUN_REAL")
            pushd "$project" >/dev/null
            lean_path=$(run lake env printenv LEAN_PATH)
            popd >/dev/null
            test -n "$lean_path"
            reader=("${restricted[@]}" LEAN_PATH="$lean_path" "$LANDRUN_REAL" --ro / --rw /dev
                --rox "$prefix" -ldd -add-exec --env LEAN_PATH --env LEAN_NUM_THREADS=4
                --env "LEAN_SYSROOT=$prefix" --env "PATH=$prefix/bin" --env HOME
                -- "$prefix/bin/lean")
            ;;
        *)
            echo "The replay supports macOS and Linux." >&2
            exit 1
            ;;
    esac
    test -x "$landrun"
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        pushd "$tools/$name" >/dev/null
        run lake build "$name"
        popd >/dev/null
    done

    pushd "$project" >/dev/null
    # Exercise both restricted invocations on core alone before any project build.
    echo "== $(stamp) restricted reader preflight"
    run "${reader[@]}" --run "$replay" Init.Core Init.Core Nat.add_zero \
        | tee "$work/preflight.replay.log" | sed 's/^/preflight /'
    run python3 -I "$here/validate.py" preflight "$work"
    printf 'import Init.Core\n\n/-!\n# Axioms of the preflight theorem\n-/\n\n#print axioms Nat.add_zero\n' >"$work/PrintAxioms.lean"
    echo "== preflight axioms of Nat.add_zero"
    run "${reader[@]}" "$work/PrintAxioms.lean" \
        | tee "$work/preflight.axioms.log" | sed 's/^/preflight /'
    test "$(cat "$work/preflight.axioms.log")" = "'Nat.add_zero' does not depend on any axioms"
    echo "Restricted reader preflight complete"

    # Comparator must build the challenge and the solution first.
    validate prepare
    echo "== $(stamp) Comparator, with $landrun"
    run "${wrapper[@]}" COMPARATOR_LANDRUN="$landrun" \
        COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
        lake env "$tools/comparator/.lake/build/bin/comparator" comparator.json \
        | tee "$work/comparator.log"
    validate comparator
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        run "${reader[@]}" --run "$replay" "$solution" Challenge "$target" \
            | tee "$work/$target.log"
        run python3 -I "$here/validate.py" replay "$work" "$target" "$solution"
    done
    {
        echo "import $solution"
        printf '\n/-!\n# Axioms of the selected theorems\n-/\n\n'
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    run "${reader[@]}" "$work/PrintAxioms.lean" | tee "$work/axioms.log"
    popd >/dev/null
    validate after
    echo "== $(stamp) done"
}

"$phase"
