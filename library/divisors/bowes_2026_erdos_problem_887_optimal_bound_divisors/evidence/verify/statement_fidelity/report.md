---
name: divisors/bowes_2026_erdos_problem_887_optimal_bound_divisors/evidence/verify/statement_fidelity/report
title: "Problem 887 — statement fidelity"
desc: |
  Review for Problem 887. The least-bound conclusion suffices for the
  question. The targets omit the full claim about nonsquare examples.
created: 2026-12-22T03:00:33Z
updated: 2026-12-22T03:00:33Z
---

# Problem 887 — statement fidelity

***

## Subject and independence

**Subject.** Registry PALOMAR-2026-12-18-000167-v1, archive member
`Challenge.lean`, namespace `Erdos887`, lines 11–25. The subjects are
`sharp`, `erdos_887.parts.i` and `erdos_887.parts.ii`, including the
definition `erdos_887.parts.i.answer`. I compared all three with the
supplied Problem 887 Statement and Claim and the Statement of `theorem_1`.
The subject was frozen 2026-12-22 02:23 UTC and examined 2026-12-22
02:24–02:27 UTC. The issue is the count in an open interval, with one
bound for all positive real parameters and a threshold for each parameter.

**Reviewer.** Independent mathematical statement reviewer (GPT-6). I had a
fresh context, no role in constructing the subject and no prior judgment
of it. The allowed and actual reading comprised the supplied `subject.md`,
`Challenge.lean` and `verification.md` and the corresponding three inputs
for Problems 373 and 881 in the joint assignment. Those other problems
supply no premises here. I used the frozen inputs unchanged and received
no outside argument or prior review. There was no outside search or
communication. The independent check is given below and uses no computation.

## Restatement

For positive integers $n$ and real $C>0$, write $D_C(n)$ for the number
of distinct positive divisors strictly between $\sqrt n$ and
$\sqrt n+Cn^{1/4}$. For a natural $K$ put

$$
P(K)\iff
  \forall C\in\mathbb R_{>0}\ \exists N\in\mathbb N\
  \forall n\in\mathbb N,\quad n\ge\max(1,N)\ \Longrightarrow\ D_C(n)\le K.
$$

- **`Erdos887.sharp`** says $P(5)$ and, for every natural $K$ satisfying
  $P(K)$, $5\le K$. This is the least universal eventual bound in the
  Claim and result.
- **`Erdos887.erdos_887.parts.i`** says $P(5)$. Its answer unfolds to the
  natural number five. This gives the upper bound in both texts.
- **`Erdos887.erdos_887.parts.ii`** says $\exists K\in\mathbb N,\ P(K)$.
  This answers the problem's existence question affirmatively. It does
  not specify a value.

The Claim and `theorem_1` also require that for **every** real
$C>2\sqrt3$ and every cutoff $M$ there exists a positive **nonsquare**
$n\ge M$ with $D_C(n)=5$.

## Weakest steps

1. **Endpoints and divisor domain.** The natural floor and ceiling bound
   an open finite interval of naturals. Its filtered elements are the
   natural $d$ dividing $n$. Real square root and a real exponent $1/4$
   apply to the real value of $n$. In particular the division in the
   exponent cannot truncate to zero. For $x=\sqrt n$ and
   $y=x+Cn^{1/4}$, both nonnegative, an integer $d$ satisfies
   $\lfloor x\rfloor<d$ exactly when $x<d$, and $d<\lceil y\rceil$
   exactly when $d<y$. Indeed the least integer above $x$ strictly is
   $\lfloor x\rfloor+1$, and the greatest strictly below $y$ is
   $\lceil y\rceil-1$. Thus neither integral endpoint enters the count.
   The lower test excludes zero. The finite set counts each divisor once.
   For $n=16,\ C=2$, both endpoints 4 and 8 divide 16 and both are
   excluded. At $C=9/4$ the upper endpoint is $8.5$ and 8 enters.
   For $n=6,\ C=1$ the nonintegral lower endpoint allows 3, a divisor.
2. **Order of choices.** Eventuality at the upper end of the naturals
   means a whole tail. Increasing the threshold to at least one removes
   the sole extra input $n=0$. The threshold follows the choice of $C$.
   The bound in part ii precedes it, and the other targets use a fixed
   five. Hence the assertion is uniform in the bound alone. If absolute
   constants can be real, any admissible one is nonnegative because the
   counts are nonnegative on a nonempty tail. Taking its floor preserves
   the bound on integer counts. Conversely a natural bound is a real
   bound. This also preserves leastness at five.
