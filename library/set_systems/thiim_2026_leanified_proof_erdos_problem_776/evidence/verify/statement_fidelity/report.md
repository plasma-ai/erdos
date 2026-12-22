---
name: set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/verify/statement_fidelity/report
title: "Problem 776 — statement fidelity"
desc: |
  Review of statement fidelity for Problem 776.
created: 2026-12-22T04:53:26Z
updated: 2026-12-22T04:53:26Z
---

# Problem 776 — statement fidelity

***

## Subject and independence

An independent statement reviewer (GPT-6) examined the extraction frozen
2026-12-22T04:24:08Z on 2026-12-22 at 04:29:51 UTC. I had a fresh context,
had no role in preparing the result, adapted challenge or extraction, and had
not built on the result. I was allowed to read only the frozen packet. I read
its entire `subject.md`, `Challenge.lean`, `comparator.json`, `LICENSE` and
`verification.md` (the supplied `docs/verification.md`). I left those inputs
unchanged. I saw no private arguments, prior assessments, outside search
results or substantive communications about the answer.

The question is whether the two selected types express the proposed result
and how far they answer the problem and the manuscript claim. I use the
strict convention that a threshold guarantees success for **every** larger
integer. All independent reasoning is below. This is a mathematical reading
of statements, with no computational evidence.

The following paths identify the texts supplied in the extraction.

- `wiki/problems/set_systems/E0776/_index.md`, lines 24–38, Statement and
  Formulation, and `wiki/problems/set_systems/E0776/claims/2026_07_17_thiim.md`,
  lines 32–40, Claim.
- `library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/definition_1_3.md`,
  lines 17–30, including the maximum and threshold conventions.
- Under `library/set_systems/thiim_2026_leanified_proof_erdos_problem_776/`,
  the proposed text for `is_erdos_threshold_of_ge_378.md` in
  `subject.md` lines 76–87, and the supplied copies of
  `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json`.

## Selection and scope of reading

Under items 5 and 7 of “A separate Lean formalization”, the comparison
subject is module `Challenge`. Its imports (lines 11–28) name only Lean and
Mathlib. The configuration selects both declarations below against
`Erdos776.Uniform.LowerWindow.PhaseAssembly`. The packet gives the following
source locations for Lean 4.30.0.

- `Erdos776.Uniform.isErdosThreshold_of_ge_378`, challenge lines 70–72,
  attributed to `Erdos776/Uniform/LowerWindow/PhaseAssembly.lean` lines 236–237.
- `Erdos776.Uniform.extremalOccupiedLevels_eq_middle_iff`, challenge lines
  74–77, attributed to `Erdos776/Uniform/GlobalThreshold.lean` lines 47–49.
- The source definition locators are `Erdos776/Combinatorics/Antichain.lean`
  lines 19, 22–23, 26–27, `Erdos776/Uniform/OccupiedLevels.lean` lines 17–18,
  25–27, 337–339, and `Erdos776/Uniform/GlobalThreshold.lean` lines 17–21,
  82–84.

I read the challenge types and all their local definitions. The source
locations are provenance only. Both proof bodies in the challenge are
placeholders. The configuration lists no separate definition targets and
permits `propext`, `Quot.sound` and `Classical.choice`. This selection alone
cannot establish proof validity, axiom use or agreement of the definitions
with the source. I did not inspect project files, toolchain pins, imported
library implementations or receipts, build anything, or run a comparison or
kernel replay.

## Restatement

For integers $r,n$ in the stated domains, let $g(n,r)$ maximize the number
of occupied sizes among families of distinct subsets of an $n$-point set
that are incomparable under inclusion and have at least $r$ members of
each occupied size. Write $G_r(n)$ for $g(n,r)=n-3$ and $E_r(n)$ for the
existence of one such family realizing exactly $n-3$ sizes.

1. For each integer $r\ge378$, $T=2r+5$ satisfies $G_r(n)$ for all integers
   $n>T$, and $T\le M$ for every nonnegative integer $M$ for which $G_r(n)$
   holds for all integers $n>M$.
2. For every pair of integers $r\ge4$ and $n\ge r+1$, $G_r(n)$ holds if
   and only if $E_r(n)$ holds.

These are distinct assertions. The second quantifies over many pairs outside
the first and supplies no threshold value by itself.

## Weakest steps and independent checks

### 1. Objects and multiplicities

I assume the usual Lean and Mathlib meanings of natural arithmetic,
`Fin n`, finite sets, membership coercion, `IsAntichain`, range, filter,
cardinality, nonemptiness, finite universe and supremum. In particular
`IsAntichain R S` forbids $R(A,B)$ on **distinct** members of $S$, and
natural subtraction truncates at zero.

In lines 34–40, relabel each point $j$ of `Fin n` by $j+1$. The induced
bijections preserve inclusion and cardinality in both directions.
`Family` uses finite sets at both levels. The problem's indexed list cannot
repeat a set because equality implies containment at distinct indices.
Conversely every finite family can be enumerated without repetitions.
`IsSperner` excludes inclusion in either order for distinct members,
equivalent here to excluding proper containment. A self-comparison would
wrongly exclude every nonempty family.

In lines 39–40 and 49–54, the filter counts precisely the members of size
$i$. The range includes both $0$ and $n$, and every member has size in
that range. Nonemptiness therefore selects the entire size set, once per
size. The lower bound applies to every selected size and only those sizes.
In lines 56–58 one family must meet both conditions. The name
`OccupiedMiddleProfileExists` imposes no further restriction on which sizes
occur. If “achieves” meant at least $n-3$ sizes, keeping all sets of any
$n-3$ occupied sizes gives exact attainment whenever $n\ge3$.

