---
name: polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_finite
title: "erdos_509_finite: a disk cover of total radius at most two"
desc: |
  A monic polynomial of degree $n\ge1$ has its closed unit lemniscate
  covered by at most $n$ closed disks with positive radii summing to
  at most $2$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-22T02:47:05Z
---

***

## Statement

For every monic $f\in\mathbb C[z]$ of degree $n\ge1$,
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/_index|Gao]]
proves that there are $k\le n$ centers $c_i\in\mathbb C$ and radii $r_i>0$
with

$$
\{z:|f(z)|\le1\}\subseteq\bigcup_{i=1}^k\{z:|z-c_i|\le r_i\},
\qquad \sum_{i=1}^k r_i\le2.
$$

**Source.** `Split509.erdos_509_finite` in `lean/Erdos509.lean`, lines
25–27, with `level` and `Cover` in `lean/Cover.lean`, lines 15 and
105–108. In the Palomar port, `Erdos509.erdos_509_finite` in
`Solution.lean` gives the conclusion directly in Mathlib terms. The
declaration `Erdos509.erdos_509` in `Proof509/Erdos509.lean` gives the
cover with positive summable radii without specifying the disk count.

**Read status.** Claims checked against the original definitions and Lean
statement and the opening theorem in `verified-route.tex`. The
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/verify/replay_receipt|kernel replay]]
and
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 cover both declarations in the port. Only the finite
theorem gives the disk count.

## Proof pointer

The original declaration applies `finite_cover_of_energy` to
`energyComparison_verified`. The manuscript compares a polynomial
potential with an interval model. If one disk fails, the comparison gives
a split with the sum of the two capacities no greater than the starting
bound. The proof transfers this alternative to relatively open and closed
pieces, each of which contains a root. Induction on the number of distinct
roots then bounds the number of disks.

**Bears on.** [[../wiki/problems/polynomials/E0509/_index|Problem 509]].
The theorem gives the requested sum without a connectivity condition.
