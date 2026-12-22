---
name: additive_bases/guillabert_camelo_2026_erdos_problem_881_negative_answer_order_17/evidence/verify/statement_fidelity/report
title: "Problem 881 — statement fidelity"
desc: |
  Review for Problem 881. The counterexample suffices for the question. The
  targets omit the stronger claim about distinct witnesses.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 881 — statement fidelity

***

## Subject and independence

**Subject.** Registry PALOMAR-2026-12-03-000121-v1, archive member
`Challenge.lean`, namespace `Erdos881`. I examined
`IsAsymptoticAddBasisOfOrder`, `IsMinimalAsymptoticAddBasisOfOrder`,
`erdos_881_disproof` and `erdos_881_counterexample` (lines 24–43) against
the supplied Problem 881 Statement, Formulation and Claim and the Statements
of `theorem_1_1` and `corollary_1_2`. The subject was frozen 2026-12-22
02:23 UTC and examined 2026-12-22 02:24–02:26 UTC. The distinction between
exactly and at most a given number of summands applies at both orders.

**Reviewer.** Independent mathematical statement reviewer (GPT-6). I had a
fresh context, no part in constructing the subject and no prior judgment
of it. The allowed and actual reading comprised the frozen `subject.md`,
`Challenge.lean` and `verification.md` for this problem and the corresponding
three inputs for Problems 373 and 887 in the joint assignment. The latter
supply no premises here. I used the frozen inputs unchanged and received
no outside argument or review. There was no outside search or communication.
The following reasoning is the independent check. No computation was used.

## Restatement

Write $E_r(X)$ when some natural $T$ works for every natural $n\ge T$,
with a possibly different representation of $n$ by exactly $r$ members of
$X$ for each $n$. Write $U_r(X)$ for the same condition with at most $r$
members. Both allow repetition. In the definition of $E_r$, eventuality at
the upper end of the naturals gives precisely this threshold. A function
on the $r$ positions can repeat values, and summing over the positions
counts all their occurrences. No injectivity or distinctness is imposed.

- **`Erdos881.erdos_881_disproof`.** Negating the entire universal
  implication gives, classically, some natural $k$ and some
  $A\subseteq\mathbb N$ with $E_k(A)$ such that for every infinite
  $B\subseteq A$, both $E_k(A\setminus B)$ and $E_{k+1}(A\setminus B)$
  fail. The minimality predicate supplies the first failure. Negating the
  existence of a successful deletion supplies the second. There is no
  specified $k$ or required zero in this target.
- **`Erdos881.erdos_881_counterexample`.** A single $A$ containing zero
  satisfies these conditions at $k=17$. For each infinite deletion and
  each of 17 and 18, every proposed threshold has a missing sum at or
  above it. The missing sums may depend on the deletion and the threshold.
- **Written requirements.** The problem asks whether every minimal basis
  admits a successful infinite deletion, with $U$ at both orders. The
  claim gives a negative answer at 17. Theorem 1.1 additionally asks for
  an injection $a\mapsto n_a$ on the nonzero elements of a zero-containing
  basis, with $n_a$ absent from the exact 18-fold sumset after deleting
  just $a$. Corollary 1.2 gives both conventions for every such basis.

## Weakest steps

