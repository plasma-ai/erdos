#!/usr/bin/env bash
set -euo pipefail

# Check Problem 617 against the standalone corpus statement
# --------------------------------------------------------
#
# usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh work folder outside the repository. Fetch compares the held
# archive with the pinned Lean/ subtree and retrieves dependencies. Check runs offline,
# under build.sb on macOS or in a network-disabled VM on Linux. It runs
# Comparator before building the solution separately, then checks every
# dependency of the target in an empty Lean kernel and prints its axioms.
# Linux needs landrun and a user systemd manager.
# On macOS the outer profile restricts writes and network access but does
# not isolate the checker from the build.

here=$(realpath "$(dirname "${BASH_SOURCE[0]}")")
archive=$here/../assets/erdos_617_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
# the commit the archive was made from
commit=609ef9b72d6d8bcdb7fa8d2207f61ee0ffe61cdf
targets=(Erdos617.erdos_617)
[ $# -ge 1 ] && [ $# -le 2 ] || {
    echo "usage: replay.sh WORKDIR [fetch|check]" >&2
    exit 2
}
mkdir -p "$1"
# the folder's physical path, since the sandbox profile matches paths with their links resolved
work=$(realpath "$1")
phase=${2:-all}
src=$work/src
tools=$work/tools
project=$src/Lean
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    mkdir "$src"
    tar -xzf "$archive" -C "$src"

    echo "== compare with the source repository at $commit"
    if git clone --quiet --no-checkout https://github.com/H0W4RD-dev/erdos-617-proof.git \
        "$work/upstream" && git -C "$work/upstream" cat-file -e "$commit^{commit}"; then
        mkdir "$work/fresh"
        # through a file: macOS tar stops reading at the end-of-archive marker, and the pipe's
        # writer would then die of SIGPIPE under pipefail
        git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit" Lean
        tar -xf "$work/fresh.tar" -C "$work/fresh"
        if git -c core.fileMode=true diff --no-index --quiet -- "$src" "$work/fresh"; then
            echo "the extracted tree matches git archive $commit Lean"
        elif [ "$?" -eq 1 ]; then
            echo "WARNING: the extracted tree differs from git archive $commit Lean" >&2
        else
            echo "WARNING: could not compare the extracted tree with git archive $commit Lean" >&2
        fi
    else
        echo "WARNING: the pinned source is unavailable; the tree was not compared" >&2
    fi

    echo "== $(stamp) toolchain $(cat "$project/lean-toolchain"), Mathlib and its cache"
    # the tree's lakefile.toml is declarative and requires Mathlib alone
    pushd "$project" >/dev/null
    lake exe cache get
    popd >/dev/null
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
        pushd "$tools/$name" >/dev/null
        lake env true
        popd >/dev/null
    done
}

run() { # run the command with its temporary files in WORKDIR, under the build sandbox on macOS
    mkdir -p "$work/tmp"
    if [ "$(uname -s)" = Darwin ]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" env TMPDIR="$work/tmp" "$@"
    else
        env TMPDIR="$work/tmp" "$@"
    fi
}

validate_inputs() {
    run python3 -I "$here/validate.py" "$src" "$archive" "$commit" "$1" "${targets[@]}"
}

