#!/usr/bin/env bash
set -euo pipefail

# Validate the Lean corpus and audit stamp
# ----------------------------------------
# Usage: scripts/gate.sh [--clean [rev]]
# Environment: LEAN_NUM_THREADS caps Lake's parallel compiles and the kernel
# replay's parallel modules (default 4).
#
# No arguments validate the working tree. Clean mode archives a committed
# revision (HEAD by default), fetches its binary cache, and hands that
# independent checkout to the revision's own launcher and then to its own
# self-test harness, which reruns the refusal suite there.

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
LEAN_DIR="$(dirname "$SCRIPT_DIR")"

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

# The names the gate admits at the top of lean/. Anything else there, a
# second lakefile, a folder of built files spelled in any way a disk may fold
# into .lake, or a folder of sources outside Erdos/ and Audit/, could change
# what the build reads without passing the rules below.
ADMITTED_NAMES=(.gitignore Audit Erdos Manifest.json README.md lake-manifest.json
    lakefile.toml lean-toolchain scripts)

# Refuse a symbolic link anywhere in the Lean project at $1 outside its build
# folder, naming the first one found. The gate reads sources as files: a
# link's target can lie outside what a reviewer reads, and Lake and the audit
# follow one. The build folder is pruned: it may be a link itself, and package
# checkouts inside it may hold links.
refuse_links() {
    local link
    link="$(cd "$1" && find . -path ./.lake -prune -o -type l -print -quit)"
    if [[ -n "$link" ]]; then
        echo "Error: lean/ holds a symbolic link (${link#./}); the gate reads sources as files and refuses links." >&2
        exit 1
    fi
}

# Refuse a path whose first component is not one of ADMITTED_NAMES, compared
# byte for byte. The paths, relative to lean/ and each ended by a NUL, come on
# standard input.
refuse_unlisted_names() {
    local LC_ALL=C path name admitted
    while IFS= read -r -d '' path; do
        name="${path%%/*}"
        for admitted in "${ADMITTED_NAMES[@]}"; do
            if [[ "$name" == "$admitted" ]]; then
                continue 2
            fi
        done
        echo "Error: lean/$name is not one of the names the gate admits at the top of lean/." >&2
        exit 1
    done
}

# T1. Refuse a tracked path made of any byte outside A-Z a-z 0-9 . _ / -, and
# two tracked paths equal ignoring ASCII case, which a disk that folds case
# writes as one file: the text compiled would then not be the text a reader
# sees at one of the two paths. The paths, relative to lean/ and each ended by
# a NUL, come on standard input.
refuse_unsafe_paths() {
    local -x LC_ALL=C
    local path clash
    local -a paths=()
    while IFS= read -r -d '' path; do
        if [[ "$path" =~ [^A-Za-z0-9._/-] ]]; then
            echo "Error: lean/$path has a byte outside A-Z a-z 0-9 . _ / - in its name." >&2
            exit 1
        fi
        paths+=("$path")
    done
    if [[ "${#paths[@]}" -eq 0 ]]; then
        return 0
    fi
    # every path is safe bytes by now, so one path per line is exact; ignoring
    # ASCII case maps A-Z to a-z and nothing else. The last step reads all its
    # input, so that no step before it dies of a closed pipe.
    clash="$(printf '%s\n' "${paths[@]}" \
        | awk '{ print tolower($0) "\t" $0 }' | sort \
        | awk -F '\t' 'NR > 1 && $1 == last && clash == "" { clash = previous "\t" $2 }
            { last = $1; previous = $2 }
            END { if (clash != "") print clash }')"
    if [[ -n "$clash" ]]; then
        echo "Error: lean/${clash%%$'\t'*} and lean/${clash#*$'\t'} differ only in case." >&2
        exit 1
    fi
}

