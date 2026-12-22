---
name: problems/primes/E1201/claims/evidence/verify/whole_claim/report
title: "Problem 1201 — Large prime divisors in blocks of consecutive integers"
desc: |
  Review for Problem 1201. The conclusion concerns lower density. The
  deduction uses the stated uniform short-interval theorem and Mertens’
  theorem.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 1201 — Large prime divisors in blocks of consecutive integers

***

## Subject and independence

An independent mathematical reviewer (GPT-6) examined the complete written
argument for the modified question, with inclusive products and sums and
upper and lower asymptotic densities. The supplied Problem 1201
`subject.md` was frozen on 2026-12-22 at 00:54:37 UTC and examined on
2026-12-22 at 00:55:19 UTC. The modified question occupies lines 5–14,
the claim and scope lines 16–26, the premises lines 28–56 and the proof
lines 58–85. All independent reasoning is below. There is no code or
other mathematical input file.

The reviewer worked in a fresh context, had no part in constructing either
proof and had not used either result in prior work on this assignment.
The entire allowed and actual reading consisted of `subject.md` and
`verification.md` in each of the two supplied collections, 956 and 1201w.
These are extraction labels and filenames. No repository path for the
reviewed text or separate source edition was supplied. Only the unchanged
1201w extraction contributes mathematics here. There was no exposure to
author deliberations, prior judgments, other reviews, outside searches or
substantive communications about the proof.

## Restatement

Write $P^+(m)$ for the largest prime factor of a positive integer $m>1$
and put $P^+(1)=1$. For every real $\epsilon>0$ and every positive integer
$L$, define
$$
B_L(\epsilon)=\left\{n\ge1:
 P^+\left(\prod_{j=0}^{L-1}(n+j)\right)\le n^{1-\epsilon}\right\},
 \qquad n\text{ integral}.
$$
For each fixed $\epsilon>0$ the claim is
$$
\lim_{L\to\infty}\limsup_{N\to\infty}
\frac{|B_L(\epsilon)\cap[1,N]|}{N}=0.
$$
In particular, for every $\epsilon,\eta>0$ there is a single integer
$k\ge1$, independent of $N$, for which the lower asymptotic density of
starts $n$ with $P^+(n(n+1)\cdots(n+k))>n^{1-\epsilon}$ is at least
$1-\eta$. The claim gives neither a natural density for each fixed $k$
nor a bound for every start.

## Weakest steps

### 1. A fixed deficit in the long average

Take $0<e\le\epsilon$ with $e<1/2$. For $n\ge1$ we have
$n^{1-\epsilon}\le n^{1-e}$, hence $B_L(\epsilon)\subseteq B_L(e)$.
This also covers $\epsilon\ge1$ and the endpoint $n=1$. Set
$$
\beta=1-e/2,\qquad b=(1+\beta)/2,\qquad d=\log(b/\beta).
$$
Then $3/4<\beta<b<1$, $2\beta>1$, and $0<d<\log(7/6)<1$.

For $X\ge2$ define $f_X(m)$ on **all** positive integers by the condition
that no prime greater than $X^\beta$ divides $m$, taking values one for
true and zero for false. The prime support of a product is the union of
the two prime supports, so $f_X$ is completely multiplicative and real
with $f_X(1)=1$.

For each prime $X^\beta<p\le X^b$ the number of multiples in $[X,2X]$ is
$$
\lfloor 2X/p\rfloor-\lceil X/p\rceil+1=X/p+O(1)
$$
with an absolute error bound, even for nonintegral $X$. A shared multiple
for two distinct primes in this range would be greater than
$X^{2\beta}>2X$ for all sufficiently large $X$. Thus the sum counts
distinct zeros of $f_X$. There are at most $X^b$ summands. Dividing the
count by $X$ gives
$$
\sum_{X^\beta<p\le X^b}\frac1p+O(X^{b-1})
 =\log(b\log X)-\log(\beta\log X)+o(1)=d+o(1).
$$
Here the additive constant in the two Mertens estimates cancels, and
$b-1=-e/4<0$. Primes above $X^b$ can only contribute more zeros.
The inclusive interval has $X+O(1)$ integers. Hence the long mean with
divisor $X$ is at most $1-d+o(1)$. This upper bound allows its endpoint
error.

