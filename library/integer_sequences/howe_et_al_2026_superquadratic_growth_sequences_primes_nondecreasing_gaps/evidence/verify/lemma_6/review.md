---
name: integer_sequences/howe_et_al_2026_superquadratic_growth_sequences_primes_nondecreasing_gaps/evidence/verify/lemma_6/review
title: "Problem 455, Lemma 6 with the assigned nonvanishing premise"
desc: |
  The uniform quadratic root estimate as a deduction from the
  nonvanishing of Dirichlet L-functions in the indicated disk.
created: 2026-12-22T05:43:51Z
updated: 2026-12-22T05:43:51Z
---

# Problem 455, Lemma 6 with the assigned nonvanishing premise

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context.
I did not write or help develop the lemma or prepare the extraction. I had
no prior working context on the argument.

**Examination.** 2026-12-22 05:10:29 UTC.

**Subject.** Frozen 2026-12-22 05:07:24 UTC. The 17 December 2026 edition
of *Superquadratic growth of sequences of primes with nondecreasing gaps*,
source path `Erdos455.pdf`, p. 9, §4.1, Lemma 6, from its statement through
the end of its proof. The sole substitution is at [5, Theorem 1.1] as
specified in the external premise below. The question is whether that
premise suffices for the full uniform lower bound by the printed argument.

**Reading limits.** The allowed and actual reading was the frozen
`lemma.pdf` (one-page image of the source extract),
`../../assets/lemma_6/subject.md` (scope,
conventions, source identifications and theorem extracts) and
`docs/verification.md` (review contract). I used the supplied files unchanged.
I saw no author advocacy, prior verdicts or additional research context.
I made no outside search, followed no link and read no other sources.
There was no computation on which the result rests. All independent
derivations and attacks are given here.

## Restatement

Use natural logs. For each fixed real $C>0$ there exist $N_0(C)$
and a finite $K(C)$ such that for **every** $N\ge N_0(C)$ and every
integer $\Delta$ with $|\Delta|\le N^C$ which is not an integer
square,

$$
 \sum_{\substack{y<\ell\le z\\ \ell\ {\rm prime}}}
 \frac{1+(\Delta/\ell)}{\ell} \ \ge\ 20\log L-K(C),
 \qquad M=\log N,\quad L=\log M,\quad y=M^{100},\quad z=e^{L^{24}}.
$$

Here $\Delta$ may vary with $N$, may be negative and may contain
square factors. Zero is a square. Eventually $2<y<z$ since
$\log y=100L<L^{24}$. At an odd prime the Legendre symbol is zero
on multiples of that prime and otherwise $+1$ on squares and $-1$
on nonsquares modulo the prime. The result is examined as a deduction
under the stated external premise.

## Premises and reading depth

- No native claim, ledger row or batch dependency enters the proof.
  I found no other dependency in the consequence sentences of the lemma.
- **External nonvanishing, claims checked at supplied statement depth.**
  The 20 November 2026 original release of the Dirichlet result identified
  in `../../assets/lemma_6/subject.md` gives `src/Main.lean`,
  `LFunction_ne_zero_of_half_lt_re`,
  with type `DirichletLNonvanishingRightOfHalf` from `src/Statements.lean`.
  The supplied reading is from
  `library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_ne_zero_of_half_lt_re.md`.
  I compared that reading to the supplied expansion of item 3 of the
  27 November 2026 Mathlib-only challenge. For every positive natural
  modulus $q$, every complex Dirichlet character $\chi$ modulo $q$
  and every $s\in\mathbb C$ with $\Re s>1/2$, if
  $\chi\ne1$ **or** $s\ne1$, then
  $F(s)=\operatorname{LFunction}(\chi,s)\ne0$. The exception requires
  both the principal character and $s=1$. The premise covers imprimitive
  characters themselves. For modulus one the function is zeta. The
  headers alone would not establish the body of the definition. I take
  the given expansion and identification as hypotheses. I did not
  inspect the original source files, prove the theorem or run a formal
  check.
