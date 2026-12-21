---
name: arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/erdos_367_parts_i
title: Erdos367.erdos_367.parts.i
desc: |
  Høystad claims the product of the powerful parts of a fixed number of
  consecutive integers is eventually at most $n^{2+e(n)}$ with $e(n)\to0$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

## Statement

For every integer $k\ge1$ there is a real sequence $e(n)\to0$ such that
for all large natural numbers $n$,

$$
D(k,n)=\prod_{n\le m<n+k} B_2(m)\le n^{2+e(n)}.
$$

Here $B_2$ retains all prime powers of exponent at least two at their
full multiplicity. See
[`Erdos367Solution.lean`, lines 226–259](https://github.com/saasom/erdos-367-part-i/blob/ca2c2781a5521dee10a441b05ef5a468542f0773/Erdos367Solution.lean#L226-L259)
in
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/_index|Høystad's package]].

## Proof pointer

For $n\ge2$ take $e(n)=\max(0,\log D(k,n)/\log n-2)$, and take it
zero below two. For any $c>0$, the proof of `excess_small` uses the
logarithmic form of the
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/powerful_part_product_effective_upper|effective estimate]]
with $\varepsilon=c/4$. Eventually the logarithm of its multiplier
is at most $(c/2)\log n$, giving $e(n)\le c$.

**Read status.** Claims checked on 2026-12-20 against the definition of
the exponent, the theorem and the cited proof steps. No build or proof
verification here.

## Bears on

- This is the first estimate in
  [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]].
