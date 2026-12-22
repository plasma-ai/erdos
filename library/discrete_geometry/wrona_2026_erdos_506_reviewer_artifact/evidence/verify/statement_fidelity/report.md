---
name: discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/evidence/verify/statement_fidelity/report
title: "Problem 506 — independent statement review"
desc: |
  Review of statement fidelity for Problem 506.
created: 2026-12-22T05:11:03Z
updated: 2026-12-22T05:11:03Z
---

# Problem 506 — independent statement review

***

## Subject and independence

**Reviewer.** Independent statement reviewer, GPT-6, in a fresh context. I did
not prepare the challenge, the proposed result, the underlying formalization or
the extraction. I had no prior work on this subject in this context. I was
asked to find a discrepancy in the target, its definitions or its coverage.

**Examination.** 2026-12-22 04:29 UTC. The extraction records the corpus source
at 2026-12-22 04:02:01 UTC and the freeze at 2026-12-22 04:24:08 UTC. The
subject is the supplied text as frozen, including the following locations.

- Under `library/discrete_geometry/wrona_2026_erdos_506_reviewer_artifact/`,
  the comparison files `evidence/assets/comparator/Challenge.lean` (module
  `Challenge`, definitions and target at lines 26–57) and
  `evidence/assets/comparator/comparator.json`, and the proposed statement
  for `erdos_506.md` as supplied.
- Under `wiki/problems/discrete_geometry/E0506/`, both Statements and the
  accompanying Notes in `_index.md` lines 25–37, and the numerical claim and
  explicit-configuration clause in `claims/2026_08_20_wrona.md` lines 41–51.
- The packet identifies `Erdos506.erdos_506` in `Erdos506.Canonical` at
  `formalization/Erdos506/Canonical.lean` lines 233–238. Under the same
  `formalization/Erdos506/` directory it locates the source definitions in
  `V4/Model.lean` line 17, `Targets.lean` lines 16–17 and 35–39, and
  `Canonical.lean` lines 18–19. These are source locators only. I assessed
  the definitions and theorem type in the supplied challenge.

The frozen packet was the entire permitted read set. I read `subject.md`
(including the excerpts and proposed text), `Challenge.lean`,
`comparator.json`, `NOTICE` and the supplied `docs/verification.md` guide
in full. I saw the license filename and did not use the license as evidence.
I read the supplied inputs unchanged and wrote only this report. No author
context, other reviews, standing information, outside search or substantive
communication reached me. I did not inspect the live corpus, the solution
tree or Mathlib. All independent reasoning is below. It requires no program.

## Restatement

For each natural number $n\ge4$, consider all sets of exactly $n$ distinct
Euclidean plane points contained in no single line and in no single circle.
For each such set count once each ordinary circle containing at least three of
its points. Let $T(n)$ be 8, 11, 17 for $n=6,7,8$, respectively, and
$1+\binom{n-1}{2}-\lfloor(n-1)/2\rfloor$ otherwise. The target asserts
both that some eligible set has count $T(n)$ and that every eligible set
has count at least $T(n)$.

## Weakest steps and clause checks

### 1. Plane, admissibility and the actual minimum

`Point2` abbreviates `EuclideanSpace ℝ (Fin 2)`. Its two real coordinates
with the Euclidean metric give exactly the real plane. Every finite set of
points can be represented by a `Finset Point2`. Coercing it back to a set
preserves its members and cardinality, so `P.card = n` counts distinct
points. Restricting integers to $n\ge4$ gives the same range as the natural
number binder with `hn`.

Both negations in lines 53–54 apply to the entire set. An affine span of
dimension at most one lies in a line in the plane, and every subset of a
line has such a span. Equidistance from a common center at four or more
distinct points implies a common strictly positive radius. Conversely each
circle supplies such a center. Thus the two negations exclude exactly a
common line and a common circle. Collinear triples and concyclic proper
subsets are allowed. There is no prohibition on covering the set by the
union of a line and a circle.

