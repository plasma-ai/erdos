---
name: problems/divisors/E0143/claims/evidence/verify/whole_claim/report
title: "Independent adversarial review of Problem 143"
desc: |
  The independent review on 22 December 2026 returned refutation-failed for
  both written claims, including corrections in the second proof.
created: 2026-12-22T04:42:27Z
updated: 2026-12-22T04:42:27Z
---

# Independent adversarial review of Problem 143

***

## Subject and independence

The reviewer is a fresh GPT-6 mathematical reviewer, separate from
authorship, construction, prior use and grading. The examination was on
2026-12-22 UTC, using the extraction frozen at 04:21:45 UTC that day. The
mathematical context available was the assigned frozen packet alone. I read
its subject and review contract, the specified statement and proof texts, and
the literature inputs to the depths given below. I had no pre-existing work
on these arguments, private explanations, sibling opinions, searches outside
the packet or substantive communications about the proofs. I used the copies
as supplied, without changing them. I did not inspect repository history,
standing prose, earlier verification, formalization or executable evidence.
There was no excluded exposure.

The supplied reading copies were labeled `subject.md` and `verification.md`
for the extraction and contract, `ap.pdf` and `kll.pdf` for A and B, and
`primes.pdf`, `km.pdf` and `kmy.pdf` for the three supporting texts [20]–[22]
respectively. These are packet labels. The sources are identified below by
their native locations or published versions. The native texts are the
Statement in `wiki/problems/divisors/E0143/_index.md` lines 25–42 and the
Claims in `wiki/problems/divisors/E0143/claims/2026_10_02_apicella.md` lines
33–61
and `wiki/problems/divisors/E0143/claims/2025_02_13_koukoulopoulos_lamzouri_lichtman.md`
lines 32–50. The subjects include the following written proofs.

- **A.** Mattia Apicella, *A rational counterexample to the
  reciprocal-logarithmic assertion in Erdős problem 143*, 2 October 2026,
  `paper/erdos143-candidate.pdf` in the cited source. I read the supplied
  extract of §§1–7 and the choices in §§8.1–2, covering Definition 1.1,
  Theorems 1.2 and 2.1 and (1.1), (1.3)–(1.5). The abstract, excluded
  commentary and later sections are outside review. The extract ends on
  numbered page 13. The description of the complete document as 15 pages
  cannot be checked from this cut.
- **B.** Koukoulopoulos, Lamzouri and Lichtman (KLL), *Erdős's integer
  dilation approximation problem and GCD graphs*, arXiv 2502.09539v1, Theorem
  1 on p. 2 and proof through §11,
  from `library/divisors/koukoulopoulos_2025_erdos_s_integer_dilation_approximation_problem/`.
  The application uses the strict cutoff in the native question. The extra
  remarks on rates, related problems and history are not premises.

The targets use ordered distinct pairs, positive integer multipliers
including 1, distances at least 1, natural logarithms and nonnegative sums
understood by finite subsums. The independent checks are mathematical
derivations in this report. There is no computational leg or executable
input. The permitted external reading comprised the supplied preliminary
edition of *The Distribution of Prime Numbers*, the two papers [21], [22]
identified below and the packet's torus argument. I relied on no native
ledger claim. Neither source theorem uses the other to prove its conclusion.

## A. The reciprocal-logarithmic question

### Restatement

There exists a single countably infinite set of rationals above or equal to 2
with finitely many points in each bounded interval. Every ordered pair of
different members $a,b$ satisfies $|ka-b|\ge1$ for every integer $k\ge1$.
Each $a=m+\eta$ has integer $m\ge1$ and $0<\eta\le m^{-12}/2$. There are
strictly nested finite subsets $F_R$, $R=1,2,\ldots$, with this union and
with $W(F_R)\ge R/576$, where $W$ sums $w(x)=1/(x\log x)$. Thus $W$ of the
union is infinite, disproving the first proposed universal implication.

### Premises and coverage

I checked the following classical interfaces in Koukoulopoulos, *The
Distribution of Prime Numbers*, supplied author's preliminary version,
against Apicella §2.

- Ch. 4, Theorem 4.6, and Ch. 11, (11.1). An absolutely convergent Dirichlet
  series of a multiplicative function factors over prime powers. In
  particular, at $s=1+t>1$, the local factors for $u^{\Omega(n)}\chi(n)$ are
  $(1-u\chi(p)p^{-s})^{-1}$ for $0\le u\le1$, including $u=0$ with first term
  1. I checked the claims and the relevant proof directly. Expansion over
  finitely many primes and passage by domination by $\sum n^{-s}$ suffice.
  The unweighted L-product is nonzero there by summability of the absolute
  local deviations.
- Ch. 10, (10.5). On a finite abelian group, the indicator of equality to $b$
  is the average of $\chi(n)\overline{\chi(b)}$ over its characters. The
  group here is the units modulo $L$, with $\varphi(L)$ characters, extended
  by zero off the units. I checked the statement and the conjugation in
  (2.16). On each cyclic factor this is the finite geometric sum, and direct
  products multiply these identities. Modulus 1 gives a one-element group.
- Ch. 11 opening, (11.1)–(11.2), Theorem 11.1. I checked the statements
  concerning the absolutely convergent product, finite factors
  $\prod_{p\mid L}(1-\psi(p)p^{-s})$ for an inducing character $\psi$, and
  entire continuation for primitive nonprincipal characters. I did not verify
  the general continuation proof. For the exact continuity used here, any
  nonprincipal character sums to zero over each complete period by
  permutation by a unit on which it differs from 1. Its partial sums are
  bounded by $L$. Partial summation from $N$ to infinity bounds the tail by
  $2L N^{-s}$ on real $1\le s\le2$. This proves the needed assertion even for
  imprimitive characters. Neither nonvanishing at 1 nor an unexamined result
  of [4] is needed.

There is no further substantive external premise. The usual integration facts
apply to absolutely summable integrals or to nonnegative series as detailed
below. Primes exceed any finite threshold by the prime divisor argument on a
factorial plus 1. The mention of B gives a consistency check only.

### Weakest steps and independent derivations

**1. The Abel bound and extraction for an arbitrary fixed periodic filter.**
To attack a loss in the local Euler constants, put $z=\chi(p)p^{-1-t}$ and
$S=1-u+u|1-z|^2$. Then $S\ge1/4\ge u(1-u)$, so

$$
 |1-uz|^2=S-u(1-u)|z|^2\ge (1-|z|^2)|1-z|^{2u}.
$$

The product of quadratic losses after inversion is at most
$\prod_{n=2}^M(1-n^{-2})^{-1}=2M/(M+1)$ for primes up to $M$. For the
principal character use $(1-x^2)^u(1-x)^{-u}=(1+x)^u\le1+ux\le(1-ux)^{-1}$.
Thus the upper comparison for $|G_\chi|$ has factor $\sqrt2$, and the lower
comparison is $G_0\ge(L(1+t,\chi_0)/2)^u$. Since $1/t\le\zeta(1+t)\le1+1/t$,
the latter exceeds or equals $(\kappa_L/(4t))^u$ for sufficiently small
positive $t$ with $\kappa_L=\varphi(L)/L$. The unrestricted upper bound is
$4t^{-u}$ on $0<t\le1$. For $t\ge1$, the tail after 1 is bounded by
$2^{1-t}\sum_{n\ge2}n^{-2}$, uniformly even for $u=1$.

For $u<1$, integration of the unrestricted tail is finite, giving absolute
termwise integration for all characters and the weight $w(n)$. The same
argument with the unrestricted tail at $u=1$ multiplied by $t$ gives
$C_2=\sum_{n\ge2}1/(n\log^2 n)<\infty$. Nonprincipal integrals remain bounded
as $u\uparrow1$ by the preceding continuity and the tail estimate. For the
principal integral keep just $0<t<\epsilon_L$, since the integrand is
nonnegative. After multiplying by $1-u$ the lower bound is
$(\kappa_L/4)^u\epsilon_L^{1-u}-(1-u)\epsilon_L$.
Orthogonality therefore gives normalized lower limit at least $1/(4L)$ per
unit class.

I tested the zero class and classes sharing high prime powers with $L$. With
$g=(b,L)$, $M=L/g$, multiplication by $g$ sends $m\ge2$ in the unit class
$b/g\bmod M$ injectively to the desired class, even when $b=0$, $M=1$.
Additivity of $\Omega$ counts multiplicities even if $g$ and $m$ overlap. The
cost of replacing $\log(gm)$ by $\log m$ is bounded in the whole series by
$(\log g)C_2/g$, killed by $1-u$. The retained coefficient tends to $1/g$,
giving $1/(4gM)$. A missing $m=1$ cannot hurt the lower bound.

For each fixed $E$ of density $>2/3$ sum these finitely many lower limits.
The result is $>1/6$. The individual level weights $f_r$ are finite by the
series at $u=1/2$. Any tail with every $f_r\le1/6$ gives normalized Abel
contribution at most $1/6$, while the finite prefix gives zero in the limit.
Thus arbitrarily high levels exceed the threshold. Choose $r\ge N\ge2$. All
their labels are at least $2^r$, and proper divisibility strictly increases
$\Omega$. A finite truncation still has weight $>1/6$. This proves exactly
Theorem 2.1, even if intervening levels have zero weight.

