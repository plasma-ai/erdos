#!/usr/bin/env bash
set -euo pipefail

# Check Problem 274 against the upstream comparison statements
# --------------------------------------------------------
#
# usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh work folder outside the repository. Fetch compares the held
# archive with the pinned tree and retrieves dependencies. Check runs offline,
# under build.sb on macOS or in a network-disabled VM on Linux. It runs
# Comparator first, then checks every dependency of each target in an
# empty Lean kernel and prints each target's axioms.
# Linux needs landrun and a user systemd manager.
# On macOS the outer profile restricts writes and network access but does
# not isolate the checker from the build.

here=$(realpath "$(dirname "${BASH_SOURCE[0]}")")
archive=$here/../assets/erdos_274_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
# the commit the archive was made from
commit=d701decf37c225a3e5326fade4bd92121b1f93d4
targets=(
    Erdos274.Palomar.herzog_schonheim_solvable
    Erdos274.Palomar.erdos_274_solvable
)
[ $# -ge 1 ] && [ $# -le 2 ] || {
    echo "usage: replay.sh WORKDIR [fetch|check]" >&2
    exit 2
}
export LEAN_NUM_THREADS=4 LEAN_ABORT_ON_PANIC=1 GIT_TERMINAL_PROMPT=0
mkdir -p "$1"
# the folder's physical path, since the sandbox profile matches paths with their links resolved
work=$(realpath "$1")
phase=${2:-all}
src=$work/src
tools=$work/tools
project=$src
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    mkdir "$src"
    tar -xzf "$archive" -C "$src"

    echo "== compare with the source repository at $commit"
    if git clone --quiet --no-checkout https://github.com/Jostamon/erdos274-hs-solvable.git \
        "$work/upstream" && git -C "$work/upstream" cat-file -e "$commit^{commit}"; then
        mkdir "$work/fresh"
        # through a file: macOS tar stops reading at the end-of-archive marker, and the pipe's
        # writer would then die of SIGPIPE under pipefail
        git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit"
        tar -xf "$work/fresh.tar" -C "$work/fresh"
        if git -c core.fileMode=true diff --no-index --quiet -- "$src" "$work/fresh"; then
            echo "the extracted tree matches git archive $commit"
        elif [ "$?" -eq 1 ]; then
            echo "WARNING: the extracted tree differs from git archive $commit" >&2
        else
            echo "WARNING: could not compare the extracted tree with git archive $commit" >&2
        fi
    else
        echo "WARNING: the pinned source is unavailable; the tree was not compared" >&2
    fi

    echo "== $(stamp) toolchain $(cat "$project/lean-toolchain"), Mathlib and its cache"
    # the tree's lakefile.toml is declarative and requires Mathlib alone
    env -C "$project" lake exe cache get
    # nothing of the tree is elaborated outside the sandbox: the step above builds Mathlib's cache
    # tool and unpacks Mathlib's prebuilt files, and leaves the tree's own build folder without a
    # file
    built=0
    [ ! -d "$project/.lake/build" ] || built=$(find "$project/.lake/build" -type f | wc -l)
    if [ "$built" -eq 0 ]; then
        echo "the fetch phase built no module of the tree"
    else
        echo "WARNING: the fetch phase left $((built)) files in $project/.lake/build" >&2
    fi

    # Comparator and lean4export at the tag that matches the toolchain
    toolchain=$(cat "$project/lean-toolchain")
    tag=${toolchain#*:}
    echo "== $(stamp) Comparator and lean4export at $tag"
    mkdir "$tools"
    for name in comparator lean4export; do
        git clone --quiet --depth 1 --branch "$tag" "https://github.com/leanprover/$name.git" \
            "$tools/$name"
        echo "$name $tag $(git -C "$tools/$name" rev-parse HEAD)"
        # Lean refuses .olean files that another Lean build wrote, and lean4export reads the tree's
        pinned=$(cat "$tools/$name/lean-toolchain")
        if [ "$pinned" != "$toolchain" ]; then
            echo "$name at $tag pins $pinned, not the tree's $toolchain" >&2
            exit 1
        fi
        # loading the workspace fetches its dependencies at their manifest revisions
        env -C "$tools/$name" lake env true
    done
}

