---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/statement_fidelity/report
title: "Problem 624 statement fidelity"
desc: Independent statement review for Problem 624. The qualitative disproof establishes neither quantitative family.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 624 statement fidelity

***

## Subject and independence

An independent GPT-6 reviewer examined the frozen 2026-12-21 UTC extraction
on 2026-12-21 at 22:07 UTC. The question is whether the registered type
disproves the proposed limit for admissible thresholds and whether it also
states the two quantitative bounds. I use natural thresholds and positive
set sizes. All mathematical inputs and independent arguments appear below.

- Registry PALOMAR-2026-12-07-000016-v1, module Challenge, declaration
  `Erdos624Challenge.erdos_624` and definitions
  `Erdos624Challenge.ExistsEventuallySurjective` and `Erdos624Challenge.H`
  in the supplied copy of
  `evidence/assets/erdos_624_formalization.tar.gz member Challenge.lean`.
- Result Statement in `erdos_624.md` under
  `library/set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/`.
- Problem Statement in `wiki/problems/set_systems/E0624/_index.md`.
- Claim under `wiki/problems/set_systems/E0624/claims/` in
  `2026_11_13_howe_huffman_kohlmeyer_kruer.md`.
- Review contract in `docs/verification.md`.

I had a fresh assignment, no role in constructing the subject and no prior
work based on it. I read only the permitted assignment with those excerpts,
the contract and the unchanged challenge supplied for review. I relied on
the supplied freeze identification. I saw the embedded source comments
and references and gave them no evidentiary weight. I received no excluded
material and made no outside search. No statement input was missing.

## Restatement

For each positive integer n, use the n labels from 0 through n minus one.
Call m feasible if there exists one total function from finite subsets of
these labels to labels such that for every set Y of at least m labels and
every label x, there is some subset A of Y with value x. The function may
depend on n and m. Only the witness A may depend on Y and x once the
function is fixed. Write h(n) for the least feasible natural m. Set h(0)
to zero by convention.

The target says that some real B has the following property. For every
natural N there is a positive integer n at least N with
$h(n)-\log_2 n < B$. Equivalently, there are arbitrarily large sizes
admitting a feasible threshold below $\log_2 n+B$ for the same B.

## Weakest steps

1. **Transfer of the covering condition.** Membership of x in the image
   of the powerset is exactly existence of A as above. Equality to the
   universe requires every label, including labels outside Y. The other
   inclusion follows from the codomain. Empty and full subsets both count.
   Repetitions of values do no harm. Every subset is finite. Given a
   bijection e from the labels to X, send a subset S of X to
   $e(f(e^{-1}[S]))$. Inverse image preserves cardinality and takes the
   subsets of each Y bijectively to the subsets of its inverse image.
   Thus the same function works for all required Y. Using the inverse
   bijection gives the converse. Swapping the function and Y quantifiers
   would lose this simultaneous requirement.

2. **Attainment and the missing minimum in the problem.** For n positive
   send singletons to their members and all other sets to one fixed point.
   This works at m equal to n since only X must be tested. Feasibility
   persists when m increases, even beyond n where coverage is vacuous.
   Hence the natural infimum is attained and feasibility at m is equivalent
   to $h(n)\le m$. For n equal to one the constant map even works at zero.
   For n greater than one, Y empty rules out zero. Requiring a positive
   threshold changes at most the first positive size. At n equal to zero
   there is no function since the empty set itself needs an image. The
   explicit zero branch makes no feasibility assertion there.

   The problem imposes feasibility without specifying leastness. For any
   admissible sequence T, $T(n)\ge h(n)$. If the minimum gap diverges to
   positive infinity then every such gap does. Conversely h itself is an
   admissible sequence on positive sizes, so universal divergence implies
   divergence for h. Even real thresholds give the same universal test
   since rounding up preserves coverage and changes the gap by less than
   one. Thus failure for h fully refutes the proposed necessity. It does
   not imply failure for each admissible choice. For example T(n) equal
   to n works and its gap diverges, since for $2^j\le n<2^{j+1}$ the gap
   exceeds $2^j-j-1$.

