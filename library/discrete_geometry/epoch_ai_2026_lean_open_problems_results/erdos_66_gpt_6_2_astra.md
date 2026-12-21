---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_66_gpt_6_2_astra
title: GPT-6.2 Astra on Problem 66 with limit one quarter
desc: |
  Two Lean submissions in Epoch AI's GPT-6.2 Astra evaluation claim a set
  whose ordered count of two summands is asymptotic to $(\log n)/4$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Epoch AI,
[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|LeanOpenProblems-results]],
[Problem 66, 10 December 2026](https://github.com/epoch-research/LeanOpenProblems-results/tree/bc034f995df7176a1a44199f665f936b18ea0d17/runs/bloom68-gpt62astra-swarm32/b68p-sw32-e66-b26qqi7ycqx1rjck/Erdos66.erdos_66).
The
[report by Tom Adamczewski](https://epoch.ai/publications/inference-scaling-research-mathematics)
credits GPT-6.2 Astra. The
[15 December revision](https://github.com/epoch-research/LeanOpenProblems-results/tree/9f7bce5769f3c52be76f6c16f649bb44257c601e/runs/bloom68-gpt62astra-swarm32/b68p-sw32-e66-b26qqi7ycqx1rjck/Erdos66.erdos_66)
has the same submission files and verifier reports. Neither `Spec.lean`
file names an author. The repository root and README give no license
(read 2026-12-20).

**Statement.** In `Submission/prover-9/Spec.lean` and
`Submission/prover-19/Spec.lean`, `Erdos66.erdos_66` states that there are
$A\subseteq\mathbb N$ and a real $c\ne0$ such that

$$
\lim_{n\to\infty}
\frac{\#\{(a,b)\in A^2:a+b=n\}}{\log n}=c.
$$

Both take $c=1/4$. They use `AdditiveCombinatorics.sumRep` from
formal-conjectures, the convolution of the indicator of $A$ with itself.
The disproof placeholder with `sorry` in each file follows the proof and
is a separate declaration.

**Proof pointer.** In `prover-9/Endgame9.lean`, line 44,
`Endgame.exists_limit` calls `NearStage.realized`. It combines the estimates
for sums between nearby stages with a summable bound for distant stages
and bounds on the means. The second submission invokes
`Construction.logarithmic_basis` from `Submission.Realization`.

**Read status.** Claims checked on 2026-12-20. The two final statements
and their witnesses, `Endgame.exists_limit` and the summary of Epoch's
checks in `scores.json` were read. Neither construction was checked in
full, built or replayed here.

**Bears on.**

- [[../wiki/problems/additive_bases/E0066/_index|Problem 66]] asks for any
  nonzero limit, so one quarter suffices.
