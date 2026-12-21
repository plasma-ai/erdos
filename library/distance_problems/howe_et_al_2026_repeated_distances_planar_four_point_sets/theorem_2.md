---
name: distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2
title: "Theorem 2: the bound on isosceles triples"
desc: |
  The paper claims $O_\varepsilon(n^{2+\varepsilon})$ triples with an
  apex equidistant from two other points, for every $\varepsilon>0$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/_index|Repeated distances in planar four-point sets]],
Theorem 2, p. 1. Sections 1.1–1.2 outline the argument on p. 2.

**Statement.** For $n$ distinct points in the Euclidean plane, count
$(x,\{y,z\})$ with three different points and $|x-y|=|x-z|$. The base
is unordered and the apex is marked, so an equilateral triangle contributes
three and a collinear triple with a midpoint contributes one. The maximum
$M(n)$ over such point sets is claimed to satisfy

$$
M(n)\ll_\varepsilon n^{2+\varepsilon}
\qquad\text{for every }\varepsilon>0.
$$

This is the triple estimate used in the paper's answer to
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]].

**Proof pointer.** Section 3 assumes $M(n)/n^{2+\delta}$ is unbounded for
some fixed $\delta>0$ and takes a sequence of record values. Given the
perpendicular bisector of a base, the apex and one endpoint can be sampled
independently. Sections 4–7 use this to compare overlaps for the weighted
sample with those for uniform pairs. Sections 8–10 adapt arguments from
OpenAI's weak pinned planar distance theorem, treating bounded and
unbounded arithmetic scales separately. `ProofGuide.md` describes a
finite walk in the Lean argument in place of Section 7's spectral step.

**Read status.** Claims checked on 20 December 2026. Read the printed
statement, the proof outline, the start of Section 3 and parts of the
formal proof guide. The proof was not verified.
