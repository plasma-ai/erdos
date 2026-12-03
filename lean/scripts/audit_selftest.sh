#!/usr/bin/env bash
set -euo pipefail

# Prove the audit still rejects what it must and admits only what it re-evaluates
# -------------------------------------------------------------------------------
# Usage: scripts/audit_selftest.sh
# Environment: LEAN_NUM_THREADS caps Lake's parallel compiles (default 4).
#
# The audit's value is its refusals: sorried proofs, custom axioms,
# compiler-shaped axioms that do not compile, compiler-shaped axioms
# that evaluate to false, unsafe constants, opaque constants, partial
# defs, constants of the quotient kind, @[implemented_by], @[extern],
# @[csimp], metaprogramming (a notation and a term macro among it), a
# corpus module importing a module from outside the corpus, the
# toolchain and the dependency packages' tracked sources (the audit
# library, and a stray built module), malformed claim triples and a
# stale manifest must all fail it; a native_decide proof must pass it
# with its NOTE line, and the manifest must record a native_decide
# claim's compiler axiom where each row should. This harness re-proves
# each verdict against the live toolchain: for every fixture in
# scripts/selftest/ (one class per file), it copies the fixture to
# Erdos/AuditSelfTestProbe.lean, builds, runs the audit, and requires a
# nonzero exit whose output contains every `-- EXPECT:` fragment of the
# fixture (one per line). A fixture with `-- MODE: check` runs
# `audit --check` instead of the bare audit.
# A fixture with `-- MODE: admit` must instead pass: exit zero with the
# fragments (the audit's NOTE line) in its output. A fixture with
# `-- MODE: print` must pass the same way under `audit --print`, and the
# manifest it prints must hold exactly the compiler records that its
# `-- RECORD: <claim id or top> <declaration>` lines place in each named
# claim row and in the top-level array (`top`): each record from the
# probe module, and each record of a row naming an axiom the row lists
# and appearing in the top-level array. No row or array that the lines
# leave unnamed may hold a record from the probe module, and a print
# fixture without RECORD lines fails. python3 reads that manifest. A
# fixture with `-- MODE: replay` holds a declaration the kernel never
# checked: it must pass the bare audit, and the kernel replay of the
# probe module must then exit nonzero with the fragments in its output.
# The kernel replay must also pass each admit fixture's probe module. A
# fixture with `-- MODE: sources` holds what the audit's source pass must
# refuse before a build, and is never compiled: the harness makes it the
# one corpus source of a scratch project that has this project's pins and
# built dependencies, runs `audit --sources` there, and requires a
# nonzero exit with the fragments. The same scratch project, given
# another toolchain and other package commits, must be refused for its
# pins. A fixture with `-- STRAY: <folder>` imports a module that no
# library owns: before the build, the harness compiles
# scripts/selftest/stray/AuditSelfTestStray.lean into that folder of
# built modules, given relative to lean/. With a module's name after the
# folder, `-- STRAY: <folder> <module>`, it compiles
# scripts/selftest/stray/<module>.lean there instead: a module under a
# package's own name, planted ahead of the package on the search path. A
# built file that already stands at the place is never replaced. A
# fixture with `-- SHADOW: <folder>` is honest itself: after the build,
# the harness plants a copy of every built corpus module, the probe's
# among them, by hard links into that folder of built modules, ahead of
# the project's own on the search path, where the audit must refuse to
# read them. Every module, not the probe's alone: the search path turns
# every corpus module to that folder, and an audit without its check
# before the load would otherwise stop at the first module it could not
# find, before the probe's initializer runs. The source pass must also
# refuse a symbolic link among the sources of the scratch project. A
# final control run on the unmodified corpus must pass. Each failure
# prints the last 40 lines of the failing command's output. The probe,
# its built module, a planted stray module and a planted shadow are
# removed on every exit path: the gate replays every built module, so a
# refused probe left built would fail it. The stamp digest is taken
# before the first fixture and taken again after the control; only a
# complete pass whose two digests match rewrites the stamp, so an input
# edited during the run is never certified. Ignored build state may
# change on any run.
#
# Run on demand after editing Audit/ or bumping the toolchain -- it
# rebuilds and re-imports the corpus once per fixture, so it takes
# minutes, not seconds. The clean gate (scripts/gate.sh --clean) runs
# the archived revision's copy of it.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
LEAN_DIR="$(dirname "$SCRIPT_DIR")"
PROBE="$LEAN_DIR/Erdos/AuditSelfTestProbe.lean"
PROBE_MODULE="Erdos.AuditSelfTestProbe"
STRAY_DIR="$SCRIPT_DIR/selftest/stray"
# The path, less its extension, of a stray module's built files while one is
# planted.
STRAY_BUILT=""
# The folder of a planted shadow, and every file planted in it, while one is
# planted.
SHADOW_ROOT=""
SHADOW_FILES=()

