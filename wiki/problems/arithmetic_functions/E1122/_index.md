---
name: problems/arithmetic_functions/E1122
title: Problem 1122
desc: |
  A real additive function whose strict decreases have natural
  density zero is a nonnegative multiple of $\log n$ on every
  positive integer.
tags:
- Number theory
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-10-08T01:29:58Z
---

# Problem 1122

[[problems/arithmetic_functions/_index|..]]

[[problems/arithmetic_functions/E1122/claims/_index|claims/]]: The 3 claim pages of Problem 1122, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f:\mathbb{N}\to \mathbb{R}$ be an additive function (i.e.
$f(ab)=f(a)+f(b)$ whenever $(a,b)=1$). Let

$$
A=\{ n \geq 1: f(n+1)< f(n)\}.
$$

If $\lvert A\cap [1,X]\rvert =o(X)$ then must $f(n)=c\log n$ for some $c\in
\mathbb{R}$?

**Status.** Yes. The
[[problems/arithmetic_functions/E1122/claims/2026_09_08_gu|proof claimed by Qiyuan Gu]]
gives $f(n)=c\log n$ for every positive integer with a single
constant $c\ge0$ [Gu26, Theorem 1.1]. A negative slope would give
a decrease at every integer.

**Source.** [erdosproblems.com/1122](https://www.erdosproblems.com/1122),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1122,
https://www.erdosproblems.com/1122.

**References.**

- [Er46] Erdős, P., On the distribution function of additive functions. Ann.
  of Math. (2) 47 (1946), 1-20.
- [Gu26] Anonymous, Almost everywhere monotone additive functions.
  [[../library/arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/_index|Zenodo v2]],
  revision of 23 September 2026, claimed by Qiyuan Gu.
- [Ma22] Mangerel, Alexander P., Additive functions in short intervals, gaps and
  a conjecture of Erdős. Ramanujan J. (2022), 1023-1090.

**Formalization.** The archive of [Gu26] includes a Lean theorem
with four cited results as hypotheses. The
[[problems/arithmetic_functions/E1122/claims/2026_09_08_gu|claim page]]
describes its scope. The solution rests on the written proof.

## Current assessment

**Argument.** In
[[../library/arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/theorem_1_1|Theorem 1.1]]
the key step is to find a real $c$ with

$$
\sum_p\frac{\min\{1,(f(p)-c\log p)^2\}}p<\infty.
$$

If every such sum diverges, normalizing $f$ modulo the logarithm
and clipping its prime values gives a function with a positive
variance bound. Clipping the values at integers instead controls the
effect of the sparse decreases. The two clippings are close enough
that short-interval estimates force an incompatible upper bound.

The [[problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim/report|written review]]
proves the prime criterion directly under the density hypothesis.
It also establishes the concentration equivalence with the single
factor of $p$ in the denominator, correcting the forward formula in
[Er46, Theorem V]. The resulting distribution of consecutive
differences is symmetric and gives zero mass to the negative
half-line, so it is concentrated at zero. Its local factors force
$f(p^k)=c\log(p^k)$ at every prime power. Coprime additivity now
gives the conclusion.

**Earlier results.** [[problems/arithmetic_functions/E1122/claims/1946_01_01_erdos|Erdős]]
posed the conjecture in [Er46, p. 3]. He proved the conclusion when
$A$ is empty and also when $f(n+1)-f(n)\to0$.
[[problems/arithmetic_functions/E1122/claims/2021_08_27_mangerel|Mangerel]]
proved it for completely additive functions satisfying
$\lim_{\varepsilon\to0^+}F_f(\varepsilon)=0$ and
$|A\cap[1,X]|\ll X/(\log X)^{2+\delta}$ for some $\delta>0$
[Ma22, Corollary 1.7]. The corollary requires complete additivity
even though the erdosproblems.com commentary says additive.
The full proof needs no separate growth hypothesis at higher
prime powers.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/arithmetic_functions/erdos_1946_distribution_function_additive_functions/_index|erdos_1946_distribution_function_additive_functions]]
- [[../library/arithmetic_functions/erdos_1946_distribution_function_additive_functions/conjecture_p3|erdos_1946_distribution_function_additive_functions / conjecture_p3]]
- [[../library/arithmetic_functions/erdos_1946_distribution_function_additive_functions/theorem_11|erdos_1946_distribution_function_additive_functions / theorem_11]]
- [[../library/arithmetic_functions/erdos_1946_distribution_function_additive_functions/theorem_13|erdos_1946_distribution_function_additive_functions / theorem_13]]
- [[../library/arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/_index|gu_2026_almost_everywhere_monotone_additive_functions]]
- [[../library/arithmetic_functions/gu_2026_almost_everywhere_monotone_additive_functions/theorem_1_1|gu_2026_almost_everywhere_monotone_additive_functions / theorem_1_1]]
- [[../library/arithmetic_functions/mangerel_2022_additive_functions_short_intervals_gaps_conjecture/_index|mangerel_2022_additive_functions_short_intervals_gaps_conjecture]]

<!-- END problem library links -->