### 2. From a bad product to an exceptional start

Fix $\delta=d/4$. Every sufficiently large integer $h$ satisfies
$C'\log\log h/\log h\le\delta$ since this ratio tends to zero.
Hold one such $h$ fixed. Eventually $X\ge h$ and
$$
\frac{(2X)^{1-e}}{X^\beta}=2^{1-e}X^{-e/2}<1.
$$
For every $n\in B_{h+1}(e)\cap[X,2X]$, all prime factors of every one
of $n,n+1,\ldots,n+h$ are at most $n^{1-e}\le(2X)^{1-e}$. This uses the
threshold at the **start** even when $n+h>2X$. Therefore the short sum
divided by $h$ equals $(h+1)/h$. For a nonexceptional start the supplied
short-interval inequality bounds it above by
$$
1-d+o(1)+\delta+C'\frac{\log\log h}{\log h}
\le 1-d/2+o(1)<1
$$
for large $X$. For instance the long-mean error can be made at most $d/4$.
The incompatible bounds force every bad start into the exceptional set.
After division by $X$ the resulting bound is
$$
\frac{|B_{h+1}(e)\cap[X,2X]|}{X}\le
A_h+R_X,\qquad
A_h=\frac{C(\log h)^{1/3}}{\delta^2 h^{\delta/25}},
\qquad R_X=\frac{C}{\delta^2(\log X)^{1/50}}.
$$
Here $C,C'$ are the absolute constants from the supplied premise.

### 3. Order of limits and complementation

For fixed $h$ and finite integer $J\ge1$ let $X_j=N/2^j$ for
$1\le j\le J$. As $N\to\infty$, even $X_J$ eventually exceeds every
required threshold. The closed blocks $[X_j,2X_j]$ cover the range
from $N2^{-J}$ through $N$. Counting a shared endpoint twice can only
increase an upper bound. At most $N2^{-J}$ positive integers are left
below the covered range. It follows for all sufficiently large $N$ that
$$
\frac{|B_{h+1}(e)\cap[1,N]|}{N}
\le 2^{-J}+A_h(1-2^{-J})+\sum_{j=1}^J2^{-j}R_{X_j}.
$$
The finite sum tends to zero. Even if the scale parameter were restricted
to integers, using $\lfloor X_j\rfloor$ would omit at most two integers
per block at its right end, at cost $2J/N$ in the bound. Taking the
upper limit in $N$, then sending $J$ to infinity, leaves
$\overline d(B_{h+1}(\epsilon))\le\overline d(B_{h+1}(e))\le A_h$.

The exponent $\delta/25$ is fixed and positive, so $A_h\to0$ as
$h\to\infty$. The estimate applies to every sufficiently large integer
$h$, hence to all sufficiently large lengths $L=h+1$. Nonnegativity
gives the claimed limit. Choose one such $h$ with $A_h\le\eta$ and
set $k=h$. At each integer $N$ the good fraction equals one minus the
bad fraction for $B_{k+1}(\epsilon)$. Thus its lower limit equals one
minus the bad upper limit and is at least $1-\eta$. The good condition
is strict even in the case of equality at the bad threshold.

## Strongest attack — a changing function and a moving set of exceptions

A short-interval result for each fixed function with a threshold depending
on that function could be useless for $f_X$. One could always be applying
it below its threshold. Likewise a mere long average deficit would allow
all the zeros to concentrate in part of the block. The supplied Theorem 1
applies at each scale with absolute constants over every real multiplicative
function in range and every $2\le h\le X$. There is no extra function-dependent
starting scale in that statement. It applies separately with
$f_{N/2^j}$ on each of the finitely many blocks. The bad product condition
is the same in all blocks, while the exceptional sets may change entirely.
The count uses only containment on each individual block and addition of
upper bounds. No common exceptional set, independence of overlapping
windows or infinite sum of nonuniform errors is needed.

An equivalent stress test is to suppose the bad upper density exceeds
$A_h$ by some $\rho>0$. Choose $J$ with $2^{-J}<\rho/3$ and then take
$N$ large enough that every retained $R_{X_j}<\rho/3$. The displayed
bound rules out every fraction above $A_h+2\rho/3$ from then on. Even
concentration of all the remaining bad starts in the untreated tail
cannot produce the supposed upper density.

## Premises and ledger

