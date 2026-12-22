---
name: distance_problems/shi_2026_rare_distances_finite_planar_point_sets_erdos_problem_132/evidence/verify/statement_fidelity/report
title: "Problem 132 · Statement fidelity of the rare-distance targets"
desc: |
  Review for Problem 132. These targets cover both questions for the modified
  range of at least five points.
created: 2026-12-22T02:35:23Z
updated: 2026-12-22T02:35:23Z
---

# Problem 132 · Statement fidelity of the rare-distance targets

***

## Subject and independence

I examined the extract frozen on 2026-12-22 at 02:23 UTC, read on
2026-12-22 at 02:24 UTC. The source locator is registry
PALOMAR-2026-12-16-000044-v1, archive member `Challenge.lean`
(lines 20–73). The comparison texts are the two Statements, Claim, `main`,
`theorem_1_1` and `theorem_1_2` in the supplied Problem 132 extract.
I tried to refute the match of all three targets to these texts, including
whether they suffice for the modified problem with unordered pairs.

I was the independent mathematical reviewer (GPT-6), in a fresh context
with no part in authorship, collaboration or prior use of this work.
The allowed and actual file set was `verification.md`, `subject.md` and `Challenge.lean`
for each of Problems 132, 509 and 510. Only the Problem 132 material
enters this comparison. I used the supplied frozen texts unchanged. I saw
no private argument, prior judgment or other excluded communication and
made no outside search. I did not inspect solutions, imports, build inputs
or replay evidence. The checks below are mathematical and use no program.

## Restatement

For a finite subset $A$ of the Euclidean plane let $n=|A|$. Write $m_A(d)$
for the number of unordered two-element subsets of $A$ with distance $d$,
and $r(A)$ for the number of different positive real $d$ with
$1\le m_A(d)\le n$. Let $f(n)$ be the least $r(A)$ over all sets of size $n$.

- `Erdos132.First.erdos132_first` (lines 49–51) requires $r(A)\ge2$
  for **every** $A$ of size at least five. The result `theorem_1_1`
  asks instead for **one** such distance strictly below the diameter.
- `OMA.S_erdos_132.tendsto_minRareCount_atTop` (lines 63–64) requires
  that for every real $B$ there be a natural $N$ such that every natural
  $n\ge N$ has $f(n)\ge B$, viewing $f(n)$ in the reals.
- `OMA.S_erdos_132.main` (lines 68–70) conjoins precisely those two
  target propositions. This matches the result `main`, including its
  first threshold and the unrestricted tail of the sequence.

## Weakest steps

1. **Counting pairs.** In lines 25–33 the ambient space has two real
   coordinates and Euclidean distance. A finite set cannot duplicate a
   point. `offDiag` takes both orders and excludes every diagonal.
   Swapping entries is a fixed-point-free involution on each filtered
   distance class by symmetry of the metric. Thus natural division by
   two in `pairMultiplicity` is exact, even for an absent distance.
   The image in `rareDistances` deduplicates equal real values, all
   positive by separation. Both endpoints of the multiplicity interval
   are included. For example, a regular pentagon has two distances with
   five unordered pairs each. Counting ordered pairs without halving, or
   using a strict upper bound, would lose both.
2. **Diameter.** Two distinct retained values automatically give a
   positive retained value below the maximum, even without a multiplicity
   bound on that maximum. The converse and the Claim's phrase “including
   the diameter” need such a bound. Here is a direct derivation.

   Put $D=\max_{x,y\in A}|y-x|>0$. For each ordered pair at distance $D$
   take the unit direction $u=(y-x)/D$. The projection of $z-x$ onto $u$
   is at most $|z-x|\le D$, with equality at $D$ only for $z=y$.
   Applying the same argument from $y$ in direction $-u$ shows $x$ is
   the unique minimum. Thus the ordered pair occurs as the unique
   endpoints of the projection in this direction.

   In the noncollinear case let the convex hull have $h\le n$ vertices.
   A tie for the maximum projection occurs precisely when the supporting
   line contains a hull edge, at one outward normal per edge. A tie for
   the minimum occurs at their negatives. Removing these at most $2h$
   directions from the unit circle leaves at most $2h$ open arcs. On
   each arc the two unique maximizing and minimizing points are constant,
   since strict inequalities between the winner and finitely many
   competitors persist locally. Each ordered diameter pair occurs on
   some arc, and an arc supplies only one ordered pair. Hence at most
   $2h$ ordered pairs attain $D$, giving $1\le m_A(D)\le h\le n$.
   Collinear sets have just the two endpoints as an unordered diameter
   pair. This proves the required converse and the diameter consequence
   in the actual plane. Neither is a separate conjunct in the target.