1. **Changing the convention after deletion.** Let $A$ be the order-17
   witness and let $B\subseteq A$ be infinite. Put $B'=B\setminus\{0\}$.
   This set is still infinite, $A\setminus B'$ contains zero, and it
   contains $A\setminus B$. Every sum of at most 18 terms in the latter
   can therefore be padded to exactly 18 terms in the former. Failure of
   $E_{18}(A\setminus B')$ forces failure of $U_{18}(A\setminus B)$,
   hence also of $U_{17}$ and both exact orders there. Initially $E_{17}(A)$
   gives $U_{17}(A)$. This proves every clause of the Claim, including
   minimality, for the same $A$. It also gives the first target by
   specialization of the proposed universal implication to this witness.
2. **Testing the unspecified witness separately.** Even the disproof
   target alone yields a negative answer under $U$. Order zero produces
   only zero, and a finite set has a finite fixed-order sumset, so its
   witness has $k\ge1$ and $A$ infinite. Subtract $m=\min A$ from every
   element. For any remainder $X\subseteq A$, the exact $r$-fold sumset
   of its translate is the translate of the original sumset by $-rm$.
   This preserves eventual coverage in both directions for each fixed
   $r$, even if $m$ was deleted. Infinite deletions correspond bijectively.
   The translated witness contains zero, so step 1 applies with $k+1$ in
   place of 18. This transfer does not determine $k=17$.
3. **Testing the written implication.** Assume all hypotheses of Theorem
   1.1 for an arbitrary $A$. For infinite $B$, the values $n_a$ for
   $a\in B\setminus\{0\}$ form an infinite and thus unbounded set by
   injectivity. Each is absent even from the exact 18-fold sums of
   $A\setminus\{a\}$, which contains zero and contains $A\setminus B$.
   The same padding argument excludes all sums of at most 18 terms from
   the remainder at each of these values. The initial threshold gives
   both order-17 conventions on $A$. This derives Corollary 1.2 for every
   such $A$, conditionally on the written hypotheses.

## Strongest attacks and limits of coverage

**Deleting zero.** Odd positive integers cover all sufficiently large
integers with at most two terms, yet their exact two-term sums miss every
odd integer. Thus a pointwise transfer from failure of exact coverage to
failure of at-most coverage would be invalid. Step 1 uses the quantifier
over *all* infinite deletions to avoid that failure. If naturals start at
one, discard zero from the witness for the at-most formulation. Positive
sums persist after dropping zero terms, and any successful infinite
deletion would also succeed after deleting zero from the original witness.
Allowing $B=A$ adds only an empty remainder, which cannot be a basis.
The witness cannot be the whole domain, since keeping the even numbers
and 1 would then leave an at-most-two basis after infinitely many deletions.

**Recovering the stronger result.** The counterexample target supplies the
zero, the order and the threshold of Theorem 1.1. Substituting $B=\{a\}$
in its failure clause leaves a false infinitude hypothesis. A missing sum
after removing an infinite set containing $a$ may be representable after
removing only $a$, since the latter remainder is larger. The target supplies
neither the singleton exclusions nor a simultaneous injective selection.
Also, an existential witness having the conclusions of Corollary 1.2
does not quantify over all sets satisfying Theorem 1.1. Step 3 is an
independent implication, not a registered declaration. These are precise
limits on the statements compared here, with no disproof of the stronger
mathematics.

## Checklist

- **Quantifiers and scope.** Correct for the negative answer. The fixed
  order comes from the second target. Thresholds concern every sufficiently
  large integer, without density exceptions. Singletons and arbitrary
  Theorem 1.1 witnesses are outside the target quantifiers.
- **Circularity and termination.** Clear. The two transfers are direct.
  Neither presupposes the other target or an iterative deletion process.
- **Model and conventions.** The exact-sum formulation differs from the
  stated at-most formulation. Steps 1 and 2 establish entailment for this
  negative answer. Minimality concerns infinite deletions only.
- **Finite and statistical overreach.** Absent. The parity example tests
  an inference. No sampling, averaging or finite search proves a universal
  claim.
- **Uniformity.** Correct. A single basis works for all infinite deletions.
  No common missing integer or common sequence for different deletions is
  required. The translation offset is fixed for each order.
- **Extremal conclusions.** Inapplicable. Order 17 need not be least under
  the supplied definition. The minimum used in step 2 exists by well-ordering.
- **Consequences and composition.** Complete for the Claim and question.
  The distinct witnesses in step 3 are essential to that derivation and
  remain hypotheses there. No registered target states their existence.
- **Computation.** Inapplicable. No numerical bounds, capped routines,
  failure exits or computational test cases enter the review.
- **Reproduction.** Inapplicable. No rerun, cached result or gate claim
  supports these comparisons.
- **Source and verdict fidelity.** The supplied Formulation controls the
  question. Both result statements were checked separately. No independent
  ruling or external quotation is used as evidence.

## Premises and limits

I used the ordinary meanings of natural numbers, finite sums, set
difference and eventuality in the notation imported from `Mathlib`, and
classical logic for the negated universal. These definitions require no
existence theorem for bases. The supplied formulation was read as given.
Theorem 1.1 was read at statement depth and used only as an explicit
hypothesis in step 3. No local claim, external theorem, dependency standing
or batch acceptance order is needed. Proofs, library internals, build
inputs, replay and the original website were outside the read set.

## Verdict

**refutation-failed** for `Erdos881.erdos_881_disproof` as a negative
answer and for `Erdos881.erdos_881_counterexample` as the order-17 Claim
and a full negative answer to Problem 881. Both require the convention
transfer above for the supplied question.

**refuted-as-stated** for an identification of the registered statements
with the entire Theorem 1.1 or the universally conditional Corollary 1.2.
They cover the corollary's conclusion for an existing witness. This
distinction concerns statement coverage only.
