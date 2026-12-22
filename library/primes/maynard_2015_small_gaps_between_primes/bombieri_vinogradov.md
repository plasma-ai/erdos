---
name: primes/maynard_2015_small_gaps_between_primes/bombieri_vinogradov
title: The Bombieri–Vinogradov theorem in Maynard’s formulation
desc: |
  Maynard invokes the Bombieri–Vinogradov theorem for every
  fixed level of distribution below one half.
created: 2026-12-22T07:07:59Z
updated: 2026-12-22T07:07:59Z
---

***

**Source.** James Maynard,
[[primes/maynard_2015_small_gaps_between_primes/_index|Small gaps between primes]],
*Annals of Mathematics* (2) **181** (2015), 383–413,
[DOI 10.4007/annals.2015.181.1.7](https://doi.org/10.4007/annals.2015.181.1.7).
The edition read is [arXiv:1311.4600v3](https://arxiv.org/abs/1311.4600v3),
28 October 2019. Display (1.3) and its footnote on p. 1 define
level of distribution. The first sentence of p. 2 gives the
unconditional range.

**Read depth.** Claims checked. The definition and range were
checked against pp. 1–2 of the preprint on 22 December 2026.
The proof of the distribution theorem was not checked.

## Statement

Let $\pi(y)$ count primes at most $y$ and $\pi(y;q,b)$ those
among them congruent to $b$ modulo $q$. For each fixed
$0<\theta<1/2$ and each fixed $A>0$, as $y\to\infty$,

$$
\sum_{q\le y^\theta}\max_{(b,q)=1}
\left|\pi(y;q,b)-\frac{\pi(y)}{\varphi(q)}\right|
\ll_{\theta,A}\frac{y}{(\log y)^A}.
$$

The maximum for each modulus is over reduced residue classes.

## Proof pointer

Maynard invokes the theorem of Bombieri and Vinogradov without
proof. The stronger level of distribution assumed in
[[primes/maynard_2015_small_gaps_between_primes/theorem_1_4|Theorem 1.4]]
plays no part in this statement.

## Bears on

- The sieve reconstruction for
  [[../wiki/problems/arithmetic_functions/E0456/_index|Problem 456]]
  takes $\theta=0.4999$ separately at $y=aX+1$ and $y=2aX+1$.
  For fixed $a=36^j$ and fixed $W$ the distinct moduli $aWM$
  with $M\le X^{0.4998}$ lie below $y^\theta$ for large $X$.
  The reconstruction handles the reduced classes and multiplicities.
  It requires no maximum over endpoints.