- **Analytic interface, claims checked as given.** Mathlib v4.33.1,
  `Mathlib/NumberTheory/LSeries/DirichletContinuation.lean`, line 61
  defines `DirichletCharacter.LFunction` through `ZMod.LFunction`.
  `LFunction_eq_LSeries` supplies equality with the Dirichlet series for
  $\Re s>1$. `differentiableAt_LFunction` gives complex differentiability
  at $s$ when $s\ne1$ or $\chi\ne1$. These are the supplied
  interface facts, assumed at statement depth. The proof below identifies
  this continuation on the full disk without using a convention for
  evaluating a divergent series.
- **Standard background.** I use quadratic reciprocity with its two
  supplementary laws, the Chinese remainder theorem, unique factorization
  and elementary complex analysis (identity theorem, existence of a
  primitive on a disk, maximum modulus). The quantitative analytic inputs
  are the Borel–Carathéodory, Hadamard three-circles and Cauchy bounds
  in `../../assets/lemma_6/subject.md`, “Analytic conventions”, at statement
  depth. Their
  domains and constants are checked below. No prime distribution estimate
  or bound for the size of $1/F$ is assumed.

## Weakest steps and full deductions

### 1. Producing a nonprincipal character of the stated modulus

Write $\Delta=(-1)^a2^b\prod_{p\ {\rm odd}}p^{e_p}$, with
$a\in\{0,1\}$, $b\ge0$ and the product over odd prime divisors.
Set $Q=4|\Delta|\ge4$. The Kronecker symbol $(4\Delta/n)$
vanishes off the units of $Q$, including at even $n$. For positive
units, reciprocity gives

$$
 \chi(n)=(-1)^{(a+\sum_p e_p(p-1)/2)(n-1)/2}
          (-1)^{b(n^2-1)/8}
          \prod_p(n/p)^{e_p}.
$$

Indeed $4$ contributes $1$, and each odd $p$ moved to the
denominator contributes its reciprocity sign. Applying the prime laws to
the factors of $n$ gives this formula for composite odd $n$ since
the two signs in $n$ are multiplicative on odd residues modulo 4 and
8. It also gives the Kronecker sign at $-1$, since the factors
$(-1/p)^{e_p}$ cancel the odd-prime part of the first sign there.
The second sign only needs modulus 8 when $b$ is odd, in which case
$8\mid Q$. Every factor is thus a multiplicative function of a unit
class modulo $Q$. Extension by zero is a complex Dirichlet character.
At every odd prime $\ell$, $(4\Delta/\ell)=(\Delta/\ell)$, even
when both sides vanish.

I looked for a character that became principal because the square
factors removed too many unit classes. In each case one can still force
a value $-1$.

1. If some $e_p$ is odd, prescribe a nonzero nonsquare modulo $p$
   and lift it to a unit modulo $p^{e_p}$. Such a nonsquare exists
   because opposite nonzero residues pair to give the same square and
   there are only $(p-1)/2$ nonzero squares. Use $1$ at all other
   prime powers of $Q$, including its entire 2-part.
2. If all $e_p$ are even and $b$ is odd, use $5\bmod 8$, lifted
   to the 2-part, and $1$ at every odd prime power. The first sign is
   $+1$, the second $-1$.
3. Otherwise all exponents are even, so nonsquareness forces $a=1$.
   Use $3\bmod 4$, lifted to the 2-part, and $1$ at all odd prime
   powers. The first sign is $-1$.

The Chinese remainder theorem supplies a positive representative in
each case. This also covers $\Delta=-1$ and signed powers of two.
The nontrivial value on a unit is what gives $\chi\ne1$. Vanishing
off the units alone would say nothing about that distinction.

### 2. A uniform bound on the change of a single logarithm

Specialize the theorem at $q=Q$ and this $\chi$. The first
disjunct holds even at $s=1$, so the given continuation $F$ is
holomorphic and nonzero on $\Re s>7/8$, which contains the open disk
$D=\{|s-2|<9/8\}$. The complex half-plane assertion is essential.
Excluding only real zeros would leave the disk argument unsupported.

