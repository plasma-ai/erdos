---
name: problems/diophantine_problems/E1110/claims/2026_12_12_cresswell
title: Cresswell's densities and coprime exceptions for all pairs
desc: |
  Ben Cresswell claims exact natural densities for all pairs of bases and
  infinitely many pairwise coprime positive exceptions that pass every
  congruence test for each pair except $\{2,3\}$.
authors:
- Ben Cresswell
status: claimed
claim: answered
scope: full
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
updated: 2026-12-20T03:21:58Z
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

**Depends on.** The
[[../library/diophantine_problems/cresswell_2026_density_sums_divisibility_antichains/theorem|density theorem]]
would refute Yu and Chen's Conjecture 1.5 for all five pairs where they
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
on 12 December 2026 using `con-ron` and `nanoda`. The permitted axioms
were `propext`, `Classical.choice` and `Quot.sound`. Its automated
review was neutral. The combined theorem
[[../library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/full_problem|ErdosLewin.full_problem]],
which includes the coprime family, lies outside that check.

**Dating.** Both Diderot postings, the two printed dates and the Zenodo
deposit give 12 December 2026. The initial commit `4c889214` and the
registered revision differ only in `formalization.yaml`. The commit
time alone does not date publication. Palomar registered the work on
15 December.

**Standing.** Claimed. The project reports no external peer review. The
theorem statements and selected proof steps were read here, without an
independent proof review or a replay of the Lean development.
