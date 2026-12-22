#!/usr/bin/env bash
# Check the corpus comparison statement for Problem 1110 on the source's pinned Lean toolchain.
#
# usage: replay.sh WORKDIR fetch
#        replay.sh WORKDIR check
# Use a fresh work folder outside the repository. Fetch compares the held
# archive with the source and retrieves dependencies. Check runs offline,
# under build.sb on macOS or in a network-disabled VM on Linux. It runs
# Comparator before building the solution separately, then checks every
# dependency of the target in an empty Lean kernel and prints its axioms.
# Linux needs bubblewrap.
# On macOS the outer profile restricts writes and network access but does
# not isolate the checker from the build.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
archive=$here/../assets/erdos_1110_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
# the commit the archive was made from
commit=25c1ef556d896db530e0aec65791ab985abbfff1
targets=(ErdosLewin.densities)
[ $# -ge 1 ] && [ $# -le 2 ] || {
    echo "usage: replay.sh WORKDIR [fetch|check]" >&2
    exit 2
}
mkdir -p "$1"
# the folder's physical path, since the sandbox profile matches paths with their links resolved
work=$(cd "$1" && pwd -P)
phase=${2:-all}
src=$work/src
project=$src
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    mkdir "$src"
    tar -xzf "$archive" -C "$src"

    echo "== compare with the source repository at $commit"
    if git clone --quiet https://github.com/ben-cresswell4-crypto/erdos-1110.git \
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
    (cd "$project" && lake exe cache get)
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
    run python3 -I - "$src" "$archive" "$commit" "${targets[@]}" <<'PYTHON'
import json
import stat
import sys
import tarfile
from pathlib import Path

source, archive, commit, *targets = sys.argv[1:]
src = Path(source)
project = src / "."

# Lake creates its build and dependency tree at the project root.
def entries(folder):
    for path in folder.iterdir():
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            if path == project / ".lake":
                continue
            yield from entries(path)
        elif not stat.S_ISREG(mode):
            raise SystemExit(f"Unexpected source file type: {path}")
        yield path, mode

files = dict(entries(src))
with tarfile.open(archive) as tree:
    if tree.pax_headers.get("comment") != commit:
        raise SystemExit("Archive does not name the pinned commit")
    for item in tree:
        path = src / item.name
        mode = files.pop(path, 0)
        if item.isdir() and stat.S_ISDIR(mode):
            continue
        if not item.isfile() or not stat.S_ISREG(mode):
            raise SystemExit(f"Missing or wrong source file type: {item.name}")
        if (mode ^ item.mode) & stat.S_IXUSR:
            raise SystemExit(f"Executable bit differs from the archive: {item.name}")
        if path.read_bytes() != tree.extractfile(item).read():
            raise SystemExit(f"Source differs from the archive: {item.name}")
if files:
    raise SystemExit(f"Unexpected source path: {next(iter(files))}")

config = json.loads((project / "comparator.json").read_text())
if config["challenge_module"] != "Challenge" or config["solution_module"] != "Solution":
    raise SystemExit("Replay modules differ from comparator.json")
if config["theorem_names"] != targets:
    raise SystemExit("Replay targets differ from comparator.json")
definitions = []
if config.get("definition_names", []) != definitions:
    raise SystemExit("Definitions differ from comparator.json")
if config["permitted_axioms"] != ["propext", "Quot.sound", "Classical.choice"]:
    raise SystemExit("Permitted axioms differ from comparator.json")
if config.get("enable_nanoda") is not True or "external_kernels" in config:
    raise SystemExit("External kernels differ from comparator.json")
PYTHON
    prefix=$(cd "$project" && run lean --print-prefix)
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
    if [ -e "$project/.lake/build/lib/lean/Companion.olean" ]; then
        echo "Companion has already been built. Run fetch in a fresh work folder." >&2
        exit 1
    fi
    validate_inputs
    # Keep the original archive and validate its contents before installing the
    # corpus statement in the scratch copy. The solution files are unchanged.
    comparison=$here/../assets/comparator
    mv "$project/Challenge.lean" "$work/Original.lean"
    mv "$project/comparator.json" "$work/Original.json"
    cp "$comparison/Challenge.lean" "$project/Challenge.lean"
    cp "$comparison/comparator.json" "$project/comparator.json"
    hash_inputs() {
        (cd "$project" && run python3 -I -c '
import hashlib
from pathlib import Path
for name in ["Challenge.lean", "comparator.json", "Companion.lean"]:
    print(hashlib.sha256(Path(name).read_bytes()).hexdigest(), name)
')
    }
    hash_inputs
    targets=(ErdosLewin.full_problem)
    test -x "$prefix/bin/nanoda_bin"
    export PATH="$prefix/bin:$PATH"
    echo "== $(stamp) Comparator with the toolchain's exporter and Lean"
    if [ "$(uname -s)" = Darwin ]; then
        (cd "$project" && run lake comparator --config comparator.json --inadvisably-no-sandbox)
    else
        (cd "$project" && run lake comparator --config comparator.json)
    fi
    for target in "${targets[@]}"; do
        echo "== $(stamp) kernel replay of $target"
        (cd "$project" && run lake env lean --run "$replay" Companion Challenge "$target") \
            | check_replay "$target" || {
            # An interrupted replay also leaves an incomplete record. Keep its exit code.
            codes=("${PIPESTATUS[@]}")
            if [ "${codes[0]}" -ne 0 ]; then exit "${codes[0]}"; fi
            exit "${codes[1]}"
        }
    done
    {
        echo 'import Companion'
        for target in "${targets[@]}"; do echo "#print axioms $target"; done
    } >"$work/PrintAxioms.lean"
    echo "== axioms"
    (cd "$project" && run lake env lean "$work/PrintAxioms.lean")
    hash_inputs
    cmp "$comparison/Challenge.lean" "$project/Challenge.lean"
    cmp "$comparison/comparator.json" "$project/comparator.json"
    mv "$work/Original.lean" "$project/Challenge.lean"
    mv "$work/Original.json" "$project/comparator.json"
    targets=(ErdosLewin.densities)
    validate_inputs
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