On $\sigma=\Re s>1$, unique factorization and absolute convergence
give the Euler product, with logarithm

$$
 g(s)=\sum_p\sum_{k\ge1}\frac{\chi(p)^k}{k p^{ks}},
 \qquad |g(s)|\le\log\zeta(\sigma).
$$

Indeed each local sum exponentiates to $(1-\chi(p)p^{-s})^{-1}$,
and the absolute majorant follows by taking the same sum with all
character values replaced by 1. On $D$ define
$f(s)=g(2)+\int_2^s F'(w)/F(w)\,dw$. The integral is path
independent there, and $e^f=F$ by differentiation and the initial
value. On the connected intersection with $\sigma>1$, $f-g$ is
a continuous multiple of $2\pi i$ equal to zero at 2. Thus both
endpoints below use exactly $g$. In particular $f$ is real at
real arguments above 1 in $D$, and $|f(2)|\le\log\zeta(2)\le\log2$.

Multiplying a full period by the unit constructed in step 1 permutes
the residues and negates their character sum. Hence that sum is zero,
and $A(x)=\sum_{1\le n\le x}\chi(n)$ satisfies $|A(x)|\le Q$
after removing complete periods. Partial summation on $\sigma>1$
gives

$$
 F(s)=s\int_1^\infty A(x)x^{-s-1}\,dx.
$$

The integral converges locally uniformly for $\sigma>0$ by the
bound on $A$, so the identity extends there by holomorphy and
uniqueness. Thus on $|s-2|\le1.10$,

$$
 |F(s)|\le |s|Q/\sigma\le (31/9)Q,\qquad
 \Re f(s)=\log|F(s)|\le\log((31/9)Q).
$$

This bounds only the real part. To control the possible winding of the
logarithm, use Borel–Carathéodory with $R=1.10$, $r=1.05$
and center 2. The closed larger disk has a neighborhood in $D$.
Writing $B(r)=\max_{|s-2|\le r}|f(s)|$, this yields

$$
 B(1.05)\le\log2+42\big(\log((31/9)Q)+\log2\big)
          \ll_C M
$$

since $\log Q\le\log4+CM$.

For $L>20$, $0<r_-=1-1/L<r_+=1+1/L<1.05$.
On the $r_-$ disk, $\sigma\ge1+1/L$, so
$B(r_-)\le\log(1+L)$ by comparison of zeta with an integral.
Three circles (and maximum modulus) gives

$$
 B(r_+)\le B(r_-)^{1-\theta}B(1.05)^\theta,\qquad
 \theta=\frac{\log(r_+/r_-)}{\log(1.05/r_-)}
 \le \frac{2}{(L-1)\log(1.05)}.
$$

The identically zero case satisfies the bound trivially. This explicit
weight tests the loss from the large modulus. Even at its maximum,
$M^\theta=e^{L\theta}=O(1)$, and a constant depending only on $C$
raised to $\theta\in(0,1)$ stays bounded in terms of $C$.
Consequently $B(r_+)\ll_C\log L$.

Now $0<\delta=L^{-23}<\epsilon=L^{-3}<1$.
For $1+\delta\le x\le1+\epsilon$ and $|s-x|\le1/(2L)$,
$|s-2|\le1-\delta+1/(2L)<r_+$. Cauchy's estimate gives
$|f'(x)|\le2LB(r_+)$. Integration over a length at most $L^{-3}$
gives

$$
 |f(1+\delta)-f(1+\epsilon)|\ll_C L^{-2}\log L=o(1).
$$

No uniform lower bound on $F(1)$ was required.

### 3. From the two endpoints to the unsmoothed prime interval

