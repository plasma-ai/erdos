---
name: problems/diophantine_problems/E0936
title: Problem 936
desc: |
  For all sufficiently large $n$, none of $2^n+1$, $2^n-1$, $n!+1$
  and $n!-1$ is powerful.
tags:
- Number theory
- Powerful numbers
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:46:57Z
---

# Problem 936

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0936/claims/_index|claims/]]: The 7 claim pages of Problem 936, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Are

$$
2^n\pm 1
$$

and

$$
n!\pm 1
$$

powerful (i.e. if $p\mid m$ then $p^2\mid m$) for only finitely many $n$?

**Status.** Yes.
[[problems/diophantine_problems/E0936/claims/2026_12_12_guillabert|Max Guillabert's Lean proof]]
shows that for all sufficiently large $n$ each of $2^n+1$, $2^n-1$,
$n!+1$ and $n!-1$ has a prime divisor of multiplicity one. It gives
no numerical cutoff.

**Source.** [erdosproblems.com/936](https://www.erdosproblems.com/936), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #936,
https://www.erdosproblems.com/936.

**References.**

- [Cr20] P. A. CrowdMath, Applications of the abc conjecture to powerful
  numbers. arXiv:2005.07321 (2020).
- [CuPa16] D. Cushing and J. E. Pascoe, Powerful numbers and the ABC-conjecture.
  arXiv:1611.01192 (2016).

**Formalization.** Guillabert proves the
[[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|four statements]]
of [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/599cfdfc8758de33186b134b3da34563305b7e9c/FormalConjectures/ErdosProblems/936.lean)
using a port of OpenAI's Lean proof of abc. Peilin Liu, Steven Kearney
and Hieu Le also draw on OpenAI's development and state all four
conclusions without an abc hypothesis. Dave Goel's Lean reduction of
the cutoffs below takes external estimates as hypotheses.

## Current assessment

Let $x>1$ be $2^n$ or $n!$. A powerful neighbor $y=x\pm1$ satisfies
$\operatorname{rad}(y)^2\le y$, where the radical is the product of the
distinct prime divisors. Guillabert applies the
[[../library/diophantine_problems/openai_2026_abc_conjecture_lean/abc|constant form of abc]]
at $\varepsilon=1/2$ to $\min(x,y)+1=\max(x,y)$. This bounds $x$ by
a constant times $\operatorname{rad}(x)^6$. For powers of two this
is a fixed bound since $\operatorname{rad}(2^n)=2$ for $n>0$. For
factorials, $\operatorname{rad}(n!)\le4^n$ gives a constant times
$4096^n$, which $n!$ eventually exceeds.

Each sequence thus has only finitely many exceptional indices. Their
union is finite, so a single threshold works for all four sequences.
The prime divisor may depend on the sequence and on $n$.

## Known Results

Cushing and Pascoe [CuPa16] claim, assuming abc, that only finitely
many powerful numbers lie within a fixed distance of a factorial, which answers
the second question
([[problems/diophantine_problems/E0936/claims/2016_11_03_cushing_pascoe|claim page]]);
the half for $n!-k$ is left to the reader as an exercise. CrowdMath [Cr20]
claims, assuming abc, that $k^n+r$ takes only finitely many powerful
values for fixed coprime positive $k$ and $r$, which covers $2^n+1$
([[problems/diophantine_problems/E0936/claims/2020_05_15_crowdmath|claim page]]);
the paper's stated theorem does not treat $2^n-1$, although erdosproblems.com
credits it with the whole first question. The direct conditional deduction
below supplies the other sign without changing the scope attributed to
that source.

On 12 December 2026,
[[problems/diophantine_problems/E0936/claims/2026_12_12_liu|Liu]]
claimed a common cutoff for all four sequences by iterating $t\mapsto2^t$
five times from $3\cdot10^{15}$.
[[problems/diophantine_problems/E0936/claims/2026_12_12_kearney|Kearney]]
uses a bound on exceptional heights and
[[problems/diophantine_problems/E0936/claims/2026_12_12_guillabert|Guillabert]]
uses the constant form of abc.
[[problems/diophantine_problems/E0936/claims/2026_12_15_goel|Goel]]
claims that a powerful value requires $n<1000$ for $2^n\pm1$ and
$n<9.3\times10^7$ for $n!\pm1$. His proposed bounds on the product
of the primes dividing each term exactly once use a spectral height
inequality from OpenAI's Erdős–Mollin–Walsh manuscript.
[[problems/diophantine_problems/E0936/claims/2026_12_14_le|Le]]
claims finiteness using $x\le K\operatorname{rad}(x)^4$ whenever $x>1$
has a powerful neighbor.

## Scoped deduction

The [[research/powerful_numbers_and_products/_index|conditional radical argument]]
proves finiteness for all four signs under abc directly, including
$2^n-1$. This is an author-recorded conditional deduction rather than an
extension attributed to CrowdMath's statement. It supplies neither an
unconditional bound nor an effective search range.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/crowdmath_2020_applications_abc_conjecture_powerful_numbers/_index|crowdmath_2020_applications_abc_conjecture_powerful_numbers]]
- [[../library/diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/_index|cushing_2016_powerful_numbers_abc_conjecture]]
- [[../library/diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/lemma_4_3|cushing_2016_powerful_numbers_abc_conjecture / lemma_4_3]]
- [[../library/diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/theorem_4_1|cushing_2016_powerful_numbers_abc_conjecture / theorem_4_1]]
- [[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/_index|guillabert_2026_erdos_problem_936_four_variants]]
- [[../library/diophantine_problems/guillabert_2026_erdos_problem_936_four_variants/erdos_936|guillabert_2026_erdos_problem_936_four_variants / erdos_936]]
- [[../library/diophantine_problems/kearney_2026_open_math_agents/_index|kearney_2026_open_math_agents]]
- [[../library/diophantine_problems/kearney_2026_open_math_agents/erdos_936|kearney_2026_open_math_agents / erdos_936]]
- [[../library/diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials/_index|le_2026_powerful_numbers_adjacent_powers_two_factorials]]
- [[../library/diophantine_problems/le_2026_powerful_numbers_adjacent_powers_two_factorials/erdos_936|le_2026_powerful_numbers_adjacent_powers_two_factorials / erdos_936]]
- [[../library/diophantine_problems/liu_2026_jsp_000778_lean/_index|liu_2026_jsp_000778_lean]]
- [[../library/diophantine_problems/liu_2026_jsp_000778_lean/erdos_936|liu_2026_jsp_000778_lean / erdos_936]]
- [[../library/factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/_index|goel_2026_brocards_1876_problem_solved_only_three_solutions_exist]]
- [[../library/factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_3|goel_2026_brocards_1876_problem_solved_only_three_solutions_exist / theorem_1_3]]
- [[../library/factorials_binomials/goel_2026_brocards_1876_problem_solved_only_three_solutions_exist/theorem_1_4|goel_2026_brocards_1876_problem_solved_only_three_solutions_exist / theorem_1_4]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/_index|kearney_2026_radicals_gaps_and_consecutive_products]]
- [[../library/factorials_binomials/kearney_2026_radicals_gaps_and_consecutive_products/theorem_3|kearney_2026_radicals_gaps_and_consecutive_products / theorem_3]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_936|liu_2026_number_theory_notes / erdos_936]]

<!-- END problem library links -->
