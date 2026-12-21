---
name: analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/sublevel_measure_lower_bound
title: "sublevel_measure_lower_bound: a pointwise length bound"
desc: |
  States that each admissible polynomial has a real unit sublevel set of
  length at least 229/125.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

## Statement

For every monic $f\in\mathbb R[X]$ with $f\ne1$ and with the number of
roots in $[-1,1]$, counted with multiplicity, equal to $\deg f$,
[[analysis/umaru_2026_certified_lower_bound_erdos_problem_1038/_index|Umaru]]
claims

$$
\left|\{x\in\mathbb R:|f(x)|<1\}\right|\ge\frac{229}{125}.
$$

**Source.** `Erdos1038.sublevel_measure_lower_bound`, lines 57–79 of
`Erdos1038LowerBound.lean` in the edition registered with Palomar, v1.

**Read status.** Claims checked against the Lean source. The top-level
proof was read without verifying the imported lemmas or building the code.

## Proof pointer

The proof reflects the polynomial if needed, preserving the volume.
Below length $2$, `canonical_decomp` gives a lower estimate of the form
$a+b+R+s_{\rm in}$. The first certificate gives $a+b+R>357/200$.
A sum at most $229/125$ would force $s_{\rm in}\le47/1000$, the range
treated by `stage2_contradiction`.

**Bears on.** [[../wiki/problems/analysis/E1038/_index|Problem 1038]].
The root count enforces the full restriction on the roots, and $1$ is
the only constant monic polynomial.
