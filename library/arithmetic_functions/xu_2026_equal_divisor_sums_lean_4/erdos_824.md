---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824
title: "Erdos824.erdos_824"
desc: |
  The number of coprime pairs $1\le a<b<x$ with equal sums of positive
  divisors exceeds $x^{2-\varepsilon}$ for every fixed $\varepsilon>0$
  and all sufficiently large integers $x$.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.** Yao Xu,
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/_index|equal-divisor-sums-lean4]],
version 1.0.0,
[`Erdos824.erdos_824`](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Theorem.lean#L17-L19)
with the
[definition of `h`](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Challenge.lean#L16-L23).

## Statement

For a positive integer $n$, let $\sigma(n)$ be the sum of its positive
divisors. For a natural number $x$, let $h(x)$ count the pairs of integers
$(a,b)$ such that

$$
1\le a<b<x,\qquad \gcd(a,b)=1,\qquad \sigma(a)=\sigma(b).
$$

For every real $\varepsilon>0$ there is a positive integer $X$ such that
for every integer $x\ge X$,

$$
h(x)>x^{2-\varepsilon}.
$$

## Proof pointer

Xu's
[`Final.lean`](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Final.lean#L51-L75)
combines a supply of primes with a counting argument. The
[supply](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Succ/Supply.lean#L16-L27)
gives, for each $0<\delta<1/4$ and $\eta>0$ and every sufficiently
large real $y$, at least $y^{1-\eta}$ primes $2y-2<p\le5y$ for which
every prime factor of $p+1$ is at most $y^\delta$. Following Li and
Zhuang, Xu adapts the weighted dilation graph argument to primes
$p=2u-1$, so that $p+1=2u$. He reuses the estimates independent of
the sign from his work on Problem 821. The
[proof of the supply](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Succ/Blueprint/Assembly.lean#L35-L49)
combines these with the estimates for the new sign.

[`Bridge.lean`](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/Bridge.lean#L10-L55)
drops the lower restriction on $p$ and applies the port of Li and
Zhuang's conditional theorem. For $0<\varepsilon\le1$ the
[parameter choice](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/LiZhuang/Main.lean#L273-L324)
is $B=16/\varepsilon$, $y=(\log x)^B$, $\delta=1/(2B)$ and
$\eta=\varepsilon/16$. Thus $y^\delta=\sqrt{\log x}$.

Take $k=\lfloor\log x/\log(6y)\rfloor$ distinct primes from this
supply. Each product lies below $x$. Its divisor sum is the product
of the corresponding $p+1$, so it is at most $x$ and its prime
factors are at most $\sqrt{\log x}$. Each exponent is at most
$\log_2 x$, giving at most $(1+\log_2 x)^{\sqrt{\log x}}=x^{o(1)}$
possible sums. The
[counting argument](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/LiZhuang/Core.lean#L288-L309)
uses Cauchy–Schwarz to obtain many pairs with equal sums, then removes
those sharing at least $\lceil\eta k\rceil$ primes. The products are
squarefree, so dividing out their greatest common divisor preserves
equality of the sums by multiplicativity. Recording
the common factor and the order of the entries
[bounds the multiplicity](https://github.com/cadamcat/equal-divisor-sums-lean4/blob/6280393739de142f3c54160ce7083110ed55f194/Erdos824/LiZhuang/Core.lean#L123-L146)
of each resulting coprime pair. The estimates give the strict lower
bound. For $\varepsilon>1$ the bound at $1$ suffices.

**Read status.** Proof verified for `Erdos824.erdos_824` by
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/replay_receipt|kernel replay]]
and two graded statement reviews on 22 December 2026. The
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/grade|first review]]
covered the problem and claim. The
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/report|second review]]
also compared the full Statement above with the challenge.
Its
[[arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/grade|independent grade]]
confirms the match, including the strict upper cutoff on the pairs.
The comparison did not select the intermediate supply theorem separately.

**Bears on.**
[[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]].
For real $t>1$ let $n=\lceil t\rceil$ and
$u=\min(\varepsilon,1)$. Since $b<t$ is equivalent to $b<n$ for
integers $b$, the theorem gives, for all sufficiently large $t$,

$$
h(t)=h(n)>n^{2-u}\ge t^{2-u}\ge t^{2-\varepsilon}.
$$

The theorem imposes no squarefree condition on the pairs.
