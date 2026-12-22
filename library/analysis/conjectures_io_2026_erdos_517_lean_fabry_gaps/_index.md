---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps
title: "Conjectures.io: Jordan's Lean submission for Problem 517"
desc: |
  Jordan proves that an entire function with Fabry gaps assumes each value
  infinitely often, by descent on the exponential factor of a function
  with finitely many zeros.
license: reserved
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T03:53:47Z
---

# Conjectures.io: Jordan's Lean submission for Problem 517

[[analysis/_index|..]]

[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/_index|evidence/]]: Reproduction files and graded review for Problem 517 with strictly
increasing exponents.

[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|target]]: Jordan proves that an entire series with Fabry gaps takes every complex
value infinitely often, with no restriction on the order of the function.

***

Jordan, *Fabry gaps and finite fibres of entire functions*, Lean 4 submission
for [Erdős problem 517](https://conjectures.io/problems/erdos517-erdos-517).
Conjectures.io's
[record](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c)
reports verification on 7 December 2026, review on 15 December and
certification on 16 December. The record credits Jordan as solver.

**Terms.** No copy of the submission is held. The
[terms of service](https://conjectures.io/terms) of 13 August 2026, read
on 2026-10-14 and recorded on the
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|Conjectures.io card]],
grant Conjectures.io permission to distribute submissions and leave
ownership with the submitter. The Lean file read on 2026-12-20 carries
no further license. The separate
[comparison statement](evidence/assets/comparator/Challenge.lean)
uses the Fabry gap definition from formal-conjectures under the
accompanying [Apache License 2.0](evidence/assets/comparator/LICENSE),
read 2026-12-22.

**Digest.** The
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/target|target theorem]]
answers [[../wiki/problems/analysis/E0517/_index|Problem 517]]
affirmatively for the increasing sequence of degrees of nonzero Taylor
coefficients. If $f$ takes a value $w$ only finitely often, then
$f-w$ factors as a polynomial times an exponential. The argument uses
the sparsity of the Taylor series to descend through subseries of the
exponent.

**Reproduction.** Plasma AI checked the
[solution file](https://conjectures.io/results/aadf8628-bd7f-4665-b75b-91f841128c5c/solution/download)
retrieved on 20 December 2026 (9,043 lines, 464,600 bytes). A fresh
request on 22 December timed out before receiving any bytes. The
[replay script](evidence/util/replay.sh) requires the download to be
available again. Its [assembler](evidence/util/assemble.py) wraps the
submission unchanged in the task's namespace. The reduced project uses
Lean `v4.35.0-rc2` and retains both gap definitions, omitting the unused
theorem that Fejér gaps imply Fabry gaps.

**Read status.** Proof verified for `Bounty.target` by the
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/replay_receipt|kernel replay]]
and
[[analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22. The
[[../wiki/problems/analysis/E0517/claims/2026_12_07_jordan|claim page]]
distinguishes these checks from the Conjectures.io verification.