# T2. Refuse a clean copy at $1 that is not, byte for byte, the committed
# text: git's archive applies attributes (export-subst, export-ignore and
# conversions), so the copy can differ from the blobs it was made from. The
# entries of `git ls-tree -r -z` for lean/ at the revision come on standard
# input; each must be a regular file whose unpacked bytes hash, without
# filters, to its blob id, and the copy must hold no other file.
refuse_unlike_copy() {
    local project="$1" entry meta path mode oid hash index=0 files
    local -a paths=() oids=() hashes=()
    while IFS= read -r -d '' entry; do
        meta="${entry%%$'\t'*}"
        path="${entry#*$'\t'}"
        read -r mode _ oid <<<"$meta"
        if [[ "$mode" != 100644 && "$mode" != 100755 ]]; then
            echo "Error: lean/$path is tracked as something other than a regular file." >&2
            exit 1
        fi
        # a missing file counts as not the committed text
        if [[ ! -f "$project/$path" || -L "$project/$path" ]]; then
            echo "Error: lean/$path in the clean copy is not the committed text." >&2
            exit 1
        fi
        paths+=("$path")
        oids+=("$oid")
    done
    if [[ "${#paths[@]}" -gt 0 ]]; then
        # one process hashes every file, its paths safe bytes by T1
        while IFS= read -r hash; do
            hashes+=("$hash")
        done < <(for path in "${paths[@]}"; do
            printf '%s/%s\n' "$project" "$path"
        done | git hash-object --no-filters --stdin-paths)
        for path in "${paths[@]}"; do
            if [[ "${hashes[$index]:-}" != "${oids[$index]}" ]]; then
                echo "Error: lean/$path in the clean copy is not the committed text." >&2
                exit 1
            fi
            index=$((index + 1))
        done
    fi
    files="$(find "$project" -type f | wc -l | tr -d ' ')"
    if [[ "$files" -ne "${#paths[@]}" ]]; then
        echo "Error: the clean copy of lean/ holds $files files where the revision tracks ${#paths[@]}." >&2
        exit 1
    fi
}

# T3. In a checkout, judge each tracked file by its content, never by git's
# record of its size and time. First, before any hash, every entry of the
# index must be a regular file, mode 100644 or 100755: with core.symlinks
# false Git writes a tracked link to disk as a plain file, which the link rule
# above does not see, and a gitlink leaves no file to judge. Then, with B the
# entry's blob id in the index, R the file hashed without filters and F the
# file hashed under its path's filters:
#   1. R = B: the tracked text.
#   2. R != B and F = B: refused; git reports the file unmodified while the
#      build would compile other text (an `ident` expansion, a conversion of
#      line ends).
#   3. R != B, F != B and F != R: refused; the bytes are neither the blob nor
#      what git would store for them, so an attribute or a setting converts
#      them. An edit not yet staged on a path with a converting attribute is
#      refused here, knowingly.
#   4. R != B and F = R: an edit not yet staged, since the bytes are what git
#      would store; counted in EDITED.
#   5. No file at the path: counted in EDITED as an edit.
# Every untracked file outside the build folder, ignored ones included, is
# counted in UNTRACKED, for the last line.
judge_tracked_text() {
    local entry meta path mode oid index=0 raw here
    local -a paths=() oids=() absolute=() filtered=() unfiltered=()
    EDITED=0
    while IFS= read -r -d '' entry; do
        meta="${entry%%$'\t'*}"
        path="${entry#*$'\t'}"
        read -r mode oid _ <<<"$meta"
        if [[ "$mode" != 100644 && "$mode" != 100755 ]]; then
            echo "Error: lean/$path is tracked as something other than a regular file." >&2
            exit 1
        fi
        if [[ -f "$path" ]]; then
            paths+=("$path")
            oids+=("$oid")
        else
            EDITED=$((EDITED + 1))
        fi
    done < <(git ls-files -s -z)
    if [[ "${#paths[@]}" -gt 0 ]]; then
        # one process for each hash over all the paths, safe bytes by T1; git
        # reads these paths from the repository's top, so they go absolute,
        # and physical so that git finds each one's attributes
        here="$(pwd -P)"
        for path in "${paths[@]}"; do
            absolute+=("$here/$path")
        done
        while IFS= read -r oid; do
            filtered+=("$oid")
        done < <(printf '%s\n' "${absolute[@]}" | git hash-object --stdin-paths)
        while IFS= read -r oid; do
            unfiltered+=("$oid")
        done < <(printf '%s\n' "${absolute[@]}" | git hash-object --no-filters --stdin-paths)
        for path in "${paths[@]}"; do
            raw="${unfiltered[$index]:-}"
            if [[ "$raw" != "${oids[$index]}" ]]; then
                if [[ "${filtered[$index]:-}" == "${oids[$index]}" ]]; then
                    echo "Error: lean/$path is not the text git tracks, though git reports it unmodified." >&2
                    exit 1
                elif [[ "${filtered[$index]:-}" != "$raw" ]]; then
                    echo "Error: lean/$path is neither the text git tracks nor what git would store for it; an attribute or a setting converts it." >&2
                    exit 1
                fi
                EDITED=$((EDITED + 1))
            fi
            index=$((index + 1))
        done
    fi
    UNTRACKED="$(git ls-files -z --others -- . ':(exclude).lake' | tr -cd '\0' | wc -c | tr -d ' ')"
}

