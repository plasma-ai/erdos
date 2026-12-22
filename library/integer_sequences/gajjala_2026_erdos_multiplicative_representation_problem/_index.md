---
name: integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem
desc: |
  Rishikesh Gajjala's Lean formalization studies the second-order term
  for sets with at most two representations of each product by distinct
  members. The proof establishes existence of the constant.
license: Apache-2.0
created: 2026-12-22T04:52:37Z
updated: 2026-12-22T05:33:55Z
---

# integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem

[[integer_sequences/_index|..]]

[[integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/erdos_problem_796|erdos_problem_796]]: Gajjala proves convergence of the normalized error in the maximum
size of a set with at most two strict representations of any product.

[[integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 796.

***

**Source.** Rishikesh Gajjala,
[*On Erdős's Multiplicative Representation Problem*](https://github.com/rishigajjala/erdos-796-lean/tree/37f72e245ffec2bc31326d2388547f05ab02f13c),
Lean 4 formalization, version 1.0.0, 15 July 2026, Lean 4.30.0.
The README credits GPT 5.6 Sol with the initial arguments and Lean
proofs and describes subsequent human verification and rewriting.

**Digest.** The [existence theorem](erdos_problem_796.md) concerns
the error at the scale $n/\log n$ in the leading asymptotic. The
argument refines Erdős's decomposition by factor size. Gajjala relates
a combinatorial optimization over cofactors to estimates for primes
and semiprimes. The README credits Leo Goldmakher for an argument in
the Mertens development. The selected statement leaves the constant
unspecified.

**Read status.** Proof verified for the existence theorem by the
[[integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/verify/replay_receipt|kernel replay]]
and
[[integer_sequences/gajjala_2026_erdos_multiplicative_representation_problem/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The identification and numerical bounds for the
constant in the README and the manuscript proof remain unchecked.

**Held source.** The
[archive](evidence/assets/erdos_796_formalization.tar.gz) contains
the selected files from
`rishigajjala/erdos-796-lean` at
`37f72e245ffec2bc31326d2388547f05ab02f13c`.
These are `LICENSE`, `NOTICE`,
`lean-toolchain`, `lakefile.lean`, `lake-manifest.json`, `Erdos796.lean`
and the `Erdos796` directory. The selection omits the paper, audit
driver, documentation, other scripts and repository metadata. The
manifest pins Mathlib and PrimeNumberTheoremAnd separately. The
[reproduction script](evidence/util/replay.sh) obtains the dependencies
and checks the selected declaration against the
[standalone statement](evidence/assets/comparator/Challenge.lean).

**License.** The
[project license](https://github.com/rishigajjala/erdos-796-lean/blob/37f72e245ffec2bc31326d2388547f05ab02f13c/LICENSE),
README and citation file, read 22 December 2026, give Apache 2.0.
The NOTICE credits Gajjala and identifies the separate dependencies.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0796/_index|#796]] asks
  whether the normalized second-order error converges to a constant
  when representations use strictly increasing pairs.
