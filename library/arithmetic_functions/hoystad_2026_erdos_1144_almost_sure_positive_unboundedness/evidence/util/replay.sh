#!/usr/bin/env bash
set -euo pipefail

# Check Problem 1144 against the standalone corpus statement
# ---------------------------------------------------------
# Usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh work folder outside the repository. Fetch needs the network.
# Run check in a network-disabled Linux VM with landrun and a systemd user
# manager, or on macOS under build.sb. The macOS sandbox restricts writes
# and networking but cannot isolate the checker from the build.

if [ "$#" != 2 ] || [[ $2 != fetch && $2 != check ]]; then
    echo "usage: replay.sh WORKDIR fetch|check" >&2
    exit 2
fi
test "$(id -u)" -ne 0
platform=$(uname -s)
[[ $platform = Linux || $platform = Darwin ]]
here=$(dirname "$(realpath "${BASH_SOURCE[0]}")")
archive=$here/../assets/erdos_1144_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
library=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems
replay=$library/evidence/verify/Replay.lean
commit=a0050daf4bf4992355b5ab189ee9c75cd44795a3
solution=Erdos.Problem1144.Final
targets=(Erdos.Problem1144.erdos1144)
toolchain=leanprover/lean4:v4.30.0-rc2
lean=3dc1a088b6d2d8eafe25a7cd7ec7b58d731bd7cc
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
    if [[ $phase = check && $platform = Darwin ]]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" env TMPDIR="$work/tmp" "$@"
    else
        env TMPDIR="$work/tmp" "$@"
    fi
}

validate() {
    run python3 -I "$here/validate.py" "$1" "$work" "$archive" "$commit" "$solution" \
        "${targets[@]}"
}

# Use the two verifier releases tagged for the project's exact Lean version.
tool() {
    local name=$1 revision=$2
    local path=$tools/$name
    if [ "$phase" = fetch ]; then
        git clone --quiet --depth 1 --branch v4.30.0-rc2 "https://github.com/leanprover/$name.git" \
            "$path"
    fi
    test "$(run git -C "$path" rev-parse HEAD)" = "$revision"
    test "$(cat "$path/lean-toolchain")" = leanprover/lean4:v4.30.0-rc2
    status=$(run git --no-optional-locks -C "$path" status --porcelain --untracked-files=no)
    test -z "$status"
    echo "$name v4.30.0-rc2 $revision"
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
    grep -Fq "Lean (version 4.30.0-rc2," "$work/lean.version"
    echo "Direct toolchain prefix $prefix"
    run lake --version
    popd >/dev/null
    tool comparator 95e46e658f5955ba1b01596d4ac668630476008c
    tool lean4export 12581a6b680d8478175596338eb2d53383a323e3
}

fetch() {
    echo "== $(stamp) extract"
    mkdir "$project" "$tools" "$work/tmp"
    tar -xzf "$archive" -C "$project"
    echo "== compare with the source repository at $commit"
    git init -q --bare "$work/upstream"
    if git -C "$work/upstream" fetch -q --no-tags --depth=1 \
        https://github.com/saasom/Erdos1144.git "$commit"; then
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

verify_binaries() {
    local path
    for path in "${binaries[@]}"; do
        cmp "$path" "$work/binaries/${path##*/}"
    done
}

check() {
    validate fetched
    verify_tools
    pushd "$project" >/dev/null
    lean_path=$(run lake env printenv LEAN_PATH)
    popd >/dev/null
    test -n "$lean_path"
    if [ "$platform" = Darwin ]; then
        landrun=$here/build.sb
        restricted=(env)
        reader=(env LEAN_PATH="$lean_path" PATH="$prefix/bin" "$prefix/bin/lean")
    else
        ip -4 route show default >"$work/routes"
        ip -6 route show default >>"$work/routes"
        ip -o address show scope global >>"$work/routes"
        test ! -s "$work/routes"
        landrun=$(command -v landrun)
        test -x "$landrun"
        test -x "$here/landrun.sh"
        restricted=(systemd-run --user --wait --pipe --property=Nice=19
            --property=NoNewPrivileges=yes
            "--property=RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6 AF_VSOCK"
            --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp"
            LEAN_SYSROOT="$prefix" LEAN_NUM_THREADS=4 ELAN_TOOLCHAIN="$toolchain")
        reader=("${restricted[@]}" LEAN_PATH="$lean_path" "$landrun" --ro / --rw /dev
            --rox "$prefix" -ldd -add-exec --env LEAN_PATH --env LEAN_NUM_THREADS=4
            --env "LEAN_SYSROOT=$prefix" --env "PATH=$prefix/bin" --env HOME
            -- "$prefix/bin/lean")
    fi

    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        pushd "$tools/$name" >/dev/null
        run lake build "$name"
        popd >/dev/null
    done

    # At 4.30 the kernel replay API takes the empty Lean environment.
    old='let replayed ← empty\.toKernelEnv\.replay closure'
    new='let replayed := (← Lean.Environment.replay closure empty).toKernelEnv'
    test "$(grep -c "$old" "$replay")" = 1
    sed "s/$old/$new/" "$replay" >"$work/Replay.lean"
    test "$(grep -Fc "$new" "$work/Replay.lean")" = 1
    sed "s/$old/$new/" "$replay" | cmp - "$work/Replay.lean"

    # This Comparator uses PATH for landrun and the separately built exporter.
    comparator=$tools/comparator/.lake/build/bin/comparator
    exporter=$tools/lean4export/.lake/build/bin/lean4export
    mkdir "$work/guard"
    ln -s "$here/landrun.sh" "$work/guard/landrun"
    guarded_path=$prefix/bin:$work/guard:$tools/lean4export/.lake/build/bin:/usr/bin:/bin
    test "$(env PATH="$guarded_path" which landrun)" = "$work/guard/landrun"
    test "$(env PATH="$guarded_path" which lean4export)" = "$exporter"
    test ! -e "$work/landrun.log"
    mkdir "$work/binaries"
    binaries=("$comparator" "$exporter" "$landrun" "$here/landrun.sh" "$work/Replay.lean")
    for path in "${binaries[@]}"; do
        cp "$path" "$work/binaries/"
    done

    pushd "$project" >/dev/null
    # Exercise both restricted invocations on core alone before any project build.
    echo "== $(stamp) restricted reader preflight"
    run "${reader[@]}" --run "$work/Replay.lean" Init.Core Init.Core Nat.add_zero \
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
    run "${restricted[@]}" "$prefix/bin/lake" env /usr/bin/env PATH="$guarded_path" \
        LEAN_SYSROOT="$prefix" LANDRUN_REAL="$landrun" EXPORTER="$exporter" \
        LANDRUN_LOG="$work/landrun.log" "$comparator" comparator.json \
        | tee "$work/comparator.log"
    validate comparator
    cat "$work/landrun.log"
    verify_binaries
    sed "s/$old/$new/" "$replay" | cmp - "$work/Replay.lean"
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        run "${reader[@]}" --run "$work/Replay.lean" "$solution" Challenge "$target" \
            | tee "$work/$target.log"
        run python3 -I "$here/validate.py" replay "$work" "$target" "$solution"
    done
    {
        echo "import $solution"
        printf '\n/-!\n# Axioms of the selected theorem\n-/\n\n'
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    run "${reader[@]}" "$work/PrintAxioms.lean" | tee "$work/axioms.log"
    popd >/dev/null
    validate after
    verify_binaries
    echo "== $(stamp) done"
}

"$phase"
