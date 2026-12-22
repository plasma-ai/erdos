---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps
desc: |
  Proves superquadratic growth for prime sequences with nondecreasing
  gaps by a uniform finite estimate. The written proof here uses
  Alpöge's Dirichlet theorem in Lemma 6.
license: CC-BY-4.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T05:43:51Z
---

# integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps

[[integer_sequences/_index|..]]

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/_index|evidence/]]: The two graded written reviews of Problem 455 using Alpöge's
Dirichlet theorem at the nonvanishing step of Lemma 6.

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/lemma_6|lemma_6]]: A lower bound uniform in nonsquare discriminants of polynomial
height, with the nonvanishing step supplied by Alpöge's theorem.

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|theorem_1]]: Gives a uniform lower bound for the last prime of a list with
nondecreasing gaps, exceeding its squared index by a growing factor.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*Superquadratic growth of sequences of primes with nondecreasing gaps*,
[Hexagon 2612.03252v1](https://hexagonmath.org/abs/2612.03252v1),
17 December 2026. The
[repository](https://github.com/H0W4RD-dev/erdos-455-proof)
contains the [manuscript](https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf)
and Lean proofs. The authors credit OpenAI Codex with assistance in
developing the proof, checking estimates and preparing the manuscript.

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/theorem_1|Theorem 1]]
answers [[../wiki/problems/integer_sequences/E0455/_index|Problem 455]]
by forcing $q_N/N^2$ to grow. It compares the entropy of the second
differences with the information they give about a prime and its next
gap modulo small primes.

The sieve uses [[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/lemma_6|Lemma 6]]
on quadratic discriminants. For the nonvanishing step on p. 9,
the written proof here uses
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|Alpöge's theorem for Dirichlet characters]]
in place of [5, Theorem 1.1]. The
[focused review](evidence/verify/lemma_6/_index.md)
covers that deduction.

**License.** Hexagon and the repository README, read on 2026-12-20, give
CC BY 4.0 for the paper and its TeX source. The README points separately
to licenses for third-party Lean code. No license for the authors' own
Lean code was found. No file of this source is held.

**Read status.** Proof verified on 22 December 2026 for the written
Theorem 1 and the limit with this substitution. The
[whole-claim review and grade](evidence/verify/whole_claim/_index.md)
cover the proof through the sieve and the entropy comparison. They
use the external theorem at statement depth. Neither the original
reference [5] nor the Lean development was verified here. The two
Lean conclusions were read.