3. **Sharpness in divisor counts.** Leastness includes membership, so
   `sharp` gives part i, which gives part ii. It excludes $P(4)$.
   Negating $P(4)$ yields one fixed $C_0>0$ such that for every cutoff
   there is a later $n$ with at least five divisors. Increasing the cutoff
   past the threshold for $P(5)$ at $C_0$ gives exactly five. Conversely,
   the written upper bound and the written equality clause even at just
   $C=4>2\sqrt3$ exclude every smaller universal bound. Thus the
   leastness consequence follows from the supplied result.

## Strongest attack

I tried to recover the written equality clause from all three targets.
The preceding negation gives existence of $C_0$, with no bound on its
size. Monotonicity in $C$ and the upper bound propagate arbitrarily late
equality to each $C\ge C_0$, but supply no control below $C_0$. Nor do
they exclude attainment solely on squares.

For a direct test of that inference, consider an auxiliary integer count
that is zero on nonsquares and, on squares, counts the integers
$j\in\{1,2,3,4,5\}$ with $j<C$. This count increases weakly with $C$,
satisfies all three bound assertions and has least uniform bound five
by taking $C=6$ on arbitrarily large squares. Yet $C=7/2>2\sqrt3$ never
gives five, and no nonsquare ever gives five at any $C$. This example
separates the quantifiers even with monotonicity. It is **not** a
counterexample about divisors. A further arithmetic argument or target
would be needed to certify the omitted clause. None of the three types
contains the constant $2\sqrt3$ or a nonsquare condition.

## Checklist

- **Quantifiers and scope.** Exact for the eventual inequalities and the
  problem. The additional equality clause has the two gaps above. No
  density qualifier or exceptional set was silently removed.
- **Circularity and termination.** Clear. The implications compare
  propositions directly, with no induction or search for a last exception.
- **Model and conventions.** Exact for the divisor count by step 1. The
  auxiliary count only tests an inference about bounds. It supplies no
  assertion about the actual divisors.
- **Finite and statistical overreach.** Absent. The endpoint cases test
  strictness. The general identities hold for all nonnegative endpoints.
  No averages, samples or density estimates are used.
- **Uniformity.** Exact for $K$. No common $N$ is required. The single
  parameter obtained by negating $P(4)$ cannot be generalized to every
  $C>2\sqrt3$ by the stated quantifiers.
- **Extremal conclusions.** `sharp` expresses both existence at five and
  exclusion below five. Part i alone supplies the former. Part ii supplies
  existence alone. Individual sharpness at each $C$ is a separate issue.
- **Consequences and composition.** Complete for the existence question
  and the least-bound consequence. No composition of the displayed bound
  implications provides the claimed nonsquare family.
- **Computation.** Inapplicable. Exact endpoint arithmetic needs no
  enclosure routine, iteration cap, test harness or failure exit.
- **Reproduction.** Inapplicable. No rerun claim, cached output or gate
  is used.
- **Source and verdict fidelity.** The supplied result, claim and problem
  were compared separately. No external judgment or quotation is relied on.

## Premises and limits

I used the ordinary meanings of natural divisibility, natural floor and
ceiling, real powers and roots, finite sets, eventuality and least element
in the notation of `Mathlib.NumberTheory.Divisors` and
`Mathlib.Analysis.SpecialFunctions.Pow.Real`. These definitions do not
depend on any divisor estimate. Classical negation was used in step 3.
No local theorem premise, external result, standing dependency or batch
acceptance order is needed. I examined the source statements only. The
imported libraries, elaborated declarations, build inputs, proofs and
replay were outside the read set.

## Verdict

**refutation-failed** for `Erdos887.sharp` as the least-bound assertion,
`Erdos887.erdos_887.parts.i` as the upper bound and
`Erdos887.erdos_887.parts.ii` as the existence assertion. Each suffices
for the full question in Problem 887.

**refuted-as-stated** for an identification of the three target statements
with the entire Claim or `theorem_1`. The targets cover the upper bound
and universal sharpness. Equality for arbitrarily large nonsquares at
each $C>2\sqrt3$ remains outside their stated scope. This verdict is about
coverage and does not refute the omitted mathematical assertion.
