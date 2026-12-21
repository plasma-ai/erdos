---
name: diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions
desc: |
  OpenAI claims to exclude three powerful numbers in arithmetic progression
  with step one or two. The preprint gives a lower bound on the step and
  estimates on prime factors of multiplicity one.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions

[[diophantine_problems/_index|..]]

[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/proposition_16_1|proposition_16_1]]: OpenAI reports that none of 46 powerful pairs one apart and 15 pairs
two apart in the specified ranges extends to a powerful progression
on the left.

[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_3|theorem_15_3]]: A claimed height bound for a reduced fraction in terms of its denominator
and simple prime factors of its numerator and the difference of squares.

[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_4|theorem_15_4]]: OpenAI states explicit height bounds and parity conditions on the
center of a powerful progression of step one or two.

[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_1|theorem_1_1]]: OpenAI claims that an arithmetic progression of three powerful positive
integers has common difference at least three if it is increasing.

[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_2|theorem_1_2]]: OpenAI states power lower bounds for the step of a powerful progression
and for products of primes dividing consecutive integers exactly once.

[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_3_5|theorem_3_5]]: OpenAI states an inequality comparing weighted local approximations of an
algebraic direction with a metric on its conjugate rows.

***

OpenAI, *The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions*,
[preprint](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/paper.pdf),
dated 14 December 2026. The public repository's merge of 15 December 2026
(07:46 UTC) includes the manuscript and its
[computations](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026/verification/computations).
The root
[license](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/LICENSE),
read 20 December 2026, is Apache 2.0. No file of this source is held.

The manuscript applies its
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_3_5|spectral inequality]]
to a point above the ratio of center to step. The resulting
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_3|weighted height estimate]]
penalizes high prime powers in the center. For steps one and two
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_4|Theorem 15.4]]
restricts the range of
the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/proposition_16_1|search for powerful pairs]].
The manuscript claims that no pair in these ranges extends to a triple
([[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_1|Theorem 1.1]]).
A different interval of frequencies gives
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_2|Theorem 1.2]],
including a power lower bound for the step. The paper uses OpenAI's
unrefereed manuscripts on adelic comparison [42, 43] and says on p. 3 that
its proof is independent of the abc inequality.

The release's
[scope statement](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/docs/385.md)
covers Beal's conjecture and Fermat's Last Theorem. The
[[diophantine_problems/dawncx0825_2026_no_three_consecutive_powerful_numbers/erdos_364|separate Lean development]]
by dawncx0825 concerns step one.

**Read status.** Claims checked for the six linked statements. The
deductions in Sections 14–16 were read in part. Neither the proof nor the
computations have been verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  is exactly the step-one case of Theorem 1.1.
