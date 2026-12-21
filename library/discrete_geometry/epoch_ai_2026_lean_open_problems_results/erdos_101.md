---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_101
title: "Erdos101.erdos_101 on four-point lines"
desc: |
  Epoch AI reports a Lean proof by GPT-6.2 Astra of the subquadratic
  bound for four-point lines when no five points are collinear.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.**
[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|Epoch AI]],
GPT-6.2 Astra,
[long-trajectory submission](https://github.com/epoch-research/LeanOpenProblems-results/tree/bc034f995df7176a1a44199f665f936b18ea0d17/runs/bloom68-gpt62astra-long-trajectory/b68p-seq-e101-0jjt5flxutgujf23/Erdos101.erdos_101/Submission),
10 December 2026, `Spec.lean`, `Erdos101.erdos_101`. Figure 7 of
[Tom Adamczewski's report](https://epoch.ai/publications/inference-scaling-research-mathematics)
of 16 December credits the model. The metadata gives CC BY 4.0 for the
report. The repository root, README and `Spec.lean` give no license for
the proof files (read 20 December 2026). No file is held here.

**Statement.** For each $n$, let $L(n)$ be the maximum, over $n$-point
sets $S$ in the real plane with no five collinear, of the number of
lines meeting $S$ in exactly four points. The claim is $L(n)=o(n^2)$.

The definition `numLinesWithFourPointMax` uses the supremum over finite
sets with `NonCollinearFor 5 S`. The class is nonempty by taking points
on a circle. The count is bounded by $\binom n2/6$, since each such
line accounts for six different pairs. Thus the supremum is a maximum.

**Proof pointer.** Failure would give a fixed $\delta>0$ and arbitrarily
large sets with more than $\delta n^2$ four-point lines. In
`E101/Geometry/PlaneInput.lean`, `nonempty_fourDiagram` shears the
configuration and represents the points by lines, with one concurrence
of four lines for each counted line of the original set. In
`E101/Solution.lean`, `not_denseFailure` invokes
`Model.Descent.periods_of_denseFailure`, `Camera.postCritical_chart`
and `Bridge.Direction.no_public_camera` to exclude such diagrams.

**Read status.** Claims checked against `Spec.lean` on 20 December 2026.
The closing argument, diagram construction and verifier record were
read. The separate disproof in the template ends in `sorry` after the
affirmative theorem. The imported arguments were not verified, and no
build or replay was made here.

**Bears on.** The count is precisely the one in
[[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].
