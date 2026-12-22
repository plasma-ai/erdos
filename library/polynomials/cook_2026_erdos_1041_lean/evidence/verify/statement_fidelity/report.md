---
name: polynomials/cook_2026_erdos_1041_lean/evidence/verify/statement_fidelity/report
title: "Problem 1041 — independent statement review"
desc: |
  Review of statement fidelity for Problem 1041.
created: 2026-12-22T05:42:17Z
updated: 2026-12-22T05:42:17Z
---

# Problem 1041 — independent statement review

***

## Subject

**Reviewer.** Independent statement reviewer (GPT-6), in a fresh context,
with no part in writing the comparison, result page or proof. Frozen
2026-12-22T05:04:32Z. Examined 2026-12-22 at 05:07 UTC. This review applies
item 5 of “A separate Lean formalization” in `docs/verification.md` to all
three targets. It tests the stated counterexample, the two meanings of
length and the negative answer. The independent checks are mathematical
and appear below.

**Sources.** Under `library/polynomials/cook_2026_erdos_1041_lean/` I
compared the frozen `evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json` against the proposed
`erdos_1041.md`, including its description, Statement and Bears on. The
problem texts are `wiki/problems/polynomials/E1041/_index.md` lines 25–34
and 77–79, `library/polynomials/erdos_1958_metric_properties_polynomials/problem_5.md`
lines 16–20 (Problem 5, p. 139), and
`wiki/problems/polynomials/E1041/claims/2026_09_07_ani.md` lines 37–40.

The assigned external source is `wcook04/plectis-erdos` at
`0ee31b3a99ef93d2b679a427b474b23710597bad`, identified by the card's
`evidence/assets/erdos_1041_formalization.tar.gz`. The supplied version
information is Lean `v4.29.1` and Mathlib
`5e932f97dd25535344f80f9dd8da3aab83df0fe6`. The comparison names modules
`Challenge` and `Solution`. The supplied source locator for the latter's
import is `ErdosProblems.Erdos1041.Counterexample.HausdorffLength`.
All targets below have prefix `Erdos1041.Counterexample.`. The third
column gives the assigned source locations under
`lean/ErdosProblems/Erdos1041/Counterexample/`.

| Selected declaration | Challenge lines | External locator |
| --- | --- | --- |
| `erdos1041_counterexample` | 43–50 | `Assembly.lean` 319–326 |
| `erdos1041_counterexample_hausdorff` | 55–58 | `HausdorffLength.lean` 283–286 |
| `erdos1041_hausdorff_answer_false` | 64–68 | `HausdorffLength.lean` 449–453 |

## Independence and reading limits

I used only the supplied frozen mathematical extract, the review contract,
the comparison source and its configuration. These were the allowed
materials I read. The extract supplies the proposed page and the quoted
parts of the problem and claim. I used them unchanged, without retrieving
a live edition. I received no private argument, other verdict or outside
search result. I did not inspect the external archive, the solution,
the imported library sources, the build configuration or any receipt.
In particular the line references to `Defs.lean`, `Assembly.lean` and
`HausdorffLength.lean` are source locators supplied in the extract.
I can check the mathematics attributed to those locations against the
comparison, but cannot independently authenticate those locations or
the attribution of the example.

## Restatement and clause checks

### Fixed data and all local definitions

**Match.** Lines 18–27 define rational values before embedding them in
$\mathbb C$. They give $s=1/10^6$, $\varepsilon=s^2$,
$\rho=1-s^{16}$ and $t=417/40$. Thus $0<\rho<1$ and the substitution
$z/\rho$ makes sense. The auxiliary values `A`, `B` and `Cconst` are
$-5+12t-3t^2$, $-4+4t+6t^2$ and $t(-8+15t-2t^2)$, respectively.
The three complex values are $A-is$, $iB+9s/5$ and
$-\mathrm{Cconst}-162is/25$. The rational quotients do not truncate.
The minus on the real part of $c$ occurs at the cast of `Cconst`.

I tested the expansion in the reverse direction. Write $f_k$ for the
coefficient of $X^k$ in lines 29–37. Computing $f(\rho X)/\rho^7$ gives
the following full list.

| $k$ | $f_k$ | $f_k\rho^{k-7}$ |
| --- | --- | --- |
| 7 | $1$ | $1$ |
| 6 | $-\rho\varepsilon^6\bar c$ | $-\varepsilon^6\bar c$ |
| 5 | $-\rho^2\varepsilon^5\bar b$ | $-\varepsilon^5\bar b$ |
| 4 | $-\rho^3\varepsilon^4\bar a$ | $-\varepsilon^4\bar a$ |
| 3 | $\rho^4\varepsilon^4 a$ | $\varepsilon^4 a$ |
| 2 | $\rho^5\varepsilon^5 b$ | $\varepsilon^5 b$ |
| 1 | $\rho^6\varepsilon^6 c$ | $\varepsilon^6 c$ |
| 0 | $-\rho^7$ | $-1$ |