Take $H(t)=\log\zeta(1+t)+f(1+t)$ at $t=\delta,\epsilon$.
The integral comparison $1/t\le\zeta(1+t)\le1+1/t$ gives
$\log\zeta(1+t)=-\log t+O(t)$. Subtracting in order of increasing
$t$ gives $H(\delta)-H(\epsilon)=\log(\epsilon/\delta)+o_C(1)
=20\log L+o_C(1)$. The absolutely convergent endpoint expansions
give the same difference as

$$
 \sum_p\sum_{k\ge1}
 \frac{1+\chi(p)^k}{k}
 \big(p^{-k(1+\delta)}-p^{-k(1+\epsilon)}\big).
$$

The coefficient at a prime with $\chi(p)=-1$ for even $k$ is $2/k$, so
higher powers cannot simply be cancelled. Their entire contribution
for $k\ge2$ lies between 0 and
$2\sum_{n\ge2}\sum_{k\ge2}n^{-k}
=2\sum_{n\ge2}1/(n(n-1))=2$.
This bound is uniform down to $\delta=0$ for those powers alone.
For $k=1$ put
$w_p=(1+\chi(p))(p^{-\delta}-p^{-\epsilon})/p$.
It follows that $\sum_p w_p=20\log L+O_C(1)$, with every $w_p\ge0$.

For $p\le y$, integrating $(\log p)p^{-t}$ from $\delta$
to $\epsilon$ gives $w_p\le2\epsilon\log p/p$, including $p=2$.
Thus

$$
 \sum_{p\le y}w_p\le2\epsilon\log y(1+\log y)=O(1/L).
$$

For $p>z$, separate the first integer above $z$ and bound the
rest by a decreasing integral. This handles nonintegral $z$ as well.

$$
 \sum_{p>z} w_p\le2z^{-1-\delta}+2z^{-\delta}/\delta
       =O(L^{23}e^{-L})=o(1),
 \qquad \delta\log z=L .
$$

Deleting these two tails costs $o(1)$. On the remaining primes
$0\le p^{-\delta}-p^{-\epsilon}\le1$, giving

$$
 \sum_{y<p\le z}\frac{1+(\Delta/p)}p
 \ \ge\ \sum_{y<p\le z} w_p
 \ \ge\ 20\log L-O_C(1).
$$

In particular the inequality goes in the required direction even at
$p\mid\Delta$, whose unweighted numerator is 1. The endpoints
exclude a prime equal to $y$ and include one equal to $z$.

## Strongest attack

I tried to make a large square factor invalidate the use of the
nonvanishing theorem or change the numerator at many primes. For
$\Delta=-A^2$, the character on units is just the sign modulo 4.
Taking $A=15$ exposes a genuine difference between two candidate
functions. The sign character takes $-1$ at 3 and $+1$ at 5, while
the assigned character vanishes at both. Replacing the latter by its
primitive inducing character would change both Euler coefficients.
This does not break the proof. The unit with value $-1$ still exists
by step 1, the theorem applies directly at $4A^2$, and step 3 keeps
the factors at all primes dividing $A$ exactly as required.

As a separate size check, even concentrating all available factors at
primes above $y$ could change the interval sum by at most
$\log|\Delta|/(y\log y)$ when extra prime divisors in a square
factor suppress values of absolute value 1. Indeed their product divides
$|\Delta|$, each costs at least $\log y$ in its logarithm and each
term changes by at most $1/y$. This is $O_C(M^{-99}/L)$.
The exact argument does not require this estimate.

I also tried to amplify the outer logarithm bound with $Q$ as large
as allowed. Applying Cauchy directly at the outer scale would give only
an error of order $M L^{-3}$ on the short segment, which need not
tend to zero. The explicit three-circles exponent in step 2 prevents
that loss. Neither attack produced a counterexample or a missing step.

## Checklist

### Mathematical audit

- **Quantifiers and scope — satisfied.** The estimate is eventual for
  every fixed $C>0$ and every allowed $\Delta$ simultaneously. No
  exceptional family or assertion about small $N$ is needed.
- **Circularity — absent.** Nonvanishing and bounded complete-period
  remainders suffice. Neither the interval conclusion nor an equivalent
  prime distribution statement is assumed.
