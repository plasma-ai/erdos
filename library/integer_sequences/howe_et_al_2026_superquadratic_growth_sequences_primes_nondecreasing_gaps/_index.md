---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps
desc: |
  Claims that the nth term of an increasing prime sequence with
  nondecreasing gaps grows faster than its index squared, with a uniform
  finite estimate and Lean proofs.
license: CC-BY-4.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps

[[integer_sequences/_index|..]]

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|theorem_1]]: Claims a uniform lower bound for the last prime in a convex sequence,
exceeding the square of its index by a growing factor.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*Superquadratic growth of sequences of primes with nondecreasing gaps*,
[Hexagon 2612.03252v1](https://hexagonmath.org/abs/2612.03252v1),
17 December 2026. The
[repository](https://github.com/H0W4RD-dev/erdos-455-proof)
contains the manuscript and the Lean proofs.

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|Theorem 1]]
would answer [[../wiki/problems/integer_sequences/E0455/_index|Problem 455]]
by forcing a growing lower bound on $q_N/N^2$. The paper compares an upper
bound on the entropy of the second differences with the information they
give about successive primes and gaps modulo small primes.

**License.** Hexagon and the repository README, read on 2026-12-20, give
CC BY 4.0 for the paper and its TeX source. The README points separately
to licenses for third-party Lean code. No license for the authors' own
Lean code was found. No file of this source is held.

**Read status.** Claims checked against the manuscript source, the Hexagon
record and the two Lean conclusions. The outline and the use of the
zero-free region were read. No proof verification or Lean replay.
