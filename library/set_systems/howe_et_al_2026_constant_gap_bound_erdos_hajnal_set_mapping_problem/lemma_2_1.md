---
name: set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/lemma_2_1
title: Lemma 2.1 on requiring the image to lie outside the input
desc: |
  Forcing each proper subset to map outside itself raises the least
  covering threshold by at most one.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Lemma 2.1 (p. 2).

**Statement.** For $|X|=n\ge1$ let $H_0(n)$ be the least nonnegative $h$
such that some map $\mathcal P(X)\to X$ takes all values on the subsets
of every $Y\subseteq X$ with $|Y|\ge h$. Define $H(n)$ in the same way
using only proper subsets $A$ of $X$ and requiring $f(A)\notin A$.
The lemma states $H_0(n)\le H(n)\le H_0(n)+1$.

**Proof pointer.** Extend the restricted map to $X$ arbitrarily. In the
opposite direction change each forbidden image to a permitted one. For
$|Y|\ge H_0(n)+1$ a witness for color $c$ can be found inside
$Y\setminus\{c\}$. Its value survives the change.

**Read status.** Claims checked on p. 2. The short argument
and the statement of `repair_covers` in `Erdos624/OriginalConvention.lean`
were read. No Lean check was made here.

## Bears on

- [[../wiki/problems/set_systems/E0624/_index|Problem 624]].
  The two versions have the same answer
  to the question of divergence.
