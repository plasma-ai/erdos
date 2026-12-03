#!/bin/sh
# Check the Lean text quoted on the five result pages against the source it
# claims to quote, at both commits of the development and at both Mathlib
# revisions they pin.
#
# Usage: check_quotes.sh <extraction-dir> <lean-repo-checkout> <scratch-dir>
#
# For every non-blank line inside a ```lean block of the extraction files
# 01_*.txt to 05_*.txt, the script reports whether that exact line occurs as a
# whole line (leading and trailing blanks ignored) in the quoted sources at each
# commit. A quoted `theorem` header, which the pages quote without its proof,
# also counts as found when a source line is that header followed by ` :=` and
# the proof. The quoted sources are src/Main.lean and src/Statements.lean of the
# development, read with
# `git show <commit>:<path>`, and Mathlib/NumberTheory/LSeries/RiemannZeta.lean
# at the pinned Mathlib revision, fetched from raw.githubusercontent.com.
# It then reports whether the four definitions in src/Statements.lean are
# byte-identical between the two commits.
#
# Exit status: 0 when every quoted line is found at both commits and the four
# definitions are identical; 1 otherwise.

set -u
ext="$1"; repo="$2"; tmp="$3"
mkdir -p "$tmp"

ARCHIVE=40e56bab026552e089d7afcfeff08d2defb9c005
CLEANUP=fcb6eac7534875d32d68030967e2deae6d686151
ML_ARCHIVE=0df444a360eaa60ab8c11dca51a86af692955474
ML_CLEANUP=31ce06eaadf4a200c0e1407c5f10953cf606b8f8

status=0

# Assemble, for each commit, one file holding every line of the quoted sources,
# each with surrounding blanks removed.
for pair in "archive $ARCHIVE $ML_ARCHIVE" "cleanup $CLEANUP $ML_CLEANUP"; do
  set -- $pair
  label="$1"; commit="$2"; mlrev="$3"
  out="$tmp/sources_$label.txt"
  : > "$out"
  git -C "$repo" show "$commit:src/Main.lean" >> "$out" || status=1
  git -C "$repo" show "$commit:src/Statements.lean" >> "$out" || status=1
  curl -sfL "https://raw.githubusercontent.com/leanprover-community/mathlib4/$mlrev/Mathlib/NumberTheory/LSeries/RiemannZeta.lean" >> "$out" || { echo "FETCH FAILED $mlrev"; status=1; }
  sed 's/^[[:space:]]*//; s/[[:space:]]*$//' "$out" > "$out.norm"
done

# Extract the quoted Lean lines of each page and look each one up.
for page in "$ext"/0[1-5]_*.txt; do
  echo "== $(basename "$page")"
  awk '/^```lean/{inblk=1; next} /^```/{inblk=0} inblk && NF {print}' "$page" |
  sed 's/^[[:space:]]*//; s/[[:space:]]*$//' > "$tmp/quoted.txt"
  while IFS= read -r line; do
    for label in archive cleanup; do
      if grep -qxF -- "$line" "$tmp/sources_$label.txt.norm"; then
        r="found"
      elif case "$line" in theorem\ *) true ;; *) false ;; esac &&
           awk -v q="$line :=" 'index($0, q) == 1 {f=1} END {exit !f}' "$tmp/sources_$label.txt.norm"; then
        r="found"
      else
        r="MISSING"; status=1
      fi
      printf '%-8s %-8s %s\n' "$label" "$r" "$line"
    done
  done < "$tmp/quoted.txt"
done

# Compare the four definitions (everything from the first `def` on) between the commits.
git -C "$repo" show "$ARCHIVE:src/Statements.lean" | sed -n '/^def /,$p' > "$tmp/defs_archive.txt"
git -C "$repo" show "$CLEANUP:src/Statements.lean" | sed -n '/^def /,$p' > "$tmp/defs_cleanup.txt"
echo "== src/Statements.lean definitions, archive vs cleanup"
if cmp -s "$tmp/defs_archive.txt" "$tmp/defs_cleanup.txt"; then
  echo "identical ($(grep -c '^def ' "$tmp/defs_archive.txt") definitions)"
else
  echo "DIFFERENT"; diff "$tmp/defs_archive.txt" "$tmp/defs_cleanup.txt"; status=1
fi

exit $status
