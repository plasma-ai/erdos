---
name: ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/theorem_7_6
title: Theorem 7.6 on twenty levels
desc: |
  Bhattacharjee, Mandal and Bhattacharya claim a monochromatic sublattice
  of size at least $11n/20$ in every two-coloring of the power set.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[ramsey_theory/bhattacharjee_mandal_bhattacharya_2026_monochromatic_union_closed_families/_index|Bhattacharjee, Mandal and Bhattacharya]],
Zenodo v5, paper/Erdos.pdf, §7.2, Theorem 7.6, p. 28.

**Statement.** For $n\ge1$ write $n+1=20q+r$ with $0\le r<20$ and let
$e$ equal one if $r\ge12$ and zero otherwise. In every red-blue coloring
of the subsets of an $n$-set the authors claim a red sublattice and a blue
sublattice, either possibly empty, of total size at least $n+1+2q+e$.
The larger one gives

$$
f(n)\ge\left\lceil\frac{n+1+2q+e}{2}\right\rceil\ge\frac{11n}{20}.
$$

**Proof pointer.** The proof on p. 30 uses intervals of twenty levels
with two extra members per interval and one further gain for twelve
remaining levels. The twenty-level step in Lemma 7.7 uses a computer
check of 5,308,416 patterns.

**Read status.** Claims checked. The statement was read against the
printed page and the proof sampled. The computation was not repeated.

**Bears on.** This bounds the lattice parameter of
[[../wiki/problems/ramsey_theory/E1183/_index|Problem 1183]].
