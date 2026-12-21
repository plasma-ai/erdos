#!/usr/bin/env bash
# Rebuild Plasma AI's Problem 361 formalization at its own pinned toolchain, check its 14
# theorems with Comparator, and replay them in the Lean kernel from an empty environment.
#
# usage: replay.sh WORKDIR [fetch|check|nanoda]
#   WORKDIR  a fresh scratch folder outside the repository. Allow at least 50 GiB
#            of free space for the toolchain, caches, build and exports. The check takes hours.
#   fetch    extract the archive, compare it with the pinned source when available
#            and fetch the toolchain, dependencies and Mathlib cache.
#   check    run Lake Comparator with Lean, replay each target, print the axioms,
#            run StatementCheck and export the solution for a final NanoDa check.
#            On Linux, Comparator and NanoDa need bubblewrap. On macOS, build.sb denies
#            network access and restricts writes. It does not isolate the checker
#            from build code. Save the replay records and printed axioms for the receipt.
#   nanoda   retry only NanoDa on the saved export after an interruption.
#   With no phase, fetch and then check.
# needs: bash, awk, tar, gzip, git, Git LFS, Python 3 and elan, and network access for fetch.
set -euo pipefail

here=$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)
archive=$here/../assets/erdos_361_formalization.tar.gz
repo=$(git -C "$here" rev-parse --show-toplevel)
replay=$repo/library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean
# the commit the archive was made from
commit=6c786da6184443faad2d179ae1f33ed7e349e631
targets=(
    Erdos361.gcd_table_approximation
    Erdos361.real_gcd_table_approximation
    Erdos361.limiting_profile
    Erdos361.computed_gcd_table_approximation
    Erdos361.computed_real_gcd_table_approximation
    Erdos361.reciprocal_leading_term
    Erdos361.strict_reciprocal_leading_term
    Erdos361.leading_term
    Erdos361.maximumSizeReal_no_limit
    Erdos361.maximumSizeReal_eq_of_one_le
    Erdos361.eventual_exact
    Erdos361.square_root_bound
    Erdos361.reciprocal_exact
    Erdos361.all_targets
)
[ $# -ge 1 ] && [ $# -le 2 ] || {
    echo "usage: replay.sh WORKDIR [fetch|check|nanoda]" >&2
    exit 2
}
mkdir -p "$1"
work=$(cd "$1" && pwd -P)
phase=${2:-all}
src=$work/erdos-361
stamp() { date -u +%Y-%m-%dT%H:%M:%SZ; }

fetch() {
    echo "== $(stamp) extract"
    mkdir "$src"
    tar -xzf "$archive" -C "$src"

    echo "== compare with the source repository at $commit"
    if git clone --quiet https://github.com/plasma-ai/erdos-361.git "$work/upstream" \
        && git -C "$work/upstream" cat-file -e "$commit^{commit}"; then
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

    echo "== $(stamp) toolchain $(cat "$src/lean-toolchain"), Mathlib and its cache"
    (cd "$src" && lake exe cache get)
}

run() { # run the command, under the build sandbox on macOS
    if [ "$(uname -s)" = Darwin ]; then
        sandbox-exec -f "$here/build.sb" -D WORK="$work" -D HOME="$HOME" "$@"
    else
        "$@"
    fi
}

validate_inputs() {
    run python3 - "$src" "$archive" "$commit" "${targets[@]}" <<'PYTHON'
import json
import stat
import sys
import tarfile
from pathlib import Path

source, archive, commit, *targets = sys.argv[1:]
src = Path(source)

# Lake creates its build and dependency tree at the project root.
def entries(folder):
    for path in folder.iterdir():
        mode = path.lstat().st_mode
        if stat.S_ISDIR(mode):
            if path == src / ".lake":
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

config = json.loads((src / "comparator.json").read_text())
if config["challenge_module"] != "Challenge" or config["solution_module"] != "Solution":
    raise SystemExit("Replay modules differ from comparator.json")
if config["theorem_names"] != targets:
    raise SystemExit("Replay targets differ from comparator.json")
if config["permitted_axioms"] != ["propext", "Quot.sound", "Classical.choice"]:
    raise SystemExit("Permitted axioms differ from comparator.json")
PYTHON
    prefix=$(cd "$src" && run lean --print-prefix)
}