# Lake compiles one module per worker thread of its Lean runtime, sized by
# this variable; at one thread per CPU a full build can take most of a
# machine's memory.
export LEAN_NUM_THREADS="${LEAN_NUM_THREADS:-4}"

# Refuse a thread cap that is not a positive whole number before any
# Lake command.
if ! [[ "$LEAN_NUM_THREADS" =~ ^[1-9][0-9]*$ ]]; then
    echo "Error: LEAN_NUM_THREADS must be a positive whole number, not '$LEAN_NUM_THREADS'." >&2
    exit 2
fi

# Print the first expected fragment (one per line) that the output lacks.
first_missing() {
    local fragment
    while IFS= read -r fragment; do
        if ! grep -qF -- "$fragment" <<<"$2"; then
            printf '%s\n' "$fragment"
            return
        fi
    done <<<"$1"
}

# Read the manifest from a print fixture's audit output (stdin) and check
# the compiler records its `-- RECORD:` lines (the first argument) place,
# and that no unnamed row or array holds one of the probe's; exit nonzero
# with the first misplacement.
RECORD_CHECK="$(
    cat <<'PY'
import json
import sys

records, module = sys.argv[1], sys.argv[2]
text = sys.stdin.read()
try:
    manifest = json.JSONDecoder().raw_decode(text, text.find("\n{") + 1)[0]
    rows = {row["id"]: row for row in manifest["claims"]}
except (ValueError, KeyError, TypeError) as error:
    sys.exit(f"no manifest in the audit output ({error})")
placed = {}
for line in records.splitlines():
    location, declaration = line.split()
    placed.setdefault(location, []).append(declaration)
for location, declarations in placed.items():
    row = rows.get(location)
    if row is None and location != "top":
        sys.exit(f"no claim row {location}")
    found = (manifest if row is None else row)["compiler"]
    names = sorted(record["declaration"] for record in found)
    if names != sorted(declarations):
        sys.exit(f"{location} records {names}, not {sorted(declarations)}")
    for record in found:
        if record["module"] != module:
            sys.exit(f"{location} records a declaration of {record['module']}")
        if row is not None and record["axiom"] not in row["axioms"]:
            sys.exit(f"{location} records {record['axiom']} outside its axioms")
        if row is not None and record not in manifest["compiler"]:
            sys.exit(f"{location} records a record the top-level array lacks")
for location, row in [("top", manifest), *rows.items()]:
    if location not in placed and any(
        record["module"] == module for record in row["compiler"]
    ):
        sys.exit(f"{location} records a probe declaration that no RECORD line places")
PY
)"
check_records() {
    python3 -I -c "$RECORD_CHECK" "$1" "$PROBE_MODULE" <<<"$2"
}

# The digest of the inputs this run tests, compared again after the control.
BEFORE_DIGEST="$("$SCRIPT_DIR/selftest_digest.sh")"

# Never overwrite or unlink a source path that the caller already owns.
if [[ -e "$PROBE" || -L "$PROBE" ]]; then
    echo "Error: refusing to replace existing probe path: $PROBE" >&2
    exit 1
fi

# Refuse a cold cache before creating any temporary source module.
if [[ ! -f "$LEAN_DIR/.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean" &&
    ! -f "$LEAN_DIR/.lake/packages/mathlib/.lake/build/lib/Mathlib.olean" ]]; then
    echo "Error: Mathlib binary cache is missing; run 'lake exe cache get' from lean/." >&2
    echo "Refusing to run 'lake build' because it may build Mathlib from source." >&2
    exit 1
