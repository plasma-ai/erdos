---
name: problems/factorials_binomials/E0727/claims/evidence/verify/whole_claim/grade
title: "Grading the written proof for Problem 727 at two values"
desc: |
  Grade for Problem 727. The written proof gives infinitely many solutions for
  $k=3$ and uses the same integers for $k=2$.
created: 2026-12-22T06:32:21Z
updated: 2026-12-22T06:32:21Z
---

# Grading the written proof for Problem 727 at two values

***

**PASS** for both assertions in `report.md`. I accept the reviewer's
**refutation-failed** verdict for infinitely many positive integers $n$
with $((n+3)!)^2\mid(2n)!$, and **refutation-failed** for the implication
that every such $n$ also works for $k=2$.

## Record and independence

Independent mathematical grader, GPT-6, examined 2026-12-22 06:29:35 UTC.
The reviewer was a separate GPT-6 adversarial reviewer. I received a fresh
grading assignment, had no role in constructing the proof or writing the
review, and read only this packet. I assessed the report dated
2026-12-22 06:25 UTC under `verification.md`.

The subject frozen 2026-12-22 06:20:45 UTC is the Statement of
`wiki/problems/factorials_binomials/E0727/_index.md` and the Claim and
Covers of `wiki/problems/factorials_binomials/E0727/claims/2026_09_07_land.md`
in `subject.md`. I compared the report with the mathematical text of
`Land.pdf` pp. 1–7 and `Land.tex.txt` lines 1–591, the supplied edition
of `erdos_727_partial_proof.pdf` and `erdos_727_partial_proof.tex` dated
6 September 2026. I checked the analytic premise in `NIST.md`.

The reviewer's account identifies a fresh refutation assignment, separation
from development, the allowed and actual reading, unchanged inputs and
absence of excluded exposure. This matches the packet. The bibliographic
credits and draft label supply no prior ruling or attack. I see no private
advocacy, cross-review input or evidence of contamination. My independence
finding rests on the packet and disclosure. I did not inspect outside
communications or authenticate the extraction against remote editions.

The report restates both parts with the right quantifiers and ordinary
integer divisibility. It gives findings for all ten local checklist items,
the canonical failures and the named patterns. It retains three derivations,
a concrete attempt to defeat joint distribution, the premise analysis,
the application and separate verdicts. The finite checks are mathematical
and fully specified. No program, data-dependent run or computational
reproduction claim supports the result. There is one claim with the
$k=3$ assertion proved first. No native premise or pending dependency
occurs anywhere in the deductions.

## Independent checks

**Reduction and fixed primes.** Cancelling $(n!)^2$ reduces the target
to the square of the product of the three shifts dividing $\binom{2n}n$.
Each prime power $p^h$ contributes $\lfloor 2\{n/p^h\}\rfloor$ to the
latter valuation, including the carry at equality. The products in (2.1)
have coefficients $210,391,179+j$. For a pair $at+b,ut+w$, substituting
$L=at+b$ gives $f=(uL^2+(aw-ub)L)/a-j$. The three determinants are
$-41,-29,-1$ in the displayed order, with opposite signs on reversal.
Thus the six derivatives at the roots are units above 1000. Shared primes
divide a determinant or a shift difference.

At $2,3,5,7,13,181$ the individual maximum valuations of $180,181,182$
are $2,2,1,1,1,1$, while the sums are $3,2,1,1,1,1$. The chosen depths
exceed the maxima. Since $391=17\cdot23$, each next digit on the root
class of zero can be chosen uniquely. The prescribed block supplies twice
the **sum** in carries, including six at 2. The other bounded primes avoid
the product at zero. Chinese remaindering fixes $Q,t_0$ once. Each form
is positive and $O(X)$, with slope in $v$ invertible above 1000. Counting
one class per $p^2$ through $\sqrt{CX}$ costs at most
$6X/1000+O(\sqrt X)$. Outside these exclusions each remaining relevant
prime needs just one further carry after the digit $p-j$.

**Prime sums and small primes.** I checked the NIST DLMF version 1.2.9
extract at statement depth. Equations 27.12.5 and 27.12.8 suffice for the
unrestricted and fixed reduced classes. Taking the exponent there to be
1 eventually admits each fixed modulus. Equation 6.2.8 changes the main
term by a constant when the lower endpoint becomes 2. No proof of these
external results is claimed. Partial summation has integrable error since
$\int^\infty e^{-c\sqrt{\log u}}du/u$ converges, so the harmonic mass in
$(X^a,CX^b]$ tends to $\log(b/a)$ times the class fraction and
$\pi(CX)=o(X)$. The report's weighted integration is valid. Above fixed
$Z$ the error is at most twice the supremum of the harmonic remainder
there by monotonicity of the weight. Below $Z$ the weight vanishes in
the limit. The substitution $w=c\log X/\log u$ gives $E_1(20c)$ for
the chosen cutoff. The quoted bounds $20c\ge19980/3001>6$ and
$\sum_{j=0}^8 3^j/j!=806769/40320>20$ yield $4e^{-6}<1/100$.

As a separate check, let $\rho=1001/2000$. Lifting on a conditioned
root class gives $(p-1)/2$ choices for the second digit and $(p+1)/2$
thereafter through $\ell=\lfloor\log X/(2\log p)\rfloor$ digits.
The normalized cost per form is bounded by the sum of
$\rho^{\ell-1}/p$ plus $O(X^{-1/2}\log\log X)$. Split at
$y_r=X^{1/(20\cdot 2^r)}$ for integers $r\ge0$. On $(y_{r+1},y_r]$
we have $\ell\ge10\cdot 2^r$. Each band's harmonic mass above 1000
tends to $\log 2$ for fixed $r$ and is uniformly bounded, since its
endpoints are $u,u^2$ and the harmonic remainder is bounded for $u\ge2$.
For $u<2$ the band contributes nothing. Summable domination using
$2^r\ge r+1$ bounds all six forms in limsup by

