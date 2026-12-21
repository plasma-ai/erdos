---
name: problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on anti-concentration at all orders
desc: |
  The authors claim that the largest probability of an interval of radius
  $n^d$ tends to zero for $0<d<1/4$, answering the first question negatively
  and the second positively.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: answered
scope: full
published: 2026-11-18
submitted: null
links:
- url: https://hexagonmath.org/abs/2611.00582v1
  kind: preprint
  date: 2026-11-18
- url: https://hexagonmath.org/pdf/2611.00582v1
  kind: preprint
  date: 2026-11-18
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** For $G\sim G(n,1/2)$ and any fixed $0<d<1/4$, Howe, Huffman,
Kohlmeyer and Kruer claim that
$\sup_{t\in\mathbb R}\mathbb P(|\chi(G)-t|\le n^d)\to0$.

**Covers.** Both questions of
[[problems/graph_coloring/E1156/_index|Problem 1156]]. The mass of any
deterministic set of at most $C$ integers is bounded by $C$ times this
supremum, even for widely separated values. For every positive
$\omega(n)\to\infty$ eventually bounded by $n^d$, the supremum would also
give the strict bound $1/2$ for every center at every sufficiently large
order.

**Depends on.**
[[../library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1|Theorem 1.1 and §6]].
The paper uses estimates from Heckel and Panagiotou on tame colorings.

**Dating.** Hexagon records the initial deposit on 18 November 2026.
The manuscript itself is dated 17 November.

**Standing.** Claimed. The paper credits AI assistance with the argument,
checking and drafting. Hexagon labels the text primarily AI-generated and
reports no part checked and understood by a human. The proof has not been
reviewed here.
