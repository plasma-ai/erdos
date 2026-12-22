---
name: primes/lee_2026_erdos_problem_1139_unbounded_gaps/erdos_1139
title: "erdos_1139 on gaps between almost-primes"
desc: |
  For every $B>0$ infinitely many consecutive gaps in the sequence of
  positive integers with at most two prime factors counted with
  multiplicity exceed $B$ times the logarithm of the index.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T03:05:59Z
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
using squares of reserve primes for uncovered offsets. For each
$0<\eta\le1$ it gives arbitrarily large $y$ and $N\ge y$ with
$\log(N+1)\le\eta y$ and $\Omega(N+h)>2$ throughout $1\le h\le y$.
The final proof takes $v(k)\le N<N+y<v(k+1)$ and uses $k\le N$ to
bound $\log(k+1)$ by $\eta y$. For $k\ge1$ the ratio exceeds $1/\eta$.
Such indices occur arbitrarily late since $N\ge y$.

**Read status.** Proof verified for the registered theorem. On 2026-12-22
Plasma AI rebuilt the Mathlib port on Lean `v4.35.0`. Comparator accepted
the solution against `Challenge.lean` and the
[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/verify/replay_receipt|kernel replay]]
checked the entire dependency closure. The
[[primes/lee_2026_erdos_problem_1139_unbounded_gaps/evidence/verify/statement_fidelity/grade|graded statement review]]
confirms the multiplicity convention and the exact shift of index.

## Bears on

- [[../wiki/problems/primes/E1139/_index|Problem 1139]] with $v(k)=u_{k+1}$.
