---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1201
title: "erdos_1201 on the largest prime factor of a block"
desc: |
  Mira Leung claims the lower-density bound for every positive epsilon
  and eta in Lean, including the case epsilon equals one half.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Mira Leung, *Proof of Erdős Problem 1201 (Greatest Prime Factor of
Consecutive Products)*,
[Lean package](https://github.com/miraleung/formal-conjectures-proofs/tree/c1c94d8ad5cf4b2b9718d0fc8488249825257322/erdos-1201)
in
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures proofs]],
registered on 12 December 2026 as
[PALOMAR-2026-12-12-000012, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-12-000012&version=1).
The registry lists Apache-2.0, also printed in `Solution.lean`, read
on 20 December 2026.

In `erdos-1201/Solution.lean`, `Erdos1201.erdos_1201` states that
for each real $\epsilon>0$ and extended real $\eta>0$ there is a fixed
$k\in\mathbb N$ with

$$
\liminf_{x\to\infty}\frac{1}{x}
\#\{n<x:P(n(n+1)\cdots(n+k))>n^{1-\epsilon}\}\ge1-\eta.
$$

The definition in `Erdos1201/Defs.lean` uses the supremum of prime
divisors in $\mathbb N$. The count starts at zero, which contributes
nothing. The file specializes the result to $\epsilon=1/2$.

## Proof pointer

`Ws54Assembly.lean`, `erdos_1201_proof`, applies the reduction in
`Ws54Reduction.lean` to a bound on exceptional starts in $[X,2X)$.
The reduction uses $\min(\epsilon,1/8)$ to stay in the range of the
dyadic estimate. The argument uses short-interval variance estimates.

**Read status.** Claims checked. The definition and theorem were read
against `Challenge.lean` on 20 December 2026, together with the last
step and the dyadic reduction. No build or replay was made here.

## Bears on

- [[../wiki/problems/primes/E1201/_index|Problem 1201]] in its modified form.
