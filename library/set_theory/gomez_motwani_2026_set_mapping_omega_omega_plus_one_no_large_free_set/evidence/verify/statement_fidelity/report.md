---
name: set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/evidence/verify/statement_fidelity/report
title: "Problem 1173 — Statement fidelity of `Erdos1173.under_GCH`"
desc: |
  Review for Problem 1173. Full GCH is a hypothesis of the formalized answer.
  This check does not reduce the hypothesis to a single instance.
created: 2026-12-22T00:57:28Z
updated: 2026-12-22T00:57:28Z
---

# Problem 1173 — Statement fidelity of `Erdos1173.under_GCH`

***

**Verdict — refutation-failed for the full negative answer to Problem
1173 under GCH.** The ordered pair in the claim and result page also
follows under GCH. **Exact fidelity to their weaker hypothesis is
refuted.** The target assumes the entire generalized continuum hypothesis
(GCH). The claim and result page assume only its instance at
\(\aleph_\omega\). The latter theorem remains outside the scope of this
target taken alone.

## Subject and independence

The independent statement reviewer (GPT-6) examined the 2026-12-22
00:48 UTC freeze on 2026-12-22 UTC. The reviewer had a fresh context,
took no part in authorship or development and had no exposure to prior
judgments, proof results or advocacy. The permitted and actual reading
comprised only `verification.md`, `subject.md` and `Challenge.lean` for each
of the disjoint Problems 145, 1110 and 1173. No outside search or excluded
communication entered the review. Only the unchanged Problem 1173 inputs
bear on this verdict.

The comparison uses the following sections as extracted in `subject.md`
and the challenge member identified there.

- `wiki/problems/set_theory/E1173/_index.md`, Statement.
- `wiki/problems/set_theory/E1173/claims/2026_12_05_gomez_motwani.md`, Claim.
- `library/set_theory/gomez_motwani_2026_set_mapping_omega_omega_plus_one_no_large_free_set/theorem_1.md`,
  Statement.
- Registry `PALOMAR-2026-12-05-000026-v1`, held archive member
  `Challenge.lean`, declarations `Cardinal.GCH`, `Erdos1173.IsSetMapping`,
  `Erdos1173.IsFreeSet` and `Erdos1173.under_GCH`.

## Restatement

Let \(\kappa=\aleph_\omega\), \(\lambda=\aleph_{\omega+1}=\kappa^+\)
and let \(X=\omega_{\omega+1}\) be the initial ordinal of size \(\lambda\).
Assume \(2^{\aleph_\xi}=\aleph_{\xi+1}\) for every ordinal \(\xi\) in the
stated universe. Classically, the conclusion is that there is a single
function \(f:X\to\mathcal P(X)\) with all the following properties.

- Every \(\alpha\in X\) satisfies \(\alpha\notin f(\alpha)\) and
  \(|f(\alpha)|\le\kappa\).
- For every two distinct \(\alpha,\beta\in X\),
  \(|f(\alpha)\cap f(\beta)|<\kappa\).
- Every \(Y\subseteq X\) of size \(\lambda\) contains distinct
  \(\alpha,\beta\) with \(\beta\in f(\alpha)\).

## Weakest steps

1. **Domain and size.** The ordinal notation with subscript \(\omega+1\)
   specifies the initial ordinal, and `ToType` realizes its well-order.
   The cardinal notation with the same subscript gives its size. Counting
   the subtype of each image, intersection or candidate free set measures
   that set itself. The image bound is inclusive and the intersection
   bound strict, even at this singular \(\kappa\). The power-set codomain
   with a pointwise size condition is exactly the required restricted
   codomain. Self-avoidance is explicit on the result page. Even if the
   problem allowed loops, a loopless counterexample would still suffice.