**2. Resetting the grid and paying for a whole block.** Store $a=HN/q$ where
$N=GD_i n,\ q=HG-1$. The invariant is that *every* private prime avoids
*every* stored $N$. Hence $D$ can be a power of two times the product of the
distinct $N$'s, at least 48 and coprime to all private primes, with 48
available for the empty start. For $D=tN$,

$$
 |ka-D\ell|=(a/H)|kH-tq\ell|.
$$

Since $tq$ is a unit modulo $H$, this vanishes for some positive $k$ if
$H\mid\ell$ and exceeds 4 for every integer $k$ otherwise. No reduction of
$HN/q$ is implicit. For general rational $a=A/B$, shifting $(\ell,k)$ by
$(A,DB)$ proves periodicity of (4.4), since the multiplier set there is all
of $\mathbb Z$. At reset the precise density is the product over distinct
private primes of $1-1/H$, by the Chinese remainder theorem, exceeding
$99/100$.

For a current-round root $p=HG,\ q=p-1,\ c=p/q$, any $|cDh-D\ell|\le1$
requires $ph-q\ell$ to be an integer congruent to $\ell\bmod p$ of absolute
value at most $\lfloor q/D\rfloor$. Its excluded fraction is at most
$2q/(Dp)+1/p\le3/D$ for $p\ge2D$, simultaneously for every $h=kn$. This bound
remains true if $D,p$ have a common factor. At stage $s$ take exactly the
roots already inserted on this grid. Lift each exclusion to the finite common
product period. Repeated factors do not change fractions. Counting the
private primes just once, including the next, gives density
$>99/100-3s/D\ge37/50>2/3$ for $s\le\lfloor D/12\rfloor$. Thus even maximal
overlap or disjointness of excluded classes does not threaten the lemma.

**3. Finite extension and infinite iteration.** Choose $H$ strictly larger
than all previous $H,N$, than 2 and $D$, and than the reciprocal remaining
budget. This keeps the finite budget strictly positive and preserves all old
exclusions. Now fix the filter. Take the label threshold so
$n\ge2D,\ Dn>4H,\ Dn>\max F+1$ with empty maximum 0. Having obtained $P$, let
$U=D\max P$. A prime $G$ outside the private list can give
$1<c<2,\ p\ge2D,\ q\ge2U^{13}$ and $U/q<1/B_a$ for every old reduced
denominator. No future denominator enters. Then $m=Dn$ moves by
$m/q\le m^{-12}/2$, and $cm/H>4$. No private prime divides $G$, $D$ or $n$,
hence none divides their product. In the same round $D$ remains coprime to
them.

For an old source $a$, $ka-m\notin(-1,1]$ and lies in $B_a^{-1}\mathbb Z$.
Thus its negative side is $\le-1$, made smaller by the shift, and its
positive side is $\ge1+1/B_a$, still above 1 after the shift. A new source
beats every old target by more than 1 already at $k=1$. Two distinct labels
in the new block give separation $cD|kn-n'|\ge cD$ in either order. Each
label contributes at least $w(n)/(4D)$ because $cDn\le2Dn$ and $cD\le n$.
Injectivity and block ordering prevent duplicate weight. The gain exceeds
$1/(24D)$ per block and is at least $1/576$ per round since
$\lfloor D/12\rfloor\ge D/24$.

The next round uses only a finite prefix. It can be chosen recursively, or
the optional search in §8.2 can dovetail levels, cutoffs and precision. For
example the positive series for $2\operatorname{arctanh}((n-1)/(n+1))=\log n$
has an explicit geometric upper bound on the remainder, giving converging
rational lower bounds for the finite weights. Strict excess guarantees
termination. Earlier points never move. After $R$ rounds weight is at least
$R/576$. The block minima increase by more than 1, each block is finite and
nonempty, and any two union members occur together at a finite stage
controlling all multipliers. This supplies all the asserted properties of the
same countably infinite union.

### Strongest attack

A positive perturbation can destroy the exact equality $ka-m=1$, and even
strictly larger gaps might approach 1 with $k$. Removing just exact
collisions would fail. At the reset the unit condition gives a gap greater
than 4. On the current grid the closed forbidden residue interval discards
equality too. The fixed denominator lattice then gives a uniform margin on
the dangerous side for each old source, and only finitely many sources need a
simultaneous bound. This attack fails without requiring a lower bound uniform
across rounds.

### Checklist for A

| Item | Finding |
| --- | --- |
| Quantifiers, almost all versus all | Satisfied. The extraction needs arbitrarily high good levels only. Every selected pair and every positive multiplier is covered, including endpoints. |
| Circularity and termination | Satisfied. The positive budget and finite extension reestablish all hypotheses at each prefix. No infinite filter or prior divergence is used. |
| Models, conventions and entailment | Satisfied. Abel averages imply actual finite primitive sets by the tail contradiction. The rational shifts and ordered-pair proof transfer them to the specified real system. There is no axiom extension to classify. |
| Finite or statistical overreach and exceptions | Satisfied. Residue counts are exact, the union bound needs no independence, and no nonunit class or exceptional level is discarded to claim an all-level estimate. |
| Uniformity and inventories | Satisfied. All modulus-dependent limits precede the next choice. The Euler losses and per-round gain are absolute. Every simultaneous inventory of constraints is finite. |
| Extrema | Satisfied. Nonempty finite maxima exist as used. The supremum of the finite weights is infinite by the displayed lower bounds. No optimal constant is claimed. |
| Consequences and composition | Satisfied. The extension preserves every old point, near-integer bound and exclusion, and gives strict nesting, local finiteness and divergent weight. No clause relies on B. |
| Computation, certified bounds and failing inputs | Inapplicable. There is no numerical certificate or harness. The optional enumeration is justified analytically. |
| Reproduction, cached gates and rerun claims | Inapplicable. No computational evidence, gate or coverage count is used. |
| Source and verdict fidelity | Satisfied for the mathematics and source identification, with the page-count limitation above. No previous verdict is quoted or used. |

**Verdict for A — refutation-failed.** This includes the written selection
theorem and its repeated use. It refutes the convergence implication in the
question.

## B. The logarithmic-density question

### Restatement

Let $A\subset(1,\infty)$ be any countably infinite set satisfying the same
spacing condition for all ordered distinct pairs and all positive integer
multipliers. For every $\epsilon>0$ there exists $n_0$ such that for every
$n\ge n_0$ the sum over $a\in A,\ a<n$ of $1/a$ is at most $\epsilon\log n$.
In fact the inclusive real cutoff tends to zero after normalization. The
source result under review is that for any discrete $A\subset\mathbb R_{>0}$
with positive limsup of $\sum_{a\in A\cap[1,x]}1/a$ divided by $\log x$,
**every** positive tolerance admits distinct $a,b\in A$ and an integer
$n\ge1$ with $|na-b|$ strictly below it. No rate is part of the claim.

### Premises and reading depth

I checked the statement and proof of the KLL theorem through §11,
distinguishing the substantive argument from premature equalities and
incorrect expressions as specified below. KLL's Theorem 1 is the object of
this review, not a black box. There are no standing-dependent local premises.
The external texts have the following roles.

- Koukoulopoulos, *The Distribution of Prime Numbers*, author's preliminary
  edition, [20]. I checked the statements of Theorems 1.10, 14.2, Exercise
  14.5(a)–(b), the sieve axioms and Theorem 18.11(a). The specific uses are
  proved below. I have not audited the book's general proofs. Theorem 1.10
  for $C^1$ functions on $[y,z]$ gives the sum on $(y,z]$ as the integral
  minus the endpoint change of $\{t\}f(t)$ plus the integral of $\{t\}f'(t)$.
  KLL uses the linear case only. Theorem 14.2 and Exercise 14.5(b) give, for
  multiplicative $0\le f\le\tau_k$, $x\ge2$,

$$
  \sum_{n\le x} f(n)\ll_k x\exp\sum_{p\le x}(f(p)-1)/p,\qquad
  \sum_{n\le x} f(n)/n\asymp_k\exp\sum_{p\le x}f(p)/p.
$$

Here $f(1)=1$. The zero function, if admitted, gives a trivial upper bound
and is unnecessary for any lower estimate.

- [20] Axioms 1 and 2 require square-free divisor counts $A_d=X\nu(d)/d+r_d$
  for the sifting primes, multiplicative $\nu$, $\nu(p)<p$, and the inverse
  product over $u<p\le v$ of $1-\nu(p)/p$ bounded by
  $(1+C/\log u)(\log v/\log u)^\kappa$, for $3/2\le u\le v\le y$ with $y$ the
  largest sifting prime. Theorem 18.11(a) gives sifted count
  $X\prod(1-\nu(p)/p)$ with relative error $O_{\kappa,C}(s^{-s/2})$ and
  additive error $O(\sum_{d\mid P,\ d\le y^s}|r_d|)$ for $s\ge1$, with $P$
  the prime product. No part (b) or distribution level is needed. Here the
  primes are fixed as $T$ tends to infinity. The elementary finite
  calculation below supplies the asymptotic as well.
