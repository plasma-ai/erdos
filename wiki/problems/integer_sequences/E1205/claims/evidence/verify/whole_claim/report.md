---
name: problems/integer_sequences/E1205/claims/evidence/verify/whole_claim/report
title: "Problem 1205, whole-claim review of the estimate for $F(x)$"
desc: |
  Review for Problem 1205. The first-order estimate uses the rounded upper
  bound and the completed concentration and repair argument.
created: 2026-12-22T00:38:08Z
updated: 2026-12-22T00:38:08Z
---

# Problem 1205, whole-claim review of the estimate for $F(x)$

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined `subject.md` on
22 December 2026 UTC. The text was frozen at 00:30 UTC that day. It contains
the Statement and Formulation in
`wiki/problems/integer_sequences/E1205/_index.md` and the Claim, account
of the source argument, Rounding, Concentration and Repair in
`wiki/problems/integer_sequences/E1205/claims/2026_04_08_bloom.md`.
The review covers both bounds and the first-order asymptotic for one class
per positive modulus through $x$, with positive targets through $x$.
The independent derivations and attacks are below. No code, data or other
mathematical inputs are needed.

I had a fresh, isolated context and no role in constructing or using the
proof. My allowed reading consisted of the two frozen subjects for Problems
1187 and 1205 and their verification rules. I read those unchanged texts.
The other subject supplies no premise here. I saw no private reasoning,
advocacy, prior reviews or excluded communications. I made no repository or
external searches.

## Restatement

For real $x\ge1$, let $N=\lfloor x\rfloor$. For each $1\le n\le N$ choose
one residue $a_n$ modulo $n$. Count, for each integer $1\le m\le N$, how
many of the chosen classes contain $m$. Then $F(x)$ is the maximum, over
these simultaneous choices, of the minimum count over those $m$.

There are absolute constants $C,D>0$ and $x_0$ such that for every
$x\ge x_0$, with natural logarithms,

$$
\log x-C\sqrt{\log x\log\log x}\le F(x)\le\log x+D.
$$

Thus $F(x)/\log x$ tends to $1$ as $x$ tends to infinity. This estimates
the leading term. The claim specifies no optimal error or second term.

## Checklist

- **Quantifiers and scope — sound.** One system works simultaneously for
  every target at each sufficiently large $x$. The lower bound is eventual.
  The repair covers all exceptional targets, including any above $x/2$.
- **Circularity — absent.** The first choices are unrestricted independent
  draws. The remaining choices use a count proved from those draws. No
  assumption on $F(x)$ or termination of an induction enters.
- **Model and convention changes — sound.** Taking floors gives exactly the
  two integer ranges. Averaging bounds the minimum from above. The lower
  bound constructs an admissible system in the original model, with one
  class for each modulus including $1$. There is no relaxation or change of
  model class.
- **Finite and statistical overreach — absent.** The draws for distinct
  moduli are independent for each fixed target. Different targets can be
  dependent. Their bad-event indicators are only summed in expectation.
  The example at $3$ refutes a universal inequality and supplies no
  asymptotic evidence.
- **Uniformity — sound.** The tail bound is identical for all $m$ at a
  given $N$. The harmonic estimates have absolute errors and all sums in
  the construction are finite. The large-$N$ conditions below are
  independent of the choices and of the targets.
- **Extremal conclusions — sound.** There are $\prod_{n=1}^N n$ choices
  and $N$ targets. Both extrema are attained in integer counts between
  $1$ and $N$. The ceiling sum bounds every choice. A single completed
  choice achieves the lower guarantee.
- **Consequences and composition — sound.** The number of spare moduli
  suffices even if every bad target needs a separate allocation. Dividing
  by $\log x$ gives errors bounded by constant multiples of
  $\sqrt{\log\log x/\log x}$ and $1/\log x$, both tending to zero.
  This also implies divergence.
- **Computation — inapplicable to software.** All counts and inequalities
  are analytic or exact hand calculations. No numerical routine, enclosure,
  iteration cap or test harness enters the proof.
- **Reproduction — inapplicable to software.** There are no commands,
  generated inputs, coverage assertions or cached outputs. The probability
  argument is a finite existence proof with no simulation.
- **Source and verdict fidelity — limited to the frozen text.** The stated
  estimate answers the supplied question to first order. The harmonic
  upper bound attributed to the source fails as checked below. The frozen
  proof explicitly replaces it. The original commentary, survey quotation
  and website status terminology were not checked at source. No independent
  verdict is quoted as evidence.

## Weakest steps

