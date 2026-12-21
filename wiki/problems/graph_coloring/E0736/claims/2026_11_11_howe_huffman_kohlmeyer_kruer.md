---
name: problems/graph_coloring/E0736/claims/2026_11_11_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer on Taylor's conjecture
desc: |
  The authors claim a counterexample in ZFC at $m=(2^{\aleph_0})^+$,
  using finite colorings that exclude short monochromatic odd walks.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: disproved
scope: full
published: 2026-11-11
submitted: null
links:
- url: https://github.com/TheJustinSunPrize/awards/pull/5561
  kind: discussion
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos736-jsp
  kind: formalization
  date: 2026-11-11
- url: https://github.com/Ghuffy1/erdos736-jsp/blob/9a07b93bc7466a489650c3951e0642689c5d8bc5/paper/erdos736.pdf
  kind: preprint
  date: 2026-11-11
- url: https://hexagonmath.org/abs/2611.00746v1
  kind: preprint
  date: 2026-11-20
- url: https://hexagonmath.org/pdf/2611.00746v1
  kind: preprint
  date: 2026-11-20
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Howe, Huffman, Kohlmeyer and Kruer claim that in ZFC some
graph $G$ of chromatic number $\aleph_1$ has the following property.
If every finite subgraph of $H$ occurs as an ordinary subgraph of $G$,
then $\chi(H)\le2^{\aleph_0}$. Thus $m=(2^{\aleph_0})^+$ refutes
[[problems/graph_coloring/E0736/_index|Problem 736]].

**Depends on.** Their
[[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|Theorem 1.1]]
uses a construction based on work of Lambie-Hanson and
[[../library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|Proposition 2.1]]
to transfer finite colorings by compactness.

**Dating.** The manuscript bears the date 10 November 2026. The first
public posting located is Justin Sun Prize pull request 5561, opened on
11 November 2026. Hexagon published version 1 on 20 November.

**Formalization.** In `Erdos736.lean`, `Erdos736.erdos_736` negates the
universal assertion using injective maps that preserve adjacency. The
11 November submission reports kernel replay and lists only `propext`,
`Classical.choice` and `Quot.sound` for the main theorems.

**Standing.** Claimed. The submission credits ChatGPT and Codex with
assistance. Hexagon describes the text as primarily AI-generated and
states that no human has checked and understood any part of it. The
manuscript is unrefereed. The Lean development was not built or replayed
here.