- Koukoulopoulos and Maynard, *On the Duffin–Schaeffer conjecture*, arXiv
  1907.04593v3 [21]. I consulted definitions and estimates in §§6, 10–11, in
  particular Defs. 6.1, 6.4–6.6 and Lemmas 6.7, 10.1, 11.1–3 and 11.5. This
  is a comparison of statements and parts of proofs. With their integer
  vertices and exponent 10, the deletion threshold is $9\delta/10$, the
  two-small-sets exponent is $9/5$ and quality includes extra Euler factors.
  No such result is applied unchanged. KLL needs the general-exponent bounds
  proved below.
- Koukoulopoulos, Maynard and Yang, *An almost sharp quantitative version of
  the Duffin–Schaeffer conjecture*, arXiv 2404.14628v2 [22]. I checked §8
  definitions and iteration statements, §11's weight and partition estimates
  and Corollary 11.8, §§13–14 including Lemmas 13.1–2 and 14.1–2 and
  deductions of Propositions 8.1 and 8.3, and Lemma 15.1, especially Case 2
  and (15.10)–(15.15). I checked the proof arguments for the consumed
  inequalities by rederiving them with KLL's hypotheses below. The remaining
  paper is not proof-reviewed. In [22] the vertices and valuations are
  integral and nonnegative respectively, and quality has the additional
  factors $(1-{\bf1}_{f=g\ge1}/p)^{-2}(1-p^{-1-\tau/4})^{-3}$. Thus the
  original quality conclusions alone would **not** imply the ones needed
  here. The precise alternatives, thresholds and replacement loss estimates
  are given in the graph derivation. [22]'s anatomical estimates and the
  results of [16], [19] are motivations, not extra assumptions.
- I did not read Haight [17], the second-moment citation [18], the source for
  (1.7), Sperner [24] or other texts outside the packet. I prove their needed
  specializations directly. This includes the passage from the torus to the
  actual events. There is no assumption of independence of a family of
  overlaps.

#### Elementary bounds used throughout B

Here are independent justifications so that no additional prime estimate or
exercise is left implicit. For $t\ge2$, $\sum_{p\le t}\log p\ll t$ follows by
dyadic summation of the bound from
$\prod_{n<p\le2n}p\mid\binom{2n}{n}\le4^n$. Use integer powers of two for the
enclosing intervals. Counting prime powers in
$\log(\lfloor t\rfloor!)=t\log t+O(t)$, the floors cost
$O(\sum_{j\le\log_2 t}t^{1/j})=O(t)$, and powers $j\ge2$ in the main term
cost $O(t\sum_p\log p/(p(p-1)))=O(t)$. Hence
$\sum_{p\le t}\log p/p=\log t+O(1)$. Partial summation gives
$\sum_{p\le t}1/p=\log\log t+c_0+O(1/\log t)$, since the integrated error has
convergent tail $O(1/\log t)$. Thus $\prod_{p\le t}(1-1/p)\asymp1/\log t$,
with the corresponding relative $O(1/\log t)$ estimate after including the
constant. These are the Mertens estimates needed here.

For the harmonic upper bound, take the full Euler product through $x$. The
terms with powers $\ge2$ cost $O_k(p^{-2})$ per prime since
$\tau_k(p^j)=\binom{k+j-1}{j}$. For the lower bound take only square-free
products from $p\le x^b$ with weights $f(p)/p$. The full mass is
$\asymp_k\exp\sum_{p\le x^b}f(p)/p$, and the mass with $n>x$ is at most this
full mass times

$$
 \frac{\sum_{p\le x^b} f(p)\log p/p}{\log x}\le kb+O_k(1/\log x).
$$

Choose $b=1/(4k)$. The missing primes change the exponential by a bounded
factor from Mertens, and bounded $x$ is covered by the term 1. This proves
the lower estimate of Exercise 14.5 even with the square-free restriction.
For the ordinary sum, multiply by $\log x$ and split into weights $\log(x/n)$
and $\log n$. The former costs $O(x\sum_{m\le x}f(m)/m)$. For the latter
extract $p^j\Vert n$, drop coprimality by positivity and use
$\sum_{p^j\le t}j f(p^j)\log p\ll_k t$.
Indeed $j=1$ follows from the dyadic bound, and the remainder is
$O_k(\sqrt t(1+\log t)^{k+1})=O_k(t)$. This gives the same cost and proves
the specialization of Theorem 14.2. Thus KLL Lemma 3.2 holds uniformly over
this class of functions.

#### The primitive-set estimate, KLL §4

For $z\ge y\ge2$ put $L=\sum_{p\le y}f(p)/p$. For each $a$ in the primitive
set in $[z/y,z]$, multiply by square-free $m\le y$. With weights
$f(a)f(m)/(am)$ the total in the interval $[z/y,zy]$ is at least a constant
times $e^L\sum f(a)/a$. For an upper bound, allow all square-free $m=n/a$ in
that interval. Each product of weights before division by $n$ is at most the
multiplicative $g(n)$ with $g(p^j)=\max(f(p^j),f(p)f(p^{j-1}))$. Both $g(n)$
and $g(n)2^{\omega(n;y^2)}$ are divisor-bounded with parameter depending only
on $k$. In fact their prime-power bounds are $\le2k\tau_k(p^j)$ for $j\ge1$,
dominated by $\tau_{2k^2}(p^j)$ by comparing binomial factors.

The quotients $m$ correspond to incomparable subsets of the $d=\omega(n;y^2)$
primes dividing $n$ up to $y^2$. A uniformly random ordering of the $d$
primes has at most one such initial segment. A size-$i$ subset occurs with
probability $1/\binom d i$. Adding these probabilities bounds the count by
the largest binomial coefficient. That coefficient is $\ll 2^d/\sqrt{d+1}$ by
the central binomial product $\binom{2j}j/4^j=\prod_{i\le j}(1-1/(2i))$ and
the odd case by addition. Split at $d=L+1$, giving either $2^d/\sqrt{L+1}$ up
to an absolute constant or $2^{L+1}$.

For either multiplicative weight $F=g$ or $g2^{\omega(\cdot;y^2)}$, the
harmonic sum over the interval is

$$
 \ll_k\frac{\log y}{\log z}\exp\sum_{p\le zy} F(p)/p .
$$

When $y\le\sqrt z$ this follows by partial summation from the first estimate
of Lemma 3.2 as $\log t\asymp\log z$ throughout. For $y>\sqrt z$ use the full
harmonic bound, which also covers a lower endpoint of 1. Mertens bounds all
prime-factor contributions from $(y,y^2]$ and $(z,zy]$ in the exponent by
$O_k(1)$. Writing $B=\sum_{y<p\le z}(f(p)-1)/p$, the upper bound for the
counted weight is consequently

$$
 \ll_k e^B\left(e^{2L}/\sqrt{1+L}+(2e)^L\right)\ll_k e^{B+2L}/\sqrt{1+L}.
$$

Divide by $e^L$ and use $L=\log\log y+\sum_{p\le y}(f(p)-1)/p+O(1)$. The
$O(1)$ is missing in the last equality on p. 23, but the argument uses only
comparability after exponentiation. This proves Theorem 4.1.

For Corollary 4.2, $1\le f\le\tau_k,\ 3\le y\le z,\ Q\le y^C$, insert the
coprimality indicator. Missing primes $p\mid Q,\ p>y$ contribute $O_{k,C}(1)$
by Mertens up to $y^C$. The exponential thus saves $\ll_{k,C}\varphi(Q)/Q$
relative to the unrestricted one. Splitting at $\log y$ gives
$\sum_{p\mid Q}1/p\le\log\log\log y+O_C(1)$ for large $y$, since
$\omega(Q)\ll_C\log y$. This leaves $1+L\gg_{k,C}\log\log y$, also on the
bounded range. Taking $f=1,\ z=q x,\ y=x$ in Theorem 4.1 proves precisely the
version of (1.7) needed in §2 for $[q,qx]$. This deduction does not use
Theorem 1.

### Weakest step 1. Transferring overlaps and choosing a finite family

**Exact events.** If the conclusion of Theorem 1 fails for some tolerance,
shrink it to $\epsilon\le1$. Already $n=1$ forces $\epsilon$-spacing, even
under the weakest interpretation of discrete. Removing the part below 2
therefore costs bounded reciprocal mass on $[1,x]$. Scaling the remaining set
by $1/\epsilon$ multiplies its reciprocal sum at $x$ by $\epsilon$ relative
to the old cutoff $\epsilon x$, preserving positivity of the limsup. The
scaled set satisfies (2.2), is 1-spaced and has no integral ratio between
distinct terms. All finite cutoff sums are now finite.

Use the open unit intervals centered at $n\alpha,\ n\ge1$ for $M_\alpha$, and
retain only $P^-(n)>\alpha$ for $N_\alpha$ with $P^-(1)=\infty$. Distinct
centers in each family are at least 1 apart. Write $P_T$ for normalized
Lebesgue measure on $[0,T]$. For fixed $\alpha$, counting surviving residues
modulo $\prod_{p\le\alpha}p$ yields
$P_T(N_\alpha)\to\kappa(\alpha)=\alpha^{-1}\prod_{p\le\alpha}(1-1/p)$. Errors
from clipping end intervals are $O(1/T)$.

