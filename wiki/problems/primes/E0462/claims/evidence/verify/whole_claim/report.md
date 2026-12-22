---
name: problems/primes/E0462/claims/evidence/verify/whole_claim/report
title: "Problem 462 · Independent review of the window bound"
desc: |
  Review for Problem 462. The prime interval under RH suffices for the printed
  sum, which includes primes. No composite-only conclusion follows.
created: 2026-12-22T00:38:08Z
updated: 2026-12-22T00:38:08Z
---

# Problem 462 · Independent review of the window bound

***

## Subject and independence

I reviewed the whole deduction as an independent mathematical reviewer
(GPT-6) on 22 December 2026 UTC. The subject was frozen at 00:30 UTC that
day. The target is the printed second sum, with primes included, under the
Riemann hypothesis (RH), with $C=1$ and lower bound $1$. The reasoning is
below. No computation is needed.

The frozen extraction `subject.md` supplies these sections.

- Statement and Formulation in `wiki/problems/primes/E0462/_index.md`.
- Claim and Argument in
  `wiki/problems/primes/E0462/claims/1920_01_01_cramer.md`.
- Theorem 5, Statement and source attribution, in `theorem_5.md` under
  `library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/`.

I took no part in writing or developing either deduction under review.
I had no prior work based on either claim. In a fresh, isolated assignment
I read only the permitted frozen subjects
for Problems 462 and 985, the full verification contract and
the supplied code for 985. I worked from those fixed copies throughout and
left them unchanged. No other proof, private advocacy, prior verdict,
search result or outside communication informed the review. I did not open
the linked sources. The two deductions are independent.

## Restatement

Assume RH and the quoted prime distribution result specified below. For
some real $X$, for every real $x\ge X$, let $I_x$ be the closed interval
$[x,x+\sqrt{x}(\log x)^2]$, using natural logarithms. Then

$$
\sum_{n\in I_x\cap\mathbb Z}\frac{p(n)}{n}\ge 1,
$$

where $p(n)$ is the least prime divisor of $n$. We can take $X=4$ using
the stated explicit theorem. The preceding asymptotic for nonprimes is
outside the target.

## Checklist

- **Quantifiers and scope.** Satisfied. The theorem covers every real
  start from $4$ onward, including a prime start. Both endpoints count.
  No exceptional set, density qualification or limit extremum intervenes.
  The convention at $1$ is immaterial.
- **Circularity.** None. The external prime interval theorem supplies an
  integer with a specified property independently of the sum. No induction
  or termination argument is used.
- **Model and convention changes.** Satisfied for the printed sum. An
  actual prime is a summation index. Removing primes changes the conclusion
  available from that witness. There is no abstract model transfer.
- **Finite and statistical overreach.** Absent. No sample, probabilistic
  argument, averaged estimate or inference from the global asymptotic is
  used.
- **Uniformity.** Satisfied. The width coefficient and the lower bound are
  both $1$, independent of $x$. The implicit gap estimate requires only
  one fixed constant. There is no exchange of sums and limits.
- **Extremal conclusions.** The witness contributes exactly $1$ in the
  stated units. Neither optimal width nor sharpness of the lower bound
  is claimed.
- **Consequences and composition.** Satisfied under RH. The interval
  inclusion and the weight calculation below give the uniform bound and
  hence $\gg 1$. Adding prime terms preserves a composite lower bound.
  The reverse deduction lacks a witness.
- **Computation.** Inapplicable. All comparisons are analytic. There is
  no numerical enclosure, iteration cap, test harness or failure exit.
- **Reproduction.** Inapplicable to software. No executable claim, cache
  or run record enters the argument. The derivations below give both
  routes from the stated inputs.
- **Source and verdict fidelity.** The explicit route matches the theorem
  excerpt, including RH, the interval and its domain. The original papers
  were outside the read set. No earlier verifier ruling is used or quoted.
  The verdict below is written in full.

## Weakest steps

1. **From a prime gap to a real start.** Write $p_k$ for the $k$th prime.
   Given a fixed $K>0$ with
   $p_{k+1}-p_k\le K\sqrt{p_k}\log p_k$ for all $k\ge k_0$, choose
   $x\ge\max(p_{k_0},e^K)$ and $p_k\le x<p_{k+1}$. Then

   $$
   0<p_{k+1}-x\le K\sqrt{p_k}\log p_k
     \le K\sqrt{x}\log x\le\sqrt{x}(\log x)^2.
   $$

   The two positive factors increase with $x$. This route gives the
   required eventual bound without an explicit value for $K$.

2. **Independent direct inclusion.** For $x\ge4$,
   $\log x\ge\log4=2\int_1^2 dt/t>1>22/25$. Thus the interval from
   Theorem 5 lies inside $I_x$, with the same left endpoint. This gives
   the bound even without using the historical gap estimate.

3. **From membership to mass.** Either route produces a prime $q\in I_x$.
   Its only prime divisor is $q$, so the summand is $q/q=1$. Each other
   index is an integer greater than $1$ and has positive weight. No
   estimate on the number of other indices is necessary.

## Strongest attack

I tried to break the passage from a closed prime interval to a consecutive
gap. At $x=p_k$ the theorem can return $p_k$ itself, which gives no upper
bound for $p_{k+1}$ by direct substitution. For $p_k>3$, apply it instead
at $p_k+h$ for every $h>0$. Any prime returned is at least $p_{k+1}$, so

$$
p_{k+1}\le p_k+h+\frac{22}{25}\sqrt{p_k+h}\log(p_k+h).
$$

Continuity as $h$ decreases to zero gives the quoted gap consequence. This
uses the real domain explicitly. For the sum even a prime at the left
endpoint already suffices.

I also tested carrying the first sum's exclusion into the second. At
$x=4$ one has $1<\log4<7/5$ (the cubic Taylor sum for $e^{7/10}$ exceeds
$2$). Thus the right endpoint lies strictly between $6$ and $8$. The
composites contribute only $2/4+2/6=5/6$. This breaks the stronger claim
of a composite bound of $1$ from $4$ onward. It says nothing against an
eventual lower bound. The prime argument alone leaves the composite
question open.

## Premises

No native claim is used as a theorem. There is no ledger row, pending
dependency or acceptance order to apply. RH is assumed throughout the
claim and supplies the hypothesis of either external route.

- Carneiro, Milinovich and Soundararajan, *Fourier optimization and prime
  gaps*, arXiv:1708.04122v2 (2018), §1.2, Theorem 5, published in
  *Comment. Math. Helv.* 94 (2019), 533–568. The supplied statement
  under RH gives a prime in
  $[x,x+(22/25)\sqrt{x}\log x]$ for each real $x\ge4$. I checked the
  application against the entire quoted statement and derived the gap
  consequence separately. The source paper and its proof in §6 were
  unread. The quotation is an explicit external input.
- Cramér, *Some theorems concerning prime numbers*, *Arkiv för Matematik,
  Astronomi och Fysik* 15 (1920), no. 5. The argument identifies the
  RH estimate $p_{k+1}-p_k\ll\sqrt{p_k}\log p_k$ by its restatement
  in the 1936 paper, formula (3). I checked the implication from the
  estimate as supplied. Both originals were unread. Theorem 5 suffices
  independently of this attribution.

I did not assess the historical wording, the linked formalization or the
global asymptotic. The printed domain is fixed by the assignment.

## Verdict and grading

**refutation-failed** for the deduction under RH from the specified
external inputs. The explicit route yields $C=1$ and a sum at least $1$
for every real $x\ge4$. This gives no unconditional conclusion or
eventual composite-only lower bound. A separate grader assesses the report.
