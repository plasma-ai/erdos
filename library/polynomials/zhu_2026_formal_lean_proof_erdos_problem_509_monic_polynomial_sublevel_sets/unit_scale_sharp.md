---
name: polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/unit_scale_sharp
title: "unit_scale_sharp: finite covers at unit scale"
desc: |
  Claims that for every real C below two some closed unit lemniscate
  requires total radius greater than C for any finite disk cover.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

For each $C<2$,
[[polynomials/zhu_2026_formal_lean_proof_erdos_problem_509_monic_polynomial_sublevel_sets/_index|Zhu]]
claims that some monic polynomial $p\in\mathbb C[z]$ of degree at
least one has the following property. Every finite family of closed disks
of strictly positive radii covering $\{z:|p(z)|\le1\}$ has sum of radii
greater than $C$. There is no restriction on the number of disks.

**Source.** `Erdos509.unit_scale_sharp` in `Erdos509Proof/Sharp.lean`,
v1.1.1. The definition of `closedSublevel` is in
`Erdos509Proof/Target.lean`.

**Read status.** Claims checked against the declaration and definition.
The construction and final deduction were read. No proof check was made.

## Proof pointer

For $\max(0,C/2)<a<1$, `interval_poly` iterates monic quadratics to obtain
a polynomial of modulus at most one on $[-2a,2a]$. The proof projects
the disks to intervals covering that segment, which requires a sum of
radii at least $2a$.

**Bears on.** [[../wiki/problems/polynomials/E0509/_index|Problem 509]].
This concerns the constant uniform over all degrees.
