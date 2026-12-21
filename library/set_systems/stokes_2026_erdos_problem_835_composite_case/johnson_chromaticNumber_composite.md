---
name: set_systems/stokes_2026_erdos_problem_835_composite_case/johnson_chromaticNumber_composite
title: Stokes's formalization of the composite case
desc: |
  For $k>2$ with $k+1$ composite the Lean theorem states that the
  chromatic number of $J(2k,k)$ exceeds $k+1$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/stokes_2026_erdos_problem_835_composite_case/_index|Stokes]],
`Solution.lean`, `Erdos835Palomar.johnson_chromaticNumber_composite`
(lines 290–294).

**Statement.** Join two $k$-subsets of a $2k$-set when their intersection
has size $k-1$. For every integer $k>2$ with $k+1$ composite, the
development states that this graph requires at least $k+2$ colors.
Lines 298–309 specialize the statement to all odd $k>2$ and to $k=9$.

**Proof pointer.** Lines 276–287 identify the case of equality in the
clique bound for $k>0$ with a coloring using all $k+1$ colors inside
every $(k+1)$-set. For each $1\le j\le k$, `color_count` counts the
$k$-subsets of one color inside a $(k+j)$-set, forcing
$k+1\mid\binom{k+j}{j}$. The lemma `not_dvd_choose` contradicts this
at $j=p$ for a prime divisor $p<k+1$ of $k+1$.

**Read status.** Claims checked in the challenge and solution files.
The last proof steps were read, without checking the proof or building
the development.

## Bears on

- [[../wiki/problems/set_systems/E0835/_index|Problem 835]].
  The exclusion leaves the case of
  prime $k+1$ open.