In particular `-(ρ : ℂ) ^ 2` negates the square. Squaring a negative
base instead would flip the $X^5$ term. The displayed power binds before
negation. `Polynomial.C` embeds each scalar as a constant polynomial,
and `conj` takes complex conjugates. The last column recovers precisely
$F$, so absence of a separate Lean definition named $F$ loses no condition.

Line 39 defines `Omega p` by $|p(z)|<1$ using the complex norm. The
unit threshold applies to the scaled polynomial itself. Line 41 defines
`pathLength` as extended metric variation on the closed real unit
interval. Line 61 defines `fcLength` by `μH[1]`, the one-dimensional
Hausdorff measure. Its argument `s` is that set, independent of the
rational parameter. Both lengths take values in the extended nonnegative
reals, with $+\infty$ allowed. The usual dimension-one Hausdorff measure
uses diameter in length units. There is no squaring, counting of
traversals or division by a scale in `fcLength`.

### Total variation — `erdos1041_counterexample`

**Match. Full counterexample for ordinary length.** The first four
conjuncts say the fixed $f$ is monic, has natural degree seven, has
$|z|<1$ at every complex zero and has no repetitions in its multiset
of roots. Degree seven rules out the zero polynomial. For a nonzero
complex polynomial that multiset counts multiplicities, so `Nodup`
is simplicity. Splitting over $\mathbb C$ gives seven distinct roots.

For every ordered pair of unequal zeros and every real-to-complex
function continuous on $[0,1]$ taking those two values at $0,1$,
if $|f(\gamma(\tau))|<1$ for every $\tau\in[0,1]$, the total variation
is strictly above $2$. The interval test includes both ends. Any path
defined only on the interval extends by its endpoint values on either
side, and restriction gives the reverse correspondence. Neither the
hypotheses nor the variation use values outside the interval. In the
supremum of sums of successive distances, repetitions contribute zero,
and adding missing endpoints can only increase a sum. Thus the ordered
samples for `eVariationOn` give the same supremum as partitions with
both endpoints. Infinite variation satisfies this strict lower bound.
There is no smoothness, injectivity or rectifiability restriction.

### Connected sets — `erdos1041_counterexample_hausdorff`

**Match. Full image-length obstruction for this witness, using the
first target for its root and degree properties.** For each pair of
unequal zeros of the fixed $f$, every preconnected set $K\subseteq
\Omega(f)$ containing both has $\mathcal H^1(K)>2$. Membership makes
$K$ nonempty, which is exactly the extra condition for connectedness.
No compactness, path connectedness, measurability or finiteness
hypothesis occurs. A continuous image of $[0,1]$ is connected and
contains both endpoints. Taking that image as $K$ proves the page's
path consequence, including for paths with self-intersections.

### Universal assertion — `erdos1041_hausdorff_answer_false`

**Match. Full negative answer under the occurrence and image convention.**
Let $P$ be the following proposition. For each natural $n$ and each
complex polynomial $p$, if $n\ge2$, its natural degree is $n$, it is
monic, and every complex root lies in the open ball of radius one
about zero, there are two root occurrences and a continuous unit-interval
path with those endpoint values whose entire range lies in
$\{|p|<1\}$ and whose range has $\mathcal H^1<2$. The local binder `f`
ranges over all such polynomials. It does not fix the example from
line 29. For these nonzero polynomials `rootSet ℂ` lists the root
values, which suffices for the disk condition since
$\operatorname{dist}(z,0)=|z|$. The range condition uses the same
strict inequality as `Omega`. `Path` includes continuity and endpoint
conditions. `False ↔ P` states $\neg P$ because the backward map is
$P\to\mathrm{False}$ and the forward map follows from falsehood.
The negation applies to the whole universal statement.

The existential proof binder `h` requires the two-element **multiset**
to be a submultiset of the polynomial's roots. For different endpoint
values one copy of each is required. For the same value its count must
be at least two. The unused-variable option suppresses a lint warning
and leaves this requirement in place. At a double root the constant
path qualifies since the polynomial vanishes there and a singleton has
zero one-dimensional measure. At a simple root it cannot qualify by
using the same occurrence twice.

## Weakest steps and strongest attack