nanoda() {
    # Only retry a complete export from check with the same archive and checker.
    run python3 - "$work" "$archive" "$prefix/bin/nanoda_bin" "$phase" <<'PYTHON'
import hashlib
import json
import sys
from pathlib import Path

folder, archive, kernel, phase = sys.argv[1:]
work = Path(folder)
solution = work / "Solution.ndjson"
record = work / "nanoda-inputs.json"

def digest(path):
    result = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            result.update(block)
    return result.hexdigest()

if not solution.is_file() or not solution.stat().st_size:
    raise SystemExit("No complete solution export. Start the full run in a fresh work folder.")
inputs = {p.name: digest(p) for p in (Path(archive), solution, Path(kernel))}
if phase == "nanoda":
    if not record.is_file() or json.loads(record.read_text()) != inputs:
        raise SystemExit("Missing or changed NanoDa inputs. Start the full run in a fresh work folder.")
else:
    record.write_text(json.dumps(inputs) + "\n")

config = json.loads((work / "erdos-361/comparator.json").read_text())
settings = dict(use_stdin=False, export_file_path=str(solution),
                permitted_axioms=config["permitted_axioms"], unpermitted_axiom_hard_error=True,
                num_threads=1, nat_extension=True, string_extension=True, print_success_message=True)
(work / "nanoda.json").write_text(json.dumps(settings) + "\n")
PYTHON
    echo "== $(stamp) NanoDa on the saved solution export"
    (
        # A single NanoDa worker uses the main thread's stack.
        ulimit -S -s 32768
        if [ "$(uname -s)" = Darwin ]; then
            run "$prefix/bin/nanoda_bin" "$work/nanoda.json"
        else
            "${COMPARATOR_BWRAP:-bwrap}" --unshare-net --ro-bind / / --dev /dev --proc /proc \
                "$prefix/bin/nanoda_bin" "$work/nanoda.json"
        fi
    )
    echo "== $(stamp) NanoDa passed"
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
    if [ -e "$work/nanoda-inputs.json" ]; then
        echo "Use the nanoda phase for a retry, or run fetch in a fresh work folder." >&2
        exit 1
    fi
    if [ -e "$src/.lake/build/lib/lean/Solution.olean" ]; then
        echo "Solution has already been built. Run fetch in a fresh work folder." >&2
        exit 1
    fi
    validate_inputs
    echo "== $(stamp) Comparator with the toolchain's exporter and Lean"
    if [ "$(uname -s)" = Darwin ]; then
        (cd "$src" && run lake comparator --config comparator.json --inadvisably-no-sandbox)
    else
        (cd "$src" && run lake comparator --config comparator.json)
    fi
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
    (cd "$src" && run lake env lean scripts/StatementCheck.lean)

    # Comparator discards its temporary export. Repeat Lake 4.36's compareIt export
    # list (builtinTargets, theorems, permitted axioms and primitiveTargets).
    echo "== $(stamp) export Solution for NanoDa"
    (
        cd "$src"
        export LEAN_ABORT_ON_PANIC=1
        run lake env "$prefix/bin/leanexport" Solution -- \
            Quot Quot.mk Quot.lift Quot.ind "${targets[@]}" propext Quot.sound Classical.choice \
            Nat.add Nat.sub Nat.mul Nat.pow Nat.gcd Nat.div Nat.mod Nat.beq Nat.ble Nat.land \
            Nat.lor Nat.xor Nat.shiftLeft Nat.shiftRight String.ofList Char.ofNat List eagerReduce \
            Nat String String.mk Char optParam autoParam semiOutParam outParam
    ) >"$work/Solution.ndjson.part"
    mv "$work/Solution.ndjson.part" "$work/Solution.ndjson"
    nanoda
    echo "== $(stamp) done"
}

case $phase in
    fetch) fetch ;;
    check) check ;;
    nanoda)
        validate_inputs
        nanoda
        ;;
    all)
        fetch
        check
        ;;
    *)
        echo "usage: replay.sh WORKDIR [fetch|check|nanoda]" >&2
        exit 2
        ;;
esac
