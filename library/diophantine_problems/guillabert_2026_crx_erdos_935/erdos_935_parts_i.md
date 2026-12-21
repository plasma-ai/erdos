---
name: diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_i
title: "erdos_935.parts.i: a radical estimate from alternating products"
desc: |
  Guillabert claims that for every fixed $\ell\ge1$ and $\varepsilon>0$,
  eventually $Q_2(n(n+1)\cdots(n+\ell))<n^{2+\varepsilon}$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

Let $M=n(n+1)\cdots(n+\ell)$ and let $Q_2$ retain each full prime power of
exponent at least two. For every real $\varepsilon>0$ and integer $\ell\ge1$,
Guillabert claims that $Q_2(M)<n^{2+\varepsilon}$ for all sufficiently large
positive integers $n$.

**Source.**
[[diophantine_problems/guillabert_2026_crx_erdos_935/_index|Max Guillabert]],
Palomar version 2, `Solution.lean`, `Erdos935.erdos_935.parts.i`, with
`Erdos367.B 2` applied to the product over the closed interval $[n,n+\ell]$.

## Proof pointer

In `Derivations.lean` the lemmas `radical_consecutive_lower` and
`powerful_part_consecutive_upper` use the two products of
$(X+i)^{\binom{\ell}{i}}$ over the even and odd $i$ in $[0,\ell]$.
Each has degree $D=2^{\ell-1}$, and the difference has degree at most
$D-\ell$. The argument applies
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's uniform-constant abc theorem]]
to the two values and their difference, obtaining
$\operatorname{rad}(M)\gg_{\ell,\delta}n^{\ell-\delta}$ for every
$\delta>0$. Here the radical is the product of distinct prime factors.
Using $Q_2(M)\operatorname{rad}(M)^2\le M^2$ with $\delta=\varepsilon/4$
leaves a factor $n^{\varepsilon/2}$ to absorb the constant.

**Read status.** Claims checked. The definition, statement, application of
abc and steps in `Derivations.lean` were read on 2026-12-20. Neither Lean
proof nor abc input was verified here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks for
  this upper bound in part (i).
