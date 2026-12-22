---
name: discrete_geometry/zhao_2026_jsp_000694_formalization/evidence/verify/statement_fidelity/report
title: "Problem 838 statement fidelity"
desc: |
  Review for Problem 838. The statements give existence of the natural-log
  limit, positive lower and upper bounds for the same chosen limit and a
  leading asymptotic for the logarithm of the minimum number of convex
  subsets. They answer the limit question. They leave the constant
  undetermined and cover only part of the manuscript theorem, which also
  claims a one-sided error bound. The review compares part (i) with the claim
  and manuscript extracts. There was no separate result excerpt for it.
created: 2026-12-22T03:33:53Z
updated: 2026-12-22T03:33:53Z
---

# Problem 838 statement fidelity

***

## Subject and independence

An independent statement reviewer (GPT-6) examined the extraction frozen
2026-12-22 03:12:16 UTC on 2026-12-22 at 03:14–03:15 UTC. The question is
which parts of the minimum-count, limit and error claims follow from the
three selected statement types, under the convex-position convention.

I had a fresh context separate from authorship and grading. I did not
construct the subject or previously work from it. Access was limited to
the three assigned blind extracts, review guidance and license notices.
For this question I read the unchanged `subject.md` excerpts,
`Challenge.lean`, `comparator.json` and the supplied `docs/verification.md`
guidance. No private argument, sibling assessment, excluded communication
or outside search result entered the comparison. The checks below use
only the mathematical text and ordinary definitions.

The formalization card directory is
`library/discrete_geometry/zhao_2026_jsp_000694_formalization/`.
I compared `evidence/assets/comparator/Challenge.lean` (21–80) and
`evidence/assets/comparator/comparator.json` there against
`erdos_838_parts_ii.md` (19–27) and `c_star_pos_and_bounds.md` (18–20).
The other supplied passages were

- `wiki/problems/discrete_geometry/E0838/_index.md` (26–32, Statement),
- `wiki/problems/discrete_geometry/E0838/claims/2026_12_12_howe_huffman_kohlmeyer_kruer.md`
  (37–43 and 50–57, Claim and Formalization),
- `library/discrete_geometry/howe_et_al_2026_minimum_number_convex_subsets_planar_point_set/theorem_1.md`
  (19–31, Statement).

The configuration pairs `Challenge` with `JSP694.Main` for the targets
below. The source locators supplied for `JSP694/Main.lean` are 622–623,
626–628 and 641–642, respectively. I read the challenge types only.

## What is minimized

The plane notation gives two real Euclidean coordinates. A `Finset` has
distinct elements. `Set.Triplewise` checks membership and all three
inequalities, so `EuclideanGeometry.NonTrilinear` excludes exactly triples
of distinct collinear points. It imposes no restriction on circles.

`EuclideanGeometry.ConvexIndep` removes each member from the candidate
subset before taking its real convex hull. The empty set satisfies the test
vacuously. The empty hull and a one-point hull give the singleton and pair
cases. In the triangle with vertices $(0,0),(3,0),(0,3)$, add $(1,1)$.
No three are collinear. The vertex triple counts even though its hull
contains the fourth point, while the full set fails. This separates the
stated convention from counting empty polygons or subsets closed under
convex combinations.

`Erdos838.numConvexSubsets` counts distinct sub-finsets once each. They
belong to the finite power set, so `Set.ncard` cannot take its infinite-set
default. The count lies between $1$ and $2^n$. In `Erdos838.f` the
infimum ranges only over counts realized by admissible sets of exactly
$n$ points. This range is nonempty for every natural $n$ by taking
$(j,j^2)$ for $0\le j<n$. A vertical line meets the parabola at most
once and any other line at most twice. Hence the natural infimum is an
attained minimum. Every set achieves at least that count, and a minimizer
defeats any larger guarantee. This recovers the problem's maximal lower
bound in its own units.

## Verdicts by target

### `Erdos838.erdos_838.parts.ii` (64–66)

**Faithful to the existence result and the full limit question.** One
real $c$ is the limit of $\ln f(n)/(\ln n)^2$ along all natural $n$
tending to infinity. The square applies to the logarithm. There is no
exceptional family, averaging or chosen subsequence. The real logarithms
and division at $n=0,1$ can have totalized values without affecting the
tail $n\ge2$. Positivity of $c$ is absent from this type alone.

For $L=\log_2 n$, the ratio $\log_2 f(n)/L^2$ equals
$(\ln 2)\ln f(n)/(\ln n)^2$. Thus the manuscript constant is
$c_*=(\ln 2)c$, exactly the conversion in the claim. A different fixed
logarithm base changes the value but preserves existence.

### `Erdos838.c_star_pos_and_bounds` (68–71)

**Faithful to the bounds on the chosen natural-log limit.** Both
occurrences of `Classical.choose` select the witness from the preceding
existence statement. Its specified property is convergence of this same
sequence. Uniqueness of a real limit at infinity also excludes any
different choice of constant. The closed interval is
$[1/(8\ln 2),1/\ln 2]$. Since $\ln 2>0$, this gives strict positivity
and $1/8\le c_*\le1$ in base two. The name of the target alone could
suggest a base-two bound, but the actual expressions are natural-log
bounds. They give no exact value or sharpness assertion.

### `Erdos838.erdos_838.parts.i` (73–78, including `answer`)

**Faithful to the leading logarithmic asymptotic.** The comparison
function is exactly $c(\ln n)^2$ for the same chosen witness.
Asymptotic equivalence at infinity makes the difference little-oh of
this comparison function. The lower bound makes the latter positive
for $n\ge2$, so equivalently $\ln f(n)/(c(\ln n)^2)\to1$. This is the
positive limit estimate in the claim. The existence statement by itself
would leave open $c=0$ and would not justify that division.

**The one-sided error estimate is outside these targets.** In base two
the conclusion gives $\log_2 f(n)=c_*L^2+o(L^2)$. To test whether the
claimed exponent follows from this information, take an illustrative
integer sequence $g(n)=\lceil 2^{L^2/2+L^{39/20}}\rceil$ for $n\ge2$.
Rounding adds at most one to its base-two logarithm. Its limit constant
$1/2$ satisfies the bounds, and the leading equivalence holds. Yet its
positive excess divided by $L^{19/10}$ is at least $L^{1/20}$, unbounded.
This tests the inference from the asymptotics alone. It makes no claim
that $g$ is the geometric minimum.

## Scope and assumptions

Together the types answer the limit question and estimate the logarithm
to leading order under the supplied subset convention. They cover only
part of the manuscript theorem, as the Formalization excerpt indicates.
No separate result-page statement for part (i) was supplied. I used the
standard Mathlib meanings of finite sets, convex hull, infimum, real
logarithm, choice and asymptotic notation. The cited existence type
supplies the witness interface for the other two statements. I did not
assume or certify a proof of that type. No other local claim is required
for this comparison. Placeholder proofs, solution code, elaboration,
toolchain, build, replay, grading and tier are outside this assessment.
