---
name: arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/powerful_part_product_effective_upper
title: Erdos367.powerful_part_product_effective_upper
desc: |
  Høystad states an upper bound with an explicit multiplier and
  exponent $2+2\varepsilon$ for every positive starting point.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

For integers $k,n\ge1$, let $D(k,n)=\prod_{n\le m<n+k}B_2(m)$, where
$B_2$ keeps the exact prime powers of exponent at least two. For every
$\varepsilon>0$, with $A=A(k,\varepsilon)$ as in the
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/radical_consecutive_product_lower|radical bound]],
the theorem states that $C=\exp(2(k\log k+A))$ is positive and

$$
D(k,n)\le Cn^{2+2\varepsilon}.
$$

See
[`Erdos367Solution.lean`, lines 115–223](https://github.com/saasom/erdos-367-part-i/blob/ca2c2781a5521dee10a441b05ef5a468542f0773/Erdos367Solution.lean#L115-L223)
in
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/_index|Høystad's package]].

## Proof pointer

Put $P=n(n+1)\cdots(n+k-1)$. The lemmas `prod_B_dvd` and `B_le_square`
give $D(k,n)\le B_2(P)\le(P/\operatorname{rad}(P))^2$. The radical bound
and $P\le(kn)^k$ give the stated multiplier.

**Read status.** Claims checked on 2026-12-20 against the challenge,
the solution and the steps leading to the bound. No build or proof
verification here.

## Bears on

- The estimate for every $\varepsilon>0$ leads to the first bound in
  [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]].
