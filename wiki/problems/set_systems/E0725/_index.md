---
name: problems/set_systems/E0725
title: Problem 725
desc: |
  Asks for an asymptotic formula for the number of $k\times n$ Latin rectangles.
tags:
- Combinatorics
status: solved
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:46:57Z
---

# Problem 725

[[problems/set_systems/_index|..]]

[[problems/set_systems/E0725/claims/_index|claims/]]: The 5 claim pages of Problem 725, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Give an asymptotic formula for the number of $k\times n$ Latin
rectangles.

**Status.**
[[problems/set_systems/E0725/claims/2026_11_30_mineev_devin|Mineev and Devin]]
proved a uniform asymptotic formula for all $0\le k\le n$. In particular,
the number of labeled Latin squares satisfies
$L_{n,n}\sim e^{5/6-n/2}(n!)^{3n}/(n^2)!$.

**Source.** [erdosproblems.com/725](https://www.erdosproblems.com/725), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #725,
https://www.erdosproblems.com/725.

**References.**

- [ErKa46] Erdős, Paul and Kaplansky, Irving, The asymptotic number of Latin
  rectangles. Amer. J. Math. (1946), 230-236.
- [Ya51] Yamamoto, Koichi, On the asymptotic number of Latin rectangles. Jpn. J.
  Math. (1951), 113-119.
- [GoMc90] Godsil, C. D. and McKay, B. D., Asymptotic enumeration of Latin
  rectangles. J. Combin. Theory Ser. B 48 (1990), no. 1, 19–44. Not in the
  erdosproblems.com bibliography; the result is named in a comment on the
  erdosproblems.com discussion thread of 2026-04-24. Not held.

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/725.lean)
leaves the formula open. Li and Mejia supply Lean proofs for their
respective ranges. Mineev and Devin's
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/_index|Lean development]]
covers all shapes.

## Current assessment

The count $L_{k,n}$ labels the rows, columns and symbols. OEIS A001009,
cited in the erdosproblems.com commentary, counts rectangles with the
first row and column in natural order. For $1\le k\le n$ its count
$R_{k,n}$ satisfies $L_{k,n}=n!(n-1)!R_{k,n}/(n-k)!$.

Put

$$
\Phi(k,n)=(n!)^k\left(\frac{n!}{(n-k)!}\right)^{2n}
\frac{((n-k)n)!}{(n^2)!}\exp\left(-\frac{k}{2}+\frac{k}{3n}\right).
$$

Mineev and Devin's
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1|Theorem 1.1]]
gives $L_{k,n}\sim\Phi(k,n)$ uniformly over $0\le k<n$. Each row
matches columns to symbols. The argument counts ordered decompositions
of regular bipartite graphs into such matchings. When $n-k$ is small,
it compares the counts for different choices of the unused edges.

For $k=n$,
[[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2|Corollary 1.2]]
uses $\Phi(n-1,n)$. Each column of an $(n-1)\times n$ rectangle lacks
one symbol, and each symbol is missing in just one column. This forces
a unique last row.
Substituting $k=n$ directly in $\Phi$ would give a factor tending to
$e^{-1/2}$ relative to the correct answer.

## Known results

The published ranges include
[[problems/set_systems/E0725/claims/1946_04_01_erdos_kaplansky|Erdős and Kaplansky's formula]]
$L_{k,n}\sim e^{-\binom k2}(n!)^k$ for $k<(\log n)^{3/2-\epsilon}$ [ErKa46],
[[problems/set_systems/E0725/claims/1951_01_01_yamamoto|Yamamoto's extension]]
of it to $k<n^{1/3-\delta}$ [Ya51], and
[[problems/set_systems/E0725/claims/1984_01_01_godsil_mckay|Godsil and McKay's formula]]
$L_{k,n}\sim(n!)^k\bigl((n)_k/n^k\bigr)^n(1-k/n)^{-n/2}e^{-k/2}$ for
$k=o(n^{6/7})$ [GoMc90], the best published range. Between the 1951 range
and Godsil and McKay's, Yamamoto for $k=O(n^{5/12-\epsilon})$ (Res. Rep. Sci.
Div. Tokyo Womens' Univ. 19 (1969), 86–97, as Godsil and McKay cite it) and
Stein for $k=o(n^{1/2})$ (J. Combin. Theory Ser. A 25 (1978), 38–49) proved
$L_{k,n}\sim(n!)^k\exp\bigl(-\binom k2-k^3/(6n)\bigr)$, the extension Erdős's
1981 survey records; both ranges lie inside Godsil and McKay's and
erdosproblems.com credits neither.

[[problems/set_systems/E0725/claims/2026_08_03_li|Li's manuscript]]
claims the Godsil–McKay asymptotic for all $k=o(n)$.
[Mejia](https://doi.org/10.5281/zenodo.24596541)
claims a correction to Li's normalization for $1\le k\le cn$, $0<c<1$ fixed.
His [second preprint](https://doi.org/10.5281/zenodo.24620696)
of 28 November states the square formula as a conjecture. Mineev and
Devin credit him with both earlier statements.

## Scoped deduction

The [[research/methods/finite_set_thresholds|normalization calculation]]
compares the recorded Godsil–McKay expression with the simpler
$e^{-\binom k2}(n!)^k$ at $k\sim cn^{1/3}$: their ratio tends to
$e^{-c^3/6}$. This is a formula comparison. Its application to the
actual count uses the recorded theorem, whose primary proof has not been
inspected in that calculation.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_systems/erdos_1946_asymptotic_number_latin_rectangles/_index|erdos_1946_asymptotic_number_latin_rectangles]]
- [[../library/set_systems/erdos_1946_asymptotic_number_latin_rectangles/series_p234|erdos_1946_asymptotic_number_latin_rectangles / series_p234]]
- [[../library/set_systems/erdos_1946_asymptotic_number_latin_rectangles/theorem_1|erdos_1946_asymptotic_number_latin_rectangles / theorem_1]]
- [[../library/set_systems/erdos_1946_asymptotic_number_latin_rectangles/theorem_2|erdos_1946_asymptotic_number_latin_rectangles / theorem_2]]
- [[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/_index|mineev_devin_2026_resolving_erdos_problem_725]]
- [[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/corollary_1_2|mineev_devin_2026_resolving_erdos_problem_725 / corollary_1_2]]
- [[../library/set_systems/mineev_devin_2026_resolving_erdos_problem_725/theorem_1_1|mineev_devin_2026_resolving_erdos_problem_725 / theorem_1_1]]
- [[../library/set_systems/yamamoto_1951_asymptotic_number_latin_rectangles/_index|yamamoto_1951_asymptotic_number_latin_rectangles]]
- [[../library/set_systems/yamamoto_1951_asymptotic_number_latin_rectangles/theorem_1|yamamoto_1951_asymptotic_number_latin_rectangles / theorem_1]]
- [[../library/set_systems/yamamoto_1951_asymptotic_number_latin_rectangles/theorem_2|yamamoto_1951_asymptotic_number_latin_rectangles / theorem_2]]

<!-- END problem library links -->
