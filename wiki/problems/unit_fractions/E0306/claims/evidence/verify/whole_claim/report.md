---
name: problems/unit_fractions/E0306/claims/evidence/verify/whole_claim/report
title: "Problem 306 — adversarial review of the written proof"
desc: |
  The reviewer found no gap in Li's written proof of Problem 306 on
  22 December 2026 UTC. The verdict was refutation-failed.
created: 2026-12-22T03:34:02Z
updated: 2026-12-22T03:34:02Z
---

# Problem 306 — adversarial review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), charged to refute the
entire written argument and its application to Problem 306. I had a fresh,
isolated context. I did not write, help construct or previously use the
argument. I received no private rationale, previous attacks, sibling verdicts
or grading material. I saw no excluded communication or search results. I make
no claim that this review complements any earlier cycle.

**Subject.** Frozen 2026-12-22 03:23:59 UTC, examined 2026-12-22 UTC from
03:25. I read only the supplied `subject.md`, the review contract
`verification.md` and the five source figures identified below. This was the
entire permitted set. I examined the supplied frozen text throughout, made no
changes to it and observed no change. The extraction identifies these subjects.

- `wiki/problems/unit_fractions/E0306/_index.md`, Statement and Formulation.
- `wiki/problems/unit_fractions/E0306/claims/2026_09_26_li.md`, Claim and Route.
- Shisheng Li, *Unit fractions with semiprime denominators: an elementary
  proof of Erdős Problem #306*,
  [arXiv:2609.32140v1](https://arxiv.org/abs/2609.32140v1),
  26 September 2026. The supplied Written Argument reproduces
  [`erdos306.tex`](https://arxiv.org/src/2609.32140v1), lines 17–19, 43–47,
  52–63 and 107–424, including Theorem 1.1, the outline and §§2–9 through
  the proof of Proposition 4.2 and the conclusion.
- The section Prime Bounds in Lemma 2.1 supplies the external displays and
  their surrounding conventions. The editions and their applications are
  specified under Premises.

I checked the positive-rational statement, the squarefree condition, the
exact distinct-denominator convention, the small-target result and all
essential deductions. The independent arguments are below. This is a
mathematical review with no computational inputs, code or rerun steps.
I did not consult a live repository, a web page or a formal development.

## Restatement

For every pair of positive integers $a,b$ with $b$ squarefree there is a finite
nonempty set of integers $n=pq$ with $p,q$ different primes such that the
reciprocals of the set sum to $a/b$. In increasing order these are precisely
the required $1<n_1<\cdots<n_k$. Primes may recur in different terms. Having
two distinct prime divisors and total prime multiplicity two is equivalent to
this condition on each $n$.

For $0<a/b\le1/400$ the stronger assertion is that for **every** integer
$y\ge y_0(b)$ such a representation exists with each pair ordered as
$v\le2y^2<y^8<u\le y^9$. The conclusion for general targets imposes no common
interval for their larger primes.

There is one qualification to the formulation's necessity remark. The least
common multiple of the denominators is squarefree, so the **reduced**
denominator of the sum divides a squarefree integer. For a displayed fraction
without reduction the necessity would be false, as $4/24=1/6$ shows. This
does not restrict the sufficient condition in the question. Reducing an input
whose displayed denominator is squarefree preserves that property. The case
$b=1$ here concerns positive integers.

## Premises

I found no consumed native claim or ledger row, pending dependency, batch
order or conditional research hypothesis. The external inputs to the proof
are the following prime bounds. I checked the claims against the five supplied
displays, using the notation, ranges and edition details given with them
(online copies dated 2026-12-22 UTC). I did not inspect the original proofs
or independently authenticate the source files. The elementary arguments
below also establish the strength needed in the application.

- P. Erdős, *Beweis eines Satzes von Tschebyschef*, Acta Sci. Math. (Szeged)
  5 (1932), [p. 195, §§1–2](https://users.renyi.hu/~p_erdos/1932-01.pdf#page=2),
  (1) and (3). For natural $a\ge5$,
  $\prod_{a<p\le2a}p<4^{a-1}$. For natural $b\ge10$,
  $\prod_{10<p\le b}p<4^b$. The latter display omits $2,3,5,7$ and alone
  would leave a factor $210$ in a bound on the full product. The former
  suffices. Write $P(m)=\prod_{p\le m}p$. For $m=1,\ldots,8$ the values
  are $1,2,6,6,30,30,210,210$, all below $4^m$. For $m\ge9$ take
  $d=\lceil m/2\rceil$. Then $5\le d<m$ and induction using (1) gives
  $P(m)\le P(d)4^{d-1}<4^{2d-1}\le4^m$, including odd $m$.
- V. Chvátal, *A Glorious Beginning*, NDMI107 (2020),
  [§2, p. 3](https://kam.mff.cuni.cz/~chvatal/bertrand.pdf#page=3), (7),
  states $P(m)<4^m$ for every positive integer $m$.
  Taking $m=\lfloor x\rfloor$ gives the required bound for every real
  $x\ge2$. The application uses $x=2y^2$. As a separate check on (1),
  primes in $(d,2d]$ for $d\ge2$ divide $\binom{2d-1}{d}$ since $2d$ is
  composite. The two equal central coefficients together fall short of
  $2^{2d-1}$, so their individual size is below $4^{d-1}$.
- S. Ramanujan, *A proof of Bertrand’s postulate*, J. Indian Math. Soc.
  11 (1919), 181–182, Paper 24 edition,
  [p. 264](https://ramanujan.sirinudi.org/Volumes/published/ram24.pdf#page=2),
  (14) and (17). For real
  $x>300$, (14) gives $\nu(x)-\nu(x/2)>x/6-3\sqrt x$, with
  $\nu(x)=\sum_{p\le x}\log p$. Division by $\log x$ bounds the count in
  $(x/2,x]$ from below since each contribution is at most $\log x$.
  Equation (17) gives this count bound directly. For $x\ge126^2$,
  $x/42\ge3\sqrt x$, giving at least $x/(7\log x)$ primes. This covers
  both $x=2y^2$ and all the dyadic blocks used below. It also implies
  arbitrarily large primes for the reduction.

For an independent check of the eventual prime count, put
$n=\lfloor x/2\rfloor$.
The central binomial coefficient is at least $4^n/(2n+1)$. In it the exponent
of $p$ is the sum of $\lfloor 2n/p^j\rfloor-2\lfloor n/p^j\rfloor$ over
$j\ge1$. Each summand is zero or one, so primes up to $\sqrt{2n}$ account
for at most $(2n)^{\sqrt{2n}}$. Larger primes have exponent at most one,
and those in $(2n/3,n]$ have exponent zero for large $n$. The remaining
primes at most $n$ cost at most $4^{2n/3}$ by the product bound. Each prime
in $(n,2n]$ lies in $(x/2,x]$ since $n+1>x/2$ and $2n\le x$. Thus the
logarithmic weight in $(x/2,x]$ is at least

$$
\frac n3\log4-\sqrt{2n}\log(2n)-\log(2n+1).
$$

Divided by $x$ this tends to $\log4/6>1/7$. This verifies the eventual
inequality used by Li independently of the precise ranges of the external
displays. The other tools are elementary integer factorization and coprimality,
finite geometric sums, the Chinese remainder theorem and elementary real
inequalities. No conjecture about primes in shorter intervals enters.

## Weakest steps

### 1. Enough mass with enough columns, uniformly in the numerator

I tried losing both end blocks and taking the smallest allowed numerator.
Put $t=\log_2 y$. For $j=\lceil8t+1\rceil,\ldots,\lfloor9t\rfloor$ the
entire interval $(2^{j-1},2^j]$ lies inside $(y^8,y^9]$, including the
case of equality at an endpoint. Its reciprocal mass is at least
$1/(7j\log2)$. Integrating $1/s$ from the first index to one past the last
gives a lower bound for the sum of $1/j$ of at least
$\log(9t/(8t+2))$. The limiting lower bound after division by $7\log2$
exceeds $0.024$. Indeed $\log(9/8)>2/17$ by
$\log z>2(z-1)/(z+1)$ for $z>1$, and $\log2<7/10$ by the positive series
for $\exp(7/10)$. Thus even $20/833>0.024$ is a lower estimate for the
limit. This leaves room for $c_U=1/50$.

Reduce $a/b$ first. For a small target $\tau$ the reduced denominator exceeds
one. Write $B$ for its prime divisors and $W$ for the primes in
$(y^2,2y^2]$. With $y>\max B$, all primes of $B$ lie below $W$. In
$V=\{2\}\cup B\cup W$ a repeated $2$ is counted once. Put
$H_V=\sum_{v\in V}1/v$. At $x=2y^2$ the count gives
$|W|\ge y^2/(8\log y)$ as soon as the count applies and
$2\log y\ge7\log2$. Since $|W|\le y^2$, we have

$$
\tfrac12\le H_V\le C_b:=\tfrac32+\sum_{p\mid b}1/p,\qquad
e^{y^2/4}<\prod_{v\in V}v\le2b\,16^{y^2}.
$$

The lower product bound uses $w>y^2$ in every test row. The upper uses
$P(2y^2)$ and permits overcounting $2$.

For a prefix $U$ of the primes in $(y^8,y^9]$, half the mass is
$\mu=(H_V/2)\sum_{u\in U}1/u$.
Half the final mass is at least $c_U/4=1/200\ge2\tau$. Each increment is
less than $C_b/(2y^8)<1/(2b)\le\tau/2$ eventually. Thus the last prefix
with $\mu\le\tau$ contains a prime and has a successor, even if a prefix
hits $\tau$ exactly. This gives $0\le\tau-\mu<H_V/(2y^8)$ and
$2\mu\ge\tau$. Since $\sum_U1/u=2\mu/H_V\le|U|/y^8$,

$$
|U|\ge\tau y^8/H_V\ge y^8/(bC_b).
$$

All bounds remain valid with the original $b$ in the uniform estimates if
reduction shrinks the denominator. This resolves the apparent dependence
of the threshold on $a$ without requiring $b$ to vary with $y$.

### 2. Can two column labels both retain substantial weight?

Fix the tuned prefix with last prime $Y$, the row residues $\xi_v\bmod v$
and a prime $u\in U$. A column label $\zeta\bmod u$ has weight equal to
the product over $v$ of $|\cos(\pi J_v/(uv))|$, where $J_v$ has residues
$\xi_v$ and $\zeta$ modulo $v$ and $u$. Write $S_u$ for the sum of these
weights over the $u$ labels. For two distinct labels choose a
balanced nonzero difference $s$ modulo $u$. In row $w$ the two numerators
differ by $wk$ for an integer $k$ with $wk\equiv s\bmod u$. Their phase
difference modulo one is $s\bar w/u$. No assumptions about other columns
are needed. I tried allowing the difference to be very near zero modulo one
in many rows, including through negative representatives.

Write $\delta=1/(400\log y)$. If this distance is at most $\delta$, then a
balanced $t$ satisfies $|t|\le\delta u$ and $tw=s+u\ell$. The integer
$\ell$ belongs to $[-2\delta y^2-1/2,2\delta y^2+1/2]$, with at most
$4\delta y^2+2$ choices. Even $\ell=0$ gives a nonzero right side, since
$u\nmid s$. For a fixed $\ell$ its absolute value is at most
$u(2\delta y^2+1)\le y^{11}$ eventually. Six distinct possible $w$ would
force divisibility by a product exceeding $y^{12}$. Thus at most

$$
5(4\delta y^2+2)=y^2/(20\log y)+10\le y^2/(16\log y)\le |W|/2
$$

rows can hide the difference. The middle comparison needs only
$y^2/\log y\ge800$. This is uniform in $s,u$ and every row assignment.

For distance $r$ to an integer, $|\cos\pi x|^2\le1-4r^2\le e^{-4r^2}$
by the sine chord on $[0,1/2]$, including both endpoints. In each of the
remaining rows the distances $r,r'$ satisfy $r+r'>\delta$ by the circle
triangle inequality. Even if the larger distance alternates between labels,
$r^2+(r')^2>\delta^2/2$. Hence the product of the two column weights is
at most $\exp(-|W|\delta^2/2)=\varepsilon^4\le\varepsilon^2$ for
$\varepsilon=\exp(-|W|\delta^2/8)$. Two weights strictly above
$\varepsilon$ are impossible. If one label has every test distance at most
$\delta/2$, the other alone has at least $|W|/2$ distances above $\delta/2$,
so its weight is at most $\varepsilon^2$. Equality at the heavy threshold
belongs to the light labels. Finally

$$
-\log\varepsilon\ge
\frac{y^2}{10\,240\,000\log^3 y}
\ge\frac{y^2}{20\,000\,000\log^3 y}.
$$

Consequently $y^d\varepsilon\to0$ for every fixed $d$.

### 3. Can large column weights evade coherence?

Let $d_a=1/(8y^2)$. In one column choose, for each row, the balanced lift
$J_v$ of the simultaneous residues modulo $v,u$. The distance is exactly
$|J_v|/(uv)$, including a half-period tie. If every distance is at most
$d_a$, then $|J_v|\le u/4$ by $v\le2y^2$. All lifts have the same
residue modulo $u$, and their differences have magnitude at most $u/2$.
They must coincide. Row $2$ forces their common integer to have magnitude
at most $u/(4y^2)\le y^7/4$. Thus one such label in even one column
certifies coherent rows.

Taking the contrapositive, for incoherent rows **each** label of **each**
column has some bad row. That row need not be fixed across the labels.
With $z=d_a^2=1/(64y^4)$, every weight is at most $e^{-2z}$. By step 2
there is at most one weight above $\varepsilon$, including the possibility
of none. Therefore

$$
S_u\le e^{-2z}+Y\varepsilon\le e^{-z}.
$$

Indeed $e^{-z}-e^{-2z}=e^{-2z}(e^z-1)\ge z/2$ for small $z$, whereas
$Y\varepsilon\le y^9\varepsilon=o(y^{-4})$. This accounts for the whole
column, even when the best residue differs in every column.

## Strongest attack

I tried concentrating many large Fourier coefficients just outside the
cutoff. The rows of $M=y^7+1$ cannot be coherent, since
$\prod_Vv>2y^7+1$. Yet taking $M\bmod u$ in every column makes all test
phases tiny. Using only $u\le y^9$ in row $2$ gives a lower bound on
the distance of order $y^{-2}$. A bound on a single coefficient would
give no useful control over the number of label vectors.

For this example the row-$2$ distance is $M/(2u)>1/(2y^2)$ for large $y$.
To allow arbitrary changes of label, I checked the sum again via pairs.
For fixed incoherent rows and fixed $u$ write $F_i$ for the individual
weights and $S=\sum_iF_i$. Steps 2 and 3 give

$$
S^2=\sum_i F_i^2+\sum_{i\ne j}F_iF_j
\le e^{-2z}S+Y^2\varepsilon^4.
$$

If $S>e^{-2z}$, then $(S-e^{-2z})^2\le Y^2\varepsilon^4$, giving the
needed loss even under this alternative count. Fixed rows leave a Cartesian
product of column choices by the Chinese remainder theorem. Thus the log of
the bound for **all** incoherent vectors is at most

$$
\log(2b)+y^2\log16-\frac{y^4}{64bC_b}.
$$

This tends to $-\infty$ for every fixed $b$, so case III costs at most $1/4$
eventually. The argument permits an adversary to optimize the labels
independently.

I also tried making many mismatches on coherent rows while the all-matching
product was very small. For $|M|\le y^7$ the matching test distance is at
most $y^{-3}\le\delta/2$ eventually. Step 2 bounds the sum $R_u$ of the
other weights by $Y\varepsilon$. Marking one mismatched column and allowing
all choices elsewhere bounds the mass for these rows by

$$
\sum_{u\in U}R_u\prod_{u'\ne u}S_{u'}
\le |U|Y\varepsilon(1+Y\varepsilon)^{|U|-1}.
$$

Multiple mismatches are overcounted in the safe direction. This requires
neither a lower bound on the matching product nor subtracting one from an
upper bound on the sum. The proof's exact expansion over nonempty mismatch
sets gives the same required estimate. There are at most $3y^7$ choices
of $M$, and $|U|,Y\le y^9$, so case II costs at most
$3y^{25}\varepsilon\exp(y^{18}\varepsilon)=o(1)$, hence at most $1/4$.

## Composition and application

**Exact count.** Both sides of the graph are disjoint sets of primes.
Unique factorization makes the map $(v,u)\mapsto vu$ injective. With
$L=\prod_{p\in V\cup U}p$ we have $b\mid L$ by squarefreeness and $vu\mid L$
for every edge. Thus $L(\sigma(S)-\tau)$ is an integer for any subset
sum $\sigma(S)=\sum_{n\in S}1/n$ of the edge set $A$. Summing its
character over one complete residue system gives $L$ if this integer is a
multiple of $L$ and zero otherwise, by the finite geometric series.
For $e(x)=\exp(2\pi i x)$ put $\phi(h)=2^{-|A|}\prod_{n\in A}(1+e(h/n))$.
Expanding the two choices per edge gives the exact count $N$ of subsets
whose sum is congruent to $\tau$ modulo one via

$$
\frac N{2^{|A|}}=\frac1L\sum_h e(-h\tau)\phi(h).
$$

The function $|\cos\pi x|$ is periodic modulo one, so each absolute factor uses
only the pair of row and column residues. The Chinese remainder theorem
enumerates all these labels jointly once, proving the product of column
sums used above. The row product exceeds $2y^7+1$, hence no two permitted
integers $M$ share the same rows. Agreement on all columns then forces
$h=M$ in $(-L/2,L/2]$. Conversely every such small $h$ matches. For even
$L$ the unpaired endpoint $h=L/2$ lies outside this range of small $h$.
In fact $h/(2u)$ is a half-integer since $L/(2u)$ is odd, so $\phi(h)=0$.

**Signs and size.** On the small frequencies use actual fractions
$M/(uv)$ in the half-angle formula. Reducing them first modulo one could
change a cosine sign. Their magnitudes are below $1/(2y)$, so the cosine
product $P_M$ is positive and even. The phase is $e(M(\mu-\tau))$ after
multiplication by the target character. Opposite frequencies contribute
$2P_M\cos(2\pi M(\mu-\tau))$ before division by $L$. The angle is bounded
by $\pi C_b/y<\pi/2$ eventually. This only uses an upper bound on the
tuning error. The zero term contributes $1/L$. Taking real parts and
deducting both minor sums with the same normalization yields
$N/2^{|A|}\ge1/(2L)>0$.

**Equality and distinctness.** Every subset sum lies in
$[0,2\mu]\subseteq[0,1/2]$, and $0<\tau\le1/400$. A congruent sum differs
from $\tau$ by an integer strictly between $-1$ and $1$. Thus it equals
$\tau$ and the subset is nonempty. All inequalities hold simultaneously
for every sufficiently large integer $y$ depending on $b$. The thresholds
are effective by the explicit count, integral bounds and polynomial versus
exponential estimates. No numerical threshold is needed.

For any original positive target in lowest terms, choose a prime
$q\nmid ab$ large enough for $x=a/(bq)\le1/400$. The new denominator is
squarefree. This works also for $b=1$. Choose $q$ integers above the one
threshold for $bq$, each next integer larger than the preceding one's
$9/8$ power. Only finitely many choices are needed. The larger prime of
each selected semiprime belongs to its own disjoint interval. Even if that
prime occurs later as a smaller factor, two equal semiprimes would require
identical larger factors. The union therefore sorts into the required
strict order and sums to $qx=a/b$.

**Other ranges in the outline.** At the optional cutoff between $y^7/4$
and $y^8/(2H_V)$, step 3 still gives coherence. The cutoff is at most
$y^8$, so $u>y^8$ keeps all small-frequency cosines positive, the tuning
bound gives phase angle at most $\pi/2$, and matching test distances are
at most $y^{-2}$. The larger polynomial count of coherent rows is harmless.

For the outline's fixed $k>3$ and $0<\lambda<1$, the same full-block sum
has limiting lower bound $\log((k+\lambda)/k)/(7\log2)>0$. Take any
smaller positive $c_U$ and the corresponding $\eta$. For
$y^{2k}<u\le y^{2k+2\lambda}$ take cutoff $y^{2k+2\lambda-2}$, rounding
down for integer frequencies. Row $2$ forces at most one quarter of this
real cutoff. The angle and tuning bounds are $O_b(y^{2\lambda-2})$ and
the matching test bound is $y^{2\lambda-4}$. The divisor count uses at
most $D=\lceil k+\lambda+1\rceil$ primes above $y^2$ per integer of size
at most $y^{2k+2\lambda+2}$. With $\delta=1/(128D\log y)$ the exceptional
count is at most $y^2/(32\log y)+2D\le |W|/2$ eventually. The resulting
$\varepsilon$ still beats fixed powers. Case III gains an exponent at
least $y^{2k-4}/(64bC_b)$, which dominates $y^2$. The disjoint intervals
can again be chosen recursively. These checks require fixed parameters
and do not extend the argument to their boundary values.

## Checklist

1. **Quantifiers and scope — survives.** The small-target estimates hold
   eventually for every integer $y$ at fixed $b$. The final assertion
   covers every target, with no density exception or limit-subsequence
   inference. Endpoints, reduction, $b=1$ and the possible repeated prime
   $2$ are addressed above.
2. **Circularity — survives.** The small-target construction uses no
   representation assumption. Prefix selection ends within a finite list,
   and the final split needs exactly $q$ choices. The prime-product
   induction decreases its argument.
3. **Model and convention changes — survives.** The subset expansion and
   residue bijections are exact, and the mass bound transfers congruence
   to equality. No relaxed convergence or model-class classification is
   invoked.
4. **Finite and statistical overreach — survives.** The uniform subset
   average counts actual subsets. Factoring finite sums uses the full
   Cartesian product. There is no inference from sampling, correlation,
   density, finite examples or a probabilistic heuristic.
5. **Uniformity — survives.** $C_b$ and $\tau\ge1/b$ control dependence
   on the target. The divisor estimate is uniform over labels. The
   optional exponents are fixed. Only finite sums are interchanged.
6. **Extremal conclusions — no sharpness claim.** The last admissible
   prefix exists, is attained and has a successor. No claimed infimum,
   supremum or optimum constant needs extrapolation.
7. **Consequences and composition — survives.** The bounds on both sides
   of the graph, tuning, complete frequency partition, two absolute sums,
   positive count, equality and collision-free union supply each required
   clause. The necessity remark requires the reduced-denominator reading
   explained above.
8. **Computation — inapplicable.** All estimates were derived analytically.
   There is no numerical enclosure, iteration cap, test harness, failure
   exit or machine-certified range.
9. **Reproduction — inapplicable.** There are no coverage counts,
   executable instructions or cached gate results to rerun.
10. **Source and verdict fidelity — survives within the supplied text.**
    The theorem answers the supplied Statement in full. The route describes
    the small-target graph and the transfer correctly. The exact source
    displays and the missing small primes in (3) are addressed above.
    There are no verifier quotations in the subject. No external ruling
    supplies a premise.

## Verdict and limitations

**refutation-failed.** The written proof establishes the full affirmative
answer under the stated conventions. The qualification about necessity for
unreduced fractions affects the explanatory sentence alone. The conclusion
rests on the extracted written mathematics. This review does not certify
transcription against the online originals, historical or website commentary,
a formal proof or any unexamined version. I make no grade, acceptance or
tier determination.