2. **Polarity.** The negation encloses the universal assertion over maps,
   including its implication and existential free set. Classically it
   yields one admissible map for which every candidate of the required
   size fails freeness. Negating the pairwise condition then supplies the
   two distinct members. The map cannot depend on the candidate. An
   inadmissible map cannot witness the negation. Self-avoidance also makes
   the distinct-pair definition equivalent to requiring each member's
   image to miss the whole free set.
3. **Hypothesis.** In `Cardinal.GCH`, the ordinal successor at
   \(\xi=\omega\) gives exactly the equality in the result page. But the
   declaration takes the universal proposition as its argument. For
   example, it requires the equality at \(\xi=0\) as well. Specializing a
   universal hypothesis can extract the displayed equality. Supplying
   that equality alone does not supply the other instances required to
   invoke this theorem. The target contains no separate implication under
   the single equality. No independence result about cardinal arithmetic
   is needed for this comparison of hypotheses.

## Strongest attack — the direction of the forbidden pair

Failure of freeness directly gives an edge with either orientation. For a
single pair an edge from the smaller point to the larger would satisfy
that failure while missing the ordered conclusion. To test whether this
can happen throughout some large \(Y\), suppose \(|Y|=\lambda\) and no
\(x<\alpha\) in \(Y\) satisfies \(x\in f(\alpha)\).

Recursively choose \(y_\xi\in Y\) for every \(\xi<\lambda\), identifying
\(\lambda\) with its initial ordinal. At stage \(\xi\), exclude
\[
 \bigcup_{\eta<\xi}
 \bigl([0,y_\eta]\cup f(y_\eta)\bigr).
\]
There are at most \(\kappa\) earlier points. Each closed initial segment
has size at most \(\kappa\), since its endpoint lies below the initial
ordinal of \(\kappa^+\). Each image also has size at most \(\kappa\).
Thus the excluded union has size at most \(\kappa\cdot\kappa=\kappa\)
even though \(\kappa\) is singular. Take the least remaining member of
\(Y\). This produces a strictly increasing sequence of length \(\lambda\).
For \(\eta<\xi\), the choice excludes \(y_\xi\in f(y_\eta)\) and the
assumption on \(Y\) excludes \(y_\eta\in f(y_\xi)\). The range is a free
set of size \(\lambda\), a contradiction.

Hence the same map has the ordered-pair property for every large \(Y\).
Conversely that property immediately precludes a large free set. This
argument uses the image bound and successor size and preserves the
intersection condition. It removes the apparent difference in the
conclusions without reducing the hypothesis of the Lean theorem.

## Checklist

- **Quantifiers and scope pass for the problem.** Every admissible map
  having some large free set is precisely the assertion negated. Every
  large candidate is covered, with no exceptional family.
- **Circularity and hypotheses pass for the transfer.** The recursion
  continues at every stage by the cardinal bound above. It assumes no
  prior existence of a large free set.
- **Model and conventions pass.** The ordinal, cardinal, images,
  intersections and both directions of the freeness test agree with
  the stated objects.
- **Finite evidence, statistics and uniformity pass.** The bound works
  for every stage below the successor cardinal. No finite extrapolation,
  averaging or regularity of \(\kappa\) is used.
- **Extremal scope passes.** The constructed range has exactly the
  required cardinality by strict increase. No maximum among smaller
  free sets is asserted.
- **Composition and source fidelity are qualified.** The negative answer
  under GCH is complete. A claim that this declaration itself establishes
  the result page under its single equality would fail at the hypothesis.
- **Computation and reproduction are inapplicable.** No numerical
  enclosure, executable test, cached check, coverage assertion or prior
  verifier ruling enters the reasoning.

## Dependencies and limits

The comparison uses classical logic, standard ordinal and cardinal
notation, transfinite recursion on a well-order and the elementary product
law for infinite cardinals. GCH is a hypothesis throughout the application
of the target. No local claim, manuscript proof or result from another
review is used as a premise. The manuscript and the provenance of the
definitions were not independently checked. The challenge has a placeholder
proof. No solution module, build inputs or replay were examined. This
verdict concerns the statement alone and assigns no proof status or tier.
