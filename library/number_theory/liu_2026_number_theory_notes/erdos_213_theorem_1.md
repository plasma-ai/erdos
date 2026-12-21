---
name: number_theory/liu_2026_number_theory_notes/erdos_213_theorem_1
title: Liu's Theorem 1 on local square classes of squared distances
desc: |
  Liu claims a bound of order $r^7$ over a fixed real number field when
  each point sees at most $r$ square classes and every line and circle
  misses enough points.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Source.** Peilin Liu,
[*Local square classes of squared distances in planar point sets*](https://github.com/peilinliu66-dev/number-theory-notes/blob/3f1444376828dc6dea089a94b5c1e260891f6c37/JSP-000197.md),
Theorem 1, version 1, dated 13 December 2026 and
[posted](https://github.com/TheJustinSunPrize/awards/pull/5772)
on 12 December UTC. The note states no license and the
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
has no root license file in the version read on 2026-12-20.

## Statement

Let $K\subseteq\mathbb R$ be a number field. Liu claims there is a
constant $C_K$ with the following property. Suppose $r\ge1$ and
$S\subseteq\mathbb R^2$ is finite with all squared distances in $K$.
For each $A\in S$, the nonzero values $\lVert P-A\rVert^2$ for $P\in S$
must represent at most $r$ classes in $K^\times/(K^\times)^2$. The
classes may depend on $A$. If each line misses at least five points of
$S$ and each circle misses at least four, then $|S|\le C_K r^7$.

## Proof pointer

Section 1 uses Theorem C(i) of OpenAI's unrefereed
[*Vojta's conjecture and strong Bombieri–Lang*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L436-L452)
to supply the Lang hypothesis for the uniformity theorems of Hassett
and Caporaso, Harris and Mazur. In §2 four fixed points allow at most
$r^4$ choices of twists of a surface. Its projected components give
$O_K(r^4)$ points or curves of bounded degree. On each curve §3 uses
three more distance functions to count at most $r^3$ twists of a double
cover, bounding the contribution by $O_K(r^3)$ points.

**Read status.** Claims checked against the whole note on 2026-12-20.
The proof and its inputs have not been verified here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0213/_index|Problem 213]] uses
  the specialization to $r=1$ in
  [[number_theory/liu_2026_number_theory_notes/erdos_213|Corollary 2]].
