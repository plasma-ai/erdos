---
name: primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139
title: "erdos_1139 on gaps between almost-primes"
desc: |
  States that the gaps in the sequence of positive integers with at most
  two prime factors exceed every fixed multiple of the logarithm of the
  index infinitely often.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

In
[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/_index|Lee's development]],
`Erdos1139/Proof.lean`, line 3880,
`Erdos1139Proof.erdos_1139` states the following without hypotheses.
Enumerate the positive integers $n$ with $\Omega(n)\le2$ in increasing
order from $v(0)=1$, counting prime factors with multiplicity. Then

$$
\limsup_{k\to\infty}\frac{v(k+1)-v(k)}{\log(k+1)}=+\infty.
$$

## Proof pointer

The file imports only Mathlib. The construction in `large_holes` uses
residue classes to force two assigned prime factors at each offset,
using squares of reserve primes for uncovered offsets. For arbitrarily
small $\eta>0$ it seeks arbitrarily large $y$ and $N\ge y$ with
$\log(N+1)\le\eta y$ and $\Omega(N+h)>2$ throughout $1\le h\le y$.
The final proof takes $v(k)\le N<N+y<v(k+1)$ and uses $k\le N$.

**Read status.** Claims checked against the registered proof and
`Challenge.lean` on 20 December 2026. The final deduction and the
proof outline were read. The sieve estimates were not checked.

## Bears on

- [[../wiki/problems/primes/E1139/_index|Problem 1139]] with $v(k)=u_{k+1}$.
