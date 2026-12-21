---
name: number_theory/liu_2026_number_theory_notes/erdos_208_part_i
title: Subpower gaps between consecutive squarefree integers
desc: |
  Peilin Liu claims that for each positive exponent the gap following a
  squarefree integer is at most that power of the integer for all large
  starting points.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Let $1=s_1<s_2<\cdots$ be the squarefree integers. Liu's theorem states
that, for each real $\varepsilon>0$,

$$
s_{n+1}-s_n\ll_\varepsilon s_n^\varepsilon.
$$

For $0<\varepsilon<1$ the final paragraph gives the sharper bound
$s_{n+1}-s_n\le\lfloor s_n^\varepsilon\rfloor$ for all large $n$.

**Source.** Peilin Liu,
[*Subpower gaps between consecutive squarefree integers*](https://github.com/peilinliu66-dev/number-theory-notes/blob/d52aa9784c68d714f0ca12767ef20f835cdc7aac/Erdos-208-part-i.md),
version 1, 13 December 2026 (12 December UTC), the theorem labeled
Erdős 208, part (i), and its proof. The note gives no license. See the
[[number_theory/liu_2026_number_theory_notes/_index|collection]].

**Read status.** Claims checked against the full note on 2026-12-20.
The proof was read for its argument, without verifying it or its input.

## Proof pointer

For a block of $L\ge3$ consecutive integers with product
$\Pi=(m+1)\cdots(m+L)$, Liu uses alternating binomial coefficients as
exponents to form two products of degree $d=2^{L-2}$ whose difference has
degree at most $d-L+1$. He applies Theorem A of OpenAI's unrefereed
[*The abc conjecture*](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-abc-conjecture-December-11-2026/build/main.tex#L119-L137)
with exponent $1+1/(2d)$ after dividing out the common factor, obtaining
$\Pi/\operatorname{rad}(\Pi)\ll_L m^{3/2}$. With
$H=\lfloor s_n^\varepsilon\rfloor$, a sieve leaves at least $H/3$ of
the next $H$ integers free of prime square divisors $p^2$ with $p\le H$.
The product bound limits the remaining exclusions in each fixed block
to fewer than $R$ for integers $R>3/(2\varepsilon)$ and $L>4R$.

## Bears on

- [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]] (i)
  asks for this bound. The logarithmic estimate in (ii) is outside it.