fi

# Remove the probe, every build output of its module, and a planted stray
# module's built files.
remove_probe() {
    rm -f "$PROBE"
    if [[ -d "$LEAN_DIR/.lake/build" ]]; then
        find "$LEAN_DIR/.lake/build" -path "*/${PROBE_MODULE//.//}.*" -type f -delete
    fi
    if [[ -n "$STRAY_BUILT" ]]; then
        rm -f "$STRAY_BUILT.olean" "$STRAY_BUILT.ilean"
        STRAY_BUILT=""
    fi
    if [[ -n "$SHADOW_ROOT" ]]; then
        # the folders the shadow made must go too: left behind, they would
        # turn every corpus module to the package's build folder
        for planted in "${SHADOW_FILES[@]+"${SHADOW_FILES[@]}"}"; do
            rm -f "$planted"
        done
        if [[ -d "$SHADOW_ROOT" ]]; then
            find "$SHADOW_ROOT" -depth -type d -empty -delete
        fi
        SHADOW_ROOT=""
        SHADOW_FILES=()
    fi
}

# A source fixture is never compiled: it holds what the source pass must
# refuse before a build. The pass reads it as the one corpus source of a
# scratch project with this project's pins and built dependencies, so a
# fixture costs one import and not a pass over the corpus.
SOURCES_DIR="$(mktemp -d)"
trap 'remove_probe; rm -rf -- "$SOURCES_DIR"' EXIT
mkdir "$SOURCES_DIR/Erdos"
cp "$LEAN_DIR/lean-toolchain" "$LEAN_DIR/lake-manifest.json" "$SOURCES_DIR/"
ln -s "$LEAN_DIR/.lake" "$SOURCES_DIR/.lake"

# Run the built audit's source pass on the scratch project, in this
# project's Lake environment.
source_pass() {
    # shellcheck disable=SC2016 # the inner shell expands them
    nice -n 15 lake env bash -c 'cd "$1" && exec "$2" --sources' _ \
        "$SOURCES_DIR" "$LEAN_DIR/.lake/build/bin/audit"
}

# Lake and the audit resolve this project from lean/.
cd "$LEAN_DIR"

# The kernel replay runs the toolchain's own checker, named by its path:
# Lake's environment puts package executables ahead of the toolchain's.
CHECKER="$(lean --print-prefix)/bin/leanchecker"
failed=0

# The source fixtures run the audit before any build with a probe, so it is
# built first, alone.
if ! output="$(nice -n 15 lake build audit 2>&1)"; then
    echo "selftest FAIL audit: the audit does not build"
    tail -n 40 <<<"$output"
    exit 1
