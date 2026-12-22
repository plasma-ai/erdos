---
name: integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774
desc: |
  Proves a uniform bound on the number of dissociated classes needed to
  color a set of natural numbers with a fixed extraction fraction.
license: reserved
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:53:47Z
---

# integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774

[[integer_sequences/_index|..]]

[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/erdos774_uniform|erdos774_uniform]]: For every positive extraction fraction one finite number of colors
suffices for all eligible sets of natural numbers, finite or infinite.

[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/_index|evidence/]]: Reproduction files and graded review for the finite union and uniform
coloring in Problem 774.

***

JenW1N, *Erdős problem 774*,
[Conjectures.io result](https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738),
submitted and verified on 12 December 2026. Conjectures.io credits only
the account. The
[[../wiki/problems/integer_sequences/E0774/claims/2026_12_12_kruer_kohlmeyer|claim page]]
explains the attribution to Liam Kruer and Jensen Kohlmeyer.

**Digest.** The
[Lean file](https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738/solution)
represents equal subset sums by signed relations. It combines weighted
extraction and a finite coloring estimate, then passes to infinite sets.
The resulting
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/erdos774_uniform|uniform coloring theorem]]
gives the finite union in
[[../wiki/problems/integer_sequences/E0774/_index|Problem 774]] with one
bound on the number of pieces for all sets with a common extraction
fraction.

**License.** No license appears in the Lean file read on 2026-12-20.
The
[[number_theory/conjectures_io_2026_lean_solutions_erdos_problems/_index|Conjectures.io card]]
records the [terms](https://conjectures.io/terms) read on 2026-10-14.
They license the submission to Conjectures.io alone. No copy of the
submission is held. The separate
[comparison statements](evidence/assets/comparator/Challenge.lean)
use definitions from formal-conjectures under the accompanying
[Apache License 2.0](evidence/assets/comparator/LICENSE), read 2026-12-22.

**Reproduction.** Plasma AI checked the
[solution file](https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738/solution/download)
retrieved on 20 December 2026 (5,435 lines, 219,866 bytes). A fresh
request on 22 December timed out before receiving any bytes. The
[replay script](evidence/util/replay.sh) requires the download to be
available again. Its [assembler](evidence/util/assemble.py) wraps the
file unchanged in the task's namespace and prepares a reduced project
on the task's Lean `v4.35.0-rc2`.

**Read status.** Proof verified for the finite union and the uniform
coloring bound. The
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/replay_receipt|kernel replays]]
and
[[integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22 cover both declarations. Conjectures.io selected only
the finite-union target.