3. **Limit and its negation.** The source filter ranges over natural tails
   and the destination over real upper tails. Real casts precede subtraction,
   and the logarithm at positive n is the real log divided by the log of
   two. Convergence means that for each real B some natural N makes every
   gap from N onward at least B. Negating gives the strict inequality in
   the restatement. One may replace N by its maximum with one, so neither
   value at zero matters. A weak upper bound C on an unbounded sequence
   gives this negation with B equal to C plus one. Conversely, repeatedly
   taking N larger than the previous witness gives an increasing sequence
   bounded in gap by B. This gives neither an eventual upper bound nor
   any particular sequence of sizes.

## Strongest attack

I tried to recover the quantitative assertions from the negated limit.
The result requires every integer $k\ge30$ to give a feasible threshold
$8k+31$ at $2^{8k}$. The Claim requires every integer $k\ge2000$ to give
a single covering map at threshold $100k+1217$ at $2^{100k}$. By steps
1 and 2 each is equivalent to its own minimum bound. By step 3 each
implies the target since the two logarithms are exactly $8k$ and $100k$
and each family is unbounded. Neither threshold exceeds its size even at
the initial exponent, and doubling the size outpaces each unit increase
of the exponent and threshold.

The reverse inference fails as a reading of the type. Even granting the
target, change an admissible sequence from h to n at just $2^{240}$ and
$2^{200000}$. It remains admissible with the identical tail property but
fails both proposed bounds at the initial indices, where the thresholds
are 271 and 201217. This tests what follows from feasibility and the limit
alone. The modified sequence need not be minimal, so this is no numerical
counterexample for h. Establishing either family for h would require extra
information about feasible maps. The type supplies no such family or
constant. Even direct substitution between the families misses indices.
For odd k, $100k$ is not divisible by eight. For even k the result bound,
if supplied, would give the Claim bound by increasing the threshold.
The Claim bound on common sizes would still allow a gap above 31.

## Checklist verdicts

- **Quantifiers and scope pass.** All qualifying sets are covered, with
  no almost-all substitution. Arbitrarily late witnesses suffice. No
  density argument or exceptional set is involved.
- **Circularity passes for the comparison.** The minimum exists by the
  singleton construction independently of the limit. No induction assumes
  termination. The proof of the target itself is outside this review.
- **Model and convention changes pass.** The bijection works both ways
  and the minimum tests the universal assertion. No relaxed or averaged
  convergence is used. No axiom extension is classified by model class.
- **Finite and statistical overreach absent.** No finite verification,
  probabilistic heuristic, averaging or inference from samples is used.
- **Uniformity passes for the limit only.** B is independent of N. Neither
  proposed explicit constant follows from checking finite instances.
- **Extremal conclusions pass.** The natural minimum is attained in the
  original cardinality units. No optimal gap constant is asserted.
- **Consequences and composition pass for the disproof only.** The
  positive-size hypothesis ensures the required maps exist at threshold
  n. Each stronger consequence would need its own bound as a premise.
- **Computation inapplicable.** No numerical enclosure, capped iteration,
  periodic estimate or harness leg is used.
- **Reproduction inapplicable.** No executable check, rerun claim or
  cached gate supports this mathematical comparison.
- **Source and verdict fidelity pass within scope.** The two quantitative
  statements exceed the registered type. No verifier quotation was
  supplied for audit. Standing and quotations remain for the grader.
  Verdict words are written in full.

## Premises

I read the challenge type and its local definitions against the excerpts,
using standard Mathlib meanings for finite sets, natural infimum, real
logarithm and filters. No native claim, ledger premise, external literature
theorem or batch ordering is needed. The challenge has a placeholder proof.
The solution, imported library implementations, build inputs and replay
evidence were outside the assignment and unread. I assume no proof status.
There was no computational work or independent code.

## Verdict and grading

**refutation-failed** for fidelity to the full disproof of Problem 624.
The registered proposition exactly negates the limit for the minimum and
thereby answers the problem in full if established. Fidelity extends only
to the qualitative conclusion of the result and Claim. Attributing either
explicit quantitative family to this declaration would overstate its type.
Neither family is refuted here. This review grants no proof acceptance,
manuscript endorsement or tier. A distinct grader must assess this report
and any separate evidence establishing the registered proposition.
