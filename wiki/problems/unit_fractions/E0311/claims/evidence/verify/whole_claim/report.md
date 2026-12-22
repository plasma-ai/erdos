---
name: problems/unit_fractions/E0311/claims/evidence/verify/whole_claim/report
title: Problem 311 — independent review of the written proof
desc: |
  Review of 22 December 2026. The verdict is refutation-failed for
  Astra's written disproof using the specified external inequality
  at statement depth with the ordinary rational conventions.
created: 2026-12-22T05:12:08Z
updated: 2026-12-22T05:12:08Z
---

# Problem 311 — independent review of the written proof

***

## Subject

An independent mathematical reviewer (GPT-6) examined the frozen text on
2026-12-22 at 04:48:47 UTC. The freeze was 2026-12-22 at 04:37:38 UTC.
I had a fresh context, took no part in developing the argument, and was
charged to refute the whole claim. This report contains my independent
derivations and attempted counterexamples. No part of the review depends on
computation.

The subject is the Statement in
`wiki/problems/unit_fractions/E0311/_index.md` and the Claim in
`wiki/problems/unit_fractions/E0311/claims/2026_12_18_astra.md`, including
the scope of its conclusion, together with §§1–5 of
[No positive limiting exponential rate for reciprocal subset sums near one](https://github.com/BarkaszPeter/erdos-311-reciprocal-subset-sums/blob/dd85cc9aa52f145de0e5efd5ffa2861b935c76a7/paper/reciprocal-gap.md)
as extracted without verification commentary. I checked the equivalence
of the two minima, Lemma 1, the proof excluding every positive finite
limit, and its application to the question. The convention is natural
logarithms, integer denominators used at most once, errors from either
side of one, and zero errors excluded.

The outside theorem [AV] is the input identified in
`library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5.md`,
in the readable edition of 16 December 2026, project
[06-vojta](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/06-vojta/src/P).
Relative to that project's `src/P/`, the sources read were

- `VojtaSharpForm/GermDepthBounds/AdjoinRange.lean`, especially line 44,
  and `VojtaSharpForm/GermDepthBounds/TowerCondition.lean`, lines 12–29.
- `EffectiveFaltingsCosets/EffectiveSpecialisation/Bounded.lean`, lines 19–26,
  and `EffectiveVojtaInequality/VojtaBoundAssembly/Tangent.lean`, lines 12–18.
- `AbcPolynomialMethod/AbcStatements/Tower.lean`, lines 8–10, and
  `EffectiveFaltingsCosets/IntegralSpecialisations/Point.lean`, lines 1–27.

## Independence and reading limits

I read only the assigned copies. The full set of allowed files comprised
`subject.md`, `verification.md`, `reciprocal-gap.md`, `tower.md`, and the six
`.lean.txt` files named after the source files above. I used these copies
unchanged. The source links identify editions. I did not follow them,
inspect the repository, run the source, or obtain other proof material.
I received no excluded communication, advocacy, prior verdict, or other
reviewer's reasoning. This is a review of the written mathematics.
The source declaration and the supplied definitions are evidence for the
statement used. I did not verify the proof of [AV], resolve all its imports,
check compilation or audit any formalization.

## Restatement

For each positive integer $N$, take every subset of $\{1,\ldots,N\}$
and minimize the strictly positive absolute difference between its
reciprocal sum and one. Call that number $\delta(N)$. For every real
$c>0$, the sequence $u(N)/N$, where $u(N)=-\log\delta(N)$, fails
to converge to $c$. In particular no constant strictly between zero and
one gives the proposed exponential asymptotic. This does not determine
the lower limit or decide convergence to zero. For every $N$, one gets
the same minimum on forbidding every subset with reciprocal sum one
inside a candidate.

The intermediate assertion is uniform in points and primes. For every
integer $t\ge3$ and finite $T\subset\mathbb Z$, some nonzero integer
polynomial $P$ in $t$ variables and constant $C$ work for all
$x\in(\mathbb Z\setminus\{0\})^t$, all $H\ge\max_i\log|x_i|$, and
all finite sets $S$ of primes. If $P(x)\ne0$ and for each such prime
some nonzero $v\in T^t$ makes all $x_i v_j-x_j v_i$ divisible by it,
then $(t-2)\sum_{p\in S}\log p\le(t+1)H+C$. The label may depend on
the prime and may vanish modulo it.

## Premises and source boundaries

I found no native claim used as an established result, including in the
consequences. There is no local standing to check, pending dependency or
batch order. The only non-elementary input is [AV]. I checked its claim
against the supplied statement and declarations at statement depth.
I take its truth as the external premise specified in the assignment.

In more detail, `Arithmetic.V.SharpForm.towerCondition_5` has type
`TowerCondition_5`. Through `ArithmeticCondition_599` it gives
`MvPolynomialCardCondition_34` with the following parameters. For
$n,\beta\in\mathbb N$, finite decidable index sets $I,K$ of cardinalities
at most $n,2^\beta$ respectively, and a number field of degree $d$, put

$$
 E=T_4(2^{10^4(n+d+1)^3}(\beta+1)),\qquad T_0(z)=z,\quad
 T_{r+1}(z)=2^{T_r(z)}.
$$

Each auxiliary index has one integer equation involving only the base and
that auxiliary, of total degree at most $2^\beta$ and sum of absolute
coefficients at most $2^{2^\beta}$. At a solution with invertible
auxiliary Jacobian and tangent rows restricting to the base identity, a
nonzero base polynomial of degree at most $E$ and coefficient sum in
absolute values at most $2^E$ may vanish. Otherwise, **for every pair
of functions** assigning coordinate lists $I\to I\sqcup K$ to the
infinite and finite places, subject to all corresponding determinants
being nonzero, the local sum is bounded by

$$
 2^{-\beta}\sum_{i\in I} h(x_i)+\log|\operatorname{disc} F|+E .
$$

The entries of a selected column are its tangent components divided by its
coordinate value. The sum uses the log norm of the determinant, weighted
at infinity by the multiplicity. At each finite place the single existential
test over selected coordinates subtracts the log ideal norm once if any
coordinate has norm different from one. This follows directly from
`matrixDet_3` and `infinitePlaceMult`. It matters that the height sum
ranges only over the base and that the exceptional alternative concerns
only the base. I found no restriction forcing the lists to agree.

For $\mathbb Q$ the integer basis $1$ has discriminant one, the real
place has multiplicity one, and $\mathbb Z/p\mathbb Z$ has cardinality
$p$, giving $|r|_p=p^{-\operatorname{ord}_p r}$ in the usual
normalization. In the ordinary affine logarithmic height
$\sum_w\log\max(1,|r|_w)$, each finite term vanishes for an integer
and the infinite term is $\log|r|$ for a nonzero integer. I rely on
these standard rational conventions for [AV]. The supplied files name
`logHeight₁` and the place structures but do not include all imported
definitions. I have not independently certified those implementation
identifications. The references [FC], [EG] and [JSP] were unavailable and
unread. Their historical, attribution and formal-target descriptions,
and statements about what a formal proof used, are outside my findings.
The supplied question suffices to test the actual implication.

## Direct check of the minima

There are finitely many errors and the empty set contributes one.
For the more restrictive minimum construct a set with positive residual
$r_N\le1/N$. Start with residual one at $N=1$. At step $N\ge2$,
keep the previous set if its residual is at most $1/N$, including
equality. Otherwise insert $N$. The new residual is positive and at
most $1/[N(N-1)]\le1/N$. All its subsums are below one. Removing
candidates containing an exact sum cannot improve the minimum. Nor can
it increase the minimum, since each removed nonzero error is the sum
of at least one remaining reciprocal and so is at least $1/N$.
Ties really occur, for instance at $N=2$ with $\{1,2\}$ and
$\{2\}$. The argument requires equality of values only.

## Weakest steps

### 1. A single exceptional polynomial and variable local determinants

Take $n=t$ and $F=\mathbb Q$. The graph uses
$t(t-1)|T\setminus\{0\}|\,|T|$ auxiliaries. Choose $\beta$ so
$2^\beta$ dominates this count and $t$, and $2^{2^\beta}$
dominates all $1+|a|+|b|$ in the equations. The source's
`dualNumber_3` sends the optional variable to the auxiliary for that
equation. Thus the polynomial with optional term $Y$ and other
terms $-aX_j+bX_k$ has exactly the required interpretation. Set
$Y=ax_j-bx_k$, with tangent entry $a\delta_{sj}-b\delta_{sk}$
in row $s$. The differential is zero row by row, the auxiliary
Jacobian is the identity, and base rows are the identity. This checks
all four clauses of `TangentImpl`. If there are no possible nonzero
labels, $S$ is empty and the lemma is immediate.

There are at most $(E+1)^t$ possible monomials in an exceptional
polynomial, each with integer coefficient in $[-2^E,2^E]$.
Multiplying every nonzero such bounded polynomial and every graph
linear form gives a fixed nonzero polynomial in the integral domain
$\mathbb Z[X_1,\ldots,X_t]$. Each graph form has a nonzero $X_j$
term since $j\ne k$. The product itself need not be bounded at $E$.
Away from its zero set every chosen denominator exists and [AV]'s
exception is impossible.

Use the base at infinity and outside $S$. At infinity the log is
$-\sum_i\log|x_i|\ge-tH$. At an unselected prime, putting
$r=\sum_i\operatorname{ord}_p x_i\ge0$, the net term is
$(r-\mathbf1_{r>0})\log p\ge0$. For a selected prime choose $v_k\ne0$
and let $Y_j=v_kx_j-v_jx_k$ for $j\ne k$. Expanding along column
$k$ leaves a diagonal minor with entries $v_k/Y_j$.
The resulting determinant $v_k^{t-1}/(x_k\prod_{j\ne k}Y_j)$ is
nonzero in the field. Its net contribution divided by $\log p$ is

$$
 \operatorname{ord}_p x_k+\sum_{j\ne k}\operatorname{ord}_p Y_j
 -(t-1)\operatorname{ord}_p v_k-1 .
$$

The charge is exactly one since each $Y_j$ is nonzero and divisible
by $p$. With $Q_T=\prod_{a\in T\setminus\{0\}}|a|$, the expression
is at least $t-2-(t-1)\operatorname{ord}_p Q_T$. The total loss is
at most $(t-1)\log Q_T$ by factorization, even with different pivots
at different primes. Outside the finite set $S$, only divisors of the
fixed nonzero product of base entries can contribute. The finite-support
sum therefore has its ordinary value. The upper bound is at most
$t2^{-\beta}H+E\le H+E$. Comparing yields (1) with
$C=E+(t-1)\log Q_T$.

### 2. Simultaneous prime labels and the weight estimate

Write $L_M=\operatorname{lcm}(1,\ldots,M)$, $\lambda_M=\log L_M$,
and $z_N(A)=L_N(1-\sum_{a\in A}1/a)$.

For fixed $J\ge1$ and $N\ge2J^2$, the floor $U=\lfloor N/J\rfloor$
satisfies $U\ge2J$ and $N<J(U+1)\le U(U+1)/2\le U^2$.
If $U<p\le N$, then $p^2>N$ and $pJ>N$. Thus
$\operatorname{ord}_p L_N=1$, $p\nmid L_J$, and all multiples
$pb$ that occur have distinct $b<J$ within each subset. The case
$J=1$ has no primes in this interval. The subset sums of $L_J/b$
for $b\in[J]$, together with 1, give a finite integer alphabet $T_J$
independent of $N$ and $p$. Modulo $p$, multiplying the signed
numerator by $L_J$ kills every term except those indexed by a multiple
of $p$. Each surviving term is $-(L_N/p)(L_J/b)$. Hence the whole
vector $x$ is congruent to one scalar times the vector of label sums,
so all required minors vanish. When those sums are all zero as integers,
every entry of $x$ is divisible by $p$, and the all-ones vector works.
Even a nonzero label reducing to zero is allowed.

This calculation holds for each tuple without coherence across its sets.
For example with $J=2,N=8,p=5$, the sets $\{5\},\{1,5\},\varnothing$
give $x=(672,-168,840)$ and $v=(2,2,0)$. Taking absolute values
prematurely changes the first minor from 1680 to 1008, which fails
divisibility. The written proof avoids this error. In §3 the phrase
“every tuple” can include exact sums if read outside the domain of §2.
The congruences hold even for zero entries. The lemma is used only for
tuples with every entry nonzero, as its definition requires.

For each prime power $p^a\in(m,2m]$ its contribution to the factorial
valuation difference for $\binom{2m}{m}$ is one, and at every other
power the floor difference is nonnegative. Hence
$\lambda_{2m}-\lambda_m\le2m\log2$. Starting from $\lambda_1=0$
and summing to the least dyadic endpoint $2^r\ge M$ gives
$\lambda_M\le(2^{r+1}-2)\log2\le4M\log2\le B_0 M$ with
$B_0=\log4+4$. For $p\le U$, write $e=\operatorname{ord}_p L_U$.
Then $e\ge1$ and $N\le U^2<p^{2e+2}$, giving exponent at most
$2e+1\le3e$ in $L_N$. This proves
$\lambda_N\le3\lambda_U+\sum_{U<p\le N}\log p$ over primes, as
required. No asymptotic for the prime count is needed.

### 3. Uniformity of the grid obstruction and the limit contradiction

Fix $\eta>0$ before taking $N$ large. Choose integers $t\ge3,J\ge1$
with $t\eta/2>3B_0+1$ and $J\eta/2>3B_0$. All of
$T_J,\beta,E,P,C,D=\deg P$ are now fixed. At a single $N\ge2J^2$
with $N>C$, for each distinct $u(n)\ge\eta N$ with $1\le n\le N$
pick one minimizing set and use **the same** $L_N$ for all. Its
nonzero signed integer satisfies $|z_N|=L_N\delta(n)$, so distinct
values give distinct absolute values. If any exist then
$H=\lambda_N-\eta N\ge0$ and it bounds all their log magnitudes.
Otherwise the count is zero.

On any ordered $t$-tuple of the chosen integers the left side of
(1) minus the right side, using all primes in the interval, exceeds

$$
 -3\lambda_N+(t/2+2)\eta N-C
 \ \ge\ ((t/2+2)\eta-3B_0)N-C>0.
$$

Indeed the discarded weight is at most $3B_0N/J<\eta N/2$.
Thus every tuple is a zero of the same $P$. Repetitions are allowed,
including tuples on which some graph forms vanish, since the deduction
is by contraposition. If $D+1$ different integers were available,
interpolation over $\mathbb Q$ in each coordinate on those nodes would
recover $P$ from the grid values. Explicitly, the basis consists of
products over the coordinates of the polynomials
$\prod_{b\ne a}(X-b)/(a-b)$ for nodes $a,b$ in that set.
Each coordinate degree is at most $D$. All coefficients in this
basis would vanish, impossible. This gives the claimed eventual bound
$D(\eta)$ on distinct values, with no bound on the multiplicity of
each value.

Assuming convergence to $c>0$ now fixes $\eta=c/4$, then $D$,
then $m=D+1$. Choose $b$ large enough for the count bound at
$N=2mb$ and the ratio tolerance $c/(8m)$ at every index at least
$mb$. At $n_i=(m+i)b$, $0\le i<m$, the errors about the centers
$cn_i$ are less than $cb/4$. The centers differ by at least $cb$
for different indices. Every such value exceeds
$cb(m-1/4)\ge cN/4$, also for $m=1$. This produces $D+1$
distinct qualifying values, contradicting the bound.

Finally, taking the negative natural logarithm and dividing by $N$
turns exactly the proposed asymptotic into convergence to $c$.
Conversely, that convergence gives the displayed asymptotic by taking
the remainder $u(N)/N-c$. Thus the answer to the supplied question is
negative. The argument does not specify the lower limit. To test the
inference, a nondecreasing sequence $2^{\lfloor\log_2 n\rfloor}$
also has only boundedly many distinct values above $\eta N$ through
$N$ for each fixed $\eta>0$, yet has ratio lower limit $1/2$.
The sequence $\log n$ has the same count property and ratio limit
zero. These examples test the count argument alone.

## Strongest attack

I tried to invalidate Lemma 1 away from the exceptional set by making a
prime label carry no information at all. Take $T=\{0,2\}$, $p=2$,
$v=(2,0,\ldots,0)$, and all $x_i$ odd. The divisibilities are
automatic. Such points exist off any fixed nonzero $P$, by interpolation
on a sufficiently large grid of distinct odd integers. The selected
coordinates are $x_1,2x_2,\ldots,2x_t$. The determinant has 2-adic norm
one, even though $t-1$ of the coordinates are nonunits. The contribution
is **negative**, exactly $-\log2$. This defeats any uncorrected positive
lower bound. Here the paper's correction gives
$t-2-(t-1)\operatorname{ord}_2 Q_T=-1$, exactly the required amount
in units of $\log2$. More generally one can use the base list on all
primes dividing $Q_T$ and sacrifice at most
$(t-2)\sum_{p\mid Q_T}\log p\le(t-2)\log Q_T$ of the desired weight.
All remaining pivots are units. This independent bound also suffices
with the paper's constant. Both checks use the freedom to choose the
list separately at each place, which the actual quantifiers supply.

## Checklist verdicts

1. **Quantifiers and scope — sound.** The two minima agree at each
   positive integer. The count bound is eventual for every fixed
   $\eta>0$. No almost-all assertion is promoted to all, and no
   exceptional set is dropped by a density argument. The grid treats
   all exceptional tuples explicitly.
2. **Circularity — absent.** The residual recursion decreases the
   predecessor index and interpolation reduces the number of variables.
   Neither induction assumes termination or the conclusion. The
   positive limit is used only for contradiction after the count bound.
3. **Model and convention changes — sound.** The exact signed scaling
   and transfer of minima were checked above. There is no averaged or
   relaxed convergence argument. Classification of extensions by model
   class is inapplicable. The entailment needed here is checked directly
   from the variable-list quantifiers and graph hypotheses.
4. **Finite and statistical overreach — absent.** No finite verification,
   heuristic average, probabilistic estimate or independence of samples
   is used. The finite grid is a polynomial identity test by exact
   interpolation for arbitrary degree.
5. **Uniformity — sound.** All size and inventory bounds for a fixed
   alphabet precede the point and prime choices. The local sums have
   finite support for each point. The tolerance may depend on $c,m$
   since both are fixed before $b$. No infinite family bound is
   inferred from finitely many cases.
6. **Extremal conclusions — sound.** Attainment, positivity, ties and
   the $1/N$ comparison were checked in absolute reciprocal error.
   The distinct-value argument concerns exactly its negative logarithm.
   No sharp limiting value is claimed.
7. **Consequences and composition — sound on [AV].** The graph inventory
   realizes every selected coordinate, the charge is per prime, and the
   common denominator and full Cartesian grid were checked. The exclusion
   of all positive finite limits implies the stated negative answer.
   No independent proof of the outside premise is claimed.
8. **Computation — inapplicable.** No numerical enclosures, capped
   routines, harness legs, failure exits or computer enumeration support
   the proof. The example calculations are exact hand derivations.
9. **Reproduction — inapplicable.** No run instruction, computational
   coverage assertion, generator or cached gate is used. No code or
   reproduction leg is required for this written argument.
10. **Source and verdict fidelity — checked within the supplied scope.**
    The mathematical statement matches the question and the needed
    [AV] clauses match the declaration and definitions supplied, subject
    to the imported normalization limits above. Other bibliographic and
    formalization descriptions remain unchecked. No verifier ruling
    was supplied or used. The verdict is written in full.

## Verdict and grading

**refutation-failed** for the complete written argument in §§1–5,
including the equality of minima, Lemma 1 and the application to
Problem 311, relying on [AV] at statement depth as specified.
I found no unresolved inference in that deduction. The underlying
external proof and the omitted imported definitions have the reading
limits stated above. The result leaves convergence to zero and the
value of the lower limit open. Grading is reserved for a distinct
independent grader.
