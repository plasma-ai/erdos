---
name: problems/diophantine_problems/E1110/claims/2026_12_12_cresswell
title: Cresswell's densities and coprime exceptions for all pairs
desc: |
  Ben Cresswell's Lean proof gives exact natural densities for all coprime
  bases greater than one and infinitely many pairwise coprime exceptions
  passing every congruence test for each pair except $\{2,3\}$.
authors:
- Ben Cresswell
status: accepted
claim: answered
scope: full
evidence:
- formalized
published: 2026-12-12
submitted: 2026-12-12
links:
- url: https://projectdiderot.com/papers/5ef2a6c6-85ae-4841-8e13-0d1aeac5a521
  kind: preprint
  date: 2026-12-12
- url: https://projectdiderot.com/papers/19c424d2-a7da-4a83-964b-2f98b866ead6
  kind: preprint
  date: 2026-12-12
- url: https://github.com/ben-cresswell4-crypto/erdos-1110/releases/download/v1.0.0/AntichainSums.pdf
  kind: preprint
  date: 2026-12-12
- url: https://github.com/ben-cresswell4-crypto/erdos-1110/releases/download/v1.0.0/LocalGlobal.pdf
  kind: preprint
  date: 2026-12-12
- url: https://github.com/ben-cresswell4-crypto/erdos-1110/tree/25c1ef556d896db530e0aec65791ab985abbfff1
  kind: formalization
  date: 2026-12-12
- url: https://doi.org/10.5281/zenodo.25131993
  kind: formalization
  date: 2026-12-12
- url: https://github.com/teorth/erdosproblems/pull/739
  kind: discussion
  date: 2026-12-12
- url: https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49018816662
  kind: record
  date: 2026-12-12
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-15-000016&version=1
  kind: record
  date: 2026-12-15
created: 2026-12-20T02:40:53Z
updated: 2026-12-22T02:30:34Z
---

***

**Claim.** For coprime integers $p,q>1$, let $R$ comprise the sums of
finite subsets of $\{p^iq^j:i,j\ge0\}$ in which no two distinct terms
divide one another. Ben Cresswell claims that the positive integers
outside $R$ have natural density $0$ for the unordered pairs
$\{2,3\},\{2,5\},\{3,5\}$, density $1/2,1/4,2/3$ for
$\{2,7\},\{2,9\},\{3,4\}$ respectively and density $1$ otherwise.

For each pair except $\{2,3\}$ and every positive integer $D$, he also
claims an infinite pairwise coprime set of integers $n>1$ outside $R$
with $\gcd(n,pqD)=1$. For each such $n$ and every fixed modulus $m>0$
there are arbitrarily large $t\in R$ congruent to $n$ modulo $m$.

**Submission note.** The [workflow](https://github.com/PalomarRegistry/PalomarSubmission/actions/runs/49018816662)
for submission `i8d814eipno3` began on 12 December 2026 at 19:52 UTC.
Its start gives an upper bound for `submitted`.
Palomar entry PALOMAR-2026-12-15-000016, version 1,
registered on 15 December 2026, names Ben Cresswell as author. The
submission identifies the submitter as a maintainer without giving
an account name. The abstract reads

> For coprime integers p and q greater than one, consider sums of distinct
> products p^i q^j with nonnegative exponents, where no summand divides
> another. The positive integers so represented have natural density 1 for
> {2,3}, {2,5} and {3,5}, 1/2 for {2,7}, 3/4 for {2,9}, 1/3 for {3,4}, and
> 0 for every other unordered pair. The complementary densities answer the
> density question in Erdős problem 1110. For each pair except {2,3} there
> are infinitely many pairwise coprime nonrepresentable integers that are
> representable modulo every positive integer.

**Covers.** Both questions of
[[problems/diophantine_problems/E1110/_index|Problem 1110]], including
both readings of coprimality. Cresswell credits Yu and Chen and
[[problems/diophantine_problems/E1110/claims/2026_08_05_apiros3|Kamegai]]
with the earlier coprime families. The additional condition is local
representation for every modulus.

**Depends on.** Cresswell's
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem|ErdosLewin.full_problem]]
in `Companion.lean` includes the two density limits and proves the
existence of the family for every $D>0$. The proof uses no earlier
claim as a hypothesis.

**Preprints.** The
[[../library/diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/theorem|density theorem]]
refutes Yu and Chen's Conjecture 1.5 for all five pairs where they
predicted zero represented density. The companion's
[[../library/diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_1|Theorem 1]]
gives a finite test for local representation of numbers prime to $pq$.
Its
[[../library/diophantine_problems/cresswell_2026_local_global_representation_divisibility_antichains/theorem_2|Theorem 2]]
uses the density result and extends Kamegai's construction.

**Attribution.** The byline here follows the two release PDFs and the
Lean project's author list, also used by Zenodo and Palomar. Both Diderot
postings list Ben Cresswell and OpenAI Codex as authors. The project
credits OpenAI Codex (GPT-6) with substantial contributions to the proof,
Lean formalization and exposition, and OpenAI ChatGPT (GPT-6 Pro) and
Anthropic Claude (Opus and Sonnet) with mathematical assistance.

**Formalization.** Palomar reports a comparator check of
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities|ErdosLewin.densities]]
on Lean 4.36.0 on 12 December 2026 using `con-ron` and `nanoda`.
Its automated review was neutral. On 22 December 2026 Plasma AI's
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/replay_receipt|replay of the registered target]]
and
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity/grade|graded statement review]]
established the density result alone. That target omits the coprime
family and the congruence property.

**Dating.** Both Diderot postings, the two printed dates and the Zenodo
deposit give 12 December 2026. The initial commit `4c889214` and the
registered revision differ only in `formalization.yaml`. The commit
time alone does not date publication. Palomar registered the work on
15 December.

**Acceptance.** Formalized. On 22 December 2026 Plasma AI rebuilt
`Companion.lean` from the same registered revision on Lean 4.36.0.
Comparator accepted `ErdosLewin.full_problem` against a separate
statement written from Mathlib alone. The
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/replay_receipt_2|replay receipt]]
records the kernel replay of all 42,188 constants in the proof's
dependency closure into an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The target type matched
and all 1,523 constants in the statement passed comparison.

An independent GPT-6 reviewer
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity_2/report|found the combined statement faithful]]
to both result pages and sufficient for the entire Claim above
(**refutation-failed**). A distinct GPT-6 grader
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity_2/grade|passed the review]]
on 22 December 2026. Both worked in fresh contexts. With $D=1$ the
same family answers both readings of the second question. Acceptance
covers the Lean proof. The written proofs in the two preprints have
had no independent review here.
