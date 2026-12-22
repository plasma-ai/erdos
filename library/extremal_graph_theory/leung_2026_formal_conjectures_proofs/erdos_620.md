---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_620
title: "Erdos620.erdos_620: the Erdős–Rogers function for triangles"
desc: |
  Mira Leung's Lean development proves that the largest triangle-free induced
  subgraph guaranteed in a $K_4$-free graph on $n$ vertices has order
  $\sqrt{n\log n}$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-22T02:30:42Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures proofs]],
[`erdos-620`](https://github.com/miraleung/formal-conjectures-proofs/tree/685fd7877cffea5a0bbdba88015276fabf0b84c0/erdos-620),
`Solution.lean`, `Erdos620.erdos_620` and `erdos_620.answer`. This is the
version registered on 10 December 2026 in
[Palomar, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000002&version=1).
The file header and `formalization.yaml` give Apache-2.0 (read 20 December
2026). The latter credits Gemini with assistance.

**Statement.** For a simple graph $G$, let $t(G)$ be the maximum cardinality
of a vertex set inducing no triangle. Put $f(n)=\min_G t(G)$ over the
$K_4$-free simple graphs on $n$ vertices (`Erdos620/Defs.lean`). The theorem
states that there are constants $c,C>0$ such that for all sufficiently large
$n$,

$$
c\sqrt{n\log n}\le f(n)\le C\sqrt{n\log n}.
$$

**Proof pointer.** `Erdos620/Bridge.lean`, `erdos_620_isTheta`, applies
`Upper.erdos_620_upper` from `UpperAssembly.lean` to a single graph at
each large order, and `erdos_620_lower` to every such graph. The former
adapts the construction of Morris, Sahasrabudhe and Verstraëte
([arXiv:2607.16118](https://arxiv.org/abs/2607.16118v1)). For the latter,
`Erdos620/AEKSIndSet.lean` takes $\Delta=\sqrt{n\log n}$. A vertex of
degree at least $\Delta$ has a triangle-free neighborhood. Otherwise
the maximum-degree estimate in
[[extremal_graph_theory/openai_2026_logarithmic_independence_bound_clique_free_graphs/proposition_6_1|OpenAI's Proposition 6.1]],
proved in the development for $r=4$, gives an independent set of size
at least a constant times $n\log\Delta/\Delta$, of order $\sqrt{n\log n}$.

**Read status.** Proof verified for `Erdos620.erdos_620` on 22 December
2026 UTC. The first comparison, against `Challenge.lean` in the
[registered archive](evidence/assets/erdos_620_formalization.tar.gz),
failed on one of 1,242 statement constants. Comparator accepted the
solution and the kernel replayed its proof, but the challenge left
`Erdos620.erdos_620.answer` as `sorry`. The theorem type alone did not
specify a rate.

The [corpus statement](evidence/assets/comparator/Challenge.lean) defines
the answer as `fun n => Real.sqrt ((n : ℝ) * Real.log n)`. With Leung's
solution unchanged, Comparator accepted the target and the
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_3|kernel replay]]
checked 22,356 proof constants. All 1,888 statement constants matched.
The independent
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity_3/report|statement review]]
and its
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity_3/grade|grade]]
confirm that the comparison statement gives the two-sided estimate for
the induced-subgraph function.

## Bears on

- This answers [[../wiki/problems/extremal_graph_theory/E0620/_index|Problem 620]]
  in full. The formalization treats only $s=3$ of the preprint's claim
  for every fixed $s\ge2$.