$$
6\log 2\,\frac{\rho^9}{1-\rho^{10}}<\frac1{100}.
$$

Indeed $(1+1/1000)^9\le(1-9/1000)^{-1}$ gives $\rho^9<1/500$,
and $e^{7/10}>12013/6000>2$.

**Medium primes.** The reviewer's attack $x_r-px_{r+1}=0\bmod1$
would invalidate an estimate requiring cancellation at all frequencies
at once. For the fixed half-box only a finite set is needed at any fixed
precision. For highest fixed nonzero index $H\ge3$, the quadratic
coefficient in the $L=X/p+O(1)$ consecutive conditioned parameters has
denominator $q=p^{H-2}$, since its numerator reduces to $210Q^2h_H$
modulo $p$. This is a unit eventually throughout the band. I checked the
completion argument in Lemma 5.1. Squaring its complete sum leaves only
the zero shift because $2a$ is a unit, giving modulus $\sqrt q$. The
shifted geometric sums cost $O(q\log(2q))$ for a block of length at most
$q$ before multiplication by $1/\sqrt q$.

Independently, square the full incomplete sum $S$ before splitting into
blocks. A positive shift $d<L$ leaves a geometric sum at frequency
$2ad/q$. Each group of $q$ shifts has at most one zero frequency modulo
1 and otherwise distinct nonzero residues. Its absolute sum costs at
most $L+O(q\log q)$, including any last partial group. Hence

$$
\frac{|S|^2}{L^2}\ll
\frac1q+\frac{\log q}{L}+\frac{q\log q}{L^2}.
$$

Here $q\ge X^{1/20}$, $L\asymp X/p$, and
$q/L^2\ll p^H/X^2\le X^{-\eta J}$ for $\eta=10^{-6}$.
For $H=2$ the integer quadratic term drops out and $h_2Qc_i$ is
eventually nonzero modulo $p$, giving $O(p^2/X)=O(X^{-2\eta})$
after normalization. Both bounds are uniform for each fixed mode.

The continuous upper and lower products and the finite kernel
approximation in the report give volume $2^{1-J}$ as the limit.
The resonant frequency grows with $p$ and escapes each fixed finite
approximation. Summing the uniform errors against bounded harmonic mass
costs $o(1)$ after division by $X$. Trimming only lowers the mass.
The 36 bands cost at most $6\sum_{J\ge4}2^{1-J}/4=3/8$.
The 37 closed strips cover all gaps through $1/2+\eta$ because the
centres run from $2/40$ to $2/4$. Their cost is at most
$6\eta(820-6)/(1-20\eta)<1/100$. Endpoint rounding contributes
$O(X^{1/2+\eta})=o(X)$.

**Large primes.** For $L_i=pm$, the perturbation of $\alpha_i m^2$ in
$f(t)/p^2$ is bounded in absolute value by
$29CX^{-2\eta}+3X^{-1-2\eta}$. For $i=3$ it is strictly negative
at an integer, so the fractional part exceeds $1/2$ eventually.
For every other form $d_i=a_i$ and $b_i^2\equiv1\bmod d_i$, giving
$m^2\equiv p^{-2}\bmod d_i$. The possible unit squares and numbers of
bad prime classes are as follows.

| $d_i$ | Unit squares | Classes giving a fraction below half |
| --- | --- | --- |
| 35 | 1, 4, 9, 11, 16, 29 | 4 of 24 |
| 6 | 1 | 0 of 2 |
| 210 | 1, 79, 109, 121, 151, 169 | 16 of 48 |
| 15 | 1, 4 | 0 of 8 |
| 14 | 1, 9, 11 | 2 of 6 |

Each list exhausts combinations of squares modulo its prime factors
($1$ at 2 and 3, $1,4$ at 5, $1,2,4$ at 7), with two roots per odd
factor. Multiplication by $6,35,1,14,15$ respectively gives the report's
numerators. No threshold can move across an integer or half-integer for
large $X$ since the separation is at least $1/420$. The possible classes
give an upper bound even with the progression restriction. Counting at
most $X/p+1$ per prime up to $CX$ costs at most
$(5/6)\log(1/(1/2+\eta))<7/12$ in limsup, including the vanishing
$\pi(CX)/X$ endpoint contribution up to a fixed factor.

## Application and limits

Every failure is covered. In units of failures per $X$ the limsup is
strictly below $(18+30+1125+30+1750)/3000=2953/3000<99/100$.
The finitely many bounds hold together for all sufficiently large integer
$X$. This supplies Theorem 1.1's $X/100$ successes on a single fixed
progression. The map $v\mapsto f(t_0+Qv)$ is positive and strictly
increasing for $v\ge1$, so disjoint dyadic intervals yield unbounded
distinct $n$. The stated size conversion also follows from $t<2Qv$
and the report's $C_2$. The quotient of the two squared factorials is
$(n+3)^2$ in the direction required by Corollary 1.2.

This grade concerns the two infinitude assertions and their written proof
only. It makes no separate decision on a counting theorem, $k\ge4$,
historical claims, source authenticity or formal verification.