For irrational $\alpha/\beta$, the mean of each nonconstant torus character
along $(t/\alpha,t/\beta)\bmod1$ tends to zero by direct integration, as the
frequency $h/\alpha+k/\beta\ne0$ for $(h,k)\ne(0,0)$. The interval of radius
$1/(2\alpha)$ modulo 1 has length $1/\alpha$, and likewise for $\beta$.
Sandwich indicators by continuous functions differing in integral by
arbitrarily little and approximate uniformly by trigonometric polynomials.
For instance convolution with the normalized Fejér kernel
$|\sum_{j=0}^{m-1}e^{2\pi ijt}|^2/m$ works since it has mass 1 and vanishing
mass away from 0. Products then give the joint density $1/(\alpha\beta)$, and
omitting the zero centers costs $O(1/T)$. For rough events use the pointwise
identity

$$
 {\bf1}_{N_\alpha}=\sum_{d\mid\prod_{p\le\alpha}p}\mu_{\rm Mob}(d){\bf1}_{M_{d\alpha}},
$$

valid by disjointness and divisor inversion. Every scaled ratio is still
irrational. The double sum is finite and gives limiting density
$\kappa(\alpha)\kappa(\beta)$. This proves (2.11) and Lemma 2.8 with no
equidistribution uniform in the pair.

The intermediate display (2.15) is false as an exact finite-$T$ identity. The
integrand needs radius $1/2$, and a triangular sum cut at the centers also
needs $O(1/T)$. For $\alpha=\sqrt5,\ \beta=T=2$ the first two rough intervals
overlap in $[0,T]$ although the truncated double sum is empty. The direct
indicator argument proves (2.16) exactly. In (2.12) too, a counted complete
interval whose center is at $T$ can lose half its length. Only its limiting
density is relevant.

**Rational computation.** Write $\alpha>\beta\ge2,\ \alpha/\beta=s/t$ reduced
and nonintegral. Symmetry of height under inversion gives
$R=[\alpha,\beta]=s/\alpha=t/\beta$. For reduced $a/q,b/r$ the gcd removed
from $ar,bq$ is exactly $(a,b)(q,r)$, by checking each prime, so
$R=qr/((a,b)(q,r))$. A diagonal coincidence forces $t\mid m$ for the
$\alpha$-rough multiplier $m$, hence $t>\alpha$ since $t\ne1$. Off the
diagonal the center distance is $|ms-nt|/R\ge1/R$. Thus $R\le1$ gives no
overlap, and diagonal terms require $R>\alpha/\beta$, also proving Lemmas
2.6–7 at their weaker lower endpoint $\beta\ge1$.

For $R>1$, the overlap length for a fixed pair of centers is
$(1-|m\alpha-n\beta|)_+$ before clipping. At most boundedly many boundary
pairs matter by spacing, as required in (3.3). Choose integers $u,v$ with
$ut-vs=1$. For $n>0$ write $n=ks+uj$ where $j\equiv n u^{-1}\pmod s$ is
centered. Then $nt/s=kt+vj+j/s$. Positive overlap needs $|j|<R=s/\alpha<s/2$,
hence $m=kt+vj$ is unique and positive since $n\beta\ge2$. The interval of
$k$'s has length $T/(\alpha\beta R)$. Endpoints $|j|=R$ have zero weight. For
$j=0$, $s,t$ must be respectively $\beta$-rough and $\alpha$-rough and $k$
must be $\alpha$-rough. Dividing this contribution by
$\kappa(\alpha)\kappa(\beta)$ gives at most $O(\log(2\beta)/R)$ when
$R>\alpha/\beta$, as required in (3.8).

For $j\ne0$, put
$Q_1=\prod_{p\le\beta,p\mid st}p,\ Q_2=\prod_{\beta<p\le\alpha,p\mid t}p$. If
$j$ meets either product the appropriate form is identically zero modulo that
prime. At 2 both residue classes are forbidden if $jst$ is odd. Otherwise,
under $(j,Q_1Q_2)=1,\ 2\mid jQ_1$, the forbidden counts for $p\le\beta$ are 1
when $p\mid jQ_1$, 2 otherwise. Indeed a prime dividing $s$ or $t$ leaves one
nonconstant form and one nonzero constant, and the two roots for $p\nmid st$
coincide exactly when $p\mid j(ut-vs)$. For $\beta<p\le\alpha$ just the
second form $kt+vj$ matters, giving 0 if $p\mid t$ and 1 otherwise. This
includes all parities.

For the sieve specialization, encode the two forms by their product modulo
primes $\le\beta$ and the second alone at larger sifting primes, using a
single positive residue representative modulo the prime product and counting
with multiplicities. For any square-free divisor $d$ the Chinese remainder
theorem gives $\nu(d)=\prod_{p\mid d}\nu(p)$ forbidden-root classes
satisfying all the divisibilities, hence count $X\nu(d)/d+O(\nu(d))$, with
$X=T/(\alpha\beta R)$. All local counts are $<p$, at most 2 and at most
$2p/3$. The inverse products satisfy Axiom 2 with $\kappa=2$ by comparison to
$(1-1/p)^{-2}$ up to factors $1+O(p^{-2})$ and the Mertens remainder above.
Thus one may send the sieve parameter to infinity in Theorem 18.11(a) with
bounded total remainder for each fixed pair. More directly, counting the
admissible classes over the full finite period gives
$X\prod(1-\nu(p)/p)+O_{\alpha,\beta}(1)$. The single-form diagonal works the
same way. No simultaneous approximation over growing sifting sets is used.

There is an erroneous extra range in (3.10). The first product on its last
line must run over $2<p\le\beta$ dividing $jQ_1$. For
$(s,t,\alpha,\beta,j)=(12,11,24/11,2,3)$, $R=11/2,\ Q_1=2,\ Q_2=1$, and
exactly one residue mod 2 survives. The printed factor for 3 doubles that
density. The definition of $S$ following (3.11) already uses the correct
range.

**Two bounds for the off-diagonal contribution.** Write
$C=\prod_{2<p\le\beta}(1-2/p)(1-1/p)^{-2}\asymp1$. Direct division by the two
marginal densities gives the limiting off-diagonal ratio

$$
 \frac{2C}{R}
 \prod_{2<p\mid Q_1}\frac{p-1}{p-2}
 \prod_{p\mid Q_2}\frac p{p-1}\cdot S,\qquad
 S=\sum_{\substack{0<|j|\le R\\(j,Q_1Q_2)=1,\ 2\mid jQ_1}}
 (1-|j|/R)\prod_{\substack{2<p\le\beta\\p\mid j}}\frac{p-1}{p-2}.
$$

Here $2<p\mid Q_1$ means $p>2,\ p\mid Q_1$. The factor 2 comes from dividing
the density $1/2$ by $1/4$. No division by $S$ is needed even if it vanishes.

For Lemma 3.3 the unrestricted triangular sum is exactly
$t-1+\{t\}(1-\{t\})/t$ for $t\ge1$, by summing two progressions. Inverting
the coprimality test yields main term $t\varphi(q)/q$ and error
$O(2^{\omega(q)})$. If a rescaled $t$ falls below 1, the sum is empty and its
main term is $O(1)$, sufficient also for (3.13). Part (c) follows from Lemma
3.2 since the prime-power weight for allowed odd primes is $(p-1)/(p-2)\le2$,
and the cumulative exponential error from the excess over 1 is bounded by
$\sum_{p>2}1/(p(p-2))$. Therefore $S\ll R\prod_{p\mid Q_1Q_2,p\le R}(1-1/p)$.
The factors up to $R$ cancel to within $O(1)$ in the product above, and those
remaining contribute at most $O(\exp L(\alpha/\beta;R))$ by taking
logarithms. This proves (3.2) with the diagonal added.

For the sharper bound retain coprimality only to
$Q=\prod_{p\mid Q_1Q_2,p\le y}p,\ y\ge100$. Expand the divisor product as
$\sum_{d\mid j,\ d\mid\prod_{2<p\le\beta}p}f(d)$,
$f(d)=\prod_{p\mid d}(p-2)^{-1}$. For odd $d$ coprime to $Q$, the inner
triangular sum has main term $R/(2d)\prod_{p\mid Q,p>2}(1-1/p)$ and error
$O(2^{\omega(Q)})$. If 2 divides $Q_1$, coprimality supplies the half.
Otherwise substituting $j=2di$ supplies it. The error sum costs
$O(2^{\omega(Q)}\log(2R))$ since $df(d)$ on those square-free divisors is
bounded by $\tau_3$ and its prime excess over 1 costs $O(1)$ in the harmonic
estimate. The positive main sum can be extended to every such $d$ as
$1+f(p)/p=(p-1)^2/(p(p-2))$. Hence

$$
 S\le \left(R/(2C)+O(3^{\omega(Q)}\log(2R))\right)
 \prod_{\substack{p\mid Q\\2<p\le\beta}}\frac{p-2}{p-1}
 \prod_{\substack{p\mid Q\\p>\beta}}\frac{p-1}{p}.
$$

