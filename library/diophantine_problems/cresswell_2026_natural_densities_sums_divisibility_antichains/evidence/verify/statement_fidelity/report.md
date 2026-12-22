---
name: diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/evidence/verify/statement_fidelity/report
title: "Problem 1110 — Statement fidelity of `ErdosLewin.densities`"
desc: |
  Review for Problem 1110. The review covers the density classification alone.
  It leaves the coprimality question separate.
created: 2026-12-22T01:01:36Z
updated: 2026-12-22T01:01:36Z
---

# Problem 1110 — Statement fidelity of `ErdosLewin.densities`

***

**Verdict — refutation-failed for the density theorem.** The target covers
the entire result page and the density part of both the claim and the
problem. **Full coverage is refuted.** The target stops after two limits.
It gives no general conclusion about an infinite pairwise coprime family
of exceptions or the further congruence property in the claim. This is a
scope defect in a reading of this target as a complete solution. It does
not disprove either additional assertion.

## Subject and independence

The independent statement reviewer (GPT-6) examined the 2026-12-22
00:48 UTC freeze on 2026-12-22 UTC. The reviewer had a fresh context,
took no part in authorship or development and had no exposure to prior
judgments, proof results or advocacy. The permitted and actual reading
comprised only `verification.md`, `subject.md` and `Challenge.lean` for each
of the disjoint Problems 145, 1110 and 1173. No outside search or excluded
communication entered the review. Only the unchanged Problem 1110 inputs
bear on this verdict.

The comparison uses the following sections as extracted in `subject.md`
and the challenge member identified there.

- `wiki/problems/diophantine_problems/E1110/_index.md`, Statement.
- `wiki/problems/diophantine_problems/E1110/claims/2026_12_12_cresswell.md`,
  Claim.
- `library/diophantine_problems/cresswell_2026_natural_densities_sums_divisibility_antichains/densities.md`,
  Statement.
- Registry `PALOMAR-2026-12-15-000016-v1`, held archive member
  `Challenge.lean`, declaration `ErdosLewin.densities`.

## Restatement

For every pair of coprime naturals \(p,q\ge2\), let \(R\) consist of
the sums of finite sets of products \(p^i q^j\) with \(i,j\ge0\) integers,
where neither of any two distinct elements divides the other. As the
natural number \(N\) tends to infinity, the proportions of \(1,\ldots,N\)
in \(R\) and outside \(R\) converge respectively to \(d\) and \(1-d\).

| Unordered pair | Represented \(d\) | Outside \(R\) |
| --- | ---: | ---: |
| \(\{2,3\},\{2,5\},\{3,5\}\) | 1 | 0 |
| \(\{2,7\}\) | 1/2 | 1/2 |
| \(\{2,9\}\) | 3/4 | 1/4 |
| \(\{3,4\}\) | 1/3 | 2/3 |
| All remaining admissible pairs | 0 | 1 |

## Weakest steps

1. **Representation.** The subset condition checks membership of each
   summand in the product set. The antichain condition ranges over ordered
   pairs of distinct values, so forbids divisibility in either direction.
   Repeated summands would divide each other and cannot be used. The term
   \(1\) is allowed by zero exponents and can occur only alone. Even if the
   problem's exponents were read as arbitrary integers, a negative exponent
   would leave an uncancelled denominator by coprimality. Composite bases
   are allowed. The empty sum represents zero, outside the counted interval.
2. **Counting.** The filters count integers satisfying an existence
   predicate or its negation. Several witnesses for one integer still
   give a single count. For \(N\ge1\) the two counts partition an interval
   of size \(N\). Both quotients are real, and their sum is exactly one.
   The initial value at \(N=0\) is irrelevant. These are ordinary natural
   densities over all positive integers, with no restriction to units.
3. **Case split.** Equal bases would violate coprimality. Swapping the
   bases and exponents preserves the product set, so sorting by minimum
   and maximum recovers the problem's ordered pairs. The branches for
   minimum 2 select maxima 3, 5, 7 and 9. Those for minimum 3 select 4
   and 5. Every other branch gives zero represented density. Taking the
   real complement yields exactly the last column, including the distinct
   fractions at \(\{2,9\}\) and \(\{3,4\}\). The excluded problem pair
   \(\{2,3\}\) is an additional case on the claim and result page.

## Strongest attack — can the limits settle the second question?

The additional claim requires, for each pair except \(\{2,3\}\) and every
positive \(D\), an infinite pairwise coprime set of \(n>1\) outside \(R\)
with \(\gcd(n,pqD)=1\). For every such member, every positive modulus
\(m\) and every bound, some larger represented integer must be congruent
to that member modulo \(m\). Neither limit quantifies over such sets,
members, moduli or bounds. The problem itself asks for the infinite
coprime family even without the extra requirements.

Some consequences do follow. When the outside density is one, successively
choose exceptions greater than one congruent to one modulo \(pqD\) times
the product of those already chosen. Each fixed progression has positive
density, so a set of density one meets it infinitely often. This gives the
family in that case. When the represented density is one, the same
progression argument gives arbitrarily large representatives in every
fixed residue class, but zero outside density alone permits no exceptions
at all. In particular the limits do not establish infinitude for
\(\{2,5\}\) or \(\{3,5\}\).

Even a positive outside density need not guarantee the required coprimality
by counting alone. For the three intermediate rows, respectively, the even
numbers, the multiples of four, and the union of multiples of two and three
have exactly the stated outside densities. Each example precludes an
infinite pairwise coprime family. Conversely a represented set of density
zero could miss a fixed unit class above every sufficiently large bound,
as the multiples of \(p\) that are squares do. These are tests of what the
density figures force, not descriptions of the actual product sums. A
further argument about those sums would be needed for the missing scope.

## Checklist

- **Quantifiers and exceptional sets pass for density only.** Both limits
  hold for each fixed admissible pair. No per-integer or almost-everywhere
  inference supplies the extra assertions.
- **Circularity and hypotheses pass.** The only hypotheses concern the
  bases. No induction, termination or claim about the exceptions is assumed.
- **Model and conventions pass.** The sum, divisibility relation, counting
  interval and pair order agree by the checks above.
- **Finite evidence, statistics and uniformity pass.** The cases exhaust
  the stated branches. No sample, heuristic or uniform rate over bases
  enters the comparison.
- **Extrema are inapplicable.** The minimum and maximum merely sort two
  integers. Densities zero and one describe limiting proportions.
- **Composition and source fidelity pass for the result page.** Full
  problem and claim coverage fails at the separate coprimality question.
  No additional theorem is among the reviewed targets.
- **Computation and reproduction are inapplicable.** No numerical
  enclosure, executable test, cached check, coverage assertion or prior
  verifier ruling enters the reasoning.

## Dependencies and limits

This comparison uses standard Lean and Mathlib meanings of natural
coprimality, finite sets, antichains, interval filters and real limits.
It consumes no local claim, external theorem or result from another
review. The attribution to a solution file in the result page was not
independently checked. The challenge has a placeholder proof. No solution
module, build inputs or replay were examined. This verdict covers only
this declaration's statement and assigns no proof status or tier.
