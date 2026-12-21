#!/usr/bin/env bash
# Rebuild Plasma AI's Problem 1160 formalization at its own pinned toolchain, check its 41
# theorems with Comparator, and replay them in the Lean kernel from an empty environment: the
# procedure that a receipt in ../verify/ records.
#
# usage: replay.sh WORKDIR [fetch|check]
#   WORKDIR  a new or empty folder outside the repository. It receives the tree and its build,
#            Comparator and lean4export, and a clone of the source repository for the comparison:
#            several GB beside the Mathlib cache, which lake keeps in its own cache folder. The
#            tree holds about 1,216,000 lines of Lean, so allow hours for the check phase.
#   fetch    the steps that need the network. Extract ../assets/erdos_1160_formalization.tar.gz
#            into a fresh folder; compare it with a fresh `git archive` of the pinned commit,
#            reporting and never refusing a difference; fetch the toolchain, Mathlib and its cache;
#            fetch Comparator and lean4export at the toolchain's tag, with their dependencies.
#   check    the offline steps, under sandbox-exec with ./build.sb on macOS: no network, and writes
#            only to WORKDIR, the temporary folders and lake's and elan's caches. Build Comparator
#            and lean4export; run Comparator with the tree's comparator.json before anything else
#            builds Solution, as Comparator requires; run the Conjectures.io card's Replay.lean on
#            each theorem; print their axioms; run the tree's own scripts/StatementCheck.lean.
#            On Linux, Comparator requires landrun. On macOS, its scripts/fake-landrun.sh
#            stands in, and the run relies on build.sb.
#   With neither, fetch and then check.
# needs: bash, awk, tar, gzip, git and elan, and network access for fetch.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
assets=$here/../assets
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
# the commit the archive was made from
commit=9227238a3b0f33dab835ff61abf13090d9863b58
targets=(
    Erdos1160.erdos_1160_two_mul
    Erdos1160.erdos_1160_two_pow_lt
    Erdos1160.erdos_1160_higman
    Erdos1160.erdos_1160_of_le_two
    Erdos1160.erdos_1160_of_le_four
    Erdos1160.erdos_1160_of_le_five
    Erdos1160.erdos_1160_of_le_six
    Erdos1160.erdos_1160_of_le_seven
    Erdos1160.erdos_1160_of_le_eight
    Erdos1160.erdos_1160_of_le_nine
    Erdos1160.erdos_1160_of_le_eleven
    Erdos1160.erdos_1160_of_le_twelve
    Erdos1160.erdos_1160_of_le_thirteen
    Erdos1160.erdos_1160_of_le_fourteen
    Erdos1160.erdos_1160_of_not_eight_or_twelve_dvd
    Erdos1160.erdos_1160_of_primeFactorsList_length_le_five
    Erdos1160.erdos_1160_two_pow_mul_prime
    Erdos1160.erdos_1160_fifteen_strict
    Erdos1160.erdos_1160_nonsimple_fifteen
    Erdos1160.erdos_1160_of_le_fifteen
    Erdos1160.erdos_1160_of_not_dvd
    Erdos1160.erdos_1160_solvable
    Erdos1160.erdos_1160_of_two_prime_divisors
    Erdos1160.erdos_1160_of_bounded_odd_part
    Erdos1160.cumulative_solvable_and_bounded_odd_part
    Erdos1160.erdos_1160_of_coprime
    Erdos1160.erdos_1160_odd_normal_subgroup
    Erdos1160.erdos_1160_of_unique_odd_sylow
    Erdos1160.erdos_1160_of_odd_prime_power
    Erdos1160.erdos_1160_of_simple_census
    Erdos1160.erdos_1160_tail_of_simple_census
    Erdos1160.cumulative_tail_of_simple_census
    Erdos1160.cumulative_seven
    Erdos1160.cumulative_eight
    Erdos1160.cumulative_nine_lt
    Erdos1160.cumulative_ten_lt
    Erdos1160.cumulative_eleven_lt
    Erdos1160.cumulative_twelve_lt
    Erdos1160.cumulative_thirteen_lt
    Erdos1160.cumulative_fourteen_lt
    Erdos1160.cumulative_fifteen_lt
)
[ $# -ge 1 ] && [ $# -le 2 ] || {
    echo "usage: replay.sh WORKDIR [fetch|check]" >&2
    exit 2
}
phase=${2:-all}
case $phase in
    all | fetch) mkdir -p -- "$1" ;;
    check) ;;
    *)
        echo "usage: replay.sh WORKDIR [fetch|check]" >&2
        exit 2
        ;;
esac
work=$(cd -- "$1" && pwd -P)
case "$work/" in
    "$repo/"*)
        echo "Choose a work folder outside the repository." >&2
        exit 1
        ;;
