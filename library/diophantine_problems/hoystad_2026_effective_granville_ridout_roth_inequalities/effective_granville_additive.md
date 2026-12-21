---
name: diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities/effective_granville_additive
title: EffectiveGranville.effective_granville_additive
desc: |
  Høystad states a lower bound for the logarithm of the radical of a
  binary form in terms of the height of its argument, with an explicit
  additive loss.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

Let $d\ge2$ be an integer and let $f\in\mathbb Z[X]$ be primitive and
separable over $\mathbb Q$, of degree $d$ or $d-1$. Put
$F(X,Y)=\sum_i f_i X^iY^{d-i}$ and $h=1+\log\sum_i|f_i|$.
For coprime integers $a,q$ with $F(a,q)\ne0$, let
$H=\log\max(|a|,|q|)$. For every $0<\delta\le1$ the theorem states

$$
(d-2-\delta)H <
\log\operatorname{rad}|F(a,q)|+dhR(d,\lceil1/\delta\rceil),
$$

where the radical takes each prime divisor once and $R$ is the source's
`granvilleCutoff`. See
[`Solution.lean`, lines 24–31](https://github.com/saasom/effective-granville-ridout-roth/blob/c9639a711c8d4546fa6b61c793086f47a74edbe7/Solution.lean#L24-L31)
in
[[diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities/_index|Høystad's development]].

## Proof pointer

The declaration applies `Descent.granville_additive` to `Descent.strong`.
The README, “How the proofs fit together”, steps 1–6, describes grouping
primes by their valuations in the whole value of the form and applying
OpenAI's network obstruction. Below the height cutoff $hR$, the positive
additive term suffices.

**Read status.** Claims checked on 2026-12-20 against the Lean theorem
and the README's definitions. The proof was not verified or built here.

## Bears on

- For [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]],
  $f(X)=\prod_{i<k}(X+i)$, $d=k+1$ and $(a,q)=(n,1)$ give the
  coefficient $k-1-\delta$ of $\log n$.
