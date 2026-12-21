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

**Status.** Claimed.
[[problems/diophantine_problems/E0137/claims/2026_12_15_an|Xiru An]]
claims a negative answer for all $k\ge3$.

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
claims to exclude a powerful block on $(n,n+k]$ for natural
$n$ and $k\ge3$. The start $n+1$ ranges over all positive integers.

## Current assessment

A prime occurring once in one term can divide another, so excluding blocks
of individually powerful terms would not suffice. An's
[[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_1|Theorem 1]]
claims a prime occurring exactly once in the entire product. This would
be sharp in length, since $8\cdot9=2^3 3^2$ is powerful.

The papers and Lean entry statements examined on 2026-12-20 use spectral
height estimates and finite computations. The proofs and their imported
results have not been independently verified here.

## Known Results

[[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/theorem_1|Erdős and Selfridge]]
exclude perfect powers for every length at least two. A powerful number
need not be a perfect power, as $8\cdot9$ illustrates. An's
[[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/theorem_2|triple classification]]
claims that only the centers $2,3,49$ yield triples with no prime greater
than three occurring exactly once. The paper uses this for lengths through
$12$, a separate search through $17$ and a comparison on the whole block
for lengths at least $18$. The Lean argument starts the latter comparison
at $13$.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/an_2026_powerful_products_consecutive_integers/_index|an_2026_powerful_products_consecutive_integers]]
- [[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/_index|erdos_1975_product_consecutive_integers_is_never_power]]
- [[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/conjecture_p292|erdos_1975_product_consecutive_integers_is_never_power / conjecture_p292]]
- [[../library/diophantine_problems/erdos_1975_product_consecutive_integers_is_never_power/theorem_2|erdos_1975_product_consecutive_integers_is_never_power / theorem_2]]
- [[../library/diophantine_problems/pandey_2024_squarefree_numbers_short_intervals/_index|pandey_2024_squarefree_numbers_short_intervals]]
- [[../library/diophantine_problems/pandey_2024_squarefree_numbers_short_intervals/theorem_1_1|pandey_2024_squarefree_numbers_short_intervals / theorem_1_1]]
- [[../library/factorials_binomials/erdos_1982_miscellaneous_problems_number_theory/_index|erdos_1982_miscellaneous_problems_number_theory]]
- [[../library/factorials_binomials/erdos_1982_miscellaneous_problems_number_theory/conjecture_p27|erdos_1982_miscellaneous_problems_number_theory / conjecture_p27]]
- [[../library/factorials_binomials/erdos_1982_miscellaneous_problems_number_theory/conjecture_p28|erdos_1982_miscellaneous_problems_number_theory / conjecture_p28]]

<!-- END problem library links -->
