---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_996/report
title: "Problem 996 formal statement review"
desc: Independent statement review for Problem 996. The negative answer covers only part of the stronger Claim.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 996 formal statement review

***

## Subject and independence

An independent statement reviewer (GPT-6) examined the 2026-12-21 UTC
freeze on 2026-12-21 at 22:08 UTC. The question is whether the type of
`Erdos996.erdos_996` in PALOMAR-2026-12-09-000008-v1 gives the result
Statement, the mathematical Claim and a full negative answer to the problem.
I use symmetric Fourier sums, eventual Hadamard gaps and an absolute
exponent. The derivations below are the independent evidence. No calculation
by program was needed.

I read the assigned extracts of the following texts and the supplied review
contract in `docs/verification.md`.

- `wiki/problems/analysis/E0996/_index.md`, Statement
- `wiki/problems/analysis/E0996/claims/2026_12_01_leung.md`, Claim
- Under `library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/`,
  `erdos_996.md`, Statement, and the supplied challenge identified by
  `evidence/assets/erdos_996_formalization.tar.gz member erdos-996/Challenge.lean`.
  The external module is `erdos-996/Challenge.lean`. I read its definitions
  `IsLacunary`, `Erdos996.fourierPartial` and the theorem type.

This was a fresh, isolated assignment. I had no role in constructing or
using the result. I read only the supplied assignment with its extracts,
contract and unchanged challenge. I received no excluded material and made
no outside searches. I disregarded comments and references as evidence.
I took the mapping to frozen sources as supplied. No statement input appears
missing. The external `erdos-996/Solution.lean` was identified only by
locator. I did not read it, the imported modules, a manuscript, standing
records, proof checks or other reviews.

## Restatement

Write T for the additive circle of period one and μ for Haar probability.
For every real C > 0 there exist a complex L²(μ) class f and a sequence
n from the nonnegative integers to themselves with the following properties.

1. Some real c > 1 and natural K satisfy c n(j) < n(j+1) for every j ≥ K.
2. With i the imaginary unit and r an integer, the partial sum is
   Sₘf(x) = Σ_{r=-m}^m exp(2πirx) ∫ f(t) exp(-2πirt) dμ(t).
   Some finite B > 0 and M give
   ‖f − Sₘf‖₂ ≤ B / (log log log m)^C for every natural m ≥ M.
3. On a set of positive μ-measure, the complex numbers
   A_N(x) = (Σ_{0 ≤ j < N} f(n(j)x)) / N
   fail to converge to ∫ f dμ as N tends to infinity.

Indeed the outer negation excludes the existence of a positive real C
satisfying the two nested universal quantifiers and implications. At each
positive C a failure therefore supplies both hypotheses and the negation
of almost-everywhere convergence. Conversely such a failure for every C
rules out any proposed C. This is exactly the result Statement. In
particular the failure set may depend on the pair. Failure to tend to the
mean does not by its logical form specify what other limits exist.

## Weakest steps

### Fourier cutoff and norm

The parameter T of the helper specializes to 1 from the type of f.
The integer interval starts at the negative of the integer cast of m,
so negative frequencies survive even for a natural cutoff. Both endpoints
occur, with just the constant term at zero. Complex scalar multiplication
multiplies the Fourier coefficient by the character. The coefficient uses
the opposite character. Reversing both sign conventions would give the
same sum by r ↦ −r.

The pointwise subtraction uses a representative of f. On probability space
Cauchy-Schwarz gives ‖f‖₁ ≤ ‖f‖₂. Each coefficient is finite since the
character has modulus one. The finite sum is bounded and the difference
is in L². Thus the extended norm is finite and its real conversion cannot
erase an infinite error. The integral in the conclusion is finite too.
Big O at the natural top filter bounds the real norm eventually by a
constant times the absolute value of the reciprocal real power. Beyond
exp(exp(1)) the triple logarithm is positive. Neither totalized logarithms
nor division at early indices affect the bound. The bound and threshold
can depend on f and C. Even a prescribed positive multiplier could be met
by scaling a witness down by a positive factor, preserving failure.

### Circle, representatives and scalar field

Lebesgue measure on [0,1) pushed to the circle is translation invariant
(split a translated interval at the wrap) and has mass one. It therefore
gives μ. The default volume used by the unqualified almost-everywhere
binder on the unit circle has this same normalization. Taking fractional
parts and choosing the representative in [0,1) are inverse identifications
up to the discarded endpoint. They preserve the integrals, norms and
characters above. Natural repeated addition gives precisely the class of
n(j)α. For real α the exceptional set repeats by integer translations,
so nullity on a period is equivalent to nullity on the line.

For each positive integer q the inverse image in [0,1) of a measurable
set E under multiplication modulo one is the disjoint union of
(E+a)/q for a = 0,...,q−1. Its measure is |E|. This also works for
negative q by reflection. Hence changing representatives alters none of
the countably many nonzero samples outside a single null set. For the
eventually positive sequences below, zero contributes only finitely many
fixed values. The failure set is measurable up to completion by the
countable limit criterion using tolerances 1/h for positive integers h.
Consequently negating almost-everywhere success means positive measure
of failure.

