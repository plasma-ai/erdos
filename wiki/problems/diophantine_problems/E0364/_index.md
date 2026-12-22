---
name: problems/diophantine_problems/E0364
title: Problem 364
desc: |
  Asks whether three consecutive positive integers can all be powerful, meaning
  that every prime dividing such a number divides it at least twice.
tags:
- Number theory
- Powerful numbers
status: claimed
claim: disproved
erdosproblems_label: verifiable
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T15:45:11Z
---

# Problem 364

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0364/claims/_index|claims/]]: The 6 claim pages of Problem 364, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Are there any triples of consecutive positive integers all of
which are powerful (i.e. if $p\mid n$ then $p^2\mid n$)?

**Status.**
[[problems/diophantine_problems/E0364/claims/2026_12_15_openai|OpenAI]]
claims to exclude triples of powerful numbers with step one or two.
[[problems/diophantine_problems/E0364/claims/2026_12_15_an|Xiru An]]
claims that some prime divides the product of any three consecutive
positive integers exactly once. That prime would occur exactly once
in one of the three integers.

**Source.** [erdosproblems.com/364](https://www.erdosproblems.com/364), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #364,
https://www.erdosproblems.com/364.

**References.**

- [Ch25] Chan, Tsz Ho, A note on three consecutive powerful numbers. Integers
  (2025), Paper No. A7, 7.
- [Er76d] Erdős, P., Problems and results on number theoretic properties of
  consecutive integers and related questions. Proceedings of the Fifth Manitoba
  Conference on Numerical Mathematics (Univ. Manitoba, Winnipeg, Man., 1975)
  (1976), 25-44.
- [MoWa86] Mollin, R. A. and Walsh, P. G., On powerful numbers. Internat. J.
  Math. Math. Sci. (1986), 801-806.
- [Sh25] She, Jialai,
  [[../library/diophantine_problems/she_2025_nonexistence_consecutive_powerful_triplets_around_cubes/_index|Nonexistence of consecutive powerful triplets around cubes with prime-square factors]].
  Integers (2025), Paper No. A103, 9.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/364.lean),
pinned to the repository's revision of 2026-10-06, where the statement is
tagged open and carries no formal proof. The separate Lean development
by dawncx0825 states
[[../library/diophantine_problems/dawncx0825_2026_no_three_consecutive_powerful_numbers/erdos_364|the exclusion of every consecutive triple]].
It credits OpenAI with the mathematics and OpenAI Codex with the
Lean proofs. Its statement covers step one only.

## Current assessment

Erdős, Mollin and Walsh conjectured that no three consecutive positive
integers are powerful. Pairs occur infinitely often, as Mahler observed
from the Pell equation $x^2=8y^2+1$. Four consecutive integers include
one congruent to $2$ modulo $4$, so they cannot all be powerful.

On 15 December 2026, before An's paper appeared, OpenAI
[[problems/diophantine_problems/E0364/claims/2026_12_15_openai|claimed to exclude steps one and two]]
for increasing arithmetic progressions of three powerful numbers. In
[[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_1|Theorem 1.1]],
OpenAI claims to exclude triples by bounding the center $n=r^2s^3$
with $s$ squarefree. A bound on $ns^3$ restricts the possible pairs
$n,n+1$ with $4\mid n$. The paper reports 46 pairs in the search range
and a prime dividing $n-1$ exactly once for each. Its
[[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_2|lower bound on the step]]
applies only to equally spaced triples. Erdős [Er76d] also expected
$n_{k+2}-n_k>n_k^c$ for some $c>0$ for the sequence of powerful numbers
$n_k$, where the gaps need not be equal.

