---
name: distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_1
title: "Theorem 1: the exponent for four points with a repeated distance"
desc: |
  The authors claim that the maximum $f(n)$ is strictly less than
  $n^{3+\varepsilon}$ for all sufficiently large $n$ for each positive
  $\varepsilon$, and that its logarithmic exponent tends to three.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Howe, Huffman, Kohlmeyer and Kruer,
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/_index|Repeated distances in planar four-point sets]],
Theorem 1, p. 1. The deduction from Theorem 2 is on p. 3.

**Statement.** For $P\subset\mathbb R^2$ finite, count once each four-element
subset with fewer than six distinct distances. Equal lengths on two
different pairs with a common endpoint qualify. Let $f(n)$ be the maximum
count over all $n$-point sets. For every $\varepsilon>0$ the authors claim
there is $N(\varepsilon)$ such that

$$
f(n)<n^{3+\varepsilon}\quad(n\ge N(\varepsilon)),\qquad
\lim_{n\to\infty}\frac{\log f(n)}{\log n}=3.
$$

This answers the exponent question in
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]].

**Proof pointer.** Apply
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/theorem_2|Theorem 2]]
with $\varepsilon/2$ in the upper bound of
[[distance_problems/howe_et_al_2026_repeated_distances_planar_four_point_sets/lemma_2_1|Lemma 2.1]].
The remaining power of $n$ absorbs the constant. The grid lower bound
gives the other inequality for the limit.

**Formalization.** `Erdos1087/Solution.lean` states the big-O form in
`Erdos1087.erdos_1087`. `Erdos1087/Exponent.lean` gives the strict bound
and limit, and `ErdosPurdy.answer` uses the unordered-pair definition of
`Erdos1087/Specification.lean`. In `Bridge.lean`, `Challenge1087.certified`
uses the equivalent count with fewer than six distinct distances.

**Read status.** Claims checked on 20 December 2026. Read the statement
and reduction on the print, the Lean targets and their final deductions.
The proofs of the inputs were not verified or replayed.
