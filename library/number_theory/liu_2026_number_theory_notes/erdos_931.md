---
name: number_theory/liu_2026_number_theory_notes/erdos_931
title: Liu's theorem on disjoint blocks with the same prime divisors
desc: |
  Liu claims finiteness of the pairs of disjoint blocks of lengths
  $k\ge\ell\ge3$, in that order, whose products have the same prime divisors.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Theorem.** Peilin Liu,
[Finiteness for disjoint blocks of consecutive integers with the same prime divisors](https://github.com/peilinliu66-dev/number-theory-notes/blob/01cdeec7b31184e94a752efe47924ae7fa5ed405/JSP-000773.md),
version 1, printed 13 December 2026, linked on 12 December UTC in
[submission 5783](https://github.com/TheJustinSunPrize/awards/pull/5783).
The note and
[[number_theory/liu_2026_number_theory_notes/_index|collection]]
show no license for this work as read on 2026-12-20.

Put $F_s(z)=\prod_{i=1}^s(z+i)$ and let $\operatorname{rad}$ denote the
product of distinct prime divisors. The opening theorem claims that for
each fixed pair of integers $k\ge\ell\ge3$ only finitely many pairs of
nonnegative integers $(x,y)$ satisfy

$$
x+k\le y,\qquad \operatorname{rad}F_k(x)=\operatorname{rad}F_\ell(y).
$$

This is the ordered question of
[[../wiki/problems/diophantine_problems/E0931/_index|Problem 931]].

**Proof pointer.** Section 1 applies Theorem A of OpenAI's unrefereed
[Vojta's conjecture and strong Bombieri–Lang](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026/build/main.tex#L223-L286)
to bound the coordinates off a proper closed set. It uses Siegel's
theorem to pass to polynomial or Laurent polynomial pairs. Liu's
[[number_theory/liu_2026_number_theory_notes/erdos_931_power_separation|separation argument]]
excludes equal pole orders. Sections 2 and 3 and
[Appendices A–D](https://github.com/peilinliu66-dev/number-theory-notes/tree/01cdeec7b31184e94a752efe47924ae7fa5ed405/Erdos-931)
bound the ratio of the orders and use differential identities to exclude
the remaining ratios.

**Read status.** Claims checked. The theorem and Sections 1–3 were read
on 2026-12-20. The appendices, computation files and outside inputs were
not verified.
