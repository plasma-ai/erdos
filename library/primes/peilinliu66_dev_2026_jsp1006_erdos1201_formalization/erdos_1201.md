---
name: primes/peilinliu66_dev_2026_jsp1006_erdos1201_formalization/erdos_1201
title: "erdos_1201 in the JSP-001006 formalization"
desc: |
  States that for every positive epsilon and eta some fixed block length
  gives lower density at least one minus eta for starting points whose
  block has a prime divisor above the specified power of the start.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

The
[[primes/peilinliu66_dev_2026_jsp1006_erdos1201_formalization/_index|submitted development]]
states in `Erdos1201.lean`, `Erdos1201.erdos_1201`, that for each real
$\epsilon>0$ and extended real $\eta>0$ some $k\in\mathbb N$ satisfies

$$
\liminf_{x\to\infty}
\frac{1}{x}\#\{n<x:P(n(n+1)\cdots(n+k))>n^{1-\epsilon}\}\ge1-\eta.
$$

The count is on natural numbers. The file takes the supremum in
$\mathbb N$ of the product's prime divisors. The term $n=0$ does not
affect the density.

## Proof pointer

The proof uses `DyadicDensity` to count starts with a large prime
dividing a shifted term. It transfers that divisor to the product,
allows one exceptional start and passes from an eventual lower bound
to the liminf. The attribution file lists inputs from `plby/lean-proofs`
and `frenzymath/FormalPantheon`.

**Read status.** Claims checked on 20 December 2026. The definition,
theorem and final deduction were read. No build or replay was made.

## Bears on

- [[../wiki/problems/primes/E1201/_index|Problem 1201]] in the lower-density
  reading.
