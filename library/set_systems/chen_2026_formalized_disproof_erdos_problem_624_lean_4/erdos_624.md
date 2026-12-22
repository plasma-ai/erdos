---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624
title: Chen's formalization of the unrestricted disproof
desc: |
  For the least unrestricted covering threshold, $H(n)-\log_2 n$ does
  not tend to infinity.
created: 2026-12-20T02:33:19Z
updated: 2026-12-21T22:27:08Z
---

***

**Source.**
[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/_index|Chen]],
`Solution.lean`, `Erdos624Challenge.erdos_624`, registered version 1.

**Statement.** For $n>0$, let $H(n)$ be the least $m$ for which some
map from all subsets of an $n$-set to its points takes every value on the
subsets of each set of size at least $m$. Then $H(n)-\log_2 n$ does
not tend to infinity. The convention $H(0)=0$ leaves the limit unchanged.

**Quantitative bound.** In `Erdos624/RepairAndMain.lean`, `H_pow_two_le`
states that for every integer $k\ge30$, $H(2^{8k})\le8k+31$. This would
suffice for the negated limit. The registered theorem itself specifies
no sequence or bound.

**Proof pointer.** The README describes a coloring on the square of the
field of order $2^{4k}$, then an assignment on sets of size $8k+26$
to supply missing colors. `existsEventuallySurjective_pow_two` transports
the coloring to the finite ordinal. `not_erdos_624` uses the bound to
contradict an eventual gap of at least $32$.

**Read status.** Claims checked in the named declarations. Only the
final proof steps and the README outline were read.

**Standing.** Accepted as formalized for the negated limit. On 2026-12-21
Plasma AI rebuilt Chen's Lean `v4.36.0` development. Comparator accepted
the solution and the
[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/replay_receipt|kernel replay]]
checked its entire dependency closure. The
[[set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day covers the qualitative conclusion of the reviewed Statement.
The bound at $2^{8k}$ is listed separately here because the review
excludes it.

## Bears on

- [[../wiki/problems/set_systems/E0624/_index|Problem 624]].
  This treats unrestricted maps on all
  subsets, as in the Statement.
