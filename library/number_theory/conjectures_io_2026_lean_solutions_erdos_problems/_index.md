---
name: number_theory/conjectures_io_2026_lean_solutions_erdos_problems
title: "Conjectures.io: nineteen Lean solutions of Erdős problems, replayed"
desc: |
  Records nineteen Conjectures.io Lean solution files by URL and SHA-256,
  held under reserved terms and so not in the library, and keeps the kernel
  replay of each on the repository's pinned toolchain, on which eighteen claim
  pages rest their acceptance, each with a graded review of the statement
  that the card also keeps.
license: reserved
created: 2026-10-14T01:27:55Z
updated: 2026-11-29T07:51:26Z
---

# Conjectures.io: nineteen Lean solutions of Erdős problems, replayed

[[number_theory/_index|..]]

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/conjectures_io_2026_lean_solutions_erdos_problems|conjectures_io_2026_lean_solutions_erdos_problems]]: Lists the nineteen Conjectures.io records whose Lean solution files were
replayed, with each file's URL, size and SHA-256, and the terms that keep
the files out of the library.

[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/_index|evidence/]]: Keeps the kernel replays of nineteen Conjectures.io Lean solutions on the
repository's pinned toolchain; the solution files themselves are fetched by
URL.

***

Conjectures.io publishes Erdős problems as Lean tasks, each pinned to a
formal-conjectures statement, and pays for kernel-checked solutions that pass
its review. Under the rule in `docs/verification.md` ("Review and
acceptance"), a Conjectures.io certification is reported, not counted: the
acceptance of such a proof rests on this repository's own rebuild of the file
on its pinned toolchain, a kernel replay from an empty environment, and a
graded fresh-context review that finds the target to be the problem's
Statement, or for a partial claim the result the claim states. This card
records the nineteen solution files behind eighteen claim pages, on Problems
10, 12, 14 (two files), 18, 96, 108, 156, 196, 272, 354, 416, 579, 653, 859,
944, 1057, 1062 and 1068, and keeps their replays.

**The files.** Each solution is one Lean source file served by Conjectures.io
at `https://conjectures.io/results/<record id>/solution/download`. The
[source record](conjectures_io_2026_lean_solutions_erdos_problems.md) lists
the nineteen records with each file's URL, size and SHA-256.

**Holding terms.** The library holds none of the files. Conjectures.io's terms
of service (<https://conjectures.io/terms>, effective 13 August 2026, read
2026-10-14) leave ownership with the submitter and license the files to
Conjectures.io alone, so the term recorded is `reserved`; the source record
quotes the clause. A reader fetches each file by its URL and compares its
SHA-256 with the source record.

**The replays.** [evidence/verify/](evidence/verify/_index.md) keeps the replay
driver, the formal-conjectures ports to the pinned toolchain and one dated
receipt per record. All nineteen replays passed.

**The statement reviews.**
[evidence/verify/statement_fidelity/](evidence/verify/statement_fidelity/_index.md)
keeps the graded fresh-context review of 2026-11-29 of the targets of three
records against their problems' questions: Problems 156, 12 and 1068, with the
uniform form for Problem 12.
[evidence/verify/statement_fidelity_2/](evidence/verify/statement_fidelity_2/_index.md)
keeps the review of the same day of the targets of four records: Problems 14
(both questions), 354 and 10. It accepts three of its four claims. For Problem
354 it finds the target to be the question and refutes one sentence of the claim
page's description, which the page then corrected.
[evidence/verify/statement_fidelity_3/](evidence/verify/statement_fidelity_3/_index.md)
keeps the review of the same day of the targets of four records, Problems 196,
272, 18 and 859, and accepts all four claims.
[evidence/verify/statement_fidelity_4/](evidence/verify/statement_fidelity_4/_index.md)
keeps the review of the same day of the targets of four records, Problems 96,
653, 416 and 1062, and accepts all four claims.
[evidence/verify/statement_fidelity_5/](evidence/verify/statement_fidelity_5/_index.md)
keeps the review of the same day of the targets of four records, Problems 579,
108, 944 and 1057, and of a lemma of the Problem 108 record. It accepts the four
claims on the targets. For the lemma it finds that its type does not state one
sentence of the Problem 108 claim page.
[evidence/verify/statement_fidelity_6/](evidence/verify/statement_fidelity_6/_index.md)
keeps the second-cycle review of the Problem 354 target against the corrected
claim page, which accepts the claim.
[evidence/verify/statement_fidelity_7/](evidence/verify/statement_fidelity_7/_index.md)
keeps a second-cycle review of another theorem of the Problem 108 record against
that sentence, and finds that its type states the sentence but for the word
"finite". Each of the eighteen claim pages now rests its acceptance on a graded
review.

**Read status.** The files were rebuilt and replayed in the kernel, not read
as proofs. Each receipt's statement check compares the replayed target with
the Statement or the claim's result; nothing else in a file was reviewed.