In absorbing inverse factors into the error, each is at most $3/2$ except
possibly the single prime 3. For excluded primes $p>y$,
$\log((p-1)/(p-2))\le1/(p-2)\le(\log3)/p$. The resulting multiplier is at
most $3^{L(\alpha/\beta;y)}$. The error uses $\omega(Q)\le\omega(st;y)$ and
$\omega(Q)\le\beta/2+0.4\log t+O(1)$, counting odd candidates and observing
that $\log p\ge2.5$ except at finitely many primes. With $t=R\beta$,
$\sqrt3<2$ and $0.4\log3<1/2$ absorb the $\beta$-power and logarithm of $R$
respectively. This proves both error choices in (3.1).

Take $y$ larger than all primes of $st$ in place of infinity. When
$R\ge\alpha^2$, $st\le R^3$, so $\omega(st)=O(\log R/\log\log R)$ for large
$R$ by $\omega(st)!\le st$. The error is then $O(R^{-1/2})=O(1/\beta)$, with
bounded values absorbed. For $R\ge10^\beta$, $2^\beta/\sqrt R\ll1/\beta$ as
well. This proves Lemma 2.9. If $L(\alpha/\beta;R)\le1$, (3.2) immediately
gives Lemma 2.12(a). Otherwise the last dyadic $z$ with $L(\alpha/\beta;z)>1$
exists, $R<2z$, and the contribution from $R<p\le2z$ is at most
$\log(\log(2z)/\log(2R))+O(1)$, including $1<R<2$ by a constant. This proves
part (b).

**Mass and quantifiers in §2.** Choose $0<c<1/10$ with $4c$ strictly below
the limsup. There are arbitrarily large integer cutoffs attaining $4c\log x$
by rounding up with slack. Spacing bounds the mass below $x^c$ by
$c\log x+O(1)$, proving (2.19). The minimum $\gamma$ in each rational-ratio
class exists by local finiteness and the lower endpoint. For any finite
prefix of blocks up to $x_j$, take $Q_j$ the maximum of
$10^\beta\beta H(\beta/\gamma_\beta)$ over it. Only finitely many
$\gamma\le x_j$ and $q\le Q_j$ arise. For fixed $\gamma,q$ the numerators $a$
with $\gamma a/q\in A$ are primitive even without a reduction condition by
(2.3). The proved (1.7) bound on $[q,qx]$, multiplied by $q/\gamma$, yields
$o(\log x)$ after this fixed finite sum. Thus the next block can lie above
all preceding blocks, with the old small-denominator elements removed and
mass at least $c\log x_{j+1}$.

If a newer $\alpha=\gamma a/q$ and an older $\beta=\gamma b/r$ have rational
ratio, using reduced representations gives $q>10^\beta\beta H(\beta/\gamma)$.
The reduced denominator of $\alpha/\beta$ is at least $q/r$, hence
$R>10^\beta$. Thus all pairs with $R\le10^\beta$ are internal to one block.
The rough-event mass of each selected block is $\gg c$ by its reciprocal mass
and $\ll\log(1/c)$ by integrating $1/(t\log t)$ using spacing from
$x_j^c\ge e$ to $x_j$. Lemma 2.13(a) concerns sufficiently large $T$ for the
fixed family.

For $J$ blocks fixed, let $K\asymp_c J$ be their total limiting marginal
mass. Lemma 2.14 follows since $\sum_{\beta<\alpha}1/(\beta^2\log\beta)\ll1$
and $\sum_{\alpha>\beta}1/(\alpha^2\log\alpha)\ll1/(\beta\log\beta)$ by
spacing. Thus $E_1\ll_c J$, and $E_2\ll_c J$ by internality and the per-block
upper bound. For $E_3$ the maximal bad dyadic $2^i$ of Lemma 2.12 is included
in (2.24), and adding all qualifying indices only increases the bound. Put
$2^r<R\le2^{r+1}$, so $0\le r\le i$. In block $j$,
$H(\alpha/\beta)<\alpha^3\le x_j^3$ and
$\kappa(\alpha)\ll_c\lambda(\alpha)/\log x_j$ with
$\lambda(\alpha)=1/\alpha$. Proposition 2.15 applied to the full block, which
has both required spacing properties, therefore bounds $E_3$ by a constant
depending on $c$ times

$$
 J\sum_{i\ge0}\sum_{r=0}^i \frac{i+1}{r+1}2^r e^{-2^i}\ll J,
$$

by comparison even with $\sum_i (i+1)2^{i+1}e^{-2^i}$. The proof of that
proposition is checked next.

Consequently the ordered off-diagonal sum has limsup at most $K^2+O_c(J)$, by
doubling the unordered sum and retaining every exceptional class. Add $K$ for
the diagonal. Cauchy–Schwarz applied to the sum of indicators on its support
gives limiting lower coverage at least $K^2/(K^2+O_c(J))$. The denominator is
positive for large $T$. For any prescribed uncovered fraction take $J$
sufficiently large with slack, then $T$ sufficiently large for these finitely
many events. There is no need for a fixed finite sum of probabilities to
diverge as $T\to\infty$, or for an error estimate uniform over a growing
collection. Since $N_\alpha\subset M_\alpha$, the union of the latter has the
required coverage. The disjoint unit intervals around all unselected elements
miss that union by (2.2). Clipping at $T$ costs $O(1)$ by spacing, so the
count is $o(T)$ after allowing the fixed selected elements back. Partial
summation now gives the contradiction to (2.1). This is conditional only on
Proposition 2.15 at this point.

### Weakest step 2. Rational transport and signed graph iterations

**Weighted graphs and transport, §§5–6.** I distinguish the two copies of a
vertex when the vertex sets overlap. For positive weights, write
$m_t=\delta^t\mu(V)\mu(W)=\mu(E)^t/(\mu(V)\mu(W))^{t-1}$ for nonempty graphs.
Empty graphs cost zero and can be dismissed before forming ratios. Finite
maximizers exist. A subgraph increasing $m_t$ has larger density, so the gain
persists for every larger exponent. In a $t$-maximal graph deleting a left
vertex of relative mass $a$ and incident edge fraction $b$ gives
$1-b\le(1-a)^{1-1/t}$, hence $b\ge(1-1/t)a$ by concavity. The singleton case
is immediate. This gives Lemma 5.9 on both sides. A rectangle with vertex
fractions $a,b$ has edge fraction at most $(ab)^{1-1/t}$, proving Lemma 5.12.

For $t>2$ and a right vertex $w_0$, restrict the left side to its neighbors.
This keeps left fraction at least $(1-1/t)\delta$ and density at least
$(1-1/t)\delta$ by the degree estimate. Dropping isolated right vertices
increases or preserves $m_{t-1}$. Thus $m_{t-1}$ of the result is at least
$(1-1/t)^t m_t$ with every required edge to $w_0$ present. This proves both
orientations of Lemmas 5.10–11. On p. 27 mere subgraph containment would not
imply retention of the edges to $w_0$. If maximizing $m_{t-1}$ as there,
missing edges within the chosen sides would strictly increase weight upon
addition, and omission of $w_0$ is impossible since adjoining it with every
incident edge cannot decrease density and strictly increases right mass.

For Proposition 2.15, take a global 4-weight maximizer in the initial graph
on $B,B$, and take its least vertex $\gamma$, swapping sides if necessary.
Use the previous restriction with $t=4$. All retained left vertices $v$
satisfy $H(v/\gamma)\le x^3$, and every right $w$ has a neighbor $v$, so
$H(w/\gamma)\le H(w/v)H(v/\gamma)\le x^6$ by multiplication before reduction.
Both scaled sets are rational and at least 1. For each fixed reduced
denominator their numerators are primitive since otherwise the original set
has a forbidden integral ratio. Scaling down by $\gamma$ preserves density,
multiplies 3-weight by $\gamma^2$, multiplies brackets by $\gamma$ and
preserves ratio-prime sums. Thus Proposition 6.2 with $(x^6,\gamma y,z)$
gives $m_4\ll(y\log x)^2e^{-4z}$ in the original graph. Since
$m_4=\lambda(E)^4/\lambda(B)^6$ and spacing gives $\lambda(B)\ll\log x$, the
resulting bound is $\ll\sqrt y(\log x)^2e^{-z}$, sufficient for $y\ge1$. This
uses a global maximum among original subgraphs, not just a subgraph locally
maximal under further restriction.

**Signed restrictions, §§7 and 9.** At a prime $p$, a reduced rational has
valuation $i\in\mathbb Z$ with numerator exponent $i^+$ and denominator
exponent $i^-$. The graph's assigned data enforce lower bounds on each side
and exact minima at every edge separately for these two exponents.
Restricting both sides to valuations $i,j$ and assigning those values at an
unassigned prime is exact and keeps all old relations. Residual primes are
unassigned primes occurring in a common numerator or common denominator on
some edge. They form a finite set that can only shrink under restriction and
assignment. Even if unused primes were included in the fixed data, only
finitely many nonzero exponents matter in nontrivial graphs.

