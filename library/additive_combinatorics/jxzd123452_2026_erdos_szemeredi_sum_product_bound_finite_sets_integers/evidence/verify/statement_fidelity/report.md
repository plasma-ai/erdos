---
name: additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/evidence/verify/statement_fidelity/report
title: "Problem 52 — Fidelity of the integer sum–product statement"
desc: |
  Review for Problem 52. The proof covers nonempty integer sets. The review
  treats the elementary large-exponent cases separately.
created: 2026-12-22T02:49:17Z
updated: 2026-12-22T02:49:17Z
---

# Problem 52 — Fidelity of the integer sum–product statement

***

## Subject and independence

**Verdict — refutation-failed for statement fidelity.** The registered theorem
states the first result exactly. It implies the second result and the full
claim for nonempty finite sets. This answers the problem in its usual
asymptotic sense. A literal demand at every positive exponent parameter for
the empty set would fail at $\epsilon=2$ under the formal power convention.

I was the independent mathematical statement reviewer (GPT-6), working in a
fresh, isolated context. I did not construct the statement or its argument.
I examined the extraction frozen 2026-12-22 at 02:38:51 UTC on 2026-12-22
at 02:40 UTC. The allowed and actual reading for this review was the supplied
`verification.md`, the excerpts in `subject.md` listed below, and the complete
`Challenge.lean`. I used the frozen text unchanged. No author discussion,
prior verdict, proof, repository search or outside source entered this review.

- Problem Statement, `wiki/problems/additive_combinatorics/E0052/_index.md`,
  lines 25–30.
- Claim, `wiki/problems/additive_combinatorics/E0052/claims/2026_12_14_jxzd123452.md`,
  lines 32–36.
- Result statements in
  `library/additive_combinatorics/jxzd123452_2026_erdos_szemeredi_sum_product_bound_finite_sets_integers/`,
  `integer_sum_product.md` lines 18–27 and `sum_product_all_positive.md`
  lines 18–25.
- Registry `PALOMAR-2026-12-18-000108-v1`, external repository
  `jxzd123452/erdos-52-lean` at
  `82bf06a5a58cb4b6a9390ceec41bb42fb70d13ef`, archive member
  `Challenge.lean`, declaration `Erdos52Registry.integer_sum_product`
  (lines 21–26).

## Restatement and comparison

Fix a real $\epsilon$ strictly between zero and one. One strictly positive
real $C$ must work for every finite set $A$ of integers. Write $N=|A|$.
At least one of the two sets of values $a+b$ and $ab$, as $(a,b)$ ranges
over $A^2$, must have cardinality at least $C N^{2-\epsilon}$. Which set
meets the bound can vary with $A$.

The two strict inequalities precede the existential binder. Positivity of
$C$ is a conjunct, and the universal binder for $A$ comes inside that
existential. There is no size threshold. The type `Finset ℤ` admits every
finite set of integers, including zero and negative entries. The exponent
is a real subtraction. The input cardinality is cast to a real before
`Real.rpow`, and each output cardinality is cast before taking the maximum.
The inequality points from the proposed lower bound to that maximum.
This gives precisely `integer_sum_product.md`.

## Weakest steps

1. **Counting distinct values.** The Cartesian product contains both orders
   and every diagonal pair. Each image discards duplicates after applying
   the indicated integer operation. For $A=\{-1,0,1\}$ the images have
   sizes five and three, respectively. Counting pairs would give nine in
   each case. For $A=\{0\}$ both sizes are one, whereas forbidding equal
   entries would give zero. Neither incorrect count fits the declaration.
2. **Extending the parameter range.** For $N\ge1$ and $\epsilon\ge1$,
   $N^{2-\epsilon}\le N$. Fix any $b\in A$. Translation $a\mapsto a+b$
   embeds $A$ in $A+A$, so $C=1$ works throughout that range, including
   $\epsilon=1,2$ and all larger values. Together with the target this
   yields `sum_product_all_positive.md` and the claim with exactly the
   stated dependence on $\epsilon$. Conversely the nonempty claim supplies
   the registered range on nonempty sets, and the empty case there is
   automatic.
3. **Meaning of the problem bound.** The positive constant independent of
   $A$ supplies $\gg_\epsilon$ even for $N=1$. If the notation only
   requires sufficiently large $N$, the bound covers that entire tail.
   The integer domain agrees with the problem. No analogue over real sets
   is needed.

## Strongest attempted refutation

I tried to force a conflict between “finite” in the problem and “nonempty”
in the claim. When $A=\varnothing$ both images have size zero. For
$0<\epsilon<1$ the exponent exceeds one and the left side is zero, so
the registered theorem includes this set correctly. Extending the same
display to $A=\varnothing$ and $\epsilon=2$ gives $C\cdot 0^0\le0$.
With `Real.rpow`, $0^0=1$, contradicting $C>0$. For $\epsilon>2$ the
ordinary real power at zero with negative exponent is undefined. Thus
the empty-set qualification matters. The attempted counterexample lies
outside both result statements and does not affect the asymptotic problem.
It rules out describing the target as a literal all-sets, all-parameters
inequality under that power convention.

## Audit checklist

- **Quantifiers and scope — faithful.** Strict parameter endpoints, empty
  sets, singletons, signs and the lack of a threshold are accounted for
  above. There is no exceptional family or density qualification.
- **Circularity — clear in the comparison.** The extension uses translation
  and elementary power monotonicity. No induction or assumption of the
  missing parameter range enters it.
- **Model and conventions — faithful.** Both operations act on integers in
  the full square. Taking images gives sets, with no multiplicities,
  relaxation or averaging.
- **Finite and statistical overreach — absent.** The examples distinguish
  interpretations. The general comparison uses the defining operations
  for arbitrary $A$, with no sampling or probabilistic inference.
- **Uniformity — faithful.** The same $C$ applies to all $A$ for fixed
  $\epsilon$. The extension at $\epsilon\ge1$ uses the absolute constant one.
- **Extremal conclusions — faithful.** The maximum is the larger of two
  actual finite cardinalities. No simultaneous lower bound for both
  images or optimal constant is asserted.
- **Consequences and composition — sufficient.** The second result follows
  by the argument above. The empty-set extension past the registered
  range is unnecessary for that inference.
- **Computation — inapplicable.** No numerical enclosure, test harness,
  finite search or computed premise supports the comparison.
- **Reproduction — inapplicable.** There is no computational leg, cached
  result or rerun claim here.
- **Source and verdict fidelity — confined to the supplied excerpts.**
  The parameter distinction in the claim is accurate. No prior ruling
  was supplied or relied upon.

## Premises and limits

The comparison assumes the usual meanings of finite products, images,
cardinalities, real powers and the order on the reals. It consumes no
local claim or external research theorem as an established premise. The
two result statements are comparison targets. The registered proposition
is the antecedent of the implication checked here. The challenge contains
a proof placeholder. I did not inspect a solution, imported sources,
build configuration, manifest, elaborated declarations or replay evidence.
This verdict concerns only what the specified proposition would establish.
