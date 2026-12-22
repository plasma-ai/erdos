---
name: discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity/report
title: "Problem 588 statement fidelity"
desc: Independent statement review for Problem 588. The affirmative answer leaves the source and Problem 101 identifications open.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 588 statement fidelity

***

## Subject and independence

An independent reviewer (GPT-6) examined the 2026-12-21 UTC freeze on
2026-12-21 at 22:07 UTC. I had a fresh context, no role in constructing
the mathematics or its formalization, and no prior work relying on it.
I read only the supplied assignment with the following extracts, the
contract in `docs/verification.md`, and the unchanged external challenge
module. These were the allowed inputs. I saw no excluded communications,
search results or other reviews. I disregarded source comments and links
as evidence. I relied on the supplied identification of the frozen text.

- Problem Statement in `wiki/problems/discrete_geometry/E0588/_index.md`.
- Claim in
  `wiki/problems/discrete_geometry/E0588/claims/2026_12_15_tokengrinder.md`.
- Result Statement in
  `library/discrete_geometry/tokengrinder_2026_erdos_588/erdos_588.md`.
- External `Challenge.lean`, registry PALOMAR-2026-12-18-000143-v1,
  declaration `Erdos588.erdos_588` and all local definitions it uses.

I tested equivalence for distinct planar points and fixed integer
$k\ge4$. All independent reasoning is below. No computation was needed.

## Restatement

For every natural $k\ge4$ and every real $\varepsilon>0$ there exists
a natural $N$ such that for every natural $n\ge N$ the following
natural supremum, cast to the reals, is at most $\varepsilon n^2$.

Take all finite sets $S$ of cardinality $n$ in the real Euclidean space
indexed by `Fin 2`. Reject $S$ if any finite subset of cardinality
$k+1$ is collinear over the reals. For each remaining $S$, form the set
of affine spans of distinct pairs from $S$. Keep a span if its carrier
intersects $S$ in exactly $k$ members. Take the supremum of the natural
cardinalities of those sets of retained spans over all remaining $S$.

## Weakest steps and comparison

### 1. Which configurations and lines survive?

The two real coordinates identify the space with the ordinary plane by
a linear bijection, preserving affine combinations in both directions.
For a nonempty set, collinearity means its differences from one point
span at most one dimension. A tested subset has at least five members,
so a difference is nonzero. Thus collinearity puts it on an affine line.
Conversely, any line with at least $k+1$ members supplies a subset of
exactly that size whose differences lie in the line direction. Hence
`EuclideanGeometry.NonCollinearFor` at $k+1$ imposes precisely the cap.
A line with $k+2$ members cannot escape the exact subset test.

For $p\ne q$, the affine span is $p+\mathbb R(q-p)$, a full line,
including the vertical case. Any line with at least $k$ members contains
two distinct ones and equals their span by uniqueness of the direction
through them. The cap makes its intersection size exactly $k$. Conversely,
each span retained by `EuclideanGeometry.linesWithPointsFor` meets the
problem threshold. Affine subspaces with the same carrier are equal.
Reversing a pair or choosing another pair on that line adds no entry.
For instance, four points on one vertical line at $k=4$ contribute one
line despite twelve ordered witnesses. Repeated locations would not
give distinct set members. The result explicitly uses sets, consistent
with the usual meaning of the problem's points.

### 2. Does the supremum give the least bound?

The intersection is finite since it lies in $S$. The candidate spans
are the image of a finite set of ordered pairs, so the retained family
is finite too. Each counted line uses $\binom{k}{2}$ unordered pairs
that no other line can use. Its count $m$ therefore satisfies

$$
m\binom{k}{2}\le\binom{n}{2}.
$$

For every $n$ choose $n$ distinct points $(t,t^2)$ with integer
$1\le t\le n$. A vertical line contains at most one and any other
line gives a quadratic with at most two roots. This supplies an
admissible set even for $n=0$. Thus the possible counts form a nonempty
subset of the integers from zero through $\binom{n}{2}$. Its largest
member is attained. It bounds every configuration and any smaller
bound fails on a maximizing configuration. Consequently
`Erdos588.numLinesWithPointsMax` equals both the result and claim
maximum and the problem's minimal bound $f_k(n)$, pointwise. For
$n<k$ it is zero. For $n=k$ one collinear set realizes one, the upper
bound from the pair inequality.

