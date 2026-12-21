---
name: diophantine_problems/hong_2026_erdos_939_lean/jsp000780_all_four_targets
title: JSP000780.R31Closure.jsp000780_all_four_targets
desc: |
  Hong's Lean statement excludes coprime pairs of positive $r$-full
  integers with $r$-full sum for $r\ge4$, refuting universal existence.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/hong_2026_erdos_939_lean/_index|Hong's 17 December 2026 version]],
`layers/r31/closure/src/R31Closure.lean`, lines 199–214, the theorem
conjoins four conclusions. No two positive coprime 4-full integers have a
4-full sum, and the same holds with $4$ replaced by any $r\ge4$.
The set of solutions with $r-2$ distinct jointly coprime positive
$r$-full summands and $r$-full sum is empty for $r=4$. Consequently
it is false that such a set is nonempty for every $r\ge4$.

**Proof.** The reduction in `R30Closure` leaves the odd sums $c$ with
$2^{50}\le c<2^{65}$. The last step applies
`all_four_targets_of_odd50_65` to the sieve result
`no_odd_four_full_sum_50_65`. The definitions in
`layers/r6/src/Targets.lean` use factorization exponents.
`TargetSourceAdapters.lean` compares this with the divisibility condition
on positive inputs.

**Read status.** Claims checked against the target definitions and
conjunction. The comparison for positive inputs and final application
were read. The sieves and upstream height results were not verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  needs $r-2$ summands, so the exclusion for $r>4$ concerns a variant.
