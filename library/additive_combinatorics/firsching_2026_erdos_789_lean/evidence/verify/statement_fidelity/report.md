---
name: additive_combinatorics/firsching_2026_erdos_789_lean/evidence/verify/statement_fidelity/report
title: "Problem 789 · Statement fidelity"
desc: |
  Review of statement fidelity for Problem 789.
created: 2026-12-22T04:48:54Z
updated: 2026-12-22T04:48:54Z
---

# Problem 789 · Statement fidelity

***

## Subject and independence

**Reviewer.** Independent statement reviewer (GPT-6), in a fresh context,
examining the frozen text on 2026-12-22 at 04:38 UTC. I did not prepare
the comparison file, the result page or the proof, collaborate on them,
or previously build on them. I received no other assessment, private
argument or substantive guidance on how to decide the question.

**Question.** Does the single selected type have exactly the mathematical
content of the proposed lower bound, and how much of the claim and Problem
789 does it cover? The convention is integer sets with distinct terms
within each of two nonempty sums. The two sets of terms may intersect.
The independent derivations and counterexamples to alternative readings
are below. No computation is used.

**Read set.** I read all and only the supplied `subject.md`,
`verification.md`, `Challenge.lean`, `comparator.json` and `LICENSE`.
The extraction gives a corpus freeze of 2026-12-22T04:26:24Z. I used
the proposed result page embedded in it, marked 2026-12-22T04:37:10Z,
as supplied. That later timestamp distinguishes the proposal from the
earlier corpus excerpts. I did not observe or make any change to the
inputs, consult a live checkout or compare them to other versions.
There was no excluded search or communication exposure.

The repository locations represented by the extraction are as follows.

- Under `library/additive_combinatorics/firsching_2026_erdos_789_lean/`,
  the proposed `erdos_789.md` in full, `evidence/assets/comparator/Challenge.lean`
  (module `Challenge`) and `evidence/assets/comparator/comparator.json`.
- Under `wiki/problems/additive_combinatorics/E0789/`, `_index.md`
  lines 24–47 (Statement and Formulation), `claims/2026_09_12_korsky.md`
  lines 32–44 and `claims/1966_01_01_straus.md` lines 29–33.
- `docs/verification.md`, particularly “A separate Lean formalization”,
  items 5 and 7. The supplied license is Apache 2.0.

For identification only, the card names `evidence/assets/erdos_789_formalization.tar.gz`,
with project files `lean-toolchain` (`leanprover/lean4:v4.33.1`),
`lakefile.toml` and `lake-manifest.json`. The extraction associates
`Solution` with `FormalConjectures.ErdosProblems.«789»` and cites
`FormalConjectures/ErdosProblems/789.lean` lines 56–58, 62–63 and
907–909. I did not inspect these files or that proof. Only the comparison
module was read as Lean source.

## Restatement

Write $F(n)=\sqrt{n\log(\log n)/\log n}$ with natural logarithms on the
large positive tail. The selected type says equivalently that there exist
a single real $c>0$ and a single $N\in\mathbb N$ such that for every
natural $n\ge N$ and every $n$-element set $A\subseteq\mathbb Z$ there
exists $B\subseteq A$ with $|B|\ge cF(n)$. For this same $B$, every two
nonempty subsets $T,S\subseteq B$ having the same integer sum have the
same cardinality. No restriction is imposed on signs, diameter, or
overlap. The choice of $B$ can depend on $A$. The constants cannot.

## Selection and clause checks

The sole entry in `theorem_names` is
`Erdos789.erdos_789.variants.sqrt_loglog_div_log_isBigO`, exactly the
namespace and theorem at lines 27 and 36–38 of `Challenge.lean`.
The configuration pairs `Challenge` with `Solution`. The comparison
file imports only Mathlib and locally defines both problem-specific
notions. This meets the visible statement-file and selection requirements
of item 7. The empty `definition_names` list provides no independent
evidence of equality of definitions across modules. The configuration
permits `propext`, `Quot.sound` and `Classical.choice`. The placeholder
`sorry` at line 39 supplies no proof evidence.

