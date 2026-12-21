---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_66
title: Davis on prescribed logarithmic representation counts
desc: |
  Davis claims that the ordered two-sum count can approach $c\log n$
  with vanishing relative error from either prescribed side for every $c>0$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis,
[*Erdős’s logarithmic representation problem*](https://github.com/1337isnot1337/solved-conjectures/blob/66062219faab4da8203f4a34f30746acde3b7f36/research/erdos-66-logarithmic-bases/limit/README.md),
the unnumbered Theorem in the `limit` directory, 11 December 2026, in
[[additive_combinatorics/davis_2026_solved_conjectures/_index|Solved conjectures]].
The manuscript has no byline. The
[project page](https://itsdavis.com/solved-conjectures/results/erdos-66-logarithmic-bases/)
credits OpenAI Codex and Cinna Davis as curators. The repository's `LICENSE`
at that revision gives the MIT license, read on 2026-12-20.

**Statement.** For each real $c>0$, Davis claims a set $A$ of positive
integers for which the ordered count, including a diagonal pair once, obeys

$$
r_A(n)=\#\{(a,b)\in A^2:a+b=n\}\sim c\log n
$$

through all positive integers. One can require $r_A(n)\le c\log n$ for
all sufficiently large $n$, or choose a set with $r_A(n)\ge c\log n$
for all sufficiently large $n$.

**Proof pointer.** The proof guide uses quadratic curves to restrict the low
digits of summands in each dyadic interval. A coloring separates symmetric
roots. This lets many targets share a short list of pairs of random choices.
The guide cites the project's earlier argument using rotations of rows and
its work on Ruzsa's stability question, and the coloring method of Shi and
Dong. In
[Sections 4–5 of the conclusion](https://github.com/1337isnot1337/solved-conjectures/blob/66062219faab4da8203f4a34f30746acde3b7f36/research/erdos-66-logarithmic-bases/limit/finish.md),
the means for the two possible largest stages of a summand combine to give
$c\log n+o(\log n)$. The argument chooses multipliers tending to one from the
required side to absorb the errors in the one-sided estimates.

**Read status.** Claims checked on 2026-12-20. The theorem, proof guide
and closing argument were read. The preceding estimates and the author's
finite checks were not verified.

**Bears on.**

- [[../wiki/problems/additive_bases/E0066/_index|Problem 66]], with the
  additional choice of the limit and the eventual inequality.