1. **Rounding the upper bound.** Write $N=qn+r$ with $0\le r<n$ for each
   $n$. Among the first $qn$ targets each class occurs $q$ times. The last
   $r$ add at most one occurrence, and none when $r=0$. Counting incidences
   by modulus gives at most $\sum_{n\le N}\lceil N/n\rceil$ in total.
   If every target has count at least $s$, this total is at least $Ns$.
   The rounding loss after division by $N$ is less than $1$, giving
   $F(x)\le H_N+1$.

2. **The tail exponent and its range.** Put $M=\lfloor N/2\rfloor$. Under
   uniform independent draws for $n\le M$, every fixed $m$ selects exactly
   one winning residue for each $n$, even for $m=N$. For the resulting
   count $X_m$ and $\mu=H_M$, the centered exponential moment satisfies

   $$
   \log\mathbb E e^{\lambda(\mu-X_m)}
   =\lambda\mu+\sum_{n=1}^M\log\left(1-\frac{1-e^{-\lambda}}{n}\right)
   \le\mu(\lambda-1+e^{-\lambda})\le\mu\lambda^2/2.
   $$

   Each logarithm has positive argument, including at $n=1$. The first
   inequality uses $\log(1-u)\le-u$. The last follows by integrating
   $1-e^{-v}\le v$ from $0$ to $\lambda>0$. If $X_m<\mu-t$, the
   exponential exceeds $e^{\lambda t}$. Dividing the expectation by this
   threshold bounds the probability by $e^{\mu\lambda^2/2-\lambda t}$.
   With $\lambda=t/\mu$ and $t=2\sqrt{\mu\log\log N}$ this becomes
   $e^{-2\log\log N}=1/(\log N)^2$ for large $N$.

3. **From a real threshold to an integer guarantee.** For $j\ge1$,
   integral comparison gives $\log(j+1)\le H_j\le1+\log j$.
   Since $N\le x<N+1$ and $M+1>N/2$, both $H_N$ and $H_M$ equal
   $\log x+O(1)$. In particular $t=O(\sqrt{\log x\log\log x})$.
   The integer $K=\lfloor(\log N)^2/2\rfloor$ is at least
   $(\log N)^2/2-1$, eventually greater than $1+\log N\ge\mu$.
   Once the repair below is made, an exception has count at least $K$
   and any other target retains count at least $\mu-t$. Equality at the
   threshold is sufficient. The minimum is therefore at least $\mu-t$,
   which gives the claimed lower bound after absorbing a bounded error.

## Strongest attack

I tried to force too many simultaneous deficits for the unused moduli.
For a given $n$, targets differing by a multiple of $n$ win together,
and targets in different classes cannot both win. A product estimate
over targets would be unjustified. A bound on the average coverage alone
would also allow targets with no coverage beyond modulus $1$.

Let $B$ count the targets strictly below $\mu-t$. Summing the individual
probabilities proves $\mathbb E B\le N/(\log N)^2$ even with this
dependence. The minimum of $B$ on the finite choice space cannot exceed
its mean. Freeze a choice attaining that minimum. Even charging each
exception the full $K$ moduli, regardless of its deficit, costs

$$
BK\le \frac{N}{(\log N)^2}\frac{(\log N)^2}{2}
=\frac N2\le N-M.
$$

In any ordering of the exceptions, number them $i=1,\ldots,B$ and assign
the $i$th the moduli $M+(i-1)K+1$ through $M+iK$. These ranges are
disjoint and end by $N$ for either parity of $N$. Choosing the residue
of the assigned target works even when the target exceeds the modulus.
Any extra hits on other targets only increase their counts. No first-stage
class is overwritten, and arbitrary choices fill all remaining slots.
Thus even the worst overlap of bad events cannot defeat existence.

I also checked whether the source's sharper upper bound could survive
integer rounding. At $N=3$, the classes in the subject hit respectively
$\{1,2,3\}$, $\{1,3\}$ and $\{2\}$. All three counts are $2$. The ceiling
sum is $3+2+1=6$, so in fact $F(3)=2>11/6$. This disproves the unrounded
inequality reported in the subject. The corrected bound survives.

## Premises

The positive ranges, unrestricted choice of one class per modulus and
natural logarithms are the conventions used. The finite averaging and
exponential inequalities above supply the probability estimate directly.
No local claim, ledger row, external theorem or conditional hypothesis is
consumed. There is no standing or batch ordering dependency. The references
to Problem 689, the commentary and the survey are contextual and were unread
at source. No claim about prime moduli is used.

## Verdict and grading

**refutation-failed** for the full corrected written estimate and its
first-order consequence. The verdict does not validate the unrounded source
inequality or authenticate external wording. Grading is reserved for a
separate reviewer.
