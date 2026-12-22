---
name: additive_combinatorics/left_to_solve_2026_erdos_790_lean
title: Bounds for Erdős Problem 790 in Lean
desc: |
  Four Left to Solve submissions prove Korsky's lower bound and the
  upper bound of Choi, Komlós and Szemerédi for Problem 790 in Lean.
  They answer both subsidiary questions.
license: Apache-2.0
created: 2026-12-22T04:52:29Z
updated: 2026-12-22T05:33:55Z
---

# Bounds for Erdős Problem 790 in Lean

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790|erdos_790]]: Korsky's lower bound and the upper bound of Choi, Komlós and Szemerédi
differ by a factor of order $\log n$.

[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 790.

***

**Source.** Left to Solve, Problem 790 proofs in
[Open Math Agents](https://github.com/lefttosolve2/open-math-agents/tree/b30a2461d03f943f0c574537237cf39e61aa3a4e),
revision `b30a2461d03f943f0c574537237cf39e61aa3a4e` of 22 December 2026.
The catalog selects Google DeepMind's
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9097e2f90e66d2f6244209cb1c07f7120d17ec53),
revision `9097e2f90e66d2f6244209cb1c07f7120d17ec53` of 24 November 2026,
for the statements and definitions.

**Credit.** The account `0xa2d` contributed the proofs using Samuel
Korsky's lower bound in
[part (ii)](https://github.com/lefttosolve2/open-math-agents/pull/154401),
[part (iii)](https://github.com/lefttosolve2/open-math-agents/pull/154587)
and the
[near-linear variant](https://github.com/lefttosolve2/open-math-agents/pull/154470).
HongJin HE wrote an earlier Lean development. The account `caa1982`
contributed the
[upper bound](https://github.com/lefttosolve2/open-math-agents/pull/204382)
of Choi, Komlós and Szemerédi.

**Files and license.** The
[proof archive](evidence/assets/erdos_790_formalization.tar.gz) contains
the four unchanged submissions, `LICENSE` and `NOTICE`. All four proofs
match submissions merged in December 2026. The
[publisher notice](evidence/assets/comparator/NOTICE), copyright 2026
Guillaume Baud and the Left to Solve contributors, places the Lean
proofs under the [Apache-2.0 license](evidence/assets/comparator/LICENSE).
The [attribution](evidence/assets/assembly/ATTRIBUTION) and
[HongJin HE notice](evidence/assets/assembly/NOTICE-He) accompany the
proofs. Site content, catalog material and unrelated proofs are omitted.

The [Formal Conjectures archive](evidence/assets/formal_conjectures.tar.gz)
contains 292 files. It preserves the Problem 790 module, both utility
libraries and their root modules, the Lean 4.33.1 toolchain file, Lake
configuration and manifest, `AUTHORS` and the same Apache-2.0 license.
It retains the Formal Conjectures, Tau Ceti and Mathlib notices.
Lake fetches dependencies separately. The licenses and notices were
read on 22 December 2026.

**Digest.** The
[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790|five results]]
use one function $l(n)$ for sets of integers. No element of the
selected subset may equal a sum of two or more distinct others.
The lower proof uses a random coloring to obtain
$l(n)\ge n/(1024(\log n)^2)$ for $n\ge2$. The upper proof uses
disjoint dilates of an integer interval to show $l(n)\ll n/\log n$.
Thus $l(n)/\sqrt n$ tends to infinity and no fixed $c>0$ gives
$l(n)<n^{1-c}$ eventually. The bounds leave a logarithmic factor.

Plasma AI prepared the [comparison](evidence/assets/comparator/Challenge.lean)
and [assembly](evidence/assets/assembly/LowerSuffix.lean). The three
lower proofs share their auxiliary declarations. The assembly gives
the private lower bound a public name and renames two declarations
called `OMA.solution`. The proof bodies are unchanged.

**Read status.** Proof verified for `Erdos790Short.lower`,
`OMA.disproof`, `OMA.E790.main`, `OMA.ratio` and `OMA.near_linear` by
[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
on 22 December 2026. The
[[additive_combinatorics/left_to_solve_2026_erdos_790_lean/evidence/_index|evidence]]
includes the [replay script](evidence/util/replay.sh) and reproduction
instructions. These checks cover the five Lean statements. Only the
upper bound from the 1975 theorem was a direct target. The original
written proofs and priority are outside the review.

**Bears on.** The bounds and both subsidiary questions in
[[../wiki/problems/additive_combinatorics/E0790/_index|Problem 790]].