If the problem requires real functions, conjugation sends the coefficient
at r to the conjugate coefficient at −r. Symmetry therefore makes Sₘ
commute with taking real and imaginary parts. Each component satisfies
the same tail bound by pointwise domination. If both component averages
converged to their respective means almost everywhere, their intersection
would prove complex convergence almost everywhere. At least one component
therefore witnesses failure. Real examples also embed directly. Subtracting
the mean preserves the tail because the constant mode is included, and
shifts every positive-length average by that mean. This gives mean-zero
witnesses separately for each exponent.

### Sequence and limit

Starting one step after K all terms are positive and strictly increasing.
The tail has ratio greater than c. Conversely a positive tail with ratios
at least λ > 1 satisfies the strict inequality with c = (1+λ)/2.
If a gap is required from the first term, use the tail itself. An increasing
integer sequence becomes positive after finitely many steps, so this also
takes an integer problem example back to the natural domain.

For a prefix of length L with sample sum P(x), write D_N for the average
on the remaining tail. Then for every N > 0,
A_{N+L} = P/(N+L) + (N/(N+L)) D_N.
The first term tends to zero and the multiplier tends to one with inverse
also tending to one. Solving in either direction proves equivalence of
convergence to the specified mean at each x. This handles reindexing from
one to zero. The formal sum has N terms, the divisor is cast into the
complex numbers and N = 0 is irrelevant at infinity. No bound on the
moving last sample is needed.

## Strongest attack

I tried to manufacture a formal counterexample caused entirely by evaluating
an L² class at zero. Start with any number L of zeros followed by
1, 2, 4, 8, ... . This satisfies the formal gap with c = 3/2 on its tail.
Changing a representative at zero by b changes the average for N > L by
Lb/N outside the countable union of the inverse images of zero under the
positive multipliers. This effect vanishes. Infinitely many zeros would
defeat the argument but contradict the eventual strict inequality. The
prefix identity handles arbitrary disorder before the gap starts.

A separate attack on the stronger Claim succeeds as a scope objection.
An increasing sequence of powers of two has ratios at least two. A single
mean-zero pair as described there, failing almost everywhere, would provide
all the required witnesses. The reverse inference would exchange
“for every C there exists a pair” with “there exists a pair for every C”.
Even nested nonempty witness sets need not intersect, as shown by the
sets of integers larger than C. Also, 3, 9, 27, ... meets the gap and has
no power of two, and a positive-measure failure set could by measure alone
be just half a period. These tests distinguish the conditions. They do
not purport to construct Fourier counterexamples or disprove the stronger
claim. No common pair, special sequence or full-measure failure follows
by unpacking the type.

## Checklist verdicts

- Quantifiers and scope pass. The exponent is absolute, the gap is eventual
  and the asserted failure is on positive measure. There is no upgrade
  from almost all to all or loss of exceptional sets in a density argument.
- Circularity passes for the equivalence. Both directions use the explicit
  transfers above. There is no induction or termination assumption.
- Model and convention changes pass. The transfer preserves the actual
  pointwise averages. No relaxed limit or classification by syntactic
  analogy is used. There is no axiom extension to classify.
- Finite and statistical overreach is absent. No finite test, independence
  of samples or probabilistic heuristic supports the conclusion.
- Uniformity passes for the result only. No finite list of exponents is
  extrapolated. The gap, thresholds and constants are local to the
  relevant hypotheses. The only Fourier sums used are finite.
- Extremal conclusions are inapplicable. No sharp value or attainment is
  asserted.
- Consequences and composition pass for the negative answer. The needed
  finiteness, positivity and null-set hypotheses are established above.
  There is no inventory assumption. The extra Claim clauses exceed this
  warrant. Proof validity remains a separate premise.
- Computation and reproduction are inapplicable. There are no numerical
  brackets, harness legs, cached gates, rerun claims or computed evidence.
- Source and verdict fidelity pass for the supplied statements within
  the scope given below. There are no verifier quotations to validate in
  the extracts. Standing and grading are reserved for separate review.
  The verdict is spelled out in full.

## Premises

There are no consumed local claims, ledger rows, literature proofs or batch
dependencies. I use the standard meanings of the imported Mathlib Fourier,
measure, asymptotic, logarithm and power operations as specified above.
This is a reading of the challenge type. The imported implementations and
elaboration were not independently checked. The challenge has a placeholder
proof. No proof, comparator result, kernel replay or match to the solution
is certified here.

## Verdict and grading

**refutation-failed** for fidelity to the result Statement and for the full
negative answer to Problem 996 under the stated conventions. The formal
result alone would settle the problem. Its scope covers only part of the
stronger Claim, even after centering. A distinct grader must assess this
review and any separate evidence for the external proof. I assign no tier
and make no finding on the proof or manuscript.