Write $A_n$ for the set of natural numbers in lines 52–55. Membership
$T(n)\in A_n$ gives an admissible witness at equality. The lower-bound
clause of `IsLeast` applies to each admissible configuration by taking its
own count for $k$. Conversely an attaining configuration gives membership,
and any $k\in A_n$ comes with a configuration to which the proposed lower
bound applies. These two directions give exactly `IsLeast`. The existential
depends on $n$. There is no requirement of a unique optimizer or an
explicit rule producing one. The eligible class is nonempty for every
$n\ge4$, for instance with $n-1$ distinct points on a line and one off
it. Below four it is empty, since every triple is collinear or has a
circumcircle and smaller sets lie on a line.

### 2. Why both cardinalities count the intended objects

The inner set in `numCircles` is the intersection of the input set with
the circumference. It is finite for a coerced finset. The test `3 ≤` counts
all cases with three or more distinct incident points. Three distinct
members exclude a negative or zero radius, since a negative distance is
impossible and distance zero forces the point to be the center. A line
parametrized by $a+tv$, $v\ne0$, meets a circle in at most two points
because the squared-distance equation is quadratic with leading coefficient
$\|v\|^2>0$. Thus each qualifying sphere contains a noncollinear triple.

For three such points $x,y,z$, subtracting the squared-distance equation
for $x$ from those for $y,z$ gives
$$
2c\cdot(y-x)=\|y\|^2-\|x\|^2,\qquad
2c\cdot(z-x)=\|z\|^2-\|x\|^2.
$$
The two directions are independent, so these equations determine a unique
center $c$. Its distance to $x$ fixes the radius and yields the circle.
Consequently the qualifying sphere set is exactly the image of the finite
set of noncollinear triples under this construction. It has at most
$\binom n2(n-2)/3=\binom n3$ members. Two qualifying sphere records
representing the same geometric locus must agree by any triple on it.
Conversely every ordinary circle through at least three points contributes
its center and radius. This rules out duplicate counts, multiplicities from
different triples and a spurious zero from `Set.ncard` on infinite sets.
The definition's behavior on an infinite input set is immaterial here.

### 3. Arithmetic, exceptions and an independent count

Put $m=n-1\ge3$. The binomial coefficient is $m(m-1)/2\ge m$, so
neither natural subtraction truncates. Natural division by two gives the
floor. `v1Target` uses `v1UniformTarget` except at the three disjoint overrides.

| $n$ | Uniform expression | Selected value |
| --- | ---: | ---: |
| 4 | $1+3-1=3$ | 3 |
| 5 | $1+6-2=5$ | 5 |
| 6 | $1+10-2=9$ | 8 |
| 7 | $1+15-3=13$ | 11 |
| 8 | $1+21-3=19$ | 17 |
| 9 | $1+28-4=25$ | 25 |

For every $n\ge9$ all three tests fail and the exact claimed formula
remains. To test the circle count, put $m$ distinct
points on the unit circle in $\lfloor m/2\rfloor$ antipodal pairs and
one extra point if needed, then add the origin. The outer points force
their own circle, which misses the origin. A pair of outer points with the
origin determines a circle exactly when the pair is nonantipodal. Two
different such pairs cannot give the same circle, since it would contain
three outer points and hence be the unit circle. This gives exactly the
uniform expression. It tests the floor and the treatment of large concyclic
subsets. It gives larger counts than the selected values at 6, 7 and 8
and supplies no general lower bound.

## Strongest attack

The original Statement admits $P=\{(i,0):0\le i<n,\ i\in\mathbb N\}$
for every $n\ge3$. The line-intersection calculation shows that this set
is nonconcyclic and has count zero, the smallest possible count. In
particular at four points the original answer is zero while the target
value is three. The eligibility condition in Lean rejects precisely this
kind of witness. The target cannot serve as the answer under the original
wording. For fewer than three distinct points a common circle always
exists, so that wording has no eligible set there.

