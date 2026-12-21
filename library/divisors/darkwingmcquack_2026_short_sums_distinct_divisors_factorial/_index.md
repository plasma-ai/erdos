---
name: divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial
desc: |
  A Lean submission by DarkWingMcQuack claims a fifth-power logarithmic
  bound for factorial divisor sums by covering binary positions using
  translates of sets of digits.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial

[[divisors/_index|..]]

[[divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial/factorial_fifth|factorial_fifth]]: The Lean submission claims that the practical height of n! is eventually
bounded by a constant times the fifth power of log n.

***

DarkWingMcQuack, *Short sums of distinct divisors of a factorial*,
[LeftToSolve submission 1331](https://github.com/lefttosolve2/open-math-agents/pull/1331),
27 November 2026, `proofs/Erdos18.erdos_18c.lean`. The submission names
Codex and the model `gpt-6.2-astra`. The file has no byline. The commit
gives only the first name Lukas.

**Digest.** The claimed
[[divisors/darkwingmcquack_2026_short_sums_distinct_divisors_factorial/factorial_fifth|fifth-power bound]]
answers the last question of
[[../wiki/problems/divisors/E0018/_index|Problem 18]].
The source credits Kohlmeyer and Kruer for the divisor digits and
transfer to factorials, and Howe and coauthors for the prior ninth-power
bound.

**License.** The submission and its Lean file, read on 2026-12-20, state
no terms. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in the submitted patch.
The final deduction and selected intermediate statements were read.
Neither the checker configuration nor its imported revision of
formal-conjectures was checked. No proof was built here.