For [[problems/diophantine_problems/E0137/_index|Problem 137]],
[[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|An's Theorem 1]]
claims a prime of multiplicity one in every product of at least three
consecutive positive integers. A product of powerful numbers is
powerful, so the length-three case would exclude such triples.
The multiplicity in one term can differ from that in the product.
For example, $2$ occurs once in the first term of $2,3,4$ but three
times in their product.

An uses local estimates and geometry from OpenAI's paper together
with Theorem 10.2 of OpenAI's *Absolute spectral height inequalities
on the projective line*.
An's [[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|classification of triples]]
uses separate searches and does not assume the exclusion of
consecutive powerful numbers. The
[[problems/diophantine_problems/E0364/claims/evidence/verify/consecutive/_index|review of the deduction]]
verifies the implication from the length-three case. The reviews
for Problem 137 check the application of Theorem 10.2 but only
partly verify its proof.

The sources examined include the erdosproblems.com page and discussion
read 7 October 2026, its proof-claims tab, Sayim's Zenodo records, Ma's
arXiv record and the OpenAI preprint and separate Lean development read
20 December 2026. The written deduction from An's theorem supplies
no verification of OpenAI's search, the step-two exclusion or the
separate Lean development.

## Known results

The abc conjecture would imply that only finitely many triples exist.
According to the erdosproblems.com commentary read 7 October 2026, OEIS
A076445 excludes starts below $7.38\times10^{28}$.

For centers $x^3$, Chan [Ch25] excludes the
shape $x^3\mp1=p^3\cdot\square$ on both sides
([[problems/diophantine_problems/E0364/claims/2025_01_17_chan|claim page]],
[[../library/diophantine_problems/chan_2025_note_three_consecutive_powerful_numbers/_index|card]]),
and She [Sh25] excludes $x^3\mp1=p^2\cdot\text{cube}$ on both sides
([[problems/diophantine_problems/E0364/claims/2025_07_07_she|claim page]],
[[../library/diophantine_problems/she_2025_nonexistence_consecutive_powerful_triplets_around_cubes/_index|card]]).
[[problems/diophantine_problems/E0364/claims/2026_06_12_sayim|Sayim]]
claims to exclude the two mixed combinations.
[[problems/diophantine_problems/E0364/claims/2026_08_24_ma|Ma]]
claims to extend Chan's exclusion to centers that are $n$th powers for
every $n\geq5$ whose prime factors are all $\equiv5\pmod 8$.

Sayim's collected volume of 2026-10-04 (Zenodo 10.5281/zenodo.23127546),
linked from the discussion thread, reports computations and reductions.
Among them, no triple has a middle below $1.83\times10^{18}$, which is weaker
than the OEIS bound, and the number of consecutive pairs has a lower bound.
These computations do not decide the general case.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/chan_2025_note_three_consecutive_powerful_numbers/_index|chan_2025_note_three_consecutive_powerful_numbers]]
- [[../library/diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/_index|cushing_2016_powerful_numbers_abc_conjecture]]
- [[../library/diophantine_problems/cushing_2016_powerful_numbers_abc_conjecture/theorem_5_2|cushing_2016_powerful_numbers_abc_conjecture / theorem_5_2]]
- [[../library/diophantine_problems/dawncx0825_2026_no_three_consecutive_powerful_numbers/_index|dawncx0825_2026_no_three_consecutive_powerful_numbers]]
- [[../library/diophantine_problems/dawncx0825_2026_no_three_consecutive_powerful_numbers/erdos_364|dawncx0825_2026_no_three_consecutive_powerful_numbers / erdos_364]]
- [[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions]]
- [[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/proposition_16_1|openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions / proposition_16_1]]
- [[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_3|openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions / theorem_15_3]]
- [[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_4|openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions / theorem_15_4]]
- [[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_1|openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions / theorem_1_1]]
- [[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_2|openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions / theorem_1_2]]
- [[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_3_5|openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions / theorem_3_5]]
- [[../library/diophantine_problems/she_2025_nonexistence_consecutive_powerful_triplets_around_cubes/_index|she_2025_nonexistence_consecutive_powerful_triplets_around_cubes]]

<!-- END problem library links -->