3. **Infimum and growth.** In lines 35–39 the set of possible counts is
   nonempty for every natural $n$. Use $(j,0)$ for $0\le j<n$, including
   the empty set when $n=0$. A nonempty set of naturals has a least
   element, so the infimum is attained and no empty-infimum convention
   intervenes. Consequently $f(n)\ge k$ holds exactly when *every*
   $n$-point set has $r(A)\ge k$. Taking $B=k$ in the target gives
   `theorem_1_2`. Conversely, for any real $B$ choose a positive
   integer $k>B$ and use its threshold $N(k)$. This also justifies
   “more than” in the target's comment. No monotonicity of $f$ is needed.

## Strongest attack

A second rare distance might be missing if the diameter were too common.
The projection argument excludes this for every finite planar set with
at least two points. The other possible loss is real if the threshold is
removed. Take
$$
(0,0),\quad(1,0),\quad(1/2,\sqrt3/2),\quad(1/2,-\sqrt3/2).
$$
Five unordered pairs have distance $1$ and just one has distance $\sqrt3$.
Thus $r(A)=1$ at size four. This refutes the unrestricted first question
as a universal assertion and witnesses why five is sharp given the first
target. The example leaves the modified statement and the limit intact.

## Checklist

- **Quantifiers and scope.** Match for every $n\ge5$ in the first part
  and every sufficiently large $n$ for each bound in the second. There
  is no almost-all substitution, density exception or subsequence limit.
  Sizes zero and one give no distances.
- **Circularity and termination.** No circular implication. The diameter
  estimate uses only projections. The minimum exists by well-ordering.
  No inductive termination assumption enters the comparison.
- **Model and convention changes.** The pair involution and the projection
  count establish entailment in the plane. No relaxed, averaged or
  alternative model is used.
- **Finite and statistical overreach.** No inference from samples,
  probabilities or averages. The examples test boundaries only.
- **Uniformity.** A single threshold for each $k$ works over all sets of
  all subsequent sizes by the attained minimum.
- **Extremal conclusions.** The minimum is in numbers of distinct
  distances. The maximum distance is attained and rare. The size-four
  witness tests sharpness in points.
- **Consequences and composition.** The first target yields the
  subdiameter result. The independent diameter bound supplies the
  converse. The tail target yields the full uniform conclusion. No
  unproved premise is needed for these transfers.
- **Computation.** Inapplicable. There are no numerical enclosures,
  capped routines, test harnesses or exit-status claims.
- **Reproduction.** Inapplicable. No rerun, cached gate or computational
  evidence supports this comparison.
- **Source and verdict fidelity.** Compared every listed declaration with
  the supplied result text. The threshold is explicit. Prior rulings
  were excluded, so there are no verifier quotations to check here.

## Premises and limits

I used the ordinary meanings of the finite-set, metric, natural-infimum
and order-filter operations above. The necessary geometric and logical
transfers are given here. No local claim, external result page as an
established theorem, dependency standing or batch order is needed.
The registered statements are the objects of comparison. Their proof
bodies and the match to any built artifact are outside this examination.

## Verdict

**refutation-failed** for all three targets against the Claim and the
modified problem. The first is equivalent to `theorem_1_1` by the
diameter argument, the second is equivalent to `theorem_1_2`, and the
conjunction matches `main`. Coverage is full for the modified problem
and for the original growth question. The original unqualified first
question has a negative answer at size four. This is a statement review
only.