1. **Recovering the intended witness.** The reverse substitution in the
   table tests every conjugation, sign and power separately, including
   the constant. A missing factor of $\rho$ could change the strict
   lemniscate even if the degree and monicity were unchanged.
2. **Transferring path statements.** A segment traversed back and forth
   has greater variation than the measure of its image. Thus the first
   bound alone gives no immediate lower bound on image measure. The
   second target supplies it directly by connectedness. For the reverse
   test, covering a continuous path image by consecutive subarc images
   of diameter at most $\delta$ is possible by uniform continuity.
   Each diameter is at most the subinterval variation, and concatenating
   partitions bounds their sum by total variation. Taking $\delta$ to
   zero gives $\mathcal H^1(\mathrm{image})\le\mathrm{variation}$.
   The image bound thus implies the variation bound directly.
3. **Strongest attempted refutation.** If the endpoint test collapsed
   duplicate values, every polynomial of positive degree over $\mathbb C$
   would have a qualifying constant path. I tested $X(X-1/2)$ at
   $(0,0)$ against $X^2$ at $(0,0)$. The requested multiplicity is two
   in both cases. The available counts are respectively one and two.
   Only the latter permits the constant path. Applying the first
   target's `Nodup` to the existential test for the fixed $f$ forces
   distinct values. The second target then forces the proposed range to
   have measure $>2$, contradicting $<2$. This derives the negative
   conclusion from the two witness statements independently of the
   third target's logical packaging.

## Problem coverage

**Full negative answer under both conventions.** The problem's product
uses the roots with their multiplicities and leading coefficient one.
Conversely, factoring a monic degree-seven polynomial over $\mathbb C$
gives precisely such a product. The first target supplies the open-disk
condition on every factor. All factors have different zeros, so choosing
two different indices and choosing two different values agree here.
The original question does not spell out $n\ge2$. The exhibited $n=7$
belongs to both the unrestricted and the nontrivial reading. A single
failure suffices for either universal question. If “joins” permits the
two roots to occur at interior times, restrict to the interval between
those visits and reparameterize. Variation cannot increase and the
image only shrinks. The same obstruction applies.

This gives the entire quoted degree-seven claim and answers both the
problem page and Problem 5. Strictly greater than $2$ rules out even
equality for this example. The third target by itself states only the
failure of a universal assertion. It supplies neither the particular
degree nor a strict lower bound. The first two supply those stronger
facts. None asserts path existence, a uniform positive gap above $2$,
or a range of permissible $s$.

## Checklist verdicts

These checks concern the three statements and their stated consequences.
They do not audit any proof body.

| Item | Finding |
| --- | --- |
| Quantifiers and scope | Match. One fixed example, all eligible pairs, paths and sets, then a separate negated universal. No almost-all or exceptional-set qualification. |
| Circularity | None in the comparison. The witness gives the negative answer directly. There is no induction or termination premise. |
| Model and conventions | Match. Factoring, restricting paths and checking multiplicities give the transfers above. No relaxation or averaging. |
| Finite and statistical overreach | None. One witness disproves a universal assertion. No sample, density estimate or probabilistic inference enters. |
| Uniformity | Match. The same threshold applies to all eligible objects for this polynomial. No finite check is extrapolated to a parameter family. |
| Extremal conclusions | Match in length units. Both strict bounds allow infinity. Neither gives an attained minimum or an infimum strictly above two. |
| Consequences and composition | Match. The set result supplies the image consequence. Simplicity excludes the double-occurrence escape. All required witness hypotheses occur in the first target. |
| Computation | Inapplicable. Algebraic identities and logical checks only. No numerical enclosure, capped iteration or test harness. |
| Reproduction | Inapplicable to this comparison. No rerun, gate or cache result supports this verdict. |
| Source and verdict fidelity | Match to the supplied excerpts and proposed page. No verifier ruling was supplied or used. External provenance and replay remain independent checks. |

## Premises, limitations and verdict

I used no local claim as a proved premise. The quoted degree-seven
claim is a comparison target. The mathematical interfaces used here
are ordinary complex factorization, root multiplicity, interval
connectedness and continuity, and the usual meanings of the imported
Mathlib operations. I read their applications at the statement level.
I did not verify library implementations. The configuration selects
exactly the three names above. Its empty `definition_names` list
does not itself attest equality of definitions across modules.

**Statement verdict — faithful for all three targets, with full problem
coverage together.** I found no statement mismatch. The `sorry` bodies
in the comparison supply no proof evidence. Equality with `Solution`,
axioms, proof replay, and the independent grade remain outside this
verdict.