I also tested the stronger interpretation forbidding every collinear
triple. At $n=4$, three points on a line and one off it determine three
circles, one for each pair on the line. They are distinct because a shared
circle would contain the three collinear points. This configuration is
allowed in Lean. With no three collinear and no common circle, all four
triples determine distinct circles, so the stronger minimum is four.
For example the vertices of a triangle and a point strictly inside it
meet those restrictions. A lower bound for the larger class carries over
to this stronger class, but attainment need not. Neither mismatch affects
the modified Statement.

## Checklist

- **Quantifiers and scope.** All $n\ge4$ are covered with the exact three
  overrides. No asymptotic qualifier or hidden general-position condition
  occurs. The original and stronger readings fail the comparison above.
- **Circularity.** The definitions and their comparison use no proposed
  extremal equality. Proof circularity and termination cannot be assessed
  from the placeholder.
- **Model and convention changes.** The two-way geometric translation and
  cardinality argument give the ordinary circle count, including circles
  through more than three points. No averaging or model relaxation occurs.
- **Finite and statistical overreach.** The table tests the branches. The
  symbolic reduction covers all remaining inputs. No statistical or
  probabilistic inference is used.
- **Uniformity.** The finiteness bound depends explicitly on $n$. The
  arithmetic comparison holds for every $m\ge3$. There are no limits or
  error estimates.
- **Extremal conclusions.** Membership and the lower bound both occur in
  the type, in units of distinct circles. A default cardinal for an infinite
  family cannot change the result. I did not prove the sharp lower bounds.
- **Consequences and composition.** The numerical claim includes attainment.
  The additional assertion about explicit configurations needs separate
  evidence. An existential conclusion alone does not exhibit them.
- **Computation.** Only exact hand deductions are used. Numerical stopping
  rules, enclosures, test exits and executable checks are inapplicable.
- **Reproduction.** This comparison relies on no cached or reported run.
  Configuration inspection cannot establish replay, axiom use or equality
  of definitions in the actual solution.
- **Source and verdict fidelity.** The comparison is against the extracted
  texts only. No historical or third-party verification assertion is used.

## Premises and limits

I assume ordinary Lean and Mathlib meanings for Euclidean distance, affine
collinearity over the reals, cosphericity as common distance from a center,
sphere equality by center and radius, membership by exact distance equality,
finset coercion, `Set.ncard` as cardinality on finite sets and zero on
infinite sets, natural arithmetic, binomial coefficients and `IsLeast` as
membership and a lower bound. I did not verify those
interfaces against a dependency checkout. No local mathematical assertion,
source proof or other review is needed as an established premise of this
comparison. The historical notes supply scope distinctions only.

The challenge imports only `Mathlib` and ends its single theorem with
`sorry`. The supplied configuration selects `Erdos506.erdos_506` in
`Challenge` against `Erdos506.Canonical`, lists no separate definition
targets and permits `propext`, `Quot.sound` and `Classical.choice`. The
packet names Lean v4.30.0. I did not build or replay the solution, check the
toolchain or manifests, inspect proof terms, or verify correspondence of the
source definitions with the challenge. Those checks remain separate from
this statement review.

## Verdict

- **Proposed result.** Exact match under the stated conventions.
- **Modified Statement.** Full numerical answer on its entire nonempty
  domain, including existence of minimizers.
- **Original Statement.** Different problem. Its minimum is zero for
  $n\ge3$. The Lean theorem concerns a restricted class only.
- **No three collinear variant.** No exact match. The minima differ at four.
- **Claim excerpt.** Exact numerical and existential content. Partial coverage
  of the complete wording because the target specifies no explicit
  configurations. Whether the underlying proof supplies them is unexamined.

These findings concern what the theorem says. They do not certify a proof
of the minimum formula.
