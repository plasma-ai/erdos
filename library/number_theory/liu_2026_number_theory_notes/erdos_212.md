---
name: number_theory/liu_2026_number_theory_notes/erdos_212
title: Liu's Theorem 1 on planar distances in finitely generated fields
desc: |
  Liu claims that a planar set whose distances lie in one finitely
  generated real field is nowhere dense. For an infinite set he states
  that some line misses at most four points or some circle at most three.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu,
[*Planar distances in finitely generated fields*](https://github.com/peilinliu66-dev/number-theory-notes/blob/9a5d202c80bca172d41f5913a1bfb2f5827eee87/JSP-000196.md),
Theorem 1, version 1, dated 13 December 2026. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5769)
links the note on 12 December UTC. The note states no license and
the [[number_theory/liu_2026_number_theory_notes/_index|collection]]
has no root license file in the version read on 2026-12-20.

## Statement

Let $K\subseteq\mathbb R$ be finitely generated over $\mathbb Q$ and let
$S\subseteq\mathbb R^2$ have $\lVert P-Q\rVert\in K$ for all $P,Q\in S$.
Liu states that $S$ is nowhere dense. If $S$ is infinite, there is a line
missing at most four points of $S$ or a circle missing at most three.

## Proof pointer

In §1 Liu chooses six points of an infinite noncollinear $S$, including a
noncollinear triple. Squared distances recover coordinates over a finitely
generated extension. The product of the six distances lifts the other
points to a double cover of $\mathbb P^1\times\mathbb P^1$. Liu blows up
the 36 crossings of the branch fibers and computes the canonical class.
Theorem C(i) of OpenAI's unrefereed
[*Vojta's conjecture and strong Bombieri–Lang*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L436-L452)
is the input for nondensity on the surface. Sections 2–3 use the curve
case on double covers to restrict the number of branch points and then
count exceptions using reflection in a line or inversion in a circle.

**Read status.** Claims checked against the whole note on 2026-12-20.
The proof and the cited input have not been verified here.

**Bears on.**

- [[../wiki/problems/distance_problems/E0212/_index|Problem 212]] takes
  $K=\mathbb Q$. Nowhere density implies the negative answer.
