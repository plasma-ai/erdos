---
name: arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/radical_consecutive_product_lower
title: GeneralK.radical_consecutive_product_lower
desc: |
  Høystad claims an explicit positive constant in the radical lower
  bound that Hughes takes as a hypothesis in Problem 367.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

Fix an integer $k\ge1$ and $\varepsilon>0$. Put $f(X)=\prod_{i=0}^{k-1}(X+i)$
and

$$
A=(k+1)\left(1+\log\sum_i|f_i|\right)
 R\left(k+1,\left\lceil1/\min(\varepsilon,1)\right\rceil\right),
$$

where $f_i$ are the coefficients of $f$ and $R$ is `granvilleCutoff` in
`Erdos367Challenge.lean`, lines 19–40. The theorem states that $e^{-A}>0$
and for every positive integer $n$,

$$
\operatorname{rad}(f(n))\ge e^{-A} n^{k-1-\varepsilon}.
$$

The radical multiplies the distinct prime divisors. This supplies the
positive constant required in `GeneralK.RadLB k`, the conclusion of
`radLB`. See
[`Erdos367Solution.lean`, lines 26–107](https://github.com/saasom/erdos-367-part-i/blob/ca2c2781a5521dee10a441b05ef5a468542f0773/Erdos367Solution.lean#L26-L107)
in
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/_index|Høystad's package]].

## Proof pointer

The polynomial is monic and has distinct roots. The lemma `log_radical`
applies the
[[diophantine_problems/hoystad_2026_effective_granville_ridout_roth_inequalities/effective_granville_additive|additive Granville inequality]]
to its homogenization of degree $k+1$ at $(n,1)$ with
$\delta=\min(\varepsilon,1)$. The height is $\log n\ge0$, so replacing
$\delta$ by $\varepsilon$ preserves the lower bound. Exponentiate.

**Read status.** Claims checked on 2026-12-20 against both Lean files,
including the definition of the loss and the specialization above.
The proof was not verified or built here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/claims/2026_06_10_hughes_conditional|Hughes's conditional bound]]
  for [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]]
  takes this estimate with an unspecified positive constant.