# Scratch files of the checks below, a clean copy among them, removed when the
# launcher ends.
GATE_TEMP_DIR="$(mktemp -d)"
trap 'rm -rf -- "$GATE_TEMP_DIR"' EXIT

# The tree the verdict's line names, when there is one.
TREE=''
if [[ "$#" -gt 0 ]]; then
    if [[ "$1" != "--clean" || "$#" -gt 2 || "${2:-HEAD}" == -* ]]; then
        echo "Usage: scripts/gate.sh [--clean [rev]]" >&2
        exit 2
    fi
    REV="$(git -C "$LEAN_DIR" rev-parse --verify --end-of-options "${2:-HEAD}^{commit}")"
    # The names at the top of lean/ at the revision, and every path under it,
    # come from Git's own listing, read before the archive is written or
    # unpacked: the unpacked folder lies on the machine's disk, which may fold
    # two names into one and hide one.
    git -C "$LEAN_DIR" ls-tree -z --name-only "$REV" >"$GATE_TEMP_DIR/names"
    git -C "$LEAN_DIR" ls-tree -r -z --name-only "$REV" >"$GATE_TEMP_DIR/paths"
    git -C "$LEAN_DIR" ls-tree -r -z "$REV" >"$GATE_TEMP_DIR/entries"
    # The build and the kernel replay take as given the built file of every
    # module outside the corpus, and Lake keeps those under .lake; Lake prefers
    # lakefile.lean to the lakefile.toml the stamp binds. The list of admitted
    # names closes both; these two rules come first for their nearer messages.
    # .lake is matched in any ASCII case, as a disk that ignores case would.
    while IFS= read -r -d '' name; do
        if [[ "$(printf '%s' "$name" | LC_ALL=C tr '[:upper:]' '[:lower:]')" == ".lake" ]]; then
            echo "Error: the revision tracks files under lean/.lake; built files are never committed." >&2
            exit 1
        fi
        if [[ "$name" == "lakefile.lean" ]]; then
            echo "Error: lean/lakefile.lean is refused; lakefile.toml configures the project." >&2
            exit 1
        fi
    done <"$GATE_TEMP_DIR/names"
    refuse_unlisted_names <"$GATE_TEMP_DIR/names"
    refuse_unsafe_paths <"$GATE_TEMP_DIR/paths"
    # The tree the verdict's line names: the revision's own lean/.
    PREFIX="$(git -C "$LEAN_DIR" rev-parse --show-prefix)"
    TREE="$(git -C "$LEAN_DIR" rev-parse --verify --end-of-options "$REV:${PREFIX%/}")"
    # Archive from lean/ so the extracted project has no extra path prefix.
    # Write the archive first: tar may stop at its end marker before Git has
    # written the padding, giving Git SIGPIPE under pipefail on macOS.
    git -C "$LEAN_DIR" archive --format=tar --output="$GATE_TEMP_DIR/project.tar" "$REV"
    mkdir "$GATE_TEMP_DIR/project"
    tar -xf "$GATE_TEMP_DIR/project.tar" -C "$GATE_TEMP_DIR/project"
    LEAN_DIR="$GATE_TEMP_DIR/project"
fi

# Lake resolves this project and its generated manifest from lean/.
cd "$LEAN_DIR"

# Lake prefers lakefile.lean when both lakefiles exist, and the self-test stamp
# binds lakefile.toml alone.
if [[ -e lakefile.lean ]]; then
    echo "Error: lean/lakefile.lean is refused; lakefile.toml configures the project." >&2
    exit 1
