---
name: polynomials/gao_2026_disk_covers_polynomial_lemniscates/erdos_509_sharp
title: "erdos_509_sharp: no smaller uniform constant"
desc: |
  States that every bound below two fails for some monic polynomial,
  even for summable families of closed disks.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

For each real $b<2$,
[[polynomials/gao_2026_disk_covers_polynomial_lemniscates/_index|Gao]]
claims that some nonconstant monic $f\in\mathbb C[z]$ has the following
property. No family of closed disks with positive summable radii of sum
at most $b$ covers $\{z:|f(z)|\le1\}$. The index set can be arbitrary.

**Source.** `Erdos509.erdos_509_sharp`, `lean/Sharp.lean`, with
`Erdos509.BoundedDiscCover` in `lean/Erdos509.lean`. The Palomar port
states the same claim in `Challenge.lean`.

**Read status.** Claims checked against the original declaration and
cover structure and the port's target. The construction and projection
argument were read without checking the proof.

## Proof pointer

Choose $\max(0,b/2)<a<1$. The lemma `dyadic` uses iterated monic
quadratics to give a monic polynomial bounded by $2a^{2^k}$ on
$[-2a,2a]$. For large $k$ this segment lies in the lemniscate. Projection
of a cover to the real line gives a sum of radii at least $2a>b$.

**Bears on.** [[../wiki/problems/polynomials/E0509/_index|Problem 509]].
Sharpness is uniform over all degrees.