Set $t=2+\tau,\ 0<\tau<.01,\ a=(t-1)/t,\ M\ge2$, and use (7.4), in particular
$C_1=10^4/\tau,\ C_2=10MC_1^3,\ C_3=10^3 C_1^3,\ C_4=10^{10}M^2 C_2^2,\ C_5=\max(C_3,(50\log C_4)^3),\ C_6\ge\max(C_4,C_2^{10/\tau}),\ C_7=C_5^{C_6},\ C_8=100MC_2$.
Let $\alpha_i,\beta_j$ be the normalized left and right masses at valuations
$i,j$, and $e_{ij}$ the edge mass fraction there. With KLL quality
$q=m_t\prod p^{|f-g|}$ the exact quotient when both classes have positive
mass is

$$
 D_{ij}=e_{ij}^{\,t}(\alpha_i\beta_j)^{1-t}p^{|i-j|}.
$$

For empty classes the edge mass vanishes. This proves Lemma 9.1 without the
extra [22] factors.

For Lemmas 9.2–3, suppose $\beta_k\ge1-C_2/p,\ r\ge1,\ p^r>C_4$, and the mass
in row $k$ at distances $d=|k-j|\ge r+1$ exceeds $1/(4p^{1+\tau/4})$. Some
cell has $e_{kj}>1/(300\cdot2^{d/20}p^{1+\tau/4})$, since the two-sided
geometric sum is $<60$. Then $\beta_j\le C_2/p$ and

$$
 D_{kj}>
 \frac{(p/2^{t/20})^d\,p^{-1-\tau/2-\tau^2/4}}{300^t C_2^{1+\tau}}
 \ge \frac{p^{.88r}}{2^{1.01/9}300^{2.01}C_2^{1.01}}>M .
$$

Indeed $d\ge.99r+1.01,\ t/20<1/9,\ p/2^{1/9}\ge p^{8/9}$, and
$C_4^{.88}=10^{8.8}M^{1.76}C_2^{1.76}$. Transpose for the other bound. This
is the [22] Lemma 11.3 argument over all integers. The footnote in KLL p. 41
reverses the vacuous range, which is $p\le C_2$.

Here is a full check of the [22] §§13–14 alternative after removing the Euler
factors. Put $T_i=\alpha_i(1-\beta_i)+\beta_i(1-\alpha_i)$. Some positive
cell has either $e_{ii}\ge(\alpha_i\beta_i)^a$ or
$e_{ij}\ge(T_i+T_j)/(C_1 2^{|i-j|/20})$ for $i\ne j$. Indeed, letting
$b=\max_i\alpha_i\beta_i$, the diagonal thresholds sum to at most
$b^{\tau/(2t)}$ by Cauchy–Schwarz. The off-diagonal thresholds sum to at most
$(\tau/25)(1-\sum_i\alpha_i\beta_i)$ since $\sum_{h\ne0}2^{-|h|/20}<100$.
Their total is at most 1 by the tangent bound at 1. This works for negative
indices and finite support, including $b=0$.

A qualifying diagonal gives $D_{ii}\ge1$. For a qualifying off-diagonal put
$S=T_i+T_j\ge\alpha_i\beta_j$, $d=|i-j|$. Then

$$
 D_{ij}\ge \frac{S^2}{\alpha_i\beta_j}C_1^{-t}(p/2^{t/20})^d .
$$

If $p>C_2$ and $D_{ij}<M$, then
$S\le S^2/(\alpha_i\beta_j)\le 2MC_1^{2.01}/p\le C_2/(10p)$. Since
$S\ge(\alpha_i+\beta_j)(1-\max(\alpha_j,\beta_i))$, one of $\beta_i,\alpha_j$
exceeds $1/2$. If it is $\beta_i$, then $1-\alpha_i\le2S$, hence
$\alpha_i\ge1/2$ and $1-\beta_i\le2S$ too. The other case interchanges the
sides. This proves the $1-C_2/p$ alternative in Lemma 9.4. When a cell
suffices, maximize at fixed enlarged data to keep its exactness and gain. For
arbitrary $p$, $D_{ij}<1/C_3$ implies
$S^2/(\alpha_i\beta_j)\le C_1^3/C_3=10^{-3}$, first forcing one of the
opposite masses to exceed .9 and then its partner to exceed .9 as well. This
proves Lemma 9.5.

For Lemma 9.6 first maximize at the old fixed data. A prime could drop out of
the residual set at this step. The cell identities and estimates just proved
work for **every unassigned prime**, since they use only the partitions and
the factor for adjoining that prime. Thus this possible loss does not
invalidate the application. Unless an exact cell already costs at most $C_3$,
use the common .9 class from 9.5, also meeting $1-C_2/p$ by 9.4 if $p>10C_2$,
as two such heavy classes must coincide. Take $r=\lfloor\log_2 C_4\rfloor+1$.
Unless an off-diagonal gain is available, the chosen row retains fraction at
least $.9/2-1/4=1/5$ of all edges within distance $r$ by connectivity and
9.2. Among at most $2r+1\le10\log C_4$ cells, one has
$e_{ij}\ge1/(50\log C_4)$. Its quality is at least $q(G)/C_5$, even after
discarding all gains from vertex restriction and prime powers. This gives the
exact subgraph of [22] Lemma 14.2 needed here.

Thus iterating over current residual primes $\le C_6$ costs at most $C_7$ and
leaves none of them, proving 7.11. Maximize at fixed data before testing the
next condition, even if the small-prime or large-prime loop has zero steps.
For a residual $p>C_6$ outside the sharp class, either a distinct-index cell
gains $M$, or there is no heavy common class and Lemma 9.4 gives the required
gain $M^{{\bf1}_{i\ne j}}$. Maximize at fixed data again. Each step removes
at least this prime and is exact. These are the deductions of 7.12 and 7.11
corresponding to [22] Propositions 8.1 and 8.3. None presupposes termination
or that a prime remains sharp on arbitrary subgraphs.

**Structure and denominator iteration, §§10–11.** For a maximal graph with
only sharp residual primes $p>C_6$, choose common centers $k_p$ of mass
fraction $\ge1-C_2/p$ on both sides. By Lemma 5.12 the fraction missing both
centers is at most
$(C_2/p)^{1+\tau/t}\le1/(2p^{1+\tau/4})$, since $p>C_2^{10/\tau}$. By 9.2–3
with $r=1$ the two far tails with one center cost at most $1/(4p^{1+\tau/4})$
each. Thus keeping only the five cells in (7.1) for every such prime loses at
most

$$
 \sum_{n>C_6}n^{-1-\tau/4}\le(1+4/\tau)C_6^{-\tau/4}<.01.
$$

The integral after (10.7) is of order $x^{-c}$, not $x^{-1-c}$ as printed.
The weaker correct estimate suffices even for (10.7) itself. At least
$.99^t>.98$ of quality survives. Any prime still residual has nonzero center
since center 0 would exclude both common numerator and common denominator
factors. The sign is fixed by an edge witnessing residuality. This proves the
disjoint sign partition even if two centers are possible.

For an original residual prime occurring in a surviving ratio, one of four
neighboring cells occurs. Each has mass fraction at most
$(MC_2^{1+\tau})^{1/t}/p\le C_8/(100p)$ by its quality bound and the small
exceptional vertex fraction. The total surviving fraction with this prime is
thus at most $C_8/(20p)$ relative to the retained edges. Multiplying by
nonnegative $a_{p,i}$, summing and using Markov at $C_8 n\sum a_{p,i}/p$ for
each of the $n$ coordinates excludes at most $1/20$ in all. For a zero
threshold the quantity vanishes identically and (10.10) must be read
non-strictly. The resulting quality is at least
$(.99\cdot.95)^t q(G)>q(G)/2$. Taking a maximizing subgraph at the same data
preserves the edgewise bounds, exactness if present and the five-cell
condition. This proves the full 7.13 needed in §8, including retention of the
old data.

For 11.1, in the non-sharp case take the 7.12 step specifically at the chosen
prime using the preceding cell proof. The masses in Case 1b on p. 45 must be
normalized as in Definition 7.8. Every nonempty chosen cell has allowed
exponents. In the sharp case let $k$ be a heavy common index. Connectivity
excludes isolated vertices, so $k=k_p$ or $k_p\pm1$. If different, the
five-cell set centered at $k$ contains fraction at least $1-p^{-1-\tau/4}$ by
the single-prime calculation above. Its intersection with the original
structure has only two off-diagonal cells, one of which contains fraction at
least $1/4$ and gains at least $p/4^t>1$.

Suppose now $k=k_p<0$. Group together the edges with both exponents in
$\{k-1,k\}$, assigning $k,k$. On each such edge at least one exponent is $k$,
so the exact denominator gcd has exponent $-k$ and both numerators have
exponent 0. The two other cells are $(k+1,k)$ and $(k,k+1)$, taken exactly.
This is the required numerator-exact construction even for $k=-1$. For $k>0$,
reverse the signs and interchange numerator and denominator. The following
verifies the loss expressly for the changed quality in place of a literal
appeal to [22] Case 2.

Let the omitted vertex fractions for the grouped choice be $A/p,B/p$ with
$0\le A,B\le C_2$, and $u=p^{-1-\tau/4}$. The three edge fractions sum to 1.
The thresholds guaranteeing respectively quality ratios at least
$(1-1/p)^2(1-u),1-u,1-u$ are

