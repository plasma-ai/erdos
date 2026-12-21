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
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 364

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0364/claims/_index|claims/]]: The 5 claim pages of Problem 364, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Are there any triples of consecutive positive integers all of
which are powerful (i.e. if $p\mid n$ then $p^2\mid n$)?

**Status.** OpenAI
[[problems/diophantine_problems/E0364/claims/2026_12_15_openai|claims a negative answer]].
Its Theorem 1.1 would exclude both step one and step two in an
increasing arithmetic progression of three powerful positive integers.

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

## Current assessment

Erdős, Mollin and Walsh conjectured that no three consecutive positive
integers are powerful. Pairs occur infinitely often, as Mahler observed
from the Pell equation $x^2=8y^2+1$. Four consecutive integers include
one congruent to $2$ modulo $4$, so they cannot all be powerful.

In
[[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_1|Theorem 1.1]],
OpenAI claims to exclude triples by bounding the center $n=r^2s^3$
with $s$ squarefree. A bound on $ns^3$ restricts the possible pairs
$n,n+1$ with $4\mid n$. The paper reports 46 pairs in the search range
and a prime dividing $n-1$ exactly once for each. Its
[[../library/diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_2|lower bound on the step]]
applies only to equally spaced triples. Erdős [Er76d] also expected
$n_{k+2}-n_k>n_k^c$ for some $c>0$ for the sequence of powerful numbers
$n_k$, where the gaps need not be equal.

The sources examined include the erdosproblems.com page and discussion
read 7 October 2026, its proof-claims tab, Sayim's Zenodo records, Ma's
arXiv record and the OpenAI preprint and separate Lean development read
20 December 2026. No independent proof review or Lean replay was made here.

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
