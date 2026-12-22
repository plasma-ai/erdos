---
name: problems/factorials_binomials/E0727
title: Problem 727
desc: |
  Asks whether, for each $k\ge2$, $(n+k)!^2\mid(2n)!$ for infinitely many $n$.
tags:
- Number theory
- Factorials
status: claimed
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:34:05Z
---

# Problem 727

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0727/claims/_index|claims/]]: The 2 claim pages of Problem 727, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** Let $k\geq 2$. Does

$$
(n+k)!^2 \mid (2n)!
$$

for infinitely many $n$?

**Status.** Claimed for general $k$. The answer is yes for $k=3$
and $k=2$ by
[[problems/factorials_binomials/E0727/claims/2026_09_07_land|Johan Land's reviewed proof]].
[[problems/factorials_binomials/E0727/claims/2026_12_16_dai|Tianyue Dai's full claim]]
for every fixed $k\ge2$ remains pending. The erdosproblems.com record
carried the label OPEN.

**Source.** [erdosproblems.com/727](https://www.erdosproblems.com/727), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #727,
https://www.erdosproblems.com/727.

**References.**

- [Ba29] H. Balakran, On the values of $n$ which make $(2n)!/(n+1)!(n+1)!$ an
  integer. J. Indian Math. Soc. (1929), 97-100.
- [EGRS75] Erdős, P. and Graham, R. L. and Ruzsa, I. Z. and Straus, E. G., On
  the prime factors of $\binom{2n}{n}$. Math. Comp. (1975), 83-92.
- [Er68c] P. Erdős, Aufgabe 557. Elemente Math. (1968), 111-113.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/727.lean).
Land reports Lean proofs for $k=3$ and $k=2$. His acceptance here
rests on the written proof. Dai's
[[../library/factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/erdos_727|Lean theorem]]
states the full result using an external development for Problem 396.

## Current assessment

Land chooses $n=210t^2+391t+179$ so each of $n+1,n+2,n+3$ splits
into linear factors. He restricts $t$ to a fixed progression and
counts carries when doubling $n$ to control the prime factors of
$\binom{2n}{n}$. The
[[problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/report|written review]]
and [[problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/grade|independent grade]]
of 22 December 2026 UTC establish infinitude for these two values of
$k$. They use the prime number theorem in fixed arithmetic progressions
at statement depth. Their scope excludes $k\ge4$, the counting bound
as a separate result and any formal proof.

For the general question Dai uses an intermediate result from
[[problems/factorials_binomials/E0396/claims/2026_12_12_elias|Elias's proof of Problem 396]].
It asserts that arbitrarily long intervals consist entirely of integers
$m$ dividing $\binom{2m}{m}$. Dai chooses a subinterval whose endpoint
satisfies a congruence at small primes. The individual divisibilities then
control the remaining primes. This use of long intervals goes beyond the
density comparison below.

The reading of Dai's argument covered Theorem 1, the transfer,
his Lean statement and the Conjectures.io review of Elias's result.
Dai's proof has no independent verification or replay here.

## Known Results

[[../library/factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/theorem_1_1|Land's Theorem 1.1]]
gives infinitely many $n$ for $k=3$.
[[../library/factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/corollary_1_2|Corollary 1.2]]
uses the same $n$ for $k=2$, since $((n+3)!)^2=(n+3)^2((n+2)!)^2$.

[[../library/factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/theorem_1|Dai's Theorem 1]]
claims a stronger form for every $k\ge2$. Even if a fixed positive integer
multiplies the squared factorial, the solutions contain arbitrarily long
intervals.

## Research

Writing $B(n)=\binom{2n}{n}$, the condition is exactly
$((n+1)\cdots(n+k))^2\mid B(n)$. The author-recorded
[[theory/number_theory/L23_central_binomial_product_density/_index|fixed-window density comparison]]
shows that its solution set differs on a set of density zero from
$\{n:(n+1)\cdots(n+k)\mid B(n+k)\}$, the shifted solution set of
[[problems/factorials_binomials/E0396/_index|Problem 396]] at parameter $k-1$.
This does not transfer sparse infinitude or individual witnesses. The
[[research/methods/central_binomial_product_windows|product-window note]]
explains the shared large-prime obstruction and why density-one divisibility
by the first power of the upward product does not supply the required square.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/_index|dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus]]
- [[../library/factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/erdos_727|dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus / erdos_727]]
- [[../library/factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/lemma_2|dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus / lemma_2]]
- [[../library/factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/theorem_1|dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus / theorem_1]]
- [[../library/factorials_binomials/elias_2026_erdos_problem_396/_index|elias_2026_erdos_problem_396]]
- [[../library/factorials_binomials/elias_2026_erdos_problem_396/consecutive_runs|elias_2026_erdos_problem_396 / consecutive_runs]]
- [[../library/factorials_binomials/erdos_1975_prime_factors/_index|erdos_1975_prime_factors]]
- [[../library/factorials_binomials/erdos_1975_prime_factors/conjecture_p90_factorial_quotient|erdos_1975_prime_factors / conjecture_p90_factorial_quotient]]
- [[../library/factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/_index|land_2026_carry_counting_approach_erdos_problem_727]]
- [[../library/factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/corollary_1_2|land_2026_carry_counting_approach_erdos_problem_727 / corollary_1_2]]
- [[../library/factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/theorem_1_1|land_2026_carry_counting_approach_erdos_problem_727 / theorem_1_1]]

<!-- END problem library links -->