$$
 (1-u)^{1/t}
 \left((1-A/p)^a(1-B/p)^a(1-1/p)^{2/t},\quad A^a/p,\quad B^a/p\right).
$$

For the last two this uses the exact cell formula and bounds the other vertex
fraction by 1. A zero-mass cell is simply omitted. The first component before
the common factor is at most
$\exp(-[a(A+B)+2/t]/p)$.
Using $x^a\le ax+1/t$ for $x\ge0$ and $e^{-v}\le1-v+v^2/2$ for $v\ge0$, the
sum of thresholds is at most
$(1-u)^{1/t}(1+2C_2^2/p^2)<1$
since $p>C_2^{10/\tau}$ gives $2C_2^2/p^2<u/3$. Some positive cell or group
therefore suffices. Maximizing with its data preserves the gain. For negative
centers this proves 7.14 including the prescribed loss and sign. The positive
version 7.15 is unused. Iterating 7.14 strictly decreases the negative
residual set and cannot introduce a new positive residual prime.

### Weakest step 3. The final rational-vertex sum, §8

Fix $t=2.001,\ M=e^4$, all resulting constants absolute, and begin with the
graph of Proposition 6.2 with empty data. Its 3-weight is at most its quality
since $\delta\le1$. For a nonzero graph the preceding iterations yield the
following.

1. The exact maximal $G_1$ has only sharp residual primes $>C_6$, with
   $q(G_1)\gg e^{4U}q(G)$ where $U$ counts newly assigned unequal exponents
   above $C_6$. Old exponents stay fixed.
2. Use 7.13 with $a_{p,1}={\bf1}_{p>z}/p$. The exact structured maximal $G_2$
   has the same data and retains half the quality. Each surviving ratio has
   reciprocal sum over the original residual primes above $z$ at most
   $C_8\sum_{p>z}p^{-2}\ll1/z$.
3. Successive denominator steps end at a maximal numerator-exact $G_3$ with
   only positive residual primes. Each assigned prime is used just once. The
   product of $1-p^{-1-1/4000}$ is bounded below by a positive absolute
   constant by convergence. The additional loss $(1-1/p)^2$ applies only at
   new equal negative exponents, hence at divisors of $J^-$ below. Old
   exactness on the data of $G_2$ is preserved by restriction.

Use the notation of (8.3)–(8.8). The products of positive and negative powers
from the old assignments on the left and right are $d^\pm,e^\pm$, with gcds
$j^\pm$. New products are $D^\pm,E^\pm$, with gcds $J^\pm$ and $D^+=E^+=1$.
For clarity put

$$
 l=d^-D^-,\quad r_*=e^-E^-,\quad j=j^+j^-J^-,\quad N=\prod_{p\in R(G_3)}p^{k_p},\quad N^*=\operatorname{rad} N .
$$

Then the quality multiplier is $d^+e^+lr_*/j^2$, because absolute exponent
difference is the sum of the differences in absolute value of the positive
and negative parts. Each residual prime has positive center. It can occur in
at most one of the four square-free shifts $A^\pm(v),B^\pm(w)$ for the two
ends of an edge. For $v=a/q,\ w=b/r$ reduced, the five cells give

$$
 a=d^+NA^+a'/A^-,\quad q=lq',\quad b=e^+NB^+b'/B^-,\quad r=r_*r',
$$

where $a'q'b'r'$ is coprime to $N$, and $a',b'$ are each coprime to $J^-$ by
reduction. The numerator gcd is $j^+N/(A^-B^-)$ because the minimum at each
residual prime is its central exponent less 1 exactly at a minus shift. The
denominator gcd is $j^-J^-$. At assigned primes these assertions use the
edge-minimum conditions, even if denominator exponents of individual vertices
are not exact. No other prime can divide a gcd by definition of the residual
set. Thus

$$
 q'A^-r'B^-\asymp yjN/(lr_*).
$$

In particular $NA^+/A^-\le x,\ NB^+/B^-\le x,\ J^-\le x$. Also $N\mid ab$ for
every edge, since at least one endpoint realizes each central exponent. Thus
$N\le x^2$ if needed.

For $h(n)=\prod_{p\mid n,\ p>z}e^{4z/p}$, the prime powers have weights in
$[1,e^4]$, and convexity gives
$\sum_p(h(p)-1)/p\le(e^4-1)z\sum_{p>z}p^{-2}\ll1$. For $z>C_6$, a ratio prime
$>z$ in the old assignments contributes to the $U$ count by exactness. Those
newly assigned come from $R(G_1)$ and contribute in total $O(1/z)$. A
remaining residual prime of the ratio divides a shift, and any other ratio
prime divides $a'q'b'r'$. Since $L(v/w;z)>1$, multiplying by $4z$ and
exponentiating gives

$$
 e^{4z}\ll e^{4U}h(A^+)h(A^-)h(B^+)h(B^-)h(a')h(b')h(q')h(r').
$$

For $z\le C_6$ an absolute constant suffices. This proves the claimed
exponential gain on each retained edge, without trying to bound primes of
unreduced products by primes of a reduced ratio.

Fix an edge $(v_0,w_0)$, set $X=q'_0A^-_0,\ Y=r'_0 B^-_0$, and apply 5.10 at
$w_0$ to $G_3$. Its conclusion gives
$m_t(G_3)\ll m_{t-1}(G_4)\le\lambda(E_4)$. All left vertices have
$q'A^-\asymp X$ by their edge to $w_0$. Each right vertex has $r'B^-\asymp Y$
by some incident edge. The brackets in $(y,2y]$ give absolute comparison
constants. Here $E_4\subseteq E_3$, correcting the reversal on p. 38. Use the
original $G_3$ decomposition on both vertex copies. Give each the weight
$\mu$ equal to $\lambda$ times its own four $h$-factors above. Then

$$
 q(G)\ll e^{-4z}\frac{d^+e^+lr_*}{j^2}\left(\frac{J^-}{\varphi(J^-)}\right)^2\mu(E_4).
$$

This follows from the three retained-quality inequalities, the fact that
equal negative new exponents imply $p\mid J^-$, and the edgewise exponential
estimate. The sign of the exponential is important here.

Summing by left and right parameters, a left weight is comparable to

