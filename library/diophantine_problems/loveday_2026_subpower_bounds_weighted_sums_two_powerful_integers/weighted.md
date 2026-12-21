---
name: diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/weighted
title: "Theorem: weighted sums of two powerful integers"
desc: |
  Loveday claims a single threshold depending only on $\varepsilon$ for
  the bound $n^\varepsilon$ on the number of positive powerful solutions
  of $uP+vQ=n$ with arbitrary positive integer weights.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

[[diophantine_problems/loveday_2026_subpower_bounds_weighted_sums_two_powerful_integers/_index|Loveday's expanded preprint]],
Theorem at the start of the proof. For every real $\varepsilon>0$ there
is $N_\varepsilon$ such that for all integers $n\ge N_\varepsilon$ and
all positive integers $u,v$,

$$
\#\{(P,Q)\in\mathbb Z_{>0}^2:P,Q\text{ powerful},\ uP+vQ=n\}
\le n^\varepsilon.
$$

Here $1$ is powerful and order matters. For $u=v=1$ this gives the
positive count in
[[../wiki/problems/diophantine_problems/E0943/_index|Problem 943]].

## Proof pointer

Steps ⟨1⟩1–4 group representations by $g=\gcd(uP,vQ)$, then write the
reduced summands as $cx^2,dy^2$ by extracting squares at primes outside
$nuv$. For large $cd$, several fractions with the same denominator
$n/g$ yield a tuple summing to zero by telescoping. Interpolation lets
one avoid the exceptional polynomial in OpenAI's sharp higher abc
estimate if there are enough fractions. The resulting height bound
contradicts the saving in the product of distinct primes. For small
$cd$, a slope modulo $n/g$ identifies a solution for fixed $c,d$.
The argument counts slopes by a divisor of $n/g$ and one of two
residue ranges.

In `E943/Theorems.lean`, `Erdos943.weighted` applies
`E943.weighted_with_endpoints` to `E943.fromOpenAI`, which specializes
`sharp_higher_abc` to the rationals in `E943/SharpDependency.lean`.
The case of unit weights is `Erdos943.ordered_powerful_pairs`.

**Read status.** Claims checked. The printed theorem and key steps,
the definitions in `E943/Statement.lean` and the indicated Lean statements
were read at `v1.1.0-preprint` on 2026-12-20. No proof was verified here.
