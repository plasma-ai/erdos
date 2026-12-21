---
name: problems/integer_sequences/E0208
title: Problem 208
desc: |
  Asks whether the gap after the squarefree number $s_n$ is
  $\ll_\epsilon s_n^{\epsilon}$ for every $\epsilon>0$, and whether it is at
  most $(1+o(1))\frac{\pi^2}{6}\frac{\log s_n}{\log\log s_n}$.
tags:
- Number theory
status: open
claim: none
parts: [i, ii]
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:37:39Z
---

# Problem 208

[[problems/integer_sequences/_index|..]]

[[problems/integer_sequences/E0208/claims/_index|claims/]]: The 6 claim pages of Problem 208, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $s_1<s_2<\cdots$ be the sequence of squarefree numbers. Is it
true that, for any $\epsilon>0$ and large $n$,

$$
s_{n+1}-s_n \ll_\epsilon s_n^{\epsilon}?
$$

Is it true that

$$
s_{n+1}-s_n \leq (1+o(1))\frac{\pi^2}{6}\frac{\log s_n}{\log\log s_n}?
$$

**Status.** Peilin Liu, Max Guillabert and Andrew V. Sutherland each claim
the first bound for every $\epsilon>0$. Granville proved it assuming abc.
Filaseta and Trifonov proved it unconditionally for $\epsilon>1/5$, and
Pandey claims it for $\epsilon>1/5-\eta$ with some $\eta>0$. The second
question remains open. Erdős's lower bound shows that its constant
$\pi^2/6$ could not be lowered.

**Source.** [erdosproblems.com/208](https://www.erdosproblems.com/208), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #208,
https://www.erdosproblems.com/208.

**References.**

- [Er51] Erdős, P., Some problems and results in elementary number theory. Publ.
  Math. Debrecen (1951), 103-109.
- [Er79] [[../library/number_theory/erdos_1979_unconventional_problems_number_theory_math_mag/_index|Erdős, Paul, Some unconventional problems in number theory]]. Math. Mag.
  (1979), 67-70.
- [FiTr92] Filaseta, M. and Trifonov, O., On gaps between squarefree numbers II.
  J. London Math. Soc. (1992), 215-221.
- [Gr98] Granville, Andrew, $ABC$ allows us to count squarefrees. Internat.
  Math. Res. Notices (1998), 991-1009.
- [Pa24] Pandey, M., Squarefree numbers in short intervals. arXiv:2401.13981
  (2024).

**Formalization.** The
[formal-conjectures file of 18 September 2026](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/208.lean)
states both parts and a variant with the bound $\log s_n$, all with
`sorry`. Guillabert's Lean development and Sutherland's two bridges
address `erdos_208.parts.i`.

## Current assessment

**Part (i).** It suffices to find a squarefree integer in
$(x,x+x^\epsilon]$ for every large integer $x$. Liu and Guillabert
adapt Granville's argument by using unrefereed estimates from OpenAI
to bound how many integers in a short block have a large prime square
divisor. Sutherland claims the gap bound from either of two statements
in the Alpöge–Anonymous–Claude development. One asserts the existence of a
squarefree integer in short intervals. The other states convergence of
the positive moments
in [[problems/integer_sequences/E0145/_index|Problem 145]]. Bounding a
single term of the moment of order $1/\epsilon$ at $x=s_n$ would give
$(s_{n+1}-s_n)^{1/\epsilon}\ll_\epsilon s_n$.

**Part (ii).** The threshold in (i) can depend on $\epsilon$. The bound
for each fixed exponent gives no logarithmic estimate. Erdős [Er51]
proved a
[[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/inequality_20|lower bound]]
of $(1+o(1))(\pi^2/6)\log s_n/\log\log s_n$ along a subsequence.
In [Er79] he suggested the weaker upper bound $O(\log s_n)$ but expressed
doubt about it. erdosproblems.com also lists Problem 489 as related and
Problem 1101 as a generalization.

The reading covers the erdosproblems.com commentary, formal-conjectures,
the library cards of [Er51], [Er79], [FiTr92] and [Pa24], Liu's notes
and the cited Lean statements and reports through 2026-12-20.
The account of [Gr98] rests on the commentary and publisher's record.
No proof was independently checked or replayed here.

## Known Results

- [[problems/integer_sequences/E0208/claims/1992_04_01_filaseta_trifonov|Filaseta and Trifonov 1992]]
  proved $s_{n+1}-s_n\ll s_n^{1/5}\log s_n$.
- [[problems/integer_sequences/E0208/claims/1998_01_01_granville|Granville 1998]]
  proved (i) assuming the abc conjecture.
- [[problems/integer_sequences/E0208/claims/2024_01_25_pandey|Pandey 2024]]
  claims an exponent $1/5-\eta$ for some $\eta>0$.
- [[problems/integer_sequences/E0208/claims/2026_12_12_liu|Liu, 12 December 2026]]
  claims (i) using finite differences and effective abc.
- [[problems/integer_sequences/E0208/claims/2026_12_12_guillabert|Guillabert, 12 December 2026]]
  claims (i) in Lean via the joint radical bound.
- [[problems/integer_sequences/E0208/claims/2026_12_16_sutherland|Sutherland, 16 December 2026]]
  claims (i) from either of two results in the Alpöge–Anonymous–Claude
  development.

The author-recorded [[research/covering_prime_interfaces/density_quantifiers|density and threshold comparison]] gives the precise implication of the available density or bound, with its remaining uniformity gap. It does not change the problem's standing.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/pandey_2024_squarefree_numbers_short_intervals/_index|pandey_2024_squarefree_numbers_short_intervals]]
- [[../library/diophantine_problems/pandey_2024_squarefree_numbers_short_intervals/theorem_1_1|pandey_2024_squarefree_numbers_short_intervals / theorem_1_1]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/_index|erdos_1951_problems_results_elementary_number_theory]]
- [[../library/integer_sequences/erdos_1951_problems_results_elementary_number_theory/inequality_20|erdos_1951_problems_results_elementary_number_theory / inequality_20]]
- [[../library/integer_sequences/filaseta_1992_gaps_between_squarefree_numbers_ii/_index|filaseta_1992_gaps_between_squarefree_numbers_ii]]
- [[../library/integer_sequences/filaseta_1992_gaps_between_squarefree_numbers_ii/theorem|filaseta_1992_gaps_between_squarefree_numbers_ii / theorem]]
- [[../library/integer_sequences/guillabert_2026_crx_erdos_208/_index|guillabert_2026_crx_erdos_208]]
- [[../library/integer_sequences/guillabert_2026_crx_erdos_208/erdos_208_parts_i|guillabert_2026_crx_erdos_208 / erdos_208_parts_i]]
- [[../library/number_theory/erdos_1979_unconventional_problems_number_theory_math_mag/_index|erdos_1979_unconventional_problems_number_theory_math_mag]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_145_theorem_1|liu_2026_number_theory_notes / erdos_145_theorem_1]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_208_part_i|liu_2026_number_theory_notes / erdos_208_part_i]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|sutherland_2026_verification_alpoge_anonymous_claude]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate|sutherland_2026_verification_alpoge_anonymous_claude / erdos_145_moment_rate]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_of_moments|sutherland_2026_verification_alpoge_anonymous_claude / erdos_208_of_moments]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_part_i|sutherland_2026_verification_alpoge_anonymous_claude / erdos_208_part_i]]
- [[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_short_intervals|sutherland_2026_verification_alpoge_anonymous_claude / erdos_208_short_intervals]]

<!-- END problem library links -->
