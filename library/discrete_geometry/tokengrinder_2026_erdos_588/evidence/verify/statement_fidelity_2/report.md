---
name: discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity_2/report
title: "Statement fidelity for Problem 101"
desc: |
  Review for Problem 101. The theorem for every fixed k at least four covers
  Problem 101 by specialization at four.
created: 2026-12-22T00:38:55Z
updated: 2026-12-22T00:38:55Z
---

# Statement fidelity for Problem 101

***

## Subject and independence

I am the independent mathematical reviewer (GPT-6). I tried to refute the
agreement of `Erdos588.erdos_588` in `Challenge.lean` (lines 86–88) with all
three extracts in `subject.md`. These are the Statement of Problem 101, the
general claim and the library statement for Problem 588. The registry entry
is `PALOMAR-2026-12-18-000143-v1`. The freeze and my examination of these
files were on 2026-12-22 at 00:32 UTC.

I had a fresh context and no role in constructing the statements or proofs.
I read only the supplied `subject.md`, `Challenge.lean` and `verification.md`
for this problem and the separate Problem 566 assignment. The two reviews
share no mathematical premises. I used the frozen text unchanged. I received
no private argument or prior verdict and made no outside search. I used the
declarations themselves as evidence. This report contains the independent
reasoning. There was no proof inspection, build or computation.

## Restatement

Fix any integer $k\ge 4$. For each natural $n$, take all sets $S$ of $n$
distinct points in the real Euclidean plane such that no $k+1$ lie on one
line. Let $M_k(n)$ be the greatest number of distinct affine lines meeting
one such $S$ in exactly $k$ points. The target says that for every real
$\varepsilon>0$ there exists $N$ such that for all natural $n\ge N$,

$$
M_k(n)\le \varepsilon n^2.
$$

The threshold may depend on $k$ and $\varepsilon$. It works for every
admissible $S$ at once. Problem 101 asks for this conclusion at $k=4$.

## Weakest steps

### 1. The admissible sets and the objects counted

The notation in `Challenge.lean` line 36 gives two real coordinates, with
the usual affine structure. At lines 73–75, `S.Finite` and `S.ncard = n`
require exactly $n$ distinct points. An infinite set cannot enter at $n=0$.
At lines 46–47, `NonCollinearFor (k + 1) S` tests every finite subset of
that size. Any line containing more than $k$ points of $S$ supplies a
forbidden subset by selecting $k+1$ of them. Conversely, collinear points
of that size lie on a common line. Thus every intersection has size at
most $k$, and “at least $k$” and “exactly $k$” agree here.

At lines 55–57, two distinct points $p,q$ determine the affine span
$\{p+t(q-p):t\in\mathbb R\}$. The direction is nonzero, so neither a point
nor the whole plane enters the count. Conversely, any qualifying line has
two such points and equals their span. Equality of affine subspaces
identifies all choices of pair on the same line. The intersection with
$S$ is finite, so its `ncard` measures actual incidence.

As a test, take the four points $(1,j)$ for $j=0,1,2,3$. All twelve ordered
pairs of distinct points give the single vertical line $x=1$. This tests
both translation away from the origin and multiplicity. Adding $(1,4)$
makes the set inadmissible at $k=4$, even though the five-point line would
fail the exact-four filter.

### 2. Attainment of the maximum

For every $n$ one can take $(j,j^2)$ for $0\le j<n$ with $j$ integral.
A vertical line meets this parabola at most once. Every other line gives
a quadratic with at most two roots. This includes the empty choice when
$n=0$ and proves the family is nonempty for every allowed $k$.

Each counted line uses $\binom{k}{2}$ unordered point pairs, disjoint
from the pairs used by every other line. All determined lines form a
finite image of the pairs, and if $L$ lines qualify, then

$$
L\binom{k}{2}\le\binom{n}{2}.
$$

Thus the possible counts form a nonempty bounded set of natural numbers
even though the point sets vary over a continuum. The `sSup` is its
attained maximum. For $n<k$ it is zero.

### 3. The limit and its specialization

At lines 86–88 the natural parameter $k$ ranges over exactly the integers
in question. It is fixed before the limit. The real norms in `=o[atTop]`
reduce to the two nonnegative quantities in the restatement. On the
naturals, eventual means every $n$ above some threshold. Taking $n\ge1$
also gives the usual ratio limit with denominator $n^2$.

Every count is at most the maximum, and any bound valid for every
configuration bounds the maximum. Even under a reading in terms of
sequences of configurations, failure of the maximum bound would give
arbitrarily large bad sizes for one positive $\varepsilon$. Choosing a
maximizer there and parabola sets elsewhere would give a bad sequence.
Setting $k=4$ now gives exactly the no-five hypothesis and counts all the
lines in Problem 101.

## Strongest attack

I tried to make the limit hold spuriously by exploiting natural cardinality
or a supremum outside its meaningful range. Infinitely many possible
configurations might hide infinitely many lines or unbounded counts. The
order of operations rules this out. Each `ncard` counts lines for one
finite set before `sSup` ranges over configurations. The pair bound and
the parabola construction settle boundedness and existence independently
of the claimed asymptotic. For fixed $k$ the pair bound alone gives only
$O(n^2)$, so this check does not assume the desired saving.

## Checklist

- **Quantifiers and scope.** Match. All fixed $k\ge4$ and all sufficiently
  large sizes occur. There is no exceptional set of sizes or point sets.
- **Circularity.** No circular step in the translation. Existence and
  finiteness follow from elementary constructions without a limit theorem.
- **Model and convention changes.** Match. The span and subset arguments
  recover ordinary affine lines and the precise collinearity exclusion.
- **Finite and statistical overreach.** None. The examples test readings.
  The transfer holds for arbitrary finite $S$ and uses no averaging.
- **Uniformity.** Match. The maximum supplies uniformity in $S$. The
  displayed quantifiers impose no common threshold across $k$.
- **Extremal conclusions.** Match. The maximum exists in units of distinct
  lines, and the real cast preserves it. There is no sharp rate asserted.
- **Consequences and composition.** Match. The general library statement
  and claim agree with the target. Specialization gives the full Statement
  of Problem 101 without any further asymptotic assumption.
- **Computation.** Inapplicable. No numerical check supports the transfer.
- **Reproduction.** Inapplicable. There are no computational results or
  rerun claims. The deductions and test configurations are above.
- **Source and verdict fidelity.** Match to the supplied extracts. No
  external wording, linked file or other review is certified here.

## Premises

No local claim, pending dependency, batch order or external theorem is
needed for this comparison. I read the supplied statements and definitions
in full. I assume the standard Mathlib meanings of Euclidean space, affine
span, collinearity, finite cardinality, natural supremum and little-$o$.
I did not inspect the imported modules, toolchain, linked definitions or
a solution. The reference to Problem 588 is assessed only in the form
presented in `subject.md`.

## Verdict and grading

**refutation-failed** for statement fidelity. The target covers the full
general claim and hence all of Problem 101. Its range of fixed $k$ goes
beyond Problem 101. This verdict concerns the proposition alone. Proof
validity and grading are separate.
