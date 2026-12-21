---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_132
title: A power lower bound for the number of rare distances
desc: |
  Davis claims that every sufficiently large set of $n$ planar points
  determines at least $c n^{1/32768}$ distinct distances each occurring
  between one and $n$ times.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** Cinna Davis, in
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved Conjectures]],
[A power lower bound for the number of rare distances in the plane](https://github.com/1337isnot1337/solved-conjectures/blob/ad7901b92474927a7414a019e41f5ddc5289f1ce/results/erdos-132-rare-distances/rate.md),
opening theorem, 11 December 2026. The note has no byline. Its directory
README asks readers to cite Davis, and the repository README at this
revision names Davis and GPT-6.2 Astra as curators. The collection's MIT
license is recorded on the source card. The license file is the same at
this revision and the card's revision.

**Statement.** For an absolute $c>0$ and every sufficiently large $n$,
let $P$ consist of any $n$ distinct points in the Euclidean plane.
If $K$ counts the positive distances attained between one and $n$ times
among unordered pairs of points of $P$, the claimed bound is

$$
K\ge c\,n^{1/32768}.
$$

**Proof pointer.** Sections 1–2 adapt arguments from
[Mehta's proof of divergence](https://doi.org/10.5281/zenodo.24765427).
Take the $J=\lfloor n^{1/16384}\rfloor$ largest distances. In each
distance graph, repeatedly delete vertices of degree at most one.
Under the assumption $K\le\sqrt J$, Sections 3–6 seek to bound the total
number of surviving edges by $O(n)$, using triples of reference points
obtained by lifting to a paraboloid. Section 7 gives a lower bound of
order $n/(K+1)^2$ for each of at least $J-K$ of the graphs, yielding the
claimed exponent.

**Read status.** Claims checked against the theorem in `rate.md` on
2026-12-20. The outline, definitions and final comparison were read.
The argument and the author's calculations were not independently checked.

**Bears on.**

- [[../wiki/problems/distance_problems/E0132/_index|#132]]
  asks for divergence in its second question.
  The proposed rate gives two rare distances for sufficiently large sets.
