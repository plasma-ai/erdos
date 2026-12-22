---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence
desc: |
  The full source tree for Problem 361, including the paper, the arithmetic
  tables and the Lean proofs of the 14 target statements.
created: 2026-12-17T09:35:54Z
updated: 2026-12-21T18:55:27Z
---

# integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/_index|..]]

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/_index|verify/]]: Replay receipt and statement review of the 14 Problem 361 targets.

***

The [archive](assets/erdos_361_formalization.tar.gz) holds the entire
tree identified on the
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/_index|source card]],
at commit `6c786da6184443faad2d179ae1f33ed7e349e631`. It was made with
`git archive` and `gzip -n` and omits only Git history. The project's
`LICENSE` gives the Apache-2.0 terms, read on 2026-12-21. The four
directories under `vendor` retain the upstream licenses and notices.
Lake fetches dependencies at the revisions in `lake-manifest.json`.

## Mathematical argument

The paper is `paper/forbidden_subset_sums.pdf`. The tables are in
`blueprint/counts.md` and the proof guides in `blueprint/exact.md`
and `blueprint/proof.md`. The arithmetic formula and the recurrence
are separate functions in `Challenge.lean`.

## Lean proof terms

Use Git LFS to fetch the archive if the checkout holds only its pointer.
Run [util/replay.sh](util/replay.sh) from the corpus root, giving it
a fresh directory outside this repository. Allow at least 50 GiB of free
space for the toolchain, caches, dependencies, build and exports.

```sh
git lfs pull --include="library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/assets/erdos_361_formalization.tar.gz"
bash library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/util/replay.sh WORKDIR
```

The `fetch` phase extracts the archive, compares file contents and
executable bits with the pinned source when available and fetches the
toolchain and dependencies. A difference or an unavailable source gives
a warning. Before `check` or a `nanoda` retry, the script requires the
same paths, file types, executable bits and contents as the archive,
apart from Lake's generated `.lake` directory at the project root.

Lean 4.36.0 includes Lake Comparator and the exporter. The `check` phase
runs Comparator with Lean's default kernel and the source's `comparator.json`.
On Linux, Comparator and NanoDa use bubblewrap. On macOS, the script disables
that Linux sandbox and uses the [sandbox profile](util/build.sb) to deny
network access and restrict writes. The macOS profile does not isolate the
checker from build code. The script checks the 14 targets, runs the shared
[Replay.lean](../../../number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/Replay.lean)
on each, prints their axioms and checks `scripts/StatementCheck.lean`.

For each target the script requires one complete replay record. It
checks that the kernel replayed the proof in an empty environment,
the types and statement closures agree and the verdict is `RESULT: PASS`.
It separately requires no skipped unsafe or partial constants and exactly
`propext`, `Classical.choice` and `Quot.sound` in the proof's axiom list.
For the receipt, compare the separate `#print axioms` output with the
three permitted axioms on the source card.

The final check runs NanoDa with one worker on a fresh export of the
same build and targets. Save the output of the full run. If NanoDa is
interrupted, retry only that check in the same directory.

```sh
bash library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/util/replay.sh WORKDIR nanoda
```

The retry compares the source with the archive and checks the archive,
saved export and NanoDa binary against the original run. It does not
rebuild or repeat the Lean checks. A successful retry covers only NanoDa.
Record the interruption and retry separately. A rejection is a failed
check. The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/replay_receipt|replay receipt]]
records one run and how it departed from this script.

## Statement fidelity

The
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/_index|statement review]]
compares the 14 Lean statements with the problem, the claim and the
four mathematical result pages. The record includes the frozen subject,
the report and two grades. It does not check the proof terms.