### 2. Maximum versus attainment

Lines 60–64 take the finite supremum over all families. Invalid families
contribute zero. The empty family is valid with value zero, so this gives
the attained maximum over valid families even if none is nonempty. Thus
$G_r(n)$ gives $E_r(n)$ in the theorem's domain. The reverse implication
could fail if another family realized more sizes. Counting sets instead of
sizes or assuming attainment alone bounded the maximum would miss this risk.

Here is an independent bound, even for $r\ge2$ and $n\ge4$. Sizes $0,n$
cannot occur since each has only one possible set. If two or more singletons
occur, every larger member avoids their points by incomparability. Its size
is at most $n-2$, and there is at most one possible set of size $n-2$ on
the remaining points. Multiplicity excludes that size too. All sizes then
lie in $1,\ldots,n-3$. If size $n-1$ occurs, taking complements preserves
incomparability and multiplicity and reduces to the singleton case.
Otherwise, in the absence of both outer sizes $1,n-1$, only
$2,\ldots,n-2$ remain. Each case gives at most $n-3$ sizes. This proves the
needed converse and checks the inclusive boundary $r=4,n=5$. The broader
bound here is an independent deduction, outside the second type's stated
range.

### 3. Least threshold and strongest attack

Lines 66–68 require both the strict tail and minimality among **all**
natural candidates. The argument order changes from $(n,r)$ for the
maximum to $(r,N)$ for the threshold. Line 71 supplies exactly $(r,2r+5)$.

I tried to separate the two least thresholds by taking a competing $M$
below $r+1$, where the equivalence theorem cannot be applied to every
$n>M$. Fix $r\ge378$ and assume the first type. If $G_r(T)$ held, then
$T-1$ would satisfy its entire strict tail, contradicting minimality.
Hence $G_r(T)$ fails. Both $T$ and every larger $n$ exceed $r$, so the
second type gives failure of $E_r(T)$ and success of $E_r(n)$ for every
$n>T$. That same failure at $T$ defeats **every** smaller candidate for
either threshold, including negative integers if allowed. No equivalence
below $r+1$ or monotonicity in $n$ is needed. Conversely, a least
existence threshold equal to this positive $T$ would give the same failure
and tail for $G_r$ by the same argument.

The upper bound above gives $g(T,r)<T-3$. At $r=378$, the last failure
is $n=761$ (fewer than 758 sizes), and the guaranteed tail begins at
$n=762$ (759 sizes). The strict threshold does not say that every smaller
$n$ fails or identify the first isolated success.

## Checklist

- **Quantifiers and scope.** Both types match their proposed clauses,
  including both endpoints and all larger parameters. At $n=1,2$ the Lean
  subtraction differs from integer subtraction. For instance at $n=2$ and
  $r=378$ the empty family gives maximum zero, whereas $n-3=-1$. This
  cannot change the claimed value. In either arithmetic convention the
  threshold assertion for positive $T$ is equivalent to failure at $T$
  and success above it. These only involve $n\ge T>3$. At $n=3,r=2$
  the empty family realizes zero sizes while the singletons realize one,
  so a global equivalence would be unsafe.
- **Circularity.** The counting bound uses neither target. The threshold
  transfer takes the types as hypotheses and makes no induction or proof
  of the first type.
- **Model and convention changes.** Relabelling, distinctness, occupied
  levels and strict inequality are accounted for above. Even a convention
  requiring a nonempty family leaves the positive target counts unchanged.
- **Finite and statistical overreach.** No samples, averages or finite
  extrapolation are used. The endpoint example is arithmetic only.
- **Uniformity.** The same cutoff 378 applies to the whole tail in $r$.
  No assertion about smaller exact values follows by extrapolation.
- **Extremal conclusions.** Finite attainment, the upper bound in units
  of distinct sizes and the last failure establish the needed interfaces.
- **Consequences and composition.** The equivalence covers the last
  failure and every later $n$. The distinct scopes are given below.
- **Computation.** Inapplicable. No numerical search or certificate.
- **Reproduction.** Inapplicable. No run or cached result supports this
  reading. The independent arguments are included in full.
- **Source and verdict fidelity.** The comparison uses only the supplied
  excerpts and adapted statements. It makes no finding about the original
  manuscript's proof, other assessments or a successful formal check.

## Premises and verdict

No local result or external theorem is consumed as established. The quoted
definition supplies terminology. Finite attainment follows above without
assuming a threshold exists. The consequences below are conditional on
the selected statements, with the library semantics specified above.

- **Proposed result — full statement match.** Each type expresses its
  corresponding paragraph exactly. I found no discrepancy in either.
- **Problem as a request for estimates — full asymptotic answer.** For
  either strict threshold, $n_0(r)=2r+5$ for every integer $r\ge378$, so
  $n_0(r)/(2r)=1+5/(2r)\to1$. Even for $2\le r<378$ the witness at
  multiplicity 378 works at multiplicity $r$ for each $n>761$. The
  independent upper bound on sizes then gives maximum equality too.
  Thus $2\max(r,378)+5$ is a sufficient strict cutoff for all $r\ge2$.
  This last bound is my deduction from the selected statements.
- **Exact problem and manuscript claim — partial.** The first guaranteed
  inclusive value is $2r+6$ for $r\ge378$. The types supply no exact
  threshold for $2\le r\le377$. In particular they cover only the
  $r\ge378$ portion of the manuscript's $r\ge11$ branch. They leave
  $11\le r\le377$ and the entire $2r+4$ branch for $4\le r\le10$
  unsettled. The manuscript excerpt makes no claim for $r=2,3$.

These findings concern mathematical meaning only. The proof of the
numerical threshold and the comparison with its source declaration
remain outside this review.