fi
# Nothing under lean/ is a repository of its own. A `.git` entry there, a
# folder or a file that names one, has Git answer for another repository or
# for none: the launcher would take a checkout for no checkout, or not see the
# files below the entry, and judge nothing that is tracked. The match ignores
# case, as a disk that does would.
REPOSITORY="$(find . -path ./.lake -prune -o -iname .git -print -quit)"
if [[ -n "$REPOSITORY" ]]; then
    echo "Error: lean/ holds a .git entry (${REPOSITORY#./}); nothing under lean/ is a repository of its own." >&2
    exit 1
fi
# The tracked files are judged in a checkout. A clean copy is judged from its
# revision's listing, and outside a checkout nothing is tracked.
CHECKOUT=no
if [[ "$#" -eq 0 && "$(git rev-parse --is-inside-work-tree 2>/dev/null)" == true ]]; then
    CHECKOUT=yes
fi
# In a checkout, no file under Lake's folder may be tracked: the build and the
# kernel replay take as given the built file of every module outside the
# corpus, and Lake keeps those under .lake. The match ignores ASCII case: on a
# disk that does, a tracked .LAKE is written into .lake.
if [[ "$CHECKOUT" == yes && -n "$(git ls-files -- ':(icase).lake')" ]]; then
    echo "Error: files under lean/.lake are tracked; built files are never committed." >&2
    exit 1
fi
# No symbolic link in the project outside its build folder, before the source
# pass reads a source and before anything is fetched or built.
refuse_links .
# What the verdict's line says of a checkout: the tracked files edited and not
# yet staged, and the files git does not track, ignored ones included, both
# under lean/ outside the build folder. With both at zero the line names the
# tree it judged: the id of lean/ in the index this launcher was given, which
# can hold staged work no commit has.
EDITED=0
UNTRACKED=0
if [[ "$#" -gt 0 ]]; then
    # T2 on the unpacked copy, before anything is fetched.
    refuse_unlike_copy "$LEAN_DIR" <"$GATE_TEMP_DIR/entries"
elif [[ "$CHECKOUT" == yes ]]; then
    # One listing of the tracked paths serves D2, T1 and the count below.
    git ls-files -z >"$GATE_TEMP_DIR/paths"
    # The first component of every tracked path is one of the admitted names
    # (D2). This closes the kind that the rules on lakefile.lean and .lake
    # above guard, a disk's folding of names other than ASCII case included;
    # they come first for their nearer messages.
    refuse_unlisted_names <"$GATE_TEMP_DIR/paths"
    # An index with unmerged entries names no tree, and lists a path once for
    # each stage, which T1 would read as two.
    if [[ -n "$(git ls-files -u -- .)" ]]; then
        echo "Error: the index has unmerged entries under lean/; the gate names the tree it judges and cannot." >&2
        exit 1
    fi
    # T1, then T3.
    refuse_unsafe_paths <"$GATE_TEMP_DIR/paths"
    judge_tracked_text
    if [[ "$EDITED" -eq 0 && "$UNTRACKED" -eq 0 ]]; then
        PREFIX="$(git rev-parse --show-prefix)"
        TREE="$(git write-tree ${PREFIX:+--prefix="$PREFIX"})"
        # A file added with intent to add is in the index and not in its tree:
        # the tree must hold every file the index lists.
        LISTED="$(tr -cd '\000' <"$GATE_TEMP_DIR/paths" | wc -c | tr -d ' ')"
        HELD="$(git ls-tree -r --full-tree --name-only "$TREE" | wc -l | tr -d ' ')"
        if [[ "$HELD" != "$LISTED" ]]; then
            echo "Error: the tree of lean/ holds $HELD files where the index lists $LISTED; the gate names the tree it judges and cannot." >&2
            exit 1
        fi
    fi
fi

