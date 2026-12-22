---
name: problems/factorials_binomials/E0396
title: Problem 396
desc: |
  Asks whether, for every $k$, there is an $n$ with
  $n(n-1)\cdots(n-k)\mid\binom{2n}{n}$.
tags:
- Number theory
- Binomial coefficients
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T06:44:10Z
---

# Problem 396

[[problems/factorials_binomials/_index|..]]

[[problems/factorials_binomials/E0396/claims/_index|claims/]]: The 8 claim pages of Problem 396, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** Is it true that for every $k$ there exists $n$ such that

$$
\prod_{0\leq i\leq k}(n-i) \mid \binom{2n}{n}?
$$

**Status.**
[[problems/factorials_binomials/E0396/claims/2026_12_12_elias|Elias]]
claims a positive answer for every $k$. Plasma AI verified the witnesses
in OEIS A375077 for $1\le k\le16$ and their minimality for $1\le k\le7$.
These finite checks leave the general question unsettled.

**Source.** [erdosproblems.com/396](https://www.erdosproblems.com/396), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #396,
https://www.erdosproblems.com/396.

**References.**

- [Po14] Pomerance, C., Divisors of the middle binomial coefficient. Amer.
  Math. Monthly 122 (2015), no. 7, 636-644.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/396.lean).
The
[[../library/factorials_binomials/elias_2026_erdos_problem_396/bounty_target|Conjectures.io target]]
for Elias takes the affirmative answer and uses a descending factorial of
length $k+1$.

## Current assessment

Elias claims the full result by choosing a block of consecutive integers
each dividing its own central binomial coefficient, with an extra
congruence at small primes. The block property also enters
[[problems/factorials_binomials/E0727/claims/2026_12_16_dai|Dai's argument for Problem 727]].

The search covered the erdosproblems.com discussion, the cited literature,
OEIS and the Conjectures.io record. The recorded target and opening of the
Lean source were read. The full file was unavailable and the proof was
not replayed here.

## Known Results

For $k=0$, $n=1$ divides $\binom21=2$. For $1\le k\le16$, the
[[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/_index|finite checks]]
verify the witnesses listed in [OEIS A375077](https://oeis.org/A375077),
revision 70 of 28 July 2026. For each prime dividing the block, the
sum of its exponents over all $k+1$ factors must be at most the number
of carries when adding $n$ to itself in that base. Testing the factors
separately can give a false positive, as at $k=7$, $n=58068877$. The
block needs four factors of $5$ and the binomial coefficient has three.

The entry credits
[[problems/factorials_binomials/E0396/claims/2024_07_29_stephan|Stephan]]
($1\le k\le4$), [[problems/factorials_binomials/E0396/claims/2024_08_01_wu|Wu]]
($k=5$),
[[problems/factorials_binomials/E0396/claims/2025_02_25_alekseyev|Alekseyev]]
($k=6,7$),
[[problems/factorials_binomials/E0396/claims/2026_03_18_kesarwani|Kesarwani]]
($k=8$ to $11$ and $15$),
[[problems/factorials_binomials/E0396/claims/2026_03_23_dehorty|Dehorty]]
($k=12,13,16$) and
[[problems/factorials_binomials/E0396/claims/2026_04_03_dehorty_kesarwani|Dehorty and Kesarwani]]
($k=14$).
[[problems/factorials_binomials/E0396/claims/2013_01_25_ulas|Ulas's table]]
prints $210$ for $k=1$, a further witness, and the same values as
the entry for $2\le k\le9$.

The [[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/report|independent review]]
and [[problems/factorials_binomials/E0396/claims/evidence/verify/finite_terms/grade|grade]]
confirm the least $n$ for each $1\le k\le7$ by exhaustive search.
For $8\le k\le16$ they confirm divisibility only. Dehorty reports
certificates of minimality for $8\le k\le13$ from an external search
using a barrier theorem in Lean 4. The review covers neither that
search nor its formal ingredients. The entry lists no term for
$k\ge17$ (accessed 2026-10-07), and the erdosproblems.com thread
records growth of roughly an order of magnitude per step.

Pomerance's results in [Po14] settle no further instance. Theorem 3 of that
paper gives, for each $k\ge0$, infinitely many $n$ with $n-k\mid\binom{2n}{n}$,
the set of such $n$ having upper density below $1/3$, and a remark after the
proof of Theorem 2, leaving the details to the reader, gives, for each positive
$k$, that $\prod_{1\le i\le k}(n+i)\mid\binom{2n}{n}$ on a set of $n$ of
density one; the problem's product runs downward from $n$, where the
divisibility is rare. The thread's post of 7 April 2026 by Dehorty,
produced with GPT-5.4 in its Pro setting as the post says, bounds the upper
logarithmic density of the set of $n$ with
$\prod_{0\le i\le k}(n-i)\mid\binom{2n}{n}$ by $(1-\log2)^2$ for every
$k\ge1$, below the density $c_1\approx0.114$ of the set of $n$ with
$n\mid\binom{2n}{n}$ that Ford and Konyagin determined; the bound follows
from the Tao-Teräväinen estimate for consecutive smooth numbers and settles no
instance either. The thread's other posts (Tao's remarks on the two layers of
the problem, MalekZ's reduction through Kummer's theorem, Sothanaphan's
density heuristics made with GPT-5.4 Thinking) are comments without a
manuscript and have no pages.

## Research

The author-recorded
[[theory/number_theory/L23_central_binomial_product_density/_index|fixed-window density comparison]]
identifies this problem's solution set at parameter $k-1$, up to a shift
and a density-zero symmetric difference, with the solution set of
[[problems/factorials_binomials/E0727/_index|Problem 727]] at parameter $k$.
This transfers positive upper density, but neither a single witness nor mere
infinitude. The
[[research/methods/central_binomial_product_windows|product-window note]]
gives the valuation comparison and explains why a fixed finite system of
congruences cannot by itself ensure divisibility for all its sufficiently
large solutions.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/_index|ulas_2013_note_erdos_straus_erdos_graham]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/table_4|ulas_2013_note_erdos_straus_erdos_graham / table_4]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_3_1|ulas_2013_note_erdos_straus_erdos_graham / theorem_3_1]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_3_2|ulas_2013_note_erdos_straus_erdos_graham / theorem_3_2]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_3_4|ulas_2013_note_erdos_straus_erdos_graham / theorem_3_4]]
- [[../library/diophantine_problems/ulas_2013_note_erdos_straus_erdos_graham/theorem_a_2|ulas_2013_note_erdos_straus_erdos_graham / theorem_a_2]]
- [[../library/factorials_binomials/dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus/_index|dai_2026_factorial_divisibility_problem_erdos_graham_ruzsa_straus]]
- [[../library/factorials_binomials/elias_2026_erdos_problem_396/_index|elias_2026_erdos_problem_396]]
- [[../library/factorials_binomials/elias_2026_erdos_problem_396/bounty_target|elias_2026_erdos_problem_396 / bounty_target]]
- [[../library/factorials_binomials/pomerance_2015_divisors_middle_binomial_coefficient/_index|pomerance_2015_divisors_middle_binomial_coefficient]]
- [[../library/factorials_binomials/pomerance_2015_divisors_middle_binomial_coefficient/theorem_2|pomerance_2015_divisors_middle_binomial_coefficient / theorem_2]]
- [[../library/factorials_binomials/pomerance_2015_divisors_middle_binomial_coefficient/theorem_3|pomerance_2015_divisors_middle_binomial_coefficient / theorem_3]]

<!-- END problem library links -->
