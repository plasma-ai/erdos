---
name: problems/diophantine_problems/E0938
title: Problem 938
desc: |
  Asks whether only finitely many runs of three consecutive powerful numbers
  (integers divisible by the square of each of their prime factors) are equally
  spaced.
tags:
- Number theory
- Powerful numbers
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-04T01:53:06Z
---

# Problem 938

[[problems/diophantine_problems/_index|..]]

***

**Statement.** Let $A=\{n_1<n_2<\cdots\}$ be the sequence of powerful numbers
(if $p\mid n$ then $p^2\mid n$).

Are there only finitely many three-term progressions of consecutive terms
$n_k,n_{k+1},n_{k+2}$?

**Status.** Open.

**Source.** [erdosproblems.com/938](https://www.erdosproblems.com/938), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #938,
https://www.erdosproblems.com/938.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/938.lean).

## Current assessment

The [[research/powerful_numbers_and_products/_index|Pell interval certificate]]
exhausts every powerful number in $[130530625,130576327]$, the first
interval in the held van Doorn construction, and finds four additional
powerful numbers between the proposed progression terms. The seed therefore
fails consecutiveness. The construction's one-core-at-a-time avoidance
result does not establish simultaneous avoidance for all unwanted cores.
Neither the finite certificate nor that quantifier observation decides the
whole Pell family or the erdosproblems.com question. No broader standing survey
is supplied here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/_index|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful]]
- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/conjecture_5|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful / conjecture_5]]
- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/conjecture_7|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful / conjecture_7]]
- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/corollary_3|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful / corollary_3]]
- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/lemma_2|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful / lemma_2]]
- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/lemma_6|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful / lemma_6]]
- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/theorem_1|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful / theorem_1]]
- [[../library/diophantine_problems/doorn_2026_three_term_arithmetic_progressions_consecutive_powerful/theorem_4|doorn_2026_three_term_arithmetic_progressions_consecutive_powerful / theorem_4]]
- [[../library/diophantine_problems/narumi_2025_number_k_full_integers_between_three/_index|narumi_2025_number_k_full_integers_between_three]]
- [[../library/diophantine_problems/narumi_2025_number_k_full_integers_between_three/corollary_1|narumi_2025_number_k_full_integers_between_three / corollary_1]]
- [[../library/diophantine_problems/narumi_2025_number_k_full_integers_between_three/theorem_1|narumi_2025_number_k_full_integers_between_three / theorem_1]]

<!-- END problem library links -->