# Three files decide what Lake and the toolchain do before any check of the
# audit can run: Lake reads the manifest, and runs the configuration of every
# package it names, when it loads the project for its first command. So each
# is admitted here, before the first call of Lake or of the toolchain, and in
# clean mode before the cache is fetched, which is itself a call of Lake. A
# change to any of the three is a change to this launcher.
#
# L2. The toolchain file is exactly the admitted name and one line break. The
# file is read by elan, and what elan makes of a second line or of other white
# space is not this launcher's to guess; a toolchain from another origin
# brings other binaries.
ADMITTED_TOOLCHAIN='leanprover/lean4:v4.34.1'
if ! printf '%s\n' "$ADMITTED_TOOLCHAIN" | cmp -s - lean-toolchain; then
    echo "Error: lean/lean-toolchain is not the toolchain the gate admits ($ADMITTED_TOOLCHAIN)." >&2
    exit 1
fi
# A caller's ELAN_TOOLCHAIN outranks the toolchain file, so it is held to the
# same name, set and empty included. Inside `lake env` elan sets it to the name
# it resolved.
if [[ -n "${ELAN_TOOLCHAIN+set}" && "$ELAN_TOOLCHAIN" != "$ADMITTED_TOOLCHAIN" ]]; then
    echo "Error: ELAN_TOOLCHAIN is set to '$ELAN_TOOLCHAIN', not the toolchain the gate admits ($ADMITTED_TOOLCHAIN)." >&2
    exit 1
fi
# L1. The lakefile, its comments and blank lines aside, is exactly the text
# below, with any commit for Mathlib: the manifest's digest fixes the commit
# Lake builds from. Anything else in it changes what the build does or where
# its files go: an option for the compiler, however its key is spelled, a
# build folder, another library, another requirement. It is refused until this
# text changes with it.
ADMITTED_LAKEFILE='name = "Erdos"
defaultTargets = ["Erdos", "audit"]
[leanOptions]
autoImplicit = false
[[require]]
name = "mathlib"
git = "https://github.com/leanprover-community/mathlib4"
rev = "<commit>"
[[lean_lib]]
name = "Erdos"
globs = ["Erdos.+"]
[[lean_lib]]
name = "ErdosAudit"
globs = ["Audit.+"]
[[lean_exe]]
name = "audit"
root = "Audit.Main"
supportInterpreter = true'
ACTUAL_LAKEFILE="$(grep -vE '^[[:space:]]*(#.*)?$' lakefile.toml \
    | sed -E 's/^rev = "[0-9a-f]{40}"$/rev = "<commit>"/' || true)"
if [[ "$ACTUAL_LAKEFILE" != "$ADMITTED_LAKEFILE" ]]; then
    echo "Error: lean/lakefile.toml is not the configuration the gate admits:" >&2
    diff <(printf '%s\n' "$ADMITTED_LAKEFILE") <(printf '%s\n' "$ACTUAL_LAKEFILE") >&2 || true
    exit 1
fi
# L3. The manifest is admitted by the SHA-256 of its bytes, computed as the
# self-test's digest is. That closes the kind and not a field: an entry of
# another type, a packages folder elsewhere, a subfolder, a configuration
# file, or anything else Lake reads from it. A pin moves only with a change to
# this launcher.
ADMITTED_MANIFEST='9e82ecccc60c11171ecda8ff60c87b84d8f50451317ebc761991729cb91ff2c4'
if command -v shasum >/dev/null 2>&1; then
    SHA256=(shasum -a 256)
else
    SHA256=(sha256sum)
fi
ACTUAL_MANIFEST="$("${SHA256[@]}" lake-manifest.json 2>/dev/null | cut -d' ' -f1 || true)"
if [[ "$ACTUAL_MANIFEST" != "$ADMITTED_MANIFEST" ]]; then
    echo "Error: lean/lake-manifest.json is not the manifest the gate admits; a pin moves only with a change to the launcher." >&2
    exit 1
fi

if [[ "$#" -gt 0 ]]; then
    # A clean archive has no compiled dependencies: fetch them before building.
    lake exe cache get
fi
if [[ ! -f .lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean &&
    ! -f .lake/packages/mathlib/.lake/build/lib/Mathlib.olean ]]; then
    echo "Error: Mathlib binary cache is missing; run 'lake exe cache get' from lean/." >&2
    echo "Refusing to run 'lake build' because it may build Mathlib from source." >&2
    exit 1
fi

# Clean mode keeps the cache check above, which older launchers lack, and
# then lets the archived revision decide: its own launcher validates the
# tree in place and its own harness reruns the refusal suite.
if [[ "$#" -gt 0 ]]; then
    bash scripts/gate.sh
    bash scripts/audit_selftest.sh
    echo "Lean clean gate passed on tree $TREE."
    exit 0
