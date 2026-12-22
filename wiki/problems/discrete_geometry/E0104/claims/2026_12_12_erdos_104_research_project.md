---
name: problems/discrete_geometry/E0104/claims/2026_12_12_erdos_104_research_project
title: The Erdős 104 research project's unit-circle bound
desc: |
  The Erdős 104 research project proves that $n$ planar points determine
  only $o(n^2)$ distinct unit circles through at least three of them.
authors:
- Erdős 104 research project
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-12
submitted: null
links:
- url: https://github.com/lefttosolve2/open-math-agents/pull/269990
  kind: formalization
  date: 2026-12-12
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/Proofs/Erdos104.lean
  kind: formalization
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos104-unit-circles.pdf
  kind: preprint
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/00f18792b3c6700af903d51ef5d4102b4d655fd7/Proofs/Erdos104.lean
  kind: formalization
  date: 2026-12-15
- url: https://github.com/lefttosolve2/open-math-agents/issues/298258
  kind: discussion
  date: 2026-12-15
created: 2026-12-20T02:34:48Z
updated: 2026-12-22T04:15:20Z
---

***

**Claim.** The Erdős 104 research project claims that the largest possible
number of distinct unit circles through three or more points of an
$n$-point set in the real plane is $o(n^2)$. This answers
[[problems/discrete_geometry/E0104/_index|Problem 104]] in full.

**Covers.** The estimate holds uniformly over all sets of $n$ distinct
points. A unit circle through more than three points still counts once.
The theorem gives neither an explicit rate of decay for the ratio to
$n^2$ nor the stronger $O(n^{3/2})$ bound.

**Depends on.** ThVerg's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104|shortened Lean proof]]
ends with `OMA.solution` at line 6272 of `Proofs/Erdos104.lean`.
It uses finite windows in the plane of centers. The manuscript studies
limiting arrangements of lines. Neither the manuscript proof nor the
longer proof at line 31686 of the 13 December revision was verified here.

**Dating.** ThVerg's submission 269990 dates to 12 December 2026 at
12:59:06 UTC, according to the
[priority discussion](https://github.com/lefttosolve2/open-math-agents/issues/298258).
The draft is dated 12 December and gives the project byline. It appears
in the companion repository's 13 December revision. The submission names
Codex with GPT-6.3 Astra, and the repository also credits Claude.

**Sources examined.** The search of 20 December 2026 covered Epoch AI's
earlier posting, ThVerg's manuscript and Lean file, Conjectures.io's
record and two Is It Solved submissions. ThVerg reported a successful
statement check with only `propext`, `Classical.choice` and `Quot.sound`.
Left to Solve merged the shortened file on 14 December.

**Acceptance.** Formalized. On 22 December 2026 Plasma AI rebuilt
`Proofs.Erdos104` from the 15 December revision offline on Lean 4.33.1.
Comparator accepted `OMA.solution` against `Checks.Challenge104` with
Lean and NanoDa. The
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/replay_receipt_3|replay receipt]]
records a separate kernel replay of the full dependency closure from
an empty environment. The type and statement dependencies matched the
challenge. The only axioms were `propext`, `Classical.choice` and
`Quot.sound`.

A fresh GPT-6 reviewer found the
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_3/report|statement faithful]]
to the full question, including the attained maximum and uniform limit.
A distinct GPT-6 grader in a fresh context
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_3/grade|passed the review]]
on 22 December 2026.