### 3. Is the asymptotic assertion equivalent?

The natural parameter includes every integer in the stated range.
The real norms in little-o remove no signs since both functions are
nonnegative. The natural filter at infinity gives precisely the tail
inequality in the restatement. Dividing on $n\ge1$ gives a ratio
tending to zero (use half the tolerance for strict inequality).
Conversely, that limit gives the tail inequality by multiplication.
Zero never requires division. The same $N$ works for every admissible
configuration of each size in the tail because the extremum dominates
all counts. Conversely a bound for all such configurations holds at a
maximizer. This proves both implications for all three supplied texts.

The declaration allows $N$ to depend on $k$. Even a reading uniform in
$k$ follows here by a separate deduction. Choose $K>4$ with
$1/(K(K-1))<\varepsilon$. The pair inequality bounds $m/n^2$ by
$1/(k(k-1))$ for $n>0$, handling $k\ge K$. Take the maximum of one
and the finitely many thresholds for $4\le k<K$. This deduction uses
the geometric bound, independent of any rate in the declaration.

## Strongest attack

I tried to make the supremum trivial by exploiting the infinitely many
placements of a configuration. A natural supremum outside the bounded
nonempty case need not describe an attainable optimum. Also, natural
cardinality assigns zero to infinite sets. If one pooled the lines of
all configurations before counting, translating $k$ collinear points
to each vertical line would give infinitely many lines already at
$n=k$. The actual cardinality is taken inside the comprehension for a
single finite $S$. The separate finiteness, pair bound and existence
arguments above defeat both failures. The explicit finiteness condition
on $S$ also blocks infinite inputs with natural cardinality zero.

## Checklist

- Quantifiers and scope pass. Every fixed admissible $k$ and every
  sufficiently large $n$ occur. No almost-all upgrade or exceptional
  density set enters the argument.
- Circularity passes. The pointwise identity uses geometry and finite
  counting alone. Induction and termination are inapplicable.
- Model and convention changes pass. The coordinate identification,
  subset test and span correspondence prove entailment both ways.
  There is no relaxed or averaged model or axiom extension to classify.
- Finite and statistical overreach are absent. The examples test
  boundaries only. No probabilistic inference, sampling, correlation
  assumption or extrapolation from finitely many cases is used.
- Uniformity passes. The threshold dependencies and the separate
  argument for an infinite range of $k$ are explicit above.
- Extremal conclusions pass in units of distinct lines. The finite
  range and parabola witness supply boundedness and realizability
  for every inventory of sizes under consideration.
- Consequences and composition pass for 588. Substitution of four gives
  the no-five-collinear four-point line bound. The identification with
  Problem 101 remains unchecked because its Statement was absent.
  The linked definitions file was also absent. The pair restriction
  is verified directly in the challenge only.
- Computation is inapplicable. There are no numerical enclosures,
  iteration caps, periodic windows or harness legs needing failing cases.
- Reproduction is inapplicable. No rerun claim, cached gate or executable
  check supports this mathematical comparison.
- Source and verdict fidelity pass for the supplied statements within
  the limits above. No verifier ruling was supplied for quotation.
  Verdict words appear in full.

## Premises and limits

I used the ordinary Mathlib meanings of real Euclidean space, affine
span, collinearity, finite natural cardinality, natural supremum and
little-o at infinity as specified in the derivation. I read the local
declarations only. Imported library implementations and version pins
were outside the packet. No literature theorem, native claim, ledger
row or batch ordering enters this comparison.

The challenge has a placeholder proof. The external solution locator
`Submission/E101/Official.lean` was supplied for identification only.
I did not inspect that proof, compare its definitions, run Lean or
verify any replay. Any conclusion about a proved solution requires
separate evidence that the proof establishes this very target with
these definitions. No other manuscript is covered.

## Verdict and grading

**refutation-failed** for statement fidelity. The registered proposition
alone gives a full affirmative answer to Problem 588 and is equivalent
to the supplied mathematical claim and result for that problem. I
withhold judgment on the additional source and Problem 101 identifications.
Independent grading and any acceptance decision remain separate. This
review confers no tier.
