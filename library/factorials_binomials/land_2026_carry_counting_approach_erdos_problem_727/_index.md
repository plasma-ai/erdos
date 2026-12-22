---
name: factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727
title: "A carry-counting approach to the $k=3$ case of Erdős Problem 727"
desc: |
  Johan Land proves that infinitely many positive integers $n$ satisfy
  $((n+3)!)^2\mid(2n)!$, giving the cases $k=3$ and $k=2$ of Erdős Problem
  727.
license: unstated
created: 2026-12-22T06:33:18Z
updated: 2026-12-22T06:38:41Z
---

# A carry-counting approach to the $k=3$ case of Erdős Problem 727

[[factorials_binomials/_index|..]]

[[factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/corollary_1_2|corollary_1_2]]: Every solution for $k=3$ is a solution for $k=2$, giving infinitely many
such integers.

[[factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/theorem_1_1|theorem_1_1]]: A fixed progression in a quadratic family supplies infinitely many integers
$n$ for which $((n+3)!)^2$ divides $(2n)!$.

***

Johan Land, *A carry-counting approach to the $k=3$ case of Erdős
Problem 727*, [draft dated 6 September 2026](https://github.com/beetree/math_erdos_727/blob/2c0f2bbbbba46f82011a232233bd0c852c197439/erdos_727_partial_proof.pdf),
8 pp., posted on 7 September. Page 8 credits `gpt-6-astra`, `fable 5.1`
and `gemini-3.8` for assistance. The
[[../wiki/problems/factorials_binomials/E0727/claims/2026_09_07_land|claim page]]
records the names as supplied in the submission form.

Land chooses $n=210t^2+391t+179$ so that each of the three consecutive
integers above $n$ factors into two linear forms. He prescribes digits
at primes through $1000$ and bounds how often the remaining primes give
too few carries when doubling $n$. The proof uses the prime number
theorem for fixed arithmetic progressions. The author's Lean development
uses a separate argument, as explained on p. 8.

**Results.** [[factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/theorem_1_1|Theorem 1.1]]
gives infinitely many solutions for $k=3$.
[[factorials_binomials/land_2026_carry_counting_approach_erdos_problem_727/corollary_1_2|Corollary 1.2]]
uses the same witnesses for $k=2$.

**License.** The PDF and
[TeX source](https://github.com/beetree/math_erdos_727/blob/2c0f2bbbbba46f82011a232233bd0c852c197439/erdos_727_partial_proof.tex)
show no license for the manuscript. The
[repository root](https://github.com/beetree/math_erdos_727/tree/2c0f2bbbbba46f82011a232233bd0c852c197439)
lists no license file in this edition (read 22 December 2026 UTC).
No source file is held because no recorded license permits redistribution.

**Read status.** Proof verified for the two infinitude assertions in
§§1–7, pp. 1–7, with the external prime estimates checked at statement
depth. The [[../wiki/problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/_index|review record]]
identifies the supplied passages, including the exclusion of the
status paragraph on p. 1. The independent review and grade of
22 December 2026 UTC give no separate decision on the counting result
and do not assess the Lean proof.

**Bears on.** [[../wiki/problems/factorials_binomials/E0727/_index|Problem 727]]
at two fixed values. The paper makes no claim for $k\ge4$.