# Replay.lean prints skipped declarations and axioms without including them in its verdict.
# Keep the output for the receipt and require one complete record for this target.
check_replay() {
    awk -v target="$1" '
        function record(field, valid) {
            if (++seen[field] != 1 || !valid) {
                print "Invalid or duplicate " field " for " target > "/dev/stderr"
                failed = 1
            }
        }
        # the closure must hold exactly the three standard axioms, each once and in any order
        function standard(line,    list, names, count, i, found) {
            list = line
            if (sub(/^axioms in closure: #\[/, "", list) != 1 || sub(/\]$/, "", list) != 1) return 0
            count = split(list, names, ", ")
            if (count != 3) return 0
            for (i = 1; i <= count; i++) {
                if (names[i] != "propext" && names[i] != "Classical.choice" &&
                    names[i] != "Quot.sound") return 0
                if (++found[names[i]] != 1) return 0
            }
            return 1
        }
        { print }
        /^closure of / {
            record("closure", $3 == target ":" && $4 ~ /^[1-9][0-9]*$/ && $5 == "constants")
        }
        /^unsafe or partial constants/ {
            record("skips", $0 == "unsafe or partial constants in closure (not replayed by Environment.replay): []")
        }
        /^axioms in closure:/ { record("axioms", standard($0)) }
        /^kernel replay into/ {
            record("replay", $0 ~ /^kernel replay into an empty environment: OK in [0-9]+ ms$/)
        }
        /^challenge / {
            record("type", $0 == "challenge " target " type == solution " target " type: true")
        }
        /^statement closure:/ {
            record("statement", $0 ~ /^statement closure: [1-9][0-9]* constants, identical in challenge and solution: true #\[\]$/)
        }
        /^RESULT:/ { record("verdict", $0 == "RESULT: PASS") }
        END {
            if (failed) exit 1
            if (!seen["closure"] || !seen["skips"] || !seen["axioms"] || !seen["replay"] ||
                !seen["type"] || !seen["statement"] || !seen["verdict"]) {
                print "Incomplete replay for " target > "/dev/stderr"
                exit 1
            }
        }'
}

check() {
    if [[ -d "$project/.lake/build" && -n $(find "$project/.lake/build" -type f -print -quit) ]]; then
        echo "The source project has build outputs. Run fetch in a fresh work folder." >&2
        exit 1
    fi
    # The stand-in depends on the outer macOS sandbox.
    case $(uname -s) in
        Darwin)
            landrun=$tools/comparator/scripts/fake-landrun.sh
            wrapper=(env)
            ;;
        Linux)
            landrun=$(command -v landrun) || {
                echo "Comparator requires landrun on Linux." >&2
                exit 1
            }
            command -v systemd-run >/dev/null || {
                echo "Comparator requires systemd-run on Linux." >&2
                exit 1
            }
            # Use the address-family restriction in the pinned Comparator README.
            wrapper=(systemd-run --user --wait --pipe --property=RestrictAddressFamilies=~AF_UNIX
                --working-directory="$project" -- env PATH="$PATH" TMPDIR="$work/tmp")
            ;;
        *)
            echo "The replay supports macOS and Linux." >&2
            exit 1
            ;;
    esac
    # Validate every source file before adding the comparison library in scratch.
    validate_inputs prepare
    validate_inputs compared
    pushd "$project" >/dev/null
    prefix=$(run lean --print-prefix)
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        pushd "$tools/$name" >/dev/null
        run lake build
        popd >/dev/null
    done
    # Make the toolchain's NanoDa available to Comparator.
    nanoda=$prefix/bin/nanoda_bin
    for tool in "$landrun" "$nanoda"; do
        [ -x "$tool" ] || {
            echo "$tool is not there to run" >&2
            exit 1
        }
    done
    echo "== $(stamp) Comparator, with $landrun and $nanoda"
    run "${wrapper[@]}" COMPARATOR_LANDRUN="$landrun" \
        COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
        COMPARATOR_NANODA="$nanoda" \
        lake env "$tools/comparator/.lake/build/bin/comparator" comparator.json
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        run lake env lean --run "$replay" Erdos617 Challenge "$target" \
            | check_replay "$target" || {
            # An interrupted replay also leaves an incomplete record. Keep its exit code.
            codes=("${PIPESTATUS[@]}")
            if [ "${codes[0]}" -ne 0 ]; then exit "${codes[0]}"; fi
            exit "${codes[1]}"
        }
    done
    {
        echo 'import Erdos617'
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    run lake env lean "$work/PrintAxioms.lean"
    popd >/dev/null
    validate_inputs compared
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