- **Mertens' reciprocal-prime theorem.** The supplied premise at line 30
  is $\sum_{p\le x}1/p=\log\log x+B+o(1)$ as $x\to\infty$. It is used
  at $x=X^\beta,X^b$ for fixed positive exponents. No rate or uniformity
  as $e\to0$ is used. The supplied statement and its application were
  checked. No edition, primary locator or source proof was supplied.
- **Matomäki and Radziwiłł, *Multiplicative functions in short intervals*,
  Annals of Mathematics 183 (2016), Theorem 1, pp. 1015–1016.** The
  supplied lines 34–56 give, for every multiplicative
  $f:\mathbb N\to[-1,1]$, $2\le h\le X$ and $\delta>0$,
  $$
  \left|\frac1h\sum_{x\le m\le x+h}f(m)
  -\frac1X\sum_{X\le m\le2X}f(m)\right|
  \le\delta+C'\frac{\log\log h}{\log h}
  $$
  for all integer $x\in[X,2X]$ except at most $X(A_h+R_X)$, with the
  formulas above and absolute $C,C'>1$. I checked this stated interface,
  including the inclusive endpoints and dependence of the constants,
  against every use. Only large integral $h$, fixed $\delta=d/4$ and
  real-valued $f_X$ are needed. The stated numerical choice $C'=20000$
  and comment on complex functions play no role. The original article
  and its proof were unread. Fidelity to that edition beyond the supplied
  text remains unverified.
- Chojecki, *A note on Erdős Problem #1201*, 30 April 2026, §1 Theorem 1
  and §§2–3, identifies the source of the reconstruction. The original
  note was unread. The conclusion of that note is not a premise. The
  review covers the entire supplied reconstruction using the two stated
  external results as assumptions.
- Reading through the final density and choice of $k$ yields no consumed
  native claim or ledger row. There is no pending dependency, stale
  standing to resolve, or acceptance order between the two subjects.
  No live ledger was supplied or needed for a native premise.

## Checklist

- **Quantifiers and scope — satisfied.** The result is for each fixed
  $\epsilon>0$, every sufficiently large length in the limit, and one
  fixed $k$ for each requested tolerance. Every exceptional set is
  counted. No almost-all assertion is upgraded to all starts.
- **Circularity — absent.** Neither external premise assumes the block
  density conclusion. No induction or termination assumption occurs.
- **Model and conventions — satisfied.** The auxiliary function detects a
  necessary condition on the actual bad products. Its values outside the
  long interval are defined. The implication has the correct direction,
  with $h+1$ summands and divisor $h$. No unproved converse, averaged
  replacement, or classification of axiom systems occurs.
- **Finite and statistical overreach — absent.** Counts are deterministic.
  No finite experiment, independence of nearby starts or heuristic
  average is used. The disjointness of prime multiples follows from their
  product bound.
- **Uniformity — satisfied under the supplied premise.** The theorem's
  constants are absolute. Thresholds may depend on $e$ and the fixed
  $h,J$. The limits in $N$, $J$, and $h$ are taken in that order.
- **Extremal conclusions — satisfied.** All initial fractions are in
  $[0,1]$. Their upper and lower limits exist, and the complement identity
  uses the correct two limits. No exact fixed-length density or optimal
  $k$ is claimed.
- **Consequences and composition — satisfied.** Both exponents used in
  Mertens' theorem are fixed, the short-interval hypothesis holds on
  every retained block, the tail cost is retained, and the original
  $\epsilon$ is restored by inclusion. This gives the strict condition
  in the modified question.
- **Computation — inapplicable.** There are no numerical enclosures,
  stopping caps, periodic windows, test programs or failure exits.
- **Reproduction — inapplicable to software.** No rerun claim, cached
  gate, computational batch or test harness is used. All bounds are
  rederived here.
- **Source and verdict fidelity — limited to the extracts.** Both
  external formulas were checked at exactly their supplied strength.
  No original publication or prior verifier ruling was available for
  comparison. No verdict is quoted.

## Verdict

**refutation-failed** for the complete implication from the two supplied
external premises to the upper-density limit and the affirmative answer
to the modified question. This conclusion relies on the stated uniform
short-interval theorem and Mertens' estimate. It does not certify the
original publications, their proofs or any different formulation of the
problem.
