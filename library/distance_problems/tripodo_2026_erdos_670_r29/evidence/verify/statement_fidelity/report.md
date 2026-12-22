---
name: distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/statement_fidelity/report
title: "Problem 670 — Separated distances in fixed dimension"
desc: |
  Review for Problem 670. The fixed-dimension counterexample uses dimension
  29. It needs only arbitrarily large sets.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 670 — Separated distances in fixed dimension

***

## Subject and independence

I reviewed the statements independently in a fresh, isolated context
(model GPT-6). I took no part in their construction. The subject was
frozen on 2026-12-22 at 02:23 UTC and examined on 2026-12-22 at 02:24 UTC.
The source is `PALOMAR-2026-11-11-000002-v1`, archive member
`Challenge.lean`. I checked `Erdos670.HasSeparatedDistances` and both
registered declarations against the supplied Problem 670 Statement,
Formulation, Claim, Theorem 1.4 and Corollary 1.6.

My allowed and actual reading comprised only `subject.md`, `Challenge.lean`
and `verification.md` for Problems 611, 670 and 708. Each comparison
uses only its own mathematical inputs. The supplied texts for this review
remained unchanged. I saw no previous judgments, proofs, private arguments
or outside search results. I examined statement meaning and sufficiency
under the fixed-dimension convention. The derivations below are independent
and require no computation.

## Restatement

For a finite set $A$ in Euclidean $d$-space, assign a distance to each
two-element subset. Any two distinct such subsets must receive distances
whose absolute difference is at least one. The subsets may overlap.

- `Erdos670.erdos_670.variants.tripodo` says that for every natural cutoff
  $M$ some natural $n\ge M$ admits a set $A\subseteq\mathbb R^{29}$ of
  exactly $n$ points satisfying this separation and
  $\operatorname{diam} A < (499/500)n^2$.
- `Erdos670.erdos_670` denies that for every positive integer $d$ and
  every real $\varepsilon>0$ there is a cutoff beyond which **every**
  separated $n$-point set in $\mathbb R^d$ has diameter at least
  $(1-\varepsilon)n^2$. Equivalently, one fixed $d\ge1$ and one fixed
  $\varepsilon>0$ admit arbitrarily large violations, each strictly
  below that lower bound.

## Weakest steps

1. **Which pairs count.** The four membership conditions and the two
   inequalities within pairs select ordered representatives of genuine
   two-element subsets. Equality in the symmetric square identifies the
   two orders. Thus the last inequality between pairs excludes exactly
   the same unordered pair, including its reversal. Shared endpoints
   remain legal. The collinear points $0,1,2$ on a coordinate axis fail
   the condition because the two unit edges are distinct. A test confined
   to disjoint pairs would admit them. The real Euclidean metric gives
   ordinary lengths, and the set coercion preserves all points. On a
   nonempty finite set the diameter is the largest of the pair distances,
   allowing distance zero to oneself.
2. **From recurrence to Theorem 1.4.** Frequent occurrence at the upper
   filter on $\mathbb N$ rules out any tail on which no witness exists.
   Take $M=\max(N,600)$. Each resulting set has at least three points,
   which forces the extra minimum-distance clause by the argument below.
   Conversely Theorem 1.4 supplies an example beyond any $M$ by taking
   $N=M$ and forgetting that extra clause. The variant and Theorem 1.4
   have the same mathematical force.
3. **From the variant to Corollary 1.6.** Take $d=29$ and
   $\varepsilon=1/1000$. For $n\ge600$,
   $499n^2/500=998n^2/1000<999n^2/1000$. Applying the variant beyond
   any proposed cutoff violates the asserted lower bound. This gives
   the Claim with $\delta=1/500$. In general a strict violation gives
   the weak upper bound in the Claim with $\delta=\varepsilon$, and a
   weak upper bound with fixed $\delta>0$ gives strict violations with
   $\varepsilon=\delta/2$ for positive $n$. Allowing the lower-bound
   error to tend to zero at a rate depending on $d$ is exactly the
   eventual inequality for every positive $\varepsilon$ at that $d$.
   For example, apply it with $1/j$ and take increasing cutoffs tending
   to infinity to obtain a single vanishing error for the dimension.

## Strongest attack

Theorem 1.4 explicitly bounds the minimum distance. The variant omits it.
Two points at distance $1/2$ satisfy separation vacuously and even satisfy
the diameter inequality at $n=2$. To extend this defect to the required
sizes, pick any two distinct points $a,b$ at distance less than one and
a third point $z$. The pairs $\{a,z\}$ and $\{b,z\}$ are distinct, so

$$
1\le |d(a,z)-d(b,z)|\le d(a,b)<1.
$$

The middle inequality follows from the two triangle inequalities.
The attempted counterexample therefore fails already at $n=3$.
No small exceptional size can discharge an unbounded sequence of cutoffs.

## Checklist

Each finding applies to both declarations unless distinguished.

- **Quantifiers and scope.** Matched. The variant fixes 29 before choosing
  sizes. The negated proposition places $d,\varepsilon$ before the tail
  and quantifies over all sets on it. Neither declaration promises
  counterexamples at every large size. Sizes zero and one are immaterial.
  Dimension zero has at most one point and could add no obstruction.
- **Circularity.** No self-assumption or termination argument in the
  comparison. The contradiction uses only a specialization of the proposed
  universal bound and the independent content of the variant.
- **Model and convention changes.** Matched by the pair and metric
  checks above. No distances are squared in the separation condition.
- **Finite and statistical overreach.** None. The small configurations
  test the predicate. The implication holds for each cutoff without
  sampling, averaging or density exceptions.
- **Uniformity.** Matched. The dimension and deficit are constant along
  the witnesses. The lower-bound cutoff may depend on both dimension and
  error, never on the set.
- **Extremal conclusions.** The diameter is finite and attained on the
  sizes used. The exact normalized upper bound is $499/500$, strictly
  less than $999/1000$. Neither target asserts optimality.
- **Consequences and composition.** The variant supplies Theorem 1.4
  and its dimension-specific corollary. The bare negation supplies the
  general negative answer but by itself names neither 29 nor $499/500$.
- **Computation.** Inapplicable. No algorithm, enclosure, termination cap
  or numerical test supports the verdict.
- **Reproduction.** Inapplicable. No rerun claim, cached result or
  executable check is used.
- **Source and verdict fidelity.** Checked the supplied result statements
  separately from the problem and Claim. No reliance on a prior ruling,
  a provenance comment or an unsupplied source.

## Premises

I use the ordinary meanings of the imported Euclidean metric, symmetric
square, finite sets, diameter and filter notation. The triangle inequality
and finite maximum argument above suffice for the transfers. No local
claim, external result taken on authority, pending dependency or acceptance
order is needed. Reading depth was statement only. I did not inspect
proofs, imports, build metadata, or the provenance of copied definitions.
Whether a proof establishes a target is outside this review.

## Verdict

**refutation-failed** for `Erdos670.erdos_670.variants.tripodo` and
**refutation-failed** for `Erdos670.erdos_670` on statement fidelity.
Together they suffice for the full negative answer under the stated
fixed-dimension reading, including the claimed quantitative example.