$$
 \frac{lX}{d^+N}\frac{h(A^+)h(A^-)h(a')h(q')}{A^+a'},
$$

and the right expression has $r_*,Y,e^+,B^\pm,b',r'$. Each tuple determines
one vertex and the actual tuples suffice. Enlarging to the product of the two
sums and using $XY\asymp yjN/(lr_*)$ gives

$$
 \mu(E_4)\ll \frac{y^2j^2}{d^+e^+lr_*}\frac{S_1 S_2}{XY}.
$$

Here $S_1,S_2$ sum the displayed residual factors on the two sides. On the
right the condition must be $B^-r'\asymp Y$ by (8.15). The $X$ printed in the
definition of $S_2$ on p. 38 is wrong. The following bound uses $Y$, as
prescribed by (8.15) and (8.18).

**Reduction condition in the inner sum.** For fixed $A^\pm,q'$, the actual
numerators $a'$ form a primitive set because $a$ is a fixed multiple of $a'$
at fixed reduced denominator $lq'$. Put $K=(NA^+/A^-)J^-$. Then
$K\le x^2,\ (a',K)=1$. Apply Corollary 4.2 with both real parameters $x$,
function $h\le\tau_{55}$ and modulus $K$. By (8.9) this gives

$$
 \sum_{a'} h(a')/a' \ll \frac{\log x}{\sqrt{\log\log x}}\,\varphi(K)/K .
$$

This already proves the needed step if the sum retains only reduced
representations, which is sufficient because every original vertex was
reduced.

I also checked the visibly enlarged sum on p. 38 that omits reduction.
Membership of $C a'/D$ in $\mathcal R$ alone does not make the allowed $a'$
primitive. For instance $\mathcal R=\{3/2,3\}$ has primitive reduced
numerators separately at each denominator, yet $C=1,D=2$ permits both 3 and
6. To justify the same bound on this enlargement let $C=d^+NA^+/A^-,\ D=lq'$,
cancel the common factors of $C,D$ to get $C_0,D_0$, and split by
$d=(a',D_0)$. Then $a'=dm,\ (d,K)=1,\ (m,KD_0/d)=1$. The reduced fraction is
$C_0m/(D_0/d)$. At fixed $d$, the allowed $m$'s are primitive. The modulus
$KD_0/d\ll x^6$ since $l\le x,\ q'\ll X\le xN\le x^3$, so a fixed exponent in
Corollary 4.2 suffices. Use $h(dm)\le h(d)h(m)$ and apply it to $m\le x$. The
sum of resulting coefficients is

$$
 \sum_{\substack{d\mid D_0\\(d,K)=1}}\frac{h(d)}d
       \frac{\varphi(KD_0/d)}{KD_0/d}
 =\frac{\varphi(K)}K\prod_{\substack{p\mid D_0\\p\nmid K}}
    \left(1+\frac{h(p)-1}{p}\right)\ll\frac{\varphi(K)}K .
$$

For $p^b\Vert D_0,\ p\nmid K$, the local sum is
$1-1/p+h(p)((1-1/p)\sum_{i=1}^{b-1}p^{-i}+p^{-b})$. This direct derivation
supplies the missing justification without assuming primitivity of arbitrary
unreduced numerators. It works on either side.

**Remaining sum.** With $P(n)=\varphi(n)/n,\ D_*=NA^+/A^-$, we have
$(D_*,J^-)=1$. After the inner bound it remains to show

$$
 S_1'=\sum_{\substack{A^-A^+\mid N^*,\ D_*\le x\\ A^-q'\asymp X,\ (q',D_*)=1}}
 \frac{h(A^+)h(A^-)h(q')}{A^+}P(D_*)\ll X\sqrt{\log\log x}.
$$

Let $Z=\exp\sqrt{\log\log x}$. For sufficiently large $x$, the inverse
product over $p\mid D_*,p>Z$ is $\ll\sqrt{\log\log x}$ by Mertens between $Z$
and $\log x$ and the $O(\log x)$ possible factors above $\log x$. For bounded
$x\ge3$ use adjusted absolute constants. When $q'>Z$ the upper cutoff, a
fixed multiple of $X/A^-$, must reach $Z$. Applying Lemma 3.2 up to this
cutoff to $h(n){\bf1}_{(n,D_*)=1}$ costs at most

$$
 O\left((X/A^-)\prod_{p\mid D_*,p\le Z}(1-1/p)\right)
 \ll(X/A^-)\sqrt{\log\log x}\,P(D_*).
$$

Thus two factors $P(D_*)$ remain. Enlarging the product to a sum over
$mn\mid N^*$ with factors $h(m)h(n)/(mn)$ and $P(N/(mn))^2$ gives an upper
bound since the latter may omit primes of $D_*$. For a prime of multiplicity
$b\ge1$ the local sum is
$(1-1/p)^2+2h(p)P(p^{b-1})^2/p=1+2(h(p)-1)/p+O(p^{-2})$.
The product is absolutely bounded by (8.9), uniformly even if $N$ contains
many small primes.

For $q'\le Z$, $P(D_*)\le P(N)/P(A^-)$. Sum first over $A^-\asymp X/q'$ using
Lemma 3.2 on $h(n)n/\varphi(n)$, whose prime-power values are at most $2e^4$,
hence bounded by $\tau_{110}$, and whose prime excess is summable with weight
$1/p$ by (8.9). This costs $O(X/q')$, including bounded nonempty ranges. The
remaining bound is

$$
 \ll X P(N)\sum_{q'\le Z}h(q')/q'\sum_{A^+\mid N}h(A^+)/A^+
 \ll X P(N)\log Z\,/P(N).
$$

The last divisor bound follows from the product of $1+h(p)/(p-1)$ and (8.9).
This proves both halves of (8.19), with $1<Z<2$ covered by adjusting
constants for bounded $x\ge3$.

Consequently $S_1\ll X\log x\,P(J^-)$. The right copy gives
$S_2\ll Y\log x\,P(J^-)$, with $Y$ used in its range. Substitution proves
(8.17), cancels exactly the two adverse factors from denominator iteration,
and gives $q(G)\ll(y\log x)^2e^{-4z}$. This proves Proposition 6.2, completes
the transfer to 2.15, and discharges the last premise of the second-moment
argument.

### Strongest attack on B

The two sides need different denominator scales. They can have arbitrarily
large ratio even among the allowed graphs. For a multiple $r$ of 30 tending
to infinity, take $\mathcal R=\{30\},\ \mathcal S=\{(r+1)/r\}$,
$x=r+1,\ y=r/2,\ z=1$, and the unique edge. Both endpoints have the required
heights and primitive numerators. The bracket is $r$ since $(30,r+1)=1$. The
ratio contains primes 2, 3 and 5 with reciprocal sum $31/30>1$. No common
numerator or denominator prime is present. All the graph restrictions can
keep the singleton with empty data, $N=1,\ X=1,\ Y=r$. The printed $S_2$ with
$B^-r'\asymp X$ is zero for large $r$, since even unreduced representations
of $(r+1)/r$ require $r\mid r'$. The edge weight is positive. Thus the
displayed product upper bound on p. 38 **fails literally**.

One can also break the printed (8.18) upper bound for that definition of
$S_2$. Reverse the singleton edge, use $x=2r$, and add isolated right
vertices $b/s$ with $r\le s\le3r/2,\ 7r/4\le b\le2r,\ (b,s)=1$. At each
denominator these numerators are primitive as their ratio is less than 2.
Maximization drops the isolates, giving $X=r,\ Y=1$. The printed $S_2$ still
sums over membership in the original $\mathcal S$. It includes $\gg r^2$
coprime pairs in this box, since the fraction lost to common divisors is at
most $\sum_{d\ge2}1/d^2<1$ up to $O((\log r)/r)$ by counting multiples in the
two intervals. Each contributes at least $1/(2r)$, contradicting
$O(Y\log x)$. The box can be narrowed to any fixed positive relative width
about $r$ needed in the comparison. The first witness alone suffices to show
the transference error.

This is a genuine false line, with a local correction uniquely determined by
(8.15), the denominator $XY$ and the target (8.18). Applying the right side
on its own scale includes the omitted edge and proves the required bound as
above. This attack breaks the literal formula but does not break the theorem.
The second serious issue, that the printed inner summation need not consist
of primitive multipliers, has both a reduced-tuple resolution and the
independent cancellation argument above.

### Checklist for B

| Item | Finding |
| --- | --- |
| Quantifiers, scope and exceptional cases | Satisfied for the theorem. Positive limsup supplies the required subsequence of blocks. Each tolerance requires a single finite collection, followed by a sufficiently large time cutoff. Boundary clipping in (2.15) is incorrect as printed and corrected above. |
| Circularity and induction | Satisfied. The primitive-set input follows from independent multiplicative estimates. The block recursion has a next choice after every finite prefix. Each graph iteration strictly removes a residual prime, with an explicit treatment of zero steps. |
| Models, conventions and entailment | The fixed-period and torus counts, ratio-height transfer and signed valuation formulas justify the model changes. The printed $X$ on the right of p. 38 fails this check. The $Y$ dictated by (8.15) gives the required conclusion. No axiom extension is involved. |
| Finite and statistical overreach | Satisfied in the derivation. No heuristic independence or finite sampling is used. The correlated events enter through an exact second moment and the three separately bounded errors. |
| Uniformity and inventories | Satisfied with the stated corrections. Pair-dependent errors disappear at fixed family size. Graph constants depend only on the fixed parameters. The sieve and divisor bounds have fixed dimension or fixed divisor parameter as needed. No extrapolation from a finite list of periods or graphs occurs. |
| Extrema and own units | Satisfied. Local finiteness gives the representatives. The graph maxima, nonempty reference edges and largest bad dyadic exist where used. The final bound concerns the reciprocal mass divided by the actual logarithm. No optimality assertion is used. |
| Consequences and composition | Satisfied by the rederivations. The displayed (3.10) range, edge inclusion and right scale on p. 38, and the primitive-set specialization require the qualifications above. No unproved clause of another source is needed. |
| Computation, certified brackets and failing inputs | Inapplicable. The bracket is a defined height ratio. There is no numerical enclosure or test harness. Exact mathematical witnesses to incorrect intermediate lines are given above. |
| Reproduction, caches and rerun claims | Inapplicable. There is no rerun, computational gate or cached success on which the conclusion relies. |
| Source and verdict fidelity | The native theorem statement and its application match KLL. Several intermediate formulas fail literally. This report distinguishes their replacements from what is printed. No previous verdict was consulted. |

### Application and verdict for B

The given set is 1-spaced by $k=1$, hence discrete, with $O(\log x)$
inclusive reciprocal sum by comparison with one point per half-open unit
interval. A positive limsup would give a strict violation for tolerance 1 by
the theorem. Nonnegativity makes the normalized inclusive sum converge to
zero, and the strict-cutoff sum is sandwiched between zero and that inclusive
sum at the same cutoff. This is exactly the second displayed assertion.

**Verdict for B — refutation-failed for the mathematical claim and the
substantive proof with the explicit local corrections and derivations
above.** The frozen proof is defective if read as a sequence of literal
identities and inequalities. In particular the p. 38 inequality has a
counterexample, and the enlarged numerator sum needs justification. I do not
certify the uncorrected intermediate assertions. The independent derivations
supply every implication required for Theorem 1, including the corrected p.
38 bound. There is no outstanding mathematical premise for the theorem. The
literal p. 38 formula is refuted-as-stated, as witnessed above. This latter
verdict concerns only that intermediate expression.

## Composition, scope and grading

**Joint mathematical verdict — refutation-failed.** There is a negative
answer to the first displayed question and an affirmative answer to the
second. A and B are independent and can be read in either order before this
application. The rational set constructed in A satisfies all of B's
hypotheses, so that very set also has zero upper logarithmic density. Each
round still contributes at least $1/576$ to the reciprocal-logarithmic sum.
No convergence follows from that little-oh estimate alone.

This review establishes no quantitative rate, separate natural-density claim,
formal proof or verification of pages outside the supplied proof scope. The
status of the printed errors in B is part of the finding and should accompany
any use of the report. Grading and any acceptance decision belong to a
separate reviewer of this record.