- **Model and convention changes — satisfied.** The character, its
  continuation, its chosen logarithm and the prime symbol agree at
  every interface checked in steps 1–3.
- **Finite and statistical overreach — absent.** All estimates are
  deterministic. The example tests a potential mismatch. No inference
  rests on sampling, independence of samples or finite coverage.
- **Uniformity — satisfied.** Only the bound for $\log Q$ introduces
  $C$. The integral converges locally uniformly for each $Q$.
  Euler expansions are absolutely convergent at each endpoint, and
  higher powers and both tails have uniform majorants where used.
- **Extremal conclusions — satisfied where used.** The analytic maxima
  exist by continuity on compact disks with holomorphic neighborhoods.
  The inequality is checked in reciprocal prime weights. No assertion
  of a sharp constant or attaining discriminant occurs.
- **Consequences and composition — satisfied.** Unit nontriviality,
  cancellation, nonvanishing, log normalization, derivative control,
  endpoint sign, prime powers and interval comparison are individually
  justified above.
- **Computation — inapplicable.** No numerical certificate or algorithm
  is used.
- **Reproduction — inapplicable.** There is no claimed run or cached
  mathematical output to reproduce. The derivations are given in full.
- **Source and verdict fidelity — satisfied within the supplied extracts.**
  I checked the entire printed lemma in the image and the stipulated
  replacement against the expanded statement provided. No attribution
  to the original [5] or independent confirmation of the external
  source beyond these extracts is implied.

### Canonical failure modes

- **Almost all upgraded to all — absent.** The construction treats each
  discriminant individually.
- **Induction presupposing termination — inapplicable.** No induction
  or iterative stopping rule is used.
- **Probabilistic or averaging heuristic — absent.** Period cancellation
  is an exact permutation argument.
- **Circular use of an equivalent claim — absent.** The analytic bounds
  precede and imply the prime estimate independently of the latter.
- **Exceptional sets dropped — absent.** The primes dividing $\Delta$
  are retained. The excluded tails are bounded explicitly.
- **Finite verification overreach — absent.** The three unit cases
  exhaust all signed factorizations by parity.
- **Relaxed convergence substituted for the objects — absent.**
  The weighted difference is compared term by term after tail removal.

### Named patterns

- **Model-class transport — inapplicable to classification.** No new
  axiom system is proposed. Direct specialization proves entailment
  of the required zero-free disk.
- **Infinite family from finite instances — absent.** The bound
  $Q\le4N^C$ and the interpolation weight control the full family.
- **Extrema in the claim's units — satisfied.** Step 3 gives the
  asserted one-sided inequality itself. Sharpness is outside the claim.
- **Consequence sentences — satisfied.** Each estimate through the
  last comparison has been checked separately.
- **Carried hypotheses — satisfied.** Fixed $C$, the size bound,
  nonsquareness, positive modulus, nonprincipality and eventual radius
  ordering have explicit uses.
- **Composition and unproved premises — satisfied conditionally.**
  Nonvanishing and the analytic interface are explicit assumptions.
  No missing claim is inferred from a broader source description.
- **Reproducibility notes — inapplicable.** No rerun claims occur.
- **Verifier quotations — inapplicable.** No prior ruling is used.
- **Verdict words — satisfied.** The verdict is written in full below.
- **Certified brackets — inapplicable.** No numerical enclosures occur.
- **Harness with no failing input — inapplicable.** There is no test
  harness.
- **Gate reading caches — inapplicable.** No computational gate enters
  this mathematical review.

## Verdict and grading

**refutation-failed** for Lemma 6 as a deduction from the assigned
external theorem with the supplied analytic conventions. The printed
proof survives the substitution with the stated uniformity. Coverage
ends at this lemma. The original [5, Theorem 1.1], the proof and formal
verification of the replacement, Lemma 7 and Problem 455 as a whole
remain unexamined. This is a focused mathematical verdict. Any grading
of this report belongs to a separate reviewer.
