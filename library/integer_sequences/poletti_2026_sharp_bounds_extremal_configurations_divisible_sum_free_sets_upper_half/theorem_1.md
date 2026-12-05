---
name: integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/theorem_1
title: "Theorem 1: a dense upper-half set with property P_r starts above (r-1)M/r"
desc: |
  States that a set in the upper half of its maximum M with property P_r and
  at least (1/(r+1) - delta)M members has least member above (r-1)M/r, for M
  at least 128 r^2 (r+1).
created: 2026-12-05T00:03:29Z
updated: 2026-12-05T00:03:29Z
---

***

## Statement

**Theorem 1** (p. 3). Fix an integer $r\ge3$ and put $\delta=1/(2r^2(r+1))$,
$\alpha=1/(r+1)-\delta$ and $T=128r^2(r+1)$. Let $A$ be a nonempty finite set
of positive integers with maximum $M\ge T$ such that $A\subseteq(M/2,M]$, $A$
has property $\mathcal P_r$ and $|A|\ge\alpha M$. Then $\min A>(r-1)M/r$.

Property $\mathcal P_r$ (Section 2, p. 2): for every $a\in A$ and all
$b_1,\ldots,b_r\in A$ with every $b_i>a$, the sum $b_1+\cdots+b_r$ is not a
multiple of $a$. The $b_i$ need not be distinct, and the number of summands is
exactly $r$.

**Source.** P. Poletti, Zenodo DOI 10.5281/zenodo.24760882, version 1.0
(2 December 2026), 7 pp.; Theorem 1 and its proof, pp. 3--4. An AI-assisted
preprint, not peer reviewed (see the
[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|card]]).

**Read depth.** Claims checked: the statement and the definitions were read
clause by clause on the print on 2026-12-04. The proof was also read that day
step by step, each inequality recomputed, and no error was found; that reading
is not a filed check.

## Proof pointer

Pages 3--4, five steps. List the first $K=\lceil\log_2(r+1)\rceil$ members
$a_1<\cdots<a_K$ and let $X_i$ be the members above $a_i$. Since $a_i>M/2$,
reduction modulo $a_i$ is injective on $X_i$, and property $\mathcal P_r$ says
that the $r$-fold sumset of the residues misses $0$. Kneser's theorem, applied
in the quotient of $\mathbb Z/a_i\mathbb Z$ by the stabilizer of that sumset,
bounds the number of residue classes modulo $q_i$ that $X_i$ meets, where
$q_i\ge2$ divides $a_i$ (Step 1). If $a_1\le(r-1)M/r$, the density of $A$
forces $q_1<r$ and puts $X_1$ in one class modulo $q_1$ (Steps 2 and 3); the
same then holds for each $X_i$ and $q_i$ (Step 4). No $q_i$ divides the least
common multiple of the earlier ones, since $a_i$ and $X_i$ would then lie in
the zero class modulo $q_i$; so the common modulus at least doubles at each
step and reaches $r+1$, and $X_K$ is then too sparse for the density assumed
(Step 5).

## Dependencies

Kneser's addition theorem for finite abelian groups, which the paper cites from
Kneser (1953) and Nathanson's book. Nothing else outside the paper.

## Bears on

- [[../wiki/problems/integer_sequences/E0013/_index|Problem 13]]: a step
  toward the exact bound in the upper half for the version with $r\ge3$
  summands, a variant of the problem; it says nothing about two summands.
