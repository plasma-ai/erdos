---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim
desc: |
  The substituted argument in §§1–5 of Howe et al., with the strict
  uniform bound for finite lists and the full limit for Problem 455.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/_index|..]]

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/grade|grade]]: PASS for the review of the substituted proof of Theorem 1 and
its application to Problem 455.

[[integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/whole_claim/review|review]]: The uniform finite bound and the full limit with Alpöge's
Dirichlet theorem in Lemma 6, examined on 22 December 2026.

***

## Subject

The [combined subject](../../assets/whole_claim/subject.md) was
frozen on 22 December 2026 at 05:15 UTC. It contains the Statement
of [[../wiki/problems/integer_sequences/E0455/_index|Problem 455]]
and the mathematical part of
[[../wiki/problems/integer_sequences/E0455/claims/2026_12_17_howe_huffman_kohlmeyer_kruer|the December claim]]
as read at 04:57:19 UTC. The contract was `docs/verification.md`
as read that day.

- `howe.pdf` was the mathematical text of Howe, Huffman, Kohlmeyer
  and Kruer, [Hexagon 2612.03252v1](https://hexagonmath.org/abs/2612.03252v1),
  17 December 2026. The reading copy included pp. 1–13 and the
  references on p. 14 of the [pinned manuscript](https://github.com/H0W4RD-dev/erdos-455-proof/blob/14023e55a424db58dac5ff6bae5b9e09c34f60a9/Erdos455.pdf).
  It excluded acknowledgments and contacts.
- The sole change is in Lemma 6 on p. 9. Replace [5, Theorem 1.1]
  by [[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re|Alpöge's nonvanishing theorem]]
  for Dirichlet characters from the original release of 20 November
  2026. The proof and the application through (30) were examined
  together with this replacement.
- The subject includes the reading of the result page, the challenge
  statement of item 3 in
  [Sutherland's record](https://math.mit.edu/~drew/grh/)
  of 27 November 2026 and the analytic interface in Mathlib v4.33.1,
  `DirichletContinuation.lean`, lines 61, 75 and 92. These identify
  the continued function, its series on $\Re s>1$ and holomorphy
  away from the principal pole. The review checks their use at
  statement depth. Its section on premises also gives the classical
  estimates and their reading depth.

## External standing

The
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|source card]]
accepts this particular result, `LFunction_ne_zero_of_half_lt_re`,
under the named exception for the five release theorems in
`docs/anatomy.md`. The Dirichlet case rests on the published kernel
checks, axiom report and independent rebuild recorded by Sutherland.
The joint certification concerns the zeta case. This exception
confers no tier and requires no inference from an inner lemma.

The
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/evidence/verify/statement_fidelity/grade|statement grade, F3]]
covers the principal exception and imprimitive characters. The
wording qualification about the assigned value at the principal
pole cannot arise in Lemma 6, since the character is nonprincipal.
The two headers alone would not establish the expanded statement.
The 455 reviews rely on the supplied identification. They do not
recheck the external proof or its formal certification.

## Review and grade

The [independent review](review.md) on 22 December 2026 at 05:22 UTC
gave **refutation-failed**. The independent [grade](grade.md) at
05:26:31 UTC was **PASS**. The reviewer and grader were distinct
mathematical readers (GPT-6) in fresh contexts. Neither reported
excluded exposure. The grade covers the absolute threshold, the
strict endpoint inequality for all lists, including ties in their
gaps, and the one-based limit.

The project owner authorized acceptance on this graded written
evidence. The grade includes the uniformity over growing families
of polynomials, both determinant estimates, the choice of common
samples and the entropy comparison. The
[separate examination of Lemma 6](../lemma_6/_index.md)
stops before the sieve. A different review assuming the Dirichlet
statement of [5] did not examine this substitution and supplies no
part of the acceptance. No general Hecke assertion, proof of [5]
or formalization of Problem 455 is certified.

## Filing

The subject replaces the internal revision and private directions
with the dates, contract and scope. The two problem and claim
extracts are unchanged. The current pages give the same bound and
limit directly and identify the substitution and assessments.
The result pages are editorial accounts of the reviewed argument.

The two source headers are retained. The expanded challenge code
is given by its locator and its full mathematical content. Its Lean
text is to be read at the named source. No outside file is included.
The subject uses dollar signs for inline mathematics in the analytic
conventions. The report and grade gained page metadata, a title
separator, display spacing and line wrapping. Bullet markers are
normalized. The report is filed as `review.md`. References to it,
the subject and the contract use the filed paths. Dates, exclusions,
mathematical checks and the verdict are unchanged.
