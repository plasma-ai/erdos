---
name: set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_2
title: Theorem 1.2 on powers of two
desc: |
  The construction claims an unrestricted covering threshold of at
  most $d+1217$ on $2^d$ points for sufficiently large multiples of $100$.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

[[set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/_index|Howe, Huffman, Kohlmeyer and Kruer]],
Theorem 1.2 (p. 2), and `Erdos624/Construction.lean`, `constant_gap_colouring`.

**Statement.** For every sufficiently large positive multiple $d$ of
$100$, on a set $X$ of size $2^d$ the authors claim a map
$f:\mathcal P(X)\to X$ for which every $Y\subseteq X$ of size at least
$d+1217$ satisfies $f(\mathcal P(Y))=X$. The Lean declaration takes
$d=100k$ with $k\ge2000$.

**Proof pointer.** The closing proof in “Coverage and the bounded gap”
groups nonempty subsets by their least element. For a suitable choice of
that element in a given $Y$, the even subsets of the remaining suffix are
colored by the linear labels. A simultaneous assignment on odd subsets of
the suffix supplies the missing colors.

**Read status.** Claims checked on pp. 2 and 6 and in the Lean
declaration. The last assembly step was read. The estimates that produce
the labels and the assignment were not verified.

## Bears on

- [[../wiki/problems/set_systems/E0624/_index|Problem 624]].
  These ground-set sizes alone would
  refute the proposed limit.
