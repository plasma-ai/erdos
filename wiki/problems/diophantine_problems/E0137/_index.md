---
name: problems/diophantine_problems/E0137
title: Problem 137
desc: |
  Asks whether the product of $k\ge3$ consecutive positive integers can ever be
  powerful, meaning that $p^2$ divides it whenever a prime $p$ does.
tags:
- Number theory
- Powerful numbers
status: claimed
claim: disproved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 137

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0137/claims/_index|claims/]]: The 1 claim page of Problem 137. The problem's standing derives from it.

***

**Statement.** We say that $N$ is powerful if whenever $p\mid N$ we also have
$p^2\mid N$. Let $k\geq 3$. Can the product of any $k$ consecutive positive
integers ever be powerful?

**Status.**
[[problems/diophantine_problems/E0137/claims/2026_12_15_an|Xiru An]]
claims that for every starting point and length $k\ge3$, some prime
divides the whole product exactly once. The argument uses spectral
and local estimates from two OpenAI preprints of 14 December 2026.

**Source.** [erdosproblems.com/137](https://www.erdosproblems.com/137), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #137,
https://www.erdosproblems.com/137.

**References.**

- [Er82c] Erdős, P., Miscellaneous problems in number theory. Congr. Numer.
  (1982), 25-45.
- [Er97c] Erdős, Paul, Some of my favorite problems and results. The
  mathematics of Paul Erdős, I (1997), 47-67.
- [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathematique
  (1980).
- [ErSe75] Erdős, P. and Selfridge, J. L., The product of consecutive integers
  is never a power. Illinois J. Math. (1975), 292-301.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/137.lean).
An's
[[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/erdos_137|Lean theorem]]
states the same exclusion for $(n,n+k]$ with $n\ge0$. The formal
argument uses a different comparison from length 13 on. The Lean
proof has not been replayed here.

## Current assessment

A prime occurring once in one term can divide another. Thus it does
not suffice to exclude a block of individually powerful numbers.
[[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|An's Theorem 1]]
claims a prime of total exponent one. This would be sharp since
$8\cdot9=2^3 3^2$ is powerful.

The argument in the 15 December 2026 paper splits into three ranges.
Assuming the two global spectral inequalities, it proceeds as follows.

- For $3\le k\le12$, marking repeated divisors from primes at least
  five leaves three consecutive unmarked terms. In a powerful block
  their product could have no prime above three occurring exactly
  once. The
  [[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|triple classification]]
  leaves only the centers $2,3,49$. The first two give a block
  starting at 1 or 2 and hence a factorial with a simple prime.
  The triple about 49 has simple prime 3. Any extension in this
  range includes 47 or 51, giving the simple prime 47 or 17.
- For $13\le k\le17$, Corollary 4 handles the remaining residue
  classes of starts modulo 30030. A modified center estimate and
  finite searches exclude them all.
- For $k\ge18$, Theorem 5 assigns each prime to one position of
  maximum valuation. A comparison on the whole block excludes all
  lengths from 128 onward and bounds the remaining starts. Finite
  sieves and direct products finish lengths 18–127.

The [[problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/_index|whole review]]
includes five independent computations and a separate grade. The
[[problems/diophantine_problems/E0137/claims/evidence/verify/spectral_estimates/_index|spectral review]]
checks the use of Theorems 2.1 and 10.2 of *Absolute spectral height
inequalities on the projective line* and the local and geometric inputs
from *The Erdős–Mollin–Walsh conjecture and gaps in powerful
progressions*. The reviews verify the deductions from the two global
inequalities but only parts of their proofs. In particular, the
simultaneous calibration and underlying tensor inequalities remain
unverified here. The simultaneous trials in the companion manuscript
play no part in this argument.

## Known Results

[[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/theorem_1|Erdős and Selfridge]]
exclude perfect powers for every length at least two. A powerful number
need not be a perfect power, as $8\cdot9$ illustrates.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/_index|an_2026_powerful_products_consecutive_integers]]
- [[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|an_2026_powerful_products_consecutive_integers / theorem_1]]
- [[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|an_2026_powerful_products_consecutive_integers / theorem_2]]
- [[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/_index|erdos_1975_product_consecutive_integers_is_never_power]]
- [[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/conjecture_p292|erdos_1975_product_consecutive_integers_is_never_power / conjecture_p292]]
- [[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/theorem_2|erdos_1975_product_consecutive_integers_is_never_power / theorem_2]]
- [[../library/diophantine_problems/pandey_2024_squarefree_numbers_short_intervals/_index|pandey_2024_squarefree_numbers_short_intervals]]
- [[../library/diophantine_problems/pandey_2024_squarefree_numbers_short_intervals/theorem_1_1|pandey_2024_squarefree_numbers_short_intervals / theorem_1_1]]
- [[../library/factorials_binomials/erdos_1982_miscellaneous_problems_number_theory/_index|erdos_1982_miscellaneous_problems_number_theory]]
- [[../library/factorials_binomials/erdos_1982_miscellaneous_problems_number_theory/conjecture_p27|erdos_1982_miscellaneous_problems_number_theory / conjecture_p27]]
- [[../library/factorials_binomials/erdos_1982_miscellaneous_problems_number_theory/conjecture_p28|erdos_1982_miscellaneous_problems_number_theory / conjecture_p28]]

<!-- END problem library links -->