fi
for fixture in "$SCRIPT_DIR"/selftest/*.lean; do
    # the last fixture's probe, stray module and shadow must not reach this one
    remove_probe
    name="$(basename "$fixture" .lean)"
    expect="$(sed -n 's/^-- EXPECT: //p' "$fixture")"
    mode="$(sed -n 's/^-- MODE: //p' "$fixture" | head -1)"
    records="$(sed -n 's/^-- RECORD: //p' "$fixture")"
    stray="$(sed -n 's/^-- STRAY: //p' "$fixture" | head -1)"
    shadow="$(sed -n 's/^-- SHADOW: //p' "$fixture" | head -1)"
    if [[ -z "$expect" ]] || grep -qx -- '-- EXPECT: *' "$fixture"; then
        echo "selftest FAIL $name: missing EXPECT"
        failed=1
        continue
    fi
    if [[ "$mode" == "print" && -z "$records" ]]; then
        echo "selftest FAIL $name: missing RECORD"
        failed=1
        continue
    fi

    if [[ -n "$stray" ]]; then
        # the folder, then the module's name where it is not the usual one
        read -r stray_folder stray_module <<<"$stray"
        stray_module="${stray_module:-AuditSelfTestStray}"
        # never replace a built file, which the cleanup would then remove
        if [[ -e "$LEAN_DIR/$stray_folder/$stray_module.olean" ||
            -e "$LEAN_DIR/$stray_folder/$stray_module.ilean" ]]; then
            echo "selftest FAIL $name: a built file stands where the stray module would go"
            failed=1
            continue
        fi
        STRAY_BUILT="$LEAN_DIR/$stray_folder/$stray_module"
        if ! output="$(nice -n 15 lake env lean -R "$STRAY_DIR" \
            -o "$STRAY_BUILT.olean" -i "$STRAY_BUILT.ilean" "$STRAY_DIR/$stray_module.lean" 2>&1)"; then
            echo "selftest FAIL $name: stray module does not build"
            tail -n 40 <<<"$output"
            failed=1
            continue
        fi
    fi

    if [[ "$mode" == "sources" ]]; then
        cp "$fixture" "$SOURCES_DIR/Erdos/AuditSelfTestProbe.lean"
        status=0
        output="$(source_pass 2>&1)" || status=$?
        rm -f "$SOURCES_DIR/Erdos/AuditSelfTestProbe.lean"
        missing="$(first_missing "$expect" "$output")"
        if [[ "$status" -eq 0 ]]; then
            echo "selftest FAIL $name: source pass passed on a refused source"
            tail -n 40 <<<"$output"
            failed=1
        elif [[ -n "$missing" ]]; then
            echo "selftest FAIL $name: source pass failed without expected message '$missing'"
            tail -n 40 <<<"$output"
            failed=1
        else
            echo "selftest ok   $name"
        fi
        continue
    fi
    cp "$fixture" "$PROBE"

    if ! output="$(nice -n 15 lake build 2>&1)"; then
        echo "selftest FAIL $name: fixture does not build"
        tail -n 40 <<<"$output"
        failed=1
        continue
    fi

    if [[ -n "$shadow" ]]; then
        SHADOW_ROOT="$LEAN_DIR/$shadow/Erdos"
        while IFS= read -r built; do
            planted="$SHADOW_ROOT/${built#.lake/build/lib/lean/Erdos/}"
            mkdir -p "$(dirname "$planted")"
            ln "$built" "$planted"
            SHADOW_FILES+=("$planted")
        done < <(find .lake/build/lib/lean/Erdos -name '*.olean')
    fi

    status=0
    if [[ "$mode" == "check" ]]; then
        output="$(nice -n 15 lake exe audit --check 2>&1)" || status=$?
    elif [[ "$mode" == "print" ]]; then
        output="$(nice -n 15 lake exe audit --print 2>&1)" || status=$?
    else
        output="$(nice -n 15 lake exe audit 2>&1)" || status=$?
    fi
    missing="$(first_missing "$expect" "$output")"

    if [[ "$mode" == "replay" ]]; then
        if [[ "$status" -ne 0 ]]; then
            echo "selftest FAIL $name: audit refused a fixture meant for the replay"
            tail -n 40 <<<"$output"
            failed=1
            continue
        fi
        output="$(nice -n 15 lake env "$CHECKER" "$PROBE_MODULE" 2>&1)" || status=$?
        missing="$(first_missing "$expect" "$output")"
        if [[ "$status" -eq 0 ]]; then
            echo "selftest FAIL $name: replay passed on an unchecked declaration"
            tail -n 40 <<<"$output"
            failed=1
        elif [[ -n "$missing" ]]; then
            echo "selftest FAIL $name: replay failed without expected message '$missing'"
            tail -n 40 <<<"$output"
            failed=1
        else
            echo "selftest ok   $name"
        fi
    elif [[ "$mode" == "admit" || "$mode" == "print" ]]; then
        if [[ "$status" -ne 0 ]]; then
            echo "selftest FAIL $name: audit refused an admitted corpus"
            tail -n 40 <<<"$output"
            failed=1
        elif [[ -n "$missing" ]]; then
            echo "selftest FAIL $name: audit passed without expected report '$missing'"
            tail -n 40 <<<"$output"
            failed=1
        elif [[ "$mode" == "print" ]] \
            && ! verdict="$(check_records "$records" "$output" 2>&1)"; then
            echo "selftest FAIL $name: record check failed: $verdict"
            failed=1
        elif [[ "$mode" == "admit" ]] \
            && ! output="$(nice -n 15 lake env "$CHECKER" "$PROBE_MODULE" 2>&1)"; then
            echo "selftest FAIL $name: kernel replay refused an admitted corpus"
            tail -n 40 <<<"$output"
            failed=1
        else
            echo "selftest ok   $name"
        fi
    elif [[ "$status" -eq 0 ]]; then
        echo "selftest FAIL $name: audit passed on a violating corpus"
        tail -n 40 <<<"$output"
        failed=1
    elif [[ -n "$missing" ]]; then
        echo "selftest FAIL $name: audit failed without expected message '$missing'"
        tail -n 40 <<<"$output"
        failed=1
    else
        echo "selftest ok   $name"
    fi
done
remove_probe

# The source pass must refuse a symbolic link among the sources: it reads
# sources as files, and a link's target can lie outside what a reviewer reads.
printf 'theorem Erdos.probeLinked : True := trivial\n' >"$SOURCES_DIR/outside.lean"
ln -s "$SOURCES_DIR/outside.lean" "$SOURCES_DIR/Erdos/Linked.lean"
expect="FAIL Erdos/Linked.lean: a symbolic link; the gate reads sources as files and refuses links"
status=0
output="$(source_pass 2>&1)" || status=$?
rm -f "$SOURCES_DIR/Erdos/Linked.lean"
missing="$(first_missing "$expect" "$output")"
if [[ "$status" -eq 0 ]]; then
    echo "selftest FAIL links: source pass passed on a linked source"
    tail -n 40 <<<"$output"
    failed=1
elif [[ -n "$missing" ]]; then
    echo "selftest FAIL links: source pass failed without expected message '$missing'"
    tail -n 40 <<<"$output"
    failed=1
else
    echo "selftest ok   links (a linked source is refused)"
fi

# The source pass must refuse pins other than the ones its list of refused
# forms was read from: here another toolchain and other package commits.
printf 'leanprover/lean4:v0.0.0\n' >"$SOURCES_DIR/lean-toolchain"
sed -E 's/"rev": "[0-9a-f]{40}"/"rev": "0000000000000000000000000000000000000000"/' \
    lake-manifest.json >"$SOURCES_DIR/lake-manifest.json"
expect="lean-toolchain pins leanprover/lean4:v0.0.0
package mathlib: the manifest pins 0000000000000000000000000000000000000000"
status=0
output="$(source_pass 2>&1)" || status=$?
missing="$(first_missing "$expect" "$output")"
if [[ "$status" -eq 0 ]]; then
    echo "selftest FAIL pins: source pass passed on other pins"
    tail -n 40 <<<"$output"
    failed=1
elif [[ -n "$missing" ]]; then
    echo "selftest FAIL pins: source pass failed without expected message '$missing'"
    tail -n 40 <<<"$output"
    failed=1
else
    echo "selftest ok   pins (other pins are refused)"
fi

# The unmodified corpus must pass the source pass, the full build and the
# audit checks.
if output="$(nice -n 15 lake exe audit --sources 2>&1)" \
    && output="$(nice -n 15 lake build 2>&1)" \
    && output="$(nice -n 15 lake exe audit --check 2>&1)"; then
    echo "selftest ok   control (clean corpus passes)"
else
    echo "selftest FAIL control: clean corpus does not pass"
    tail -n 40 <<<"$output"
    failed=1
fi

# An input that changed during the run is not the input the run tested.
AFTER_DIGEST="$("$SCRIPT_DIR/selftest_digest.sh")"
if [[ "$AFTER_DIGEST" != "$BEFORE_DIGEST" ]]; then
    echo "selftest FAIL inputs: the stamp's inputs changed during the run"
    failed=1
fi

if [[ "$failed" -eq 0 ]]; then
    # stamp the pass: the gate checks this digest against the audited
    # surface (Audit/ source, toolchain + mathlib pins, harness,
    # fixtures), so a bump that skips the self-test fails the gate
    # instead of silently disarming a refusal
    printf '%s\n' "$BEFORE_DIGEST" >"$SCRIPT_DIR/selftest.stamp"
    echo "SELFTEST PASS (stamp written)"
else
    echo "SELFTEST FAIL"
fi
exit "$failed"