### Weakest steps and independent derivations

1. **Which sum comparisons are actually required?** In
   `Erdos789.IsSubsetSumSeparatingCard` (lines 29–31), $n,m$ are naturals.
   Universal quantification over `Finset ℤ` with antecedent `#A = n`
   ranges over exactly the finite sets of $n$ integers. The existential
   witness is a finite integer set with both `B ⊆ A` and `m ≤ #B`.
   The bounded universal binders require $T\subseteq B$ and $S\subseteq B$.
   The two nonemptiness hypotheses are simultaneous requirements despite
   the reversed order of the arrows. Equality of the sums implies equality
   of the counts. Enumerating a finite subset lists each element once,
   and any list of distinct terms gives that subset with the same sum and
   length. Thus the test is equivalent in both directions to excluding
   collisions of different lengths under the stated convention. No
   disjointness, proper inclusion, or uniqueness of representations is
   required. For example, $\{10,11,12,13\}$ has $10+13=11+12$ but is
   admissible since the sum ranges for different positive lengths are
   disjoint.

2. **Can a supremum supply witnesses?** For each $A$ put $q(A)$ equal
   to the largest size attained among its admissible subsets. The empty
   subset is admissible vacuously and there are only finitely many subsets.
   For every $n$, the possible $q(A)$ for $|A|=n$ form a nonempty subset
   of $\{0,\ldots,n\}$, since $A=\{i\in\mathbb Z:1\le i\le n\}$ is
   available even at $n=0$. Let $d$ be the minimum of these values.
   Every $A$ then has a witness of size at least $d$, and an $A$ attaining
   $d$ defeats any guarantee above $d$. Thus the set in
   `Erdos789.subsetSumThreshold` (lines 33–34) is exactly
   $\{0,\ldots,d\}$. Its natural `sSup` is its greatest member $d=h(n)$.
   This proves the page's boundedness and existence assertions without
   any asymptotic bound. In particular $h(0)=0$ and $h(1)=1$.
   A real lower bound $x\ge0$ on $h(n)$ gives witnesses of size at least
   $x$ by attainment. Conversely, if every $A$ has such a witness,
   $\lceil x\rceil$ is a guaranteed natural size, so $h(n)\ge x$.
   Rounding loses no constant.

3. **Direction and uniformity of big O.** At lines 37–38 the argument
   is natural, the logarithms, product, division and square root are real,
   and the right side casts $h(n)$ to $\mathbb R$. The entire quotient is
   under the square root. At `atTop` on the naturals the relation gives
   some real $C$ and $N$ with $|F(n)|\le C|h(n)|$ for every $n\ge N$.
   Enlarge $N$ to at least 3 so both logarithms are positive. Then both
   norms can be removed. Replacing $C$ by $\max(1,C)$ preserves the
   inequality since $h(n)\ge0$. Taking $c=1/\max(1,C)>0$ gives exactly
   the page's lower bound. Conversely that bound gives big O with
   $C=1/c$. No division by $h(n)$, choice of a constant per set, or
   positive-density qualification enters. Totalized operations at
   $n=0,1,2$ impose no exceptional small-input assertion on the page.

## Strongest attack

I tried to separate the problem wording from the Lean predicate by
allowing repetitions. For any two distinct positive integers $a,b$, the
sum of $b$ copies of $a$ equals the sum of $a$ copies of $b$. That reading
would force every admissible subset of $\{1,\ldots,n\}$ to have size at
most one, contradicting any positive multiple of $F(n)$ eventually.
Indeed $\log\log n\ge1$ and $\log n\le\sqrt n$ eventually, so
$F(n)\ge n^{1/4}$ there. Even $\{1,2\}$ separates the two predicates.
The attack fails against the actual subject because the supplied
Formulation specifies distinct summands within each sum, as do finite
subset sums and the result page.

