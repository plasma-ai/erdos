---
name: arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3
title: "Theorem 1.3 (p. 1): Hypothesis A+ implies h(x) > x^(2-epsilon)"
desc: |
  If for every fixed 0 < delta < 1/4 there are y^(1-o(1)) primes p <= 5y with
  p+1 free of prime factors above y^delta, then h(x) > x^(2-epsilon) for every
  epsilon > 0 and all large x, with squarefree coprime pairs.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

Write $P^+(m)$ for the largest prime factor of $m$ and let $h(x)$ count the
pairs $1\le a<b<x$ with $\gcd(a,b)=1$ and $\sigma(a)=\sigma(b)$.
**Definition 1.2** (p. 1). Hypothesis $\mathrm A^+$: for every
$0<\delta<1/4$ and every $\eta>0$ there is $y_0\ge1$ such that every real
$y\ge y_0$ has

$$
\#\{p\text{ prime}:\ p\le5y,\ P^+(p+1)\le y^\delta\}\ge y^{1-\eta}.
$$

**Theorem 1.3** (p. 1). If $\mathrm A^+$ holds, then for every
$\varepsilon>0$, $h(x)>x^{2-\varepsilon}$ for all sufficiently large $x$,
and the pairs may be taken with $a,b$ squarefree. Remark 3.1 (p. 3) notes
$h(x)=h(\lceil x\rceil)$, so the bound for natural $x$ gives it for real $x$.

**Source.** Shisheng Li and Zhong Zhuang, arXiv:2610.15674v1, as identified on
the
[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/_index|source card]];
statement p. 1, proof Section 3, pp. 2--3.

**Read status.** Claims checked: Definition 1.2 and the theorem were read
clause by clause in v1, and the proof of Section 3 was read step by step; it
is not independently reviewed here. The Lean proof of the lower bound for
natural $x$ (Section 4) was not built here.

## Proof pointer

Section 3 is Pollack and Pomerance's Section 6 argument with the smoothness
exponent sent to zero. For $0<\varepsilon<1$ fix $B\ge8/\varepsilon$,
$\eta=\varepsilon/16$ and $\delta=1/(2B)$; put $L=\log x$, $y=L^B$, and let
$\mathcal P$ be the primes $p\le5y$ with $P^+(p+1)\le y^\delta=L^{1/2}$, so
$|\mathcal P|\ge L^{B(1-\eta)}$. Products of $k=\lfloor L/\log(5y+1)\rfloor$
distinct primes of $\mathcal P$ are squarefree, lie below $x$ and number
$N\ge x^{1-\eta-1/B+o(1)}$; their values of $\sigma$ are $L^{1/2}$-smooth
integers up to $x$, of which there are $x^{o(1)}$, so Cauchy's inequality
gives $N^2x^{-o(1)}$ ordered pairs with equal $\sigma$. Pairs sharing at
least $\eta k$ primes are negligible; for the others, dividing out
$g=\gcd(a,b)\le x^\eta$ leaves coprime squarefree $u,v$ with
$\sigma(u)=\sigma(v)$, since $g$, $u$ and $v$ are pairwise coprime. Each
unordered pair arises at most $2x^\eta$ times, so
$h(x)\ge N^2/(4Ux^\eta)>x^{2-\varepsilon}$ for large $x$, $U$ being the
number of possible values.

## Dependencies

Only Hypothesis $\mathrm A^+$, at $\delta=1/(2B)$ and $\eta=\varepsilon/16$;
the rest is elementary counting.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]]: the
  question answered yes under $\mathrm A^+$; recorded on
  [[../wiki/problems/arithmetic_functions/E0824/claims/2026_10_07_li_zhuang|Li and Zhuang's claim page]].
  The squarefree pairs also bear on the variant with $a,b$ squarefree in
  place of coprime.
