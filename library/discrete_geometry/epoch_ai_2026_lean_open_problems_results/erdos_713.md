---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_713
title: Erdos713.erdos_713.parts.i.disproof
desc: |
  Epoch AI reports a Lean disproof of the pure-power asymptotic for
  bipartite graphs with at least two edges, using a graph on 735 vertices.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.**
[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|Epoch AI, LeanOpenProblems results]],
[Submission/Spec.lean](https://github.com/epoch-research/LeanOpenProblems-results/blob/bc034f995df7176a1a44199f665f936b18ea0d17/runs/bloom68-gpt62astra-attempts/b68p-ep-15-0vcsy2xiawohuzth/Erdos713.erdos_713.parts.i/Submission/Spec.lean)
and its imports. The files have no author byline. Tom Adamczewski's
[report](https://epoch.ai/publications/inference-scaling-research-mathematics)
of
16 December 2026 credits this disproof to GPT-6.2 Astra. The submission
was posted on 10 December. No license was found in the statement, README
or repository root on 2026-12-20.

**Statement.** The submission claims to disprove the following assertion.
For each natural number $q$ and every bipartite simple graph $G$ on
$\mathrm{Fin}\,q$ with at least two edges there are real numbers
$1\le\alpha<2$ and $c>0$ for which
$\operatorname{ex}(n,G)\sim cn^\alpha$ as $n\to\infty$.
The witness `E713.H735` is claimed to admit no such asymptotic even
when $\alpha$ ranges over all reals.

**Proof pointer.** `BookPin.lean`, lines 181--191, relabels the graph on
$\mathrm{Fin}\,735$ and gives bipartiteness and the edge condition.
`Counterexample.lean`, `E713.not_pure`, uses polarity examples and
an upper estimate to fix the scale $n\sqrt n$. Along the selected
intermediate orders, the argument derives a structure from stability
that would violate a restriction on orders near powers of two.
`Spec.lean` applies the proposed universal assertion to this graph.
The `sorry` is in the conjecture whose type is negated.

**Read status.** Claims checked on 2026-12-20. Read the statement and
final disproof, the witness declarations and the final reasoning in
`not_pure`. The imported estimates were not checked and the Lean proof
was not rebuilt or replayed here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0713/_index|Problem 713]]. The
  counterexample concerns existence of a power asymptotic. It gives no
  irrational exponent where such an asymptotic exists.