fi

# What a corpus source may hold is checked before any of them is compiled:
# code that a source runs while it is compiled could change that source, the
# audit or a built file before a later check looks. So the audit is built
# first and alone, from Audit/, and its source pass reads every corpus file
# with Lean's own parser. It refuses a command, an option or an attribute
# that is not on its list, an `example` among them, since it leaves no
# declaration for the audit or the kernel replay; and each listed form
# through which a proof or a term runs code written in the file.
#
# The launcher does not take the audit's exit status alone: each pass must end
# with its own verdict line, counts and all, so an audit that ends early
# without a verdict fails the gate. The check shows that the audit spoke, not
# that nothing made it speak: code that could end the audit could print the
# line first, and what keeps such code out is the source pass.
AUDIT_LOG="$GATE_TEMP_DIR/audit.log"
BUILD_LOG="$GATE_TEMP_DIR/build.log"
lake build audit
lake exe audit --sources | tee "$AUDIT_LOG"
VERDICT="$(tail -n 1 "$AUDIT_LOG")"
SOURCES_PASS='^read ([0-9]+) of ([0-9]+) sources in [0-9]+ import environments, [0-9]+ commands: SOURCES PASS$'
if ! [[ "$VERDICT" =~ $SOURCES_PASS && "${BASH_REMATCH[1]}" == "${BASH_REMATCH[2]}" ]]; then
    echo "Error: the audit's source pass ended without its verdict line." >&2
    exit 1
fi

# A `sorry` leaves an axiom for the audit to refuse and a warning in the
# build's log, which is checked as well. Lake replays the saved warnings of
# up-to-date modules, so every build reports each one.
lake build 2>&1 | tee "$BUILD_LOG"
if grep -F 'declaration uses ' "$BUILD_LOG" >&2; then
    echo "Error: the build reports a declaration that uses sorry." >&2
    exit 1
fi
lake exe audit --check | tee "$AUDIT_LOG"
VERDICT="$(tail -n 1 "$AUDIT_LOG")"
AUDIT_PASS='^audited [0-9]+ constants in [0-9]+ modules, [0-9]+ claims, [0-9]+ compiler axioms: AUDIT PASS$'
if ! [[ "$VERDICT" =~ $AUDIT_PASS ]]; then
    echo "Error: the audit ended without its verdict line." >&2
    exit 1
fi

STAMP="$LEAN_DIR/scripts/selftest.stamp"
if [[ ! -f "$STAMP" ]]; then
    echo "Error: no audit self-test stamp; run scripts/audit_selftest.sh." >&2
    exit 1
fi

EXPECTED_DIGEST="$(<"$STAMP")"
ACTUAL_DIGEST="$("$LEAN_DIR/scripts/selftest_digest.sh")"
if [[ "$ACTUAL_DIGEST" != "$EXPECTED_DIGEST" ]]; then
    echo "Error: audit self-test stamp is stale; run scripts/audit_selftest.sh." >&2
    exit 1
fi

# The kernel check of the build above is one that an option, or code that
# runs while a file is compiled, can switch off, and the audit reads the built
# environment without asking the kernel again. The source pass refuses both,
# by lists; the replay does not rest on a list. The toolchain's checker
# replays every built module of the corpus and of the audit library, found by
# name prefix and not by a list of sources, so that no module built under
# those prefixes is left out: it sends each module's declarations to the
# kernel in the environment of that module's imports, and honors no option of
# a source. For each module it reads the built file found first on the search
# path, which the audit requires, for every corpus module, to be the one in
# the project's own build folder. It replays one module per worker thread,
# under the build's cap.
lake env "$(lean --print-prefix)/bin/leanchecker" Erdos Audit

# The verdict says what was judged. Outside a checkout there is no index and
# no tree to name, and the line says only that what is on disk passed.
if [[ -n "$TREE" ]]; then
    echo "Lean gate passed on tree $TREE."
elif [[ "$CHECKOUT" == yes ]]; then
    echo "Lean gate passed, not on the tracked text: $EDITED tracked files edited, $UNTRACKED untracked."
else
    echo "Lean gate passed."
fi
