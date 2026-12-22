---
name: additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790
title: Bounds for subsets with no element equal to a sum of distinct others
desc: |
  Korsky's lower bound and the upper bound of Choi, Komlós and Szemerédi
  differ by a factor of order $\log n$.
created: 2026-12-22T04:37:10Z
updated: 2026-12-22T04:37:10Z
---

***

**Statement.** A finite set $B\subseteq\mathbb Z$ is sum-free here if
for every $a\in B$ and every $S\subseteq B\setminus\{a\}$ with $|S|\ge2$,
$\sum_{x\in S}x\ne a$. For $n\in\mathbb N$, write $l(n)$ for the largest
integer $k$ between $0$ and $n$ such that every set $A$ of $n$ integers
contains a sum-free $B\subseteq A$ with $|B|\ge k$. All logarithms are natural.

Korsky's lower bound in the form `Erdos790Short.lower` is

$$
l(n)\ge\frac{n}{1024(\log n)^2}\qquad(n\ge2).
$$

The upper bound of Choi, Komlós and Szemerédi, `OMA.E790.main`, states
that for some real $C>0$ and all sufficiently large $n$,

$$
l(n)\le C\frac{n}{\log n}.
$$

The other three declarations concern the same function.

- `OMA.ratio` states that $l(n)/\sqrt n\to+\infty$ as $n\to\infty$.
- `OMA.disproof` denies the existence of a real $c>0$ for which
  $l(n)<n^{1-c}$ for all sufficiently large $n$.
- `OMA.near_linear` states that for every real $\varepsilon>0$ there is
  an $N$ such that $l(n)\ge n^{1-\varepsilon}$ for every $n\ge N$.

**Source.** The [[additive_combinatorics/left_to_solve_2026_erdos_790_lean/_index|Left to Solve development]]
uses `Erdos790.DistinctSubsetSumFree`, `Erdos790.Guarantees` and
`Erdos790.l` from `FormalConjectures/ErdosProblems/790.lean`, lines 44–54.
The proof files have prefix `proofs/Erdos790.erdos_790.`.
In `parts.iii.lean`, lines 271–272 state `l_lower_log_sq`, given the public
name `Erdos790Short.lower` in the comparison, and line 338 states
`OMA.disproof`. In `variants.upper_bound.lean`, line 291 states the upper
bound. Line 338 of `parts.ii.lean` and of `variants.near_linear.lean`
declares `OMA.solution` in each file. The comparison names them
`OMA.ratio` and `OMA.near_linear` respectively.

**Bears on.** These are the two estimates used in
[[../wiki/problems/additive_combinatorics/E0790/claims/2026_09_13_korsky|Korsky's claim]]
and the two subsidiary questions in
[[../wiki/problems/additive_combinatorics/E0790/_index|Problem 790]].
Of the two estimates in the 1975 theorem of Choi, Komlós and Szemerédi,
this page includes only the upper bound.
The estimates leave a logarithmic factor between the bounds.
