---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6
desc: |
  The uniform estimate on nonsquare discriminants in §4.1 under
  the stated Dirichlet nonvanishing theorem.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/_index|..]]

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6/grade|grade]]: PASS for the focused review of Lemma 6 with the substituted
nonvanishing theorem, up to the end of the lemma.

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6/review|review]]: The uniform quadratic root estimate as a deduction from the
nonvanishing of Dirichlet L-functions in the indicated disk.

***

## Subject

The [frozen subject](../../assets/lemma_6/subject.md) of
22 December 2026 at 05:07:24 UTC covers the statement and proof of
[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/lemma_6|Lemma 6]]
in §4.1 of Howe, Huffman, Kohlmeyer and Kruer, 17 December 2026.
The file `lemma.pdf` was the extract from
[p. 9](https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf)
from the lemma through the end of its proof. The contract was
`docs/verification.md` as read that day.

At the appeal to [5, Theorem 1.1], substitute
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|Alpöge's Dirichlet nonvanishing theorem]]
of 20 November 2026. The statement and the analytic conventions are
given in the subject. The [whole-claim record](../whole_claim/_index.md)
explains the standing of the premise, the challenge statement and
the Mathlib v4.33.1 interface. The focused review checks their use
at supplied statement depth.

## Review and grade

An independent mathematical reviewer (GPT-6) returned
[refutation-failed](review.md) on 22 December 2026 at 05:10:29 UTC.
A separate independent mathematical grader (GPT-6) gave a
[grade of PASS](grade.md) at 05:12:24 UTC. Both worked in fresh
contexts and recorded no excluded exposure.

The grade covers the actual character modulo $4|\Delta|$, including
square factors, the holomorphic logarithm on $|s-2|<9/8$, comparison
at both endpoints and the errors after removing higher powers and
the two tails. For every fixed $C>0$ the estimate holds uniformly
for every nonsquare $|\Delta|\le N^C$ for all sufficiently large $N$.
The proof of the external result, the original reference and the
rest of Problem 455 were outside scope. The
[combined review](../whole_claim/review.md) and
[its grade](../whole_claim/grade.md) cover the application in Lemma 7.

## Filing

The subject replaces the internal revision and private directions
with the UTC time, contract and scope. The source headers are retained.
The expanded challenge code is given by its locator and its full
mathematical content. Read its Lean text at that source. No outside
file is included. Analytic conventions use dollar signs for inline
mathematics.

The report and grade gained page metadata, a title separator, house
math delimiters, display spacing and line wrapping. The report is
filed as `review.md`. References to it, the subject and the contract
use the filed paths. The mathematical checks, exclusions, dates and
verdict are unchanged.
