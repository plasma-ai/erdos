---
name: diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4
desc: |
  Keito Takeyama's Lean development claims an infinite pairwise coprime
  family of positive non-representable integers for every pair of
  coprime bases greater than one outside $\{2,3\}$.
license: MIT
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4

[[diophantine_problems/_index|..]]

[[diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4/erdos_1110|erdos_1110]]: Takeyama's Lean theorem gives an infinite pairwise coprime set of
exceptions for each coprime $p>q\ge2$ with $(p,q)\ne(3,2)$.

***

Keito Takeyama, *Erdős Problem #1110 in Lean 4: Complete Unconditional
Resolution via q-Adic Antichain Descent and Euler-Totient Modular
Power-Ratio Density*,
[Zenodo 24770250](https://doi.org/10.5281/zenodo.24770250),
3 December 2026, [repository](https://github.com/sntntHb/erdos-1110-lean4).
The Zenodo metadata and `CITATION.cff` give version 2.0.0. The deposited
archive is named `erdos-1110-lean4-v2.0.1.zip`. Both the record and the
archive's `LICENSE` give MIT (read 20 December 2026). No file of this
source is held.

The
[[diophantine_problems/takeyama_2026_erdos_problem_1110_lean_4/erdos_1110|main theorem]]
addresses coprimality. The development combines descent on the exponent
pairs with Euler's theorem, elementary congruence obstructions and
counting in a rectangle. The density of exceptions is a separate question.

**Read status.** Claims checked against the definitions and final theorem
in the deposited Lean file. The proof outline and final case split were
read, without building or replaying the development.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E1110/_index|Problem 1110]]
  has the pairwise conclusion as one reading of its second question.
