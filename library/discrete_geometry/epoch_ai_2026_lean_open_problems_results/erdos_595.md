---
name: discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_595
title: GPT-6.2 Astra's graph for Erdős Problem 595
desc: |
  Epoch AI reports a Lean proof that some infinite graph with no four-clique
  forces a monochromatic triangle in every countable edge coloring.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.**
[[discrete_geometry/epoch_ai_2026_lean_open_problems_results/_index|Epoch AI]],
GPT-6.2 Astra,
[attempt 1, Submission](https://github.com/epoch-research/LeanOpenProblems-results/tree/bc034f995df7176a1a44199f665f936b18ea0d17/runs/bloom68-gpt62astra-attempts/b68p-ep-01-hownocyynwpj07cl/Erdos595.erdos_595/Submission),
10 December 2026, `Spec.lean`, `Erdos595.erdos_595`. Tom Adamczewski's
[report](https://epoch.ai/publications/inference-scaling-research-mathematics)
of 16 December 2026 identifies the model and links this attempt. The
report's metadata gives CC BY 4.0. The repository root and README give no
license for the proof files (read 2026-12-20). No file is held here.

**Statement.** The theorem claims an infinite type $V$ and a simple graph
$G$ on $V$ with no four-clique for which there is no family
$(H_i)_{i\in\mathbb N}$ of triangle-free simple graphs on $V$ with
$G=\bigcup_i H_i$.
It takes no hypotheses. This answers
[[../wiki/problems/set_theory/E0595/_index|Problem 595]] affirmatively.

**Proof pointer.** `Host.lean` restricts the vertices in each layer to
those with triangle-free neighborhoods in earlier layers. The last vertex
of a four-clique would violate that restriction. `Indices.lean` uses
Cantor's theorem to obtain a well-order on which every countable coloring
of increasing pairs has a monochromatic triple. `Fusion.lean`,
`host_arrow`, combines the index property and the extension property of
the layered graph to force a monochromatic triangle. `Conclusion.lean`,
`build_witness`, rules out a cover by coloring each edge with a covering
index. If the vertex set were finite, an injective numbering of the first
endpoints would also contradict the ordered-pair form of `host_arrow`.

**Read status.** Claims checked on 2026-12-20 against `Spec.lean`. The
concluding argument and selected definitions and proof steps in the
imported modules were read. The separate disproof declaration ends in
`sorry` and comes after the positive theorem. No build or replay was
made here.
