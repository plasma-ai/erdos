---
name: problems/analysis/E0973
title: Problem 973
desc: |
  Asks whether there is $C>1$ such that, for every $n\geq 2$, some complex
  $z_1=1,z_2,\ldots,z_n$ with $\lvert z_i\rvert\geq 1$ satisfy
  $\lvert\sum_iz_i^k\rvert<C^{-n}$ for all $2\leq k\leq n+1$.
tags:
- Analysis
status: solved
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:19:32Z
---

# Problem 973

[[problems/analysis/_index|..]]

[[problems/analysis/E0973/claims/_index|claims/]]: The 2 claim pages of Problem 973, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Does there exist a constant $C>1$ such that, for every $n\geq 2$,
there exists a sequence $z_i\in \mathbb{C}$ with $z_1=1$ and $\lvert z_i\rvert
\geq 1$ for all $1\leq i\leq n$ with

$$
\max_{2\leq k\leq n+1}\left\lvert \sum_{1\leq i\leq n}z_i^k\right\rvert < C^{-n}?
$$

**Status.** No.
[[problems/analysis/E0973/claims/2026_07_15_luo_yang_zhu|Luo, Yang and Zhu]]
show that for each fixed $C>1$ and all sufficiently large $n$, the
maximum exceeds $C^{-n}$ for every tuple with $|z_j|\ge1$, even without
$z_1=1$.

**Source.** [erdosproblems.com/973](https://www.erdosproblems.com/973), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #973,
https://www.erdosproblems.com/973.

**References.**

- [Er92f] Erdős, L., On some problems of P. Turán concerning power sums of
  complex numbers. Acta Math. Hungar. (1992), 11-24.
- [Ha74] Hayman, W. K., Research problems in function theory: new problems.
  (1974), 155-180.
- [Tu84b] Turán, Paul, On a new method of analysis and its applications. (1984),
  xvi+584.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/83397bad317ac2cf180ffd418f791b8613d1a78f/FormalConjectures/ErdosProblems/973.lean)
(the linked commit, main on 2026-10-07), which marks the problem
research solved with the answer no, citing Luo, Yang and Zhu, and leaves its
proof unfilled.

## Current assessment

The erdosproblems.com formulation (accessed 2026-09-04) asks for a constant
$C>1$ such that, for every $n\ge2$, some $z_1,\ldots,z_n$ with $z_1=1$ and
$|z_i|\ge1$ have every power sum of index $2$ to $n+1$ below $C^{-n}$ in
modulus. The erdosproblems.com commentary records the background: Erdős had such
an exponentially small construction when the points are instead confined to the
closed unit disk, with $C$ about $1.32$, and L. Erdős [Er92f] located that
minimum between $1.746^{-n}$ and $1.745^{-n}$, while Turán's theorem [Tu84b]
bounds the maximum below by $(2e)^{-(1+o(1))n}$ when every point has modulus at
least one. Turturean's unpublished manuscript of April 2026
(<https://github.com/davidturturean/erdos-973>), which Luo, Yang and Zhu cite,
claims that the normalized infimum of the maximum is at least
$\exp(-(0.0597505\ldots+o(1))n)$, so that any admissible constant would satisfy
$C\le 1.06157\ldots$. Its verification appendix records a gap in the proof
of its numerical lemma, also noted in the first version of the paper by
Tan, Wang, Huang and Chen.

**The exterior bound.** For every fixed $\lambda>0$ the maximum exceeds
$e^{-\lambda n}$ for all large $n$. Thus its infimum has $n$th root
tending to one with or without $z_1=1$. Plasma AI's
[[problems/analysis/E0973/claims/2026_07_15_luo_yang_zhu|reconstruction]]
combines Luo, Yang and Zhu's normal-family argument with the residual
polynomial $F'-F'(0)F$ of Tan, Wang, Huang and Chen, where
$F(t)=\prod_j(1-z_jt)$.
Exponential smallness of the power sums would make $F'/(nF)$ approach a
constant along a subsequence on a disk outside the unit circle. Any
locally uniform limit on $|t|>1$ would then vanish throughout that region.
Yet $F'/(nF)$ integrates to $2\pi i$ around $|t|=2$ for every $n$.

[[problems/analysis/E0973/claims/2026_08_03_tan_wang_huang_chen|Tan, Wang, Huang and Chen]]
claim the sharper lower bound $\exp(-(1+o(1))\sqrt n\log n)$ in the
third version of their preprint. Their claim rests on a lower bound for
the normalized residual of polynomials with constant term one and all
zeros in the closed unit disk.
The negative answer above requires no such estimate.

The search covered the erdosproblems.com page, thread and proof-claims
tab, both arXiv records, the formal-conjectures file, Luo, Yang and Zhu's
code and the Palomar record of Linmiao Xu's Lean proof. No Lean proof
was built or audited here.
