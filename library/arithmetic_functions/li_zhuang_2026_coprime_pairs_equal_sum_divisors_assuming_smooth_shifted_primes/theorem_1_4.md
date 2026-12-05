---
name: arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_4
title: "Theorem 1.4 (p. 2): the weighted-dilation argument rerun for primes 2u-1 gives A+"
desc: |
  Assuming that OpenAI's argument for its count of primes with smooth p-1 is
  correct, the same argument rerun for primes 2u-1 gives x^(1-o(1)) primes p
  in (2x-2, 5x] with P^+(p+1) <= x^delta for every fixed 0 < delta < 1/4.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

**Theorem 1.4** (p. 2). Assume that the argument of OpenAI's manuscript
*Weighted dilation graphs, smooth shifted primes and totient fibers* proving
its Theorem 1.2 is correct. Then the same argument, modified as in Section 2,
shows that for every fixed $0<\delta<1/4$

$$
\#\{p\text{ prime}:\ 2x-2<p\le5x,\ P^+(p+1)\le x^\delta\}\ge x^{1-o(1)},
$$

and in particular Hypothesis $\mathrm A^+$ of
[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/theorem_1_3|Theorem 1.3]]
holds. Corollary 1.5: if that argument is correct, then $h(x)=x^{2-o(1)}$.

The manuscript's
[[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/theorem_1_2|Theorem 1.2]]
concerns $P^+(p-1)$; as stated it does not imply this theorem, which needs
its proof rerun.

**Source.** Shisheng Li and Zhong Zhuang, arXiv:2610.15674v1, as identified on
the
[[arithmetic_functions/li_zhuang_2026_coprime_pairs_equal_sum_divisors_assuming_smooth_shifted_primes/_index|source card]];
statement p. 2, the modification Section 2, p. 2, status Section 5, p. 4.

**Read status.** Claims checked: the statement and Sections 2 and 5 were read
in v1. The modification was not checked against the manuscript here, and the
manuscript's proof is not verified; nothing here is independently reviewed.

## Proof pointer

The manuscript detects primes $2u+1$ with $u$ supported on $x^\delta$-smooth
integers; Section 2 applies its argument to primes $2u-1$, so that $p+1=2u$
is smooth. The results of the manuscript's Sections 2--5 are used as stated;
in Sections 6--7, the Type II estimate and the extraction of primes, $2u+1$
becomes $2u-1$ and the congruences change accordingly, with the same local
densities and residue counts. The one step the authors call more than
notational is the determinant parametrization of the Type II estimate: from
$mn=2eh-1$ and $m'n=2eh'-1$ with $m\ne m'$ they get $m'-m=-2ek$,
$h'-h=-kn$ and $mh'-m'h=k$, so the shifted endpoints are again $m'h$ and
$m'h+k=mh'$, and the manuscript's shift-cancellation Theorem 5.1, stated for
every $0<|k|\le(\log x)^C$, applies unchanged. Section 5 says the authors
rechecked the manuscript's Sections 6--7 for the change of sign and have not
verified its Sections 3--5, which carry its new transference and
shifted-correlation method.

## Dependencies

The whole argument of the manuscript for its Theorem 1.2
([[arithmetic_functions/openai_2026_weighted_dilation_graphs_smooth_shifted_primes_totient_fibers/_index|its card]]),
an unrefereed AI-generated preprint with no outside review known.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0824/_index|Problem 824]]: the
  supply of primes that Theorem 1.3 needs, conditional on the manuscript;
  Yao Xu's Lean development claims a formal proof of it, recorded on
  [[../wiki/problems/arithmetic_functions/E0824/claims/2026_10_14_xu|its claim page]].
