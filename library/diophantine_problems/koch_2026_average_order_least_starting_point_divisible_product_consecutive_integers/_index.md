---
name: diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers
title: Average least starting point of a divisible product
desc: |
  Koch determines the order of the sum of the least positive starting
  points of divisible products of each fixed length $k\ge2$, with a
  logarithmic saving of exponent $1-1/k$.
license: CC-BY-4.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T05:33:55Z
---

# Average least starting point of a divisible product

[[diophantine_problems/_index|..]]

[[diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/theorem_1|theorem_1]]: For every fixed $k\ge2$, Koch proves that the sum of the least positive
starting points through $x$ has order $x^2(\log x)^{1/k-1}$.

***

Bennet Luis Koch, *The average order of the least starting point of a
divisible product of consecutive integers*, version 1.0, 12 December 2026,
[Zenodo 25129805](https://doi.org/10.5281/zenodo.25129805). The paper credits
OpenAI's ChatGPT and Codex with help on the argument, checks and writing.

**Holding terms.** The Zenodo record and the source archive's README, read
2026-12-20, give CC BY 4.0 for the paper. The README assigns the accompanying
verification code the MIT license. No file of this source is held.

**Digest.** For a squarefree divisor with primes larger than the block length,
each prime can divide any one term. Koch estimates how small the first
admissible starting point can be as these assignments vary.
[[diophantine_problems/koch_2026_average_order_least_starting_point_divisible_product_consecutive_integers/theorem_1|Theorem 1]]
gives matching upper and lower bounds, answering both questions of
[[../wiki/problems/diophantine_problems/E0394/_index|Problem 394]].

**Read status.** Proof verified for Theorem 1. The
[[../wiki/problems/diophantine_problems/E0394/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/diophantine_problems/E0394/claims/evidence/verify/whole_claim/grade|passing grade]]
of 22 December 2026 cover §§1–5 of version 1.0 and both applications.
The external prime estimates were checked at the level of their
statements and uses. The supplementary examples play no role.
