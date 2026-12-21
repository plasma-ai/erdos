---
name: integer_sequences/paliy_2026_erdos_problem_708/unrestricted
title: Paliy's square-root saving
desc: |
  Claims that the difference between twice the number of inputs and the
  worst minimum cover size has order the square root of that number.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

## Statement

For each $n\ge1$, let $g(n)$ be the maximum over $n$-element sets $A$ of
integers at least two and intervals $I$ of $\max A$ consecutive integers of
the least $|B|$ with $B\subseteq I$ and $\prod_{a\in A}a\mid\prod_{b\in B}b$.
Paliy claims that some absolute $c>0$ gives, for all $n\ge1$,

$$
2n-\sqrt{6n}+\tfrac12 < g(n)\le 2n-c\sqrt n.
$$

In particular $2n-g(n)=\Theta(\sqrt n)$.

**Source.** [[integer_sequences/paliy_2026_erdos_problem_708/_index|Paliy]],
[SquareRoot.pdf](https://github.com/DenisUkranian/erdos-708-research/blob/5017d6d7d9e848d15a00579adc0751a67d37785e/paper/SquareRoot.pdf),
Theorem 1, p. 1. The order statement is
`Erdos708.IntegralBound.Root.unrestricted` in
[RootConclusion.lean](https://github.com/DenisUkranian/erdos-708-research/blob/5017d6d7d9e848d15a00579adc0751a67d37785e/lean/src/RootConclusion.lean).
The Lean `g` in `StrictBound.lean` uses positive intervals. The paper gives
the sign reduction on p. 1. The declarations `tau_attained` in
`StrictBound.lean` and `g_isGreatest` in `StrictResult.lean` address
attainment of the two extrema.

**Proof pointer.** Section 2 uses a construction with two ranges of
primes for the lower bound. For the upper bound Paliy uses the
[[integer_sequences/paliy_2026_erdos_problem_708/strict_cover_signed|strict bound]]
and argues that too small a saving forces many inputs to be products of
two primes of high weight. A sieve bounds the number of such pairs.
`RoughFinal.lean` derives `squareRootLaw` from `rough_quotients`.

**Read status.** Claims checked against the print and the Lean order
statement. The proof outline was read without verification.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0708/_index|#708]] asks for the
  weaker bound $g(n)\le2n$.
