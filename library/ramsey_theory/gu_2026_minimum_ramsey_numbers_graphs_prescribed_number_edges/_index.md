---
name: ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges
title: Minimum Ramsey numbers for graphs with a prescribed number of edges
desc: |
  Qiyuan Gu claims a sharp order for the minimum Ramsey number against
  the triangle over graphs of a given size and applies it to Problem 1182.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Minimum Ramsey numbers for graphs with a prescribed number of edges

[[ramsey_theory/_index|..]]

[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/corollary_6|corollary_6]]: Gu claims $f(n)=\Theta(n^{3/2}\sqrt{\log n})$ and $F(n)=\Theta(n)$.

[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/theorem_1|theorem_1]]: Gu claims that the least Ramsey number against a triangle among graphs
with $m$ edges has order $m^{2/3}(\log m)^{-1/3}$.

***

Qiyuan Gu, *Minimum Ramsey numbers for graphs with a prescribed number
of edges and Erdős Problem 1182*,
[Hexagon 2612.00610v1](https://hexagonmath.org/2612.00610v1),
7 December 2026. The Hexagon record gives CC BY 4.0 (read 2026-12-20).
No file is held. Page 10 identifies the earlier
[Zenodo deposit](https://doi.org/10.5281/zenodo.22697303).

**Digest.** The proof of
[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/theorem_1|Theorem 1]]
uses the triangle-free process to obstruct every embedding of a
sufficiently dense graph. Gu applies this in
[[ramsey_theory/gu_2026_minimum_ramsey_numbers_graphs_prescribed_number_edges/corollary_6|Corollary 6]]
to estimate the two edge thresholds of
[[../wiki/problems/ramsey_theory/E1182/_index|Problem 1182]].
The formalization paragraph on p. 10 says the Lean theorem takes
`BennettBohmanEstimates` as a hypothesis. The paper cites the
estimates of Bennett and Bohman in the written argument.

**Read status.** Claims checked. The statements, outline and discussion of
formalization were read in the Hexagon PDF. The proof and Zenodo Lean
development were not verified.
