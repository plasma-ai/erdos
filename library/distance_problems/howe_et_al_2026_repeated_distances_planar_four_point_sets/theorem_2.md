---
name: distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2
title: "Theorem 2: the bound on isosceles triples"
desc: |
  The paper bounds the number of isosceles triples with a marked apex
  by $O_\varepsilon(n^{2+\varepsilon})$ for every $\varepsilon>0$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T04:15:29Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/_index|Repeated distances in planar four-point sets]],
Theorem 2, p. 1. Sections 1.1–1.2 outline the argument on p. 2.
The proof runs through §§3–10, pp. 3–16.

**Statement.** For $n$ distinct points in the Euclidean plane, count
$(x,\{y,z\})$ with three different points and $|x-y|=|x-z|$. The base
is unordered and the apex is marked, so an equilateral triangle contributes
three and a collinear triple with a midpoint contributes one. The maximum
$M(n)$ over such point sets satisfies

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
OpenAI's
[[distance_problems/openai_2026_weak_pinned_planar_distance_theorem/_index|weak pinned planar distance theorem]].
At unbounded arithmetic scale, transport on trees contradicts a lower
bound on the variance of distances. At bounded scale, a degenerating
family of fractional linear maps would force a nonatomic probability
measure to be a point mass.

**Read status.** Proof verified for the uniform triple bound in the
[[../wiki/problems/distance_problems/E1087/claims/evidence/verify/whole_claim/_index|graded review for Problem 1087]].
The proof establishes the estimates for the new sampling weights
directly. The review checks the external statements on real closed
fields, the product formula, interpolation and weak convergence as
used here. It does not verify the earlier paper as a whole. The
parts of `ProofGuide.md` read separately describe a finite walk in
the Lean argument in place of Section 7's spectral step.
