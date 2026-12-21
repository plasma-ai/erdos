---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_773
title: Epoch AI's disproof of near-linear growth in Erdős Problem 773
desc: |
  Epoch AI reports a disproof of the assertion that the first N squares
  have Sidon subsets of size at least N to the power 1 minus epsilon for
  every fixed positive epsilon and all sufficiently large N.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.**
[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|Epoch AI]],
[GPT-6.2 Astra, member 25](https://github.com/epoch-research/LeanOpenProblems-results/tree/bc034f995df7176a1a44199f665f936b18ea0d17/runs/bloom68-gpt62astra-swarm32/b68p-sw32-e773-dgb2leobswitzpr2/Erdos773.erdos_773/Submission/prover-25),
10 December 2026, `Spec.lean`, `Erdos773.erdos_773.disproof`.
Tom Adamczewski's
[report](https://epoch.ai/publications/inference-scaling-research-mathematics)
of 16 December lists this disproof in Figure 7. The
[GPT-6.3 Astra submission](https://github.com/epoch-research/LeanOpenProblems-results/tree/92d87bf2d98fbdde7027ff6ad7e0bdaddcd1a4fb/runs/erdos-gpt-6.3-astra_max-01a269b4-94cd-723a-b0c3-a95c32da48f7/Erdos773.erdos_773)
of 15 December has the same statement in `Submission/Spec.lean`. Neither
file has a personal byline. No license for the proofs appears in the
repository root or README read on 2026-12-20. No file is held here.

**Statement.** Let $F(N)$ be the largest cardinality of a Sidon subset
of $\{1^2,\ldots,N^2\}$, counting sums of equal elements as well. Both
files claim the negation of the assertion that for every real
$\varepsilon>0$ and all sufficiently large $N$ one has
$F(N)\ge N^{1-\varepsilon}$. Equivalently, for some $\varepsilon>0$ the
strict reverse inequality holds for arbitrarily large $N$.

**Proof pointer.** The first submission applies
`E773.disproof_of_raw_structural_gram` to `E773.rawLaw6`,
`E773.Polar7.structuralLaw` and `E773.gramLaw25`. The second uses
`E773.power_saving` to contradict the proposed lower bound. Each file
puts a `sorry` on the positive question and states its disproof separately.

**Bears on.** This answers the second question of
[[../wiki/problems/additive_bases/E0773/_index|Problem 773]] in the negative,
leaving the
order of growth undetermined.

**Read status.** Claims checked in both `Spec.lean` files on 2026-12-20.
The final proof terms and the Sidon definitions in formal-conjectures were
read. The imported proofs and version of the utility library were not
verified. Nothing was built or replayed here.
