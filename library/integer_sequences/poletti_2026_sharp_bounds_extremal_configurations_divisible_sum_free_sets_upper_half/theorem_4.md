---
name: integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_4
title: "Theorem 4: a dense upper half leaves no member in the lower half"
desc: |
  States that a set with property P_r and maximum M at least 128 r^2 (r+1)
  whose part in (M/2, M] has at least (1/(r+1) - delta)M members has no
  member at most M/2.
created: 2026-12-05T00:03:29Z
updated: 2026-12-05T00:03:29Z
---

***

## Statement

**Theorem 4** (p. 6). Fix an integer $r\ge3$ and put $\delta=1/(2r^2(r+1))$,
$\alpha=1/(r+1)-\delta$ and $T=128r^2(r+1)$. Let $A$ be a nonempty finite set
of positive integers with maximum $M\ge T$ and property $\mathcal P_r$ (no
member divides a sum of exactly $r$ strictly larger members, repetitions
allowed), and let $X=A\cap(M/2,M]$. If $|X|\ge\alpha M$, then $A=X$.

The paper's closing paragraph (p. 6) draws the consequence for sets that are
not confined to the upper half: for $M\ge T$, a set with property
$\mathcal P_r$ and more than $\lceil M/(r+1)\rceil$ members has fewer than
$\alpha M$ members in $(M/2,M]$ and so more than $\delta M$ members in
$[1,M/2]$. The paper adds that this does not rule such a set out.

**Source.** P. Poletti, Zenodo DOI 10.5281/zenodo.24760882, version 1.0
(2 December 2026), 7 pp.; Theorem 4, its proof and the closing paragraph,
p. 6. An AI-assisted preprint, not peer reviewed (see the
[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|card]]).

**Read depth.** Claims checked: the statement and the closing paragraph were
read clause by clause on the print on 2026-12-04. The proof was also read that
day step by step, each inequality recomputed, and no error was found; that
reading is not a filed check.

## Proof pointer

Page 6, four steps. The set $X$ has maximum $M$ and property $\mathcal P_r$,
so
[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_2|Theorem 2]]
bounds the number $H$ of integers missing from $X$ between $b=\min X$ and $M$
by $2d+1$, where $d=\lceil M/(r+1)\rceil-|X|\le\delta M+1$. With so few gaps,
every integer of $[2b+2H,2M-2H]$ is a sum of two members of $X$: such an
integer has at least $2H+1$ representations as a sum of two integers of
$[b,M]$, and at most $2H$ of them use a missing integer. Adding $j$ copies of
$M$ and $r-2-j$ copies of $b$ for $0\le j\le r-2$ gives overlapping intervals
whose union $[rb+2H,rM-2H]$ lies in the $r$-fold sumset of $X$ and has length
at least $M/2$. A member $a\le M/2$ of $A$ would have a multiple in that
interval, a sum of $r$ members of $X$, all larger than $a$.

## Dependencies

[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_2|Theorem 2]]
of the same paper, and through it Theorem 1.

## Bears on

- [[../wiki/problems/integer_sequences/E0013/_index|Problem 13]]: for the
  version with $r\ge3$ summands, a variant of the problem, a set larger than
  $\lceil M/(r+1)\rceil$ could not be dense in its upper half; whether such a
  set exists is left open by the paper.