Two other changes also matter. On $\{0,1\}$, disjoint nonempty subsets
give no collision, yet $\{1\}$ and $\{0,1\}$ do. Cancelling their
intersection would leave an empty side and invalidate the comparison.
On $\{0\}$, allowing an empty side would reject the singleton. The
comparison and page both retain the first collision and exclude the
second. Negative entries are allowed as well, for example the equal sums
of $\{-1,1\}$ and $\{0\}$ must be tested when all three entries occur.
These distinctions preclude replacing the convention by a nearby one.

## Premises and consequences

There is no local mathematical claim consumed as a premise of the
equivalence, no pending dependency and no batch order. I assume the
ordinary Lean and Mathlib meanings of finite sets, bounded binders,
integer sums, natural suprema, real coercions, log, square root, norm,
big O and the natural tail filter. I checked the written expressions
under those meanings without inspecting the libraries or elaborating the
terms. The definitions need no outside existence theorem by step 2.

The supplied Korsky claim is a comparison target, read at statement
depth only. Its two lower-bound formulations agree by steps 2 and 3.
The full lower bound follows under the problem's Formulation. There is
no corresponding claim here for sets of arbitrary reals or for a
particular numerical value of $c$.

The only extra result needed for the quoted two-sided comparison is
the supplied Straus claim (1966, pp. 77–80, as quoted in the claim
excerpt above). I checked the excerpt's statement and its application
only. I did not inspect the original literature or verify its proof.
Assume every admissible subset of $\{1,\ldots,N\}$ has size at most
$(4/\sqrt3+o(1))\sqrt N$ as $N\to\infty$. Take $N=n$ and choose this
positive interval as $A$. Its subsets have positive nonempty sums,
so allowing the empty sum would make no difference here. The witness
for $h(n)$ is among those subsets, giving $h(n)\ll\sqrt n$ under
that premise. The selection does not include this upper bound.

The ratio of the upper and lower scales is
$\sqrt{\log n/\log\log n}$, which diverges. The two estimates leave
different orders possible, even for integral sizes, as illustrated by
$\lfloor F(n)/2\rfloor$ and $\lfloor\sqrt n\rfloor$ on a sufficiently
large tail. These examples concern the inequalities alone. In particular,
the claim excerpt's description of the window must be read up to
constant factors. A literal lower endpoint $F(n)$ with coefficient one
does not follow from $\gg$, and the selected type does not assert it.
The proposed page uses the correct positive unspecified constant.

## Checklist

| Item | Finding for statement fidelity |
| --- | --- |
| Quantifiers and scope | Match. Every sufficiently large natural size and every set at that size are covered. No almost-all or density exception is used. |
| Circularity | Clear. The extremal value was constructed independently of the bound. No induction or termination assumption is involved. |
| Model and convention changes | Match by the two-way subset interpretation and the separating examples. No relaxed or averaged objects occur. No axiom-system extension is being classified. |
| Finite and statistical overreach | Clear. The witnesses distinguish conventions only. No sampling, probabilistic inference, averaging or extrapolation is used. |
| Uniformity | Match. Both constants precede the entire family of sets and sizes. No limit exchange is required. |
| Extremal conclusions | Match. Realizability for every size, the bound by $n$, attainment and integer rounding are proved above in cardinalities. No sharp coefficient is inferred. |
| Consequences and composition | Match for the lower bound. The upper bound is conditional on the separate interval result. The window has the stated scale only up to constants. |
| Computation | Inapplicable. No numerical enclosure, capped procedure, computational proof or test harness supports this review. |
| Reproduction | Inapplicable. No rerun, cached result, failing-input coverage or replay claim is used. |
| Source and verdict fidelity | Match to the supplied mathematical excerpts with the scope just given. No prior verifier ruling was supplied or relied on. Archive line locations and replay outcomes remain unchecked. |

## Verdict and limits

**Refutation-failed for statement fidelity.** The selected comparison
type is equivalent to the proposed page's statement and captures the
whole asymptotic lower bound in the supplied claim. It is a **partial
result for Problem 789**. The separate upper bound and a determination
of the order of growth are outside the type.

This is a review of the comparison statement under items 5 and 7.
It does not establish equality to the compiled solution, equality of
definition closures, proof validity, build order, axiom usage or replay
success. Those require separate evidence. An independent grader must
assess this report.