check() {
    mkdir "$work/tmp" "$work/binaries"
    local name prefix package target
    local comparator=$tools/comparator/.lake/build/bin/comparator
    local exporter=$tools/lean4export/.lake/build/bin/lean4export
    local -a restricted reader
    prefix=$(env -C "$project" lean --print-prefix)
    local lean_path=$project/.lake/build/lib/lean
    jq -r '.packages[].name' "$project/lake-manifest.json" >"$work/packages"
    while read -r package; do
        test -d "$project/.lake/packages/$package"
        lean_path="$lean_path:$project/.lake/packages/$package/.lake/build/lib/lean"
    done <"$work/packages"
    lean_path="$lean_path:$prefix/lib/lean"
    local landrun
    case $(uname -s) in
        Darwin)
            landrun=$tools/comparator/scripts/fake-landrun.sh
            restricted=(sandbox-exec -f "$here/build.sb" -D "WORK=$work")
            reader=(env LEAN_PATH="$lean_path" LEAN_SYSROOT="$prefix" PATH="$prefix/bin" "$prefix/bin/lean")
            ;;
        Linux)
            landrun=$here/landrun.sh
            export LANDRUN_REAL
            LANDRUN_REAL=$(command -v landrun)
            restricted=(systemd-run --user --wait --pipe --property=Nice=19
                --property=NoNewPrivileges=yes
                "--property=RestrictAddressFamilies=~AF_UNIX AF_INET AF_INET6 AF_VSOCK"
                --working-directory="$project" -- env "PATH=$prefix/bin:/usr/bin:/bin"
                LEAN_NUM_THREADS=4 LEAN_ABORT_ON_PANIC=1 "LEAN_SYSROOT=$prefix"
                "LEAN_PATH=$lean_path" "LANDRUN_REAL=$LANDRUN_REAL")
            reader=("$LANDRUN_REAL" --ro / --rw /dev --rox "$prefix" -ldd -add-exec
                --env LEAN_PATH --env LEAN_ABORT_ON_PANIC=1 --env LEAN_NUM_THREADS=4
                --env "LEAN_SYSROOT=$prefix" --env "PATH=$prefix/bin" --env HOME
                -- "$prefix/bin/lean")
            ;;
        *) exit 2 ;;
    esac
    invoke() {
        "${restricted[@]}" env TMPDIR="$work/tmp" "$@"
    }
    validate() {
        python3 -I -B "$here/validate.py" "$work" "$1"
    }
    validate before
    "$prefix/bin/lean" --version | tee "$work/lean.version"
    grep -Fq '11acb17ec6b07a8f9e9173e6845197929540936b' "$work/lean.version"
    "$prefix/bin/lake" --version
    test ! -e "$comparator"
    test ! -e "$exporter"
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        invoke env -u LEAN_PATH -C "$tools/$name" "$prefix/bin/lake" build
    done
    for name in "$comparator" "$exporter" "$landrun"; do
        test -x "$name"
        cp "$name" "$work/binaries/"
        if command -v sha256sum >/dev/null; then sha256sum "$name"; else shasum -a 256 "$name"; fi
    done
    verify() {
        for name in "$comparator" "$exporter" "$landrun"; do
            cmp "$name" "$work/binaries/${name##*/}"
        done
    }
    echo "== $(stamp) reader preflight"
    invoke "${reader[@]}" --run "$replay" Init.Core Init.Core Nat.add_zero \
        | tee "$work/preflight.log" | sed 's/^/PREFLIGHT /'
    invoke "${reader[@]}" "$here/Compare.lean"
    echo "Elaborated Compare.lean without running its main"
    test ! -e "$project/.lake/build"
    echo "== $(stamp) Comparator"
    invoke env -C "$project" "COMPARATOR_LANDRUN=$landrun" "COMPARATOR_LEAN4EXPORT=$exporter" \
        "PATH=$prefix/bin:/usr/bin:/bin" "LEAN_PATH=$lean_path" "LEAN_SYSROOT=$prefix" \
        "$comparator" "$project/comparator.json" \
        | tee "$work/comparator.log" | sed 's/^/COMPARATOR /'
    verify
    validate comparison
    invoke "${reader[@]}" --run "$here/Compare.lean" \
        | tee "$work/types.log" | sed 's/^/TYPES /'
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        invoke "${reader[@]}" --run "$replay" Solution Challenge "$target" \
            | tee "$work/$target.log" | sed "s/^/REPLAY $target /"
    done
    echo "== $(stamp) axioms"
    invoke "${reader[@]}" -DrelaxedAutoImplicit=false "$here/PrintAxioms.lean" \
        | tee "$work/axioms.log" | sed 's/^/PRINT /'
    verify
    validate after
    echo "== $(stamp) done"
}

case $phase in
    fetch) fetch ;;
    check) check ;;
    all)
        fetch
        check
        ;;
    *)
        echo "usage: replay.sh WORKDIR [fetch|check]" >&2
        exit 2
        ;;
esac