esac
src=$work/erdos-1160
tools=$work/tools
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    # Include hidden files when checking that the work folder is empty.
    shopt -s nullglob dotglob
    entries=("$work"/*)
    if [ "${#entries[@]}" -ne 0 ]; then
        echo "Fetch needs a new or empty work folder." >&2
        exit 1
    fi
    echo "== $(stamp) extract"
    mkdir "$src"
    tar -xzf "$assets/erdos_1160_formalization.tar.gz" -C "$src"

    echo "== compare with the source repository at $commit"
    if git clone --quiet https://github.com/plasma-ai/erdos-1160.git "$work/upstream"; then
        mkdir "$work/fresh"
        # through a file: macOS tar stops reading at the end-of-archive marker, and the pipe's
        # writer would then die of SIGPIPE under pipefail
        git -C "$work/upstream" archive -o "$work/fresh.tar" "$commit"
        tar -xf "$work/fresh.tar" -C "$work/fresh"
        # Compare the executable bits Git tracks as well as the file contents.
        if git -c core.fileMode=true diff --no-index --quiet -- "$src" "$work/fresh"; then
            echo "the extracted tree matches git archive $commit"
        elif [ "$?" -eq 1 ]; then
            echo "WARNING: the extracted tree differs from git archive $commit" >&2
        else
            echo "WARNING: could not compare the extracted tree with git archive $commit" >&2
        fi
    else
        echo "WARNING: the source repository is unreachable; the tree was not compared" >&2
    fi

    toolchain=$(cat "$src/lean-toolchain")
    echo "== $(stamp) toolchain $toolchain, Mathlib and its cache"
    (cd "$src" && lake exe cache get)

    # Comparator and lean4export at the tag that matches the toolchain
    tag=${toolchain#*:}
    echo "== $(stamp) Comparator and lean4export at $tag"
    mkdir "$tools"
    for name in comparator lean4export; do
        git clone --quiet --depth 1 --branch "$tag" "https://github.com/leanprover/$name.git" "$tools/$name"
        revision=$(git -C "$tools/$name" rev-parse HEAD)
        echo "$name $revision"
        # loading the workspace fetches its dependencies at their manifest revisions
        (cd "$tools/$name" && lake env true)
    done
    printf '%s\n' "$commit" >"$work/fetched-commit"
}

run() { # run the command, under the build sandbox on macOS
    if [ "$(uname -s)" = Darwin ]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" -D HOME="$HOME" "$@"
    else
        "$@"
    fi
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
        { print }
        /^closure of / {
            record("closure", $3 == target ":" && $4 ~ /^[1-9][0-9]*$/ && $5 == "constants")
        }
        /^unsafe or partial constants/ {
            record("skips", $0 == "unsafe or partial constants in closure (not replayed by Environment.replay): []")
        }
        /^axioms in closure:/ {
            record("axioms", $0 == "axioms in closure: #[propext, Classical.choice, Quot.sound]")
        }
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
    if [ ! -f "$work/fetched-commit" ] || [ "$(cat "$work/fetched-commit")" != "$commit" ]; then
        echo "Run fetch for this revision in a fresh work folder first." >&2
        exit 1
    fi
    if [ -e "$src/.lake/build/lib/lean/Solution.olean" ]; then
        echo "Solution has already been built. Run fetch in a fresh work folder." >&2
        exit 1
    fi
    case $(uname -s) in
        Linux)
            landrun=$(command -v landrun) || {
                echo "Comparator requires landrun on Linux." >&2
                exit 1
            }
            ;;
        Darwin) landrun=$tools/comparator/scripts/fake-landrun.sh ;;
        *)
            echo "The check phase supports Linux and macOS." >&2
            exit 1
            ;;
    esac
    echo "== $(stamp) build Comparator and lean4export"
    for name in comparator lean4export; do
        (cd "$tools/$name" && run lake build)
    done
    echo "== $(stamp) Comparator, with $landrun"
    (cd "$src" && run env COMPARATOR_LANDRUN="$landrun" \
        COMPARATOR_LEAN4EXPORT="$tools/lean4export/.lake/build/bin/lean4export" \
        lake env "$tools/comparator/.lake/build/bin/comparator" comparator.json)
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        (cd "$src" && run lake env lean --run "$replay" Solution Challenge "$target") \
            | check_replay "$target" || {
            # An interrupted replay also leaves an incomplete record. Keep its exit code.
            codes=("${PIPESTATUS[@]}")
            if [ "${codes[0]}" -ne 0 ]; then exit "${codes[0]}"; fi
            exit "${codes[1]}"
        }
    done
    {
        echo 'import Solution'
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    (cd "$src" && run lake env lean "$work/PrintAxioms.lean")
    echo "== $(stamp) the tree's own statement check"
    # it imports modules outside Solution's closure as well, which lake builds first
    (cd "$src" && run lake build OddOrder Erdos1160 && run lake env lean scripts/StatementCheck.lean)
    echo "== $(stamp) done"
}

case $phase in
    fetch) fetch ;;
    check) check ;;
    all)
        fetch
        check
        ;;
esac
