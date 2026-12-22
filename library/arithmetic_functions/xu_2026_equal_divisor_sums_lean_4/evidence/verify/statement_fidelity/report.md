---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/report
title: "Problem 824 — statement fidelity"
desc: |
  Review of statement fidelity for Problem 824.
created: 2026-12-22T04:43:54Z
updated: 2026-12-22T04:43:54Z
---

# Problem 824 — statement fidelity

***

## Subject and independence

I reviewed the entire affirmative target as an independent mathematical
reviewer (GPT-6) in a fresh context. I had no role in constructing the
statement or proof. I examined the extraction on 2026-12-22 at 04:00 UTC.
It was frozen on 2026-12-22 at 03:54:18 UTC. The subjects are

- `wiki/problems/arithmetic_functions/E0824/_index.md`, lines 27–38
  (Statement and Formulation), and `claims/2026_10_14_xu.md` under that
  problem, lines 35–45 (Claim).
- `evidence/assets/erdos_824_formalization.tar.gz` on the source card
  (the claim identifies `equal-divisor-sums-lean4` tag `v1.0.0`),
  specifically `Challenge.lean` lines 1–22 and `comparator.json` lines 1–16.
  The configuration selects `Erdos824.erdos_824` and `Erdos824.h` in
  `Challenge` for comparison with module `Erdos824`. The supplied locator for
  the solution theorem is `Erdos824/Theorem.lean` lines 17–18.

I read only the permitted frozen files, namely the two comparison files,
`subject.md` (including both extracts), `verification.md` (the supplied
`docs/verification.md`), `LICENSE` and `NOTICE`. The inputs stayed unchanged.
I received no other mathematical context, prior assessments or excluded
communications and made no external searches. The reasoning below is
analytic and uses no independent program.

## Restatement

For each real $\varepsilon>0$ there is a natural $N$ such that for every
natural $n\ge N$ the number of integer pairs $1\le a<b<n$ with greatest
common divisor one and equal sums of all positive divisors strictly exceeds
$n^{2-\varepsilon}$. The question is whether this says everything in the
problem, including for real cutoffs and under its stated asymptotic convention.

## Weakest steps

1. **What gets counted.** In `Challenge.lean` lines 11–16, each factor
   `Finset.Ico 1 x` contains exactly the positive naturals strictly below $x$.
   Their product supplies each ordered pair once. The filter retains only the
   increasing orientation and excludes even $(1,1)$. Here `a.Coprime b`
   means $\gcd(a,b)=1$. The remaining conjunct compares the two values of
   `ArithmeticFunction.sigma 1`. For $m>0$ it sums $d^1$ over positive
   $d\mid m$, including $1$ and $m$. No choice at zero can matter. The
   Claim resolves “number of integers” in the Statement as a count of
   pairs. Projecting onto one endpoint would give at most $x$ choices,
   incompatible with the proposed bound even for $\varepsilon=1/2$.
   The cardinality here retains every pair, even with a shared endpoint
   or sum. For instance, $14,15,23$ are pairwise coprime with
   sums $3\cdot8=4\cdot6=1+23=24$, so they contribute three pairs at $24$.
   The numbers $30,46$ have equal sums $3\cdot4\cdot6=3\cdot24=72$ but
   share the factor two and contribute no pair together.
2. **Which bound is asserted.** Lines 18–19 place the positive real
   $\varepsilon$ outside eventuality at `Filter.atTop` on the naturals.
   This is exactly the threshold quantification above. Both the base and
   the count are cast to reals, and subtraction in $2-\varepsilon$ is real.
   Negative exponents are allowed. The comparison is strict in the required
   direction. We may increase $N$ to at least two. No further hypothesis or
   answer parameter occurs. The comment on line 8 does not replace the
   inequality with the proposition `True`.
3. **Exponent convention.** For real $t>1$ there are $\lceil t\rceil-1<t$
   possible entries, so $h(t)<t^2$. Given the eventual bounds, $h(t)>0$
   eventually and $0<2-\log h(t)/\log t<\varepsilon$ eventually for each
   $\varepsilon>0$. Thus the logarithmic growth exponent tends to two.
   Even if one requires a single vanishing loss making the inequality
   strict, add $1/\log t$ to this gap on that tail. Conversely any such
   loss is eventually below each fixed $\varepsilon>0$. Requiring the bound
   for every vanishing loss would include zero and contradict the upper
   bound. The Formulation explicitly quantifies over fixed positive losses.

## Strongest attack

Rounding the cutoff up can reverse the comparison of powers. Indeed, for
$\varepsilon>2$ and nonintegral $t>1$, $\lceil t\rceil^{2-\varepsilon}$
is smaller than $t^{2-\varepsilon}$. The family of Lean bounds resolves
this. Fix $\varepsilon>0$, take $\delta=\min(\varepsilon,1)$ and choose
$t\ge\max(2,N(\delta))$. An integer $b$ satisfies $b<t$ exactly when
$b<\lceil t\rceil$, including at integral $t$. Hence

$$
h(t)=h(\lceil t\rceil)>\lceil t\rceil^{2-\delta}
\ge t^{2-\delta}\ge t^{2-\varepsilon}.
$$

The first weak comparison uses $2-\delta>0$, the second $t>1$. The real
form restricts back to naturals by rounding its threshold up. Thus neither
the strict endpoint nor any exponent in the question is lost.

## Checklist

- **Quantifiers and scope.** Every sufficiently large input is covered for
  each positive real loss. There is no exceptional subsequence.
- **Circularity.** Neither the finite count nor the equivalence arguments
  require the truth of the conjecture. No induction is used.
- **Model and conventions.** Positive integer pairs correspond bijectively
  to the filtered natural pairs. The cutoff transfer is exact.
- **Finite and statistical overreach.** The examples distinguish predicates
  only. The general identification follows by membership, with no sampling.
- **Uniformity.** The threshold may depend on the loss. A common threshold
  for all losses would force $h(n)\ge n^2$ by taking the loss to zero at
  fixed large $n$.
- **Extremal conclusions.** The exponent comparison is in logarithmic units.
  No attainment of a quadratic lower bound is asserted.
- **Consequences and composition.** The elementary upper bound, exponent
  interpretation and both cutoff directions are justified above.
- **Computation.** No numerical procedure, enclosure or test harness applies.
- **Reproduction.** No run or cache result is used to establish fidelity.
- **Source and verdict fidelity.** The selected declaration agrees with
  both supplied mathematical extracts. No outside attribution or verifier
  ruling is relied upon.

## Premises and limits

I use the standard meanings of the Mathlib interfaces imported on line 1,
as detailed above. No local claim or external proof is a premise. The
extraction identifies Lean `v4.34.1` and project files `lean-toolchain`,
`lake-manifest.json` and `lakefile.lean`. I did not inspect those files,
library implementations or the solution module. The comparison configuration
identifies the target. Its axiom list and the challenge placeholder on
line 20 supply no proof evidence. I made no build, replay or proof check.

## Verdict

**Full statement fidelity.** The selected challenge expresses the complete
affirmative answer to Problem 824 under the supplied Formulation. I found
no discrepancy in the definition, hypotheses, quantifiers or conclusion.
This finding concerns the mathematical target alone.
