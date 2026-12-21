---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_104
title: GPT-6.2 Astra's unit-circle bound
desc: |
  Epoch AI reports a Lean proof that the maximum number of unit circles
  through at least three points of an $n$-point planar set is $o(n^2)$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Epoch AI's
[10 December 2026 submission](https://github.com/epoch-research/LeanOpenProblems-results/blob/bc034f995df7176a1a44199f665f936b18ea0d17/runs/bloom68-gpt62astra-long-trajectory/b68p-seq-e104-whdfr7opnptbfl90/Erdos104.erdos_104/Submission/Spec.lean#L27-L47),
the long trajectory for Problem 104 in the
[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|FrontierMath Erdős collection]].
Figure 7 of
[Tom Adamczewski's report](https://epoch.ai/publications/inference-scaling-research-mathematics)
credits GPT-6.2 Astra. Neither the README nor the file gives license
terms, and the repository root lists no license file (read 2026-12-20).

**Statement.** For a finite subset $P$ of the Euclidean plane let $U(P)$
count distinct circles of radius $1$ containing three or more points of
$P$. The theorem `Erdos104.erdos_104` claims

$$
\max_{|P|=n}U(P)=o(n^2)\qquad(n\to\infty).
$$

The declarations `unitCircleCount`, `possibleUnitCircleCounts` and
`maxUnitCircleCount` form this maximum by taking a supremum in the
natural numbers. Every pair lies on at most two unit circles and each
counted circle accounts for at least three pairs. Thus the possible
counts form a nonempty subset of $[0,n(n-1)/3]$ and the theorem is the
uniform bound of
[[../wiki/problems/discrete_geometry/E0104/_index|Problem 104]].

**Proof pointer.** `Proof/BillWallsConclusion.lean` invokes
`Audit104.Localize.erdos104_iff_exclusion` in `Proof/Localize.lean`.
This reduces the bound to excluding dense finite incidence patterns
whose centers can be realized in arbitrarily small disks.
`Seed.no_dense_templates` in `Proof/BillWallsJoined.lean` applies the
exclusion after choosing the depth of the construction. The final
`disproof` placeholder in `Spec.lean` concerns the opposite assertion.

**Read status.** Claims checked. The definitions and statement were
compared with
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9097e2f90e66d2f6244209cb1c07f7120d17ec53/FormalConjectures/ErdosProblems/104.lean)
on 2026-12-20. The concluding steps in the three named files and the
verifier outcome were read. The imported arguments were not verified
and the submission was not replayed here.
