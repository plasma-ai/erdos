---
name: problems/arithmetic_functions/E0456/claims/evidence/verify/whole_claim/grade
title: "Grade of the written review for Problem 456"
desc: |
  Grade for Problem 456. The first two answers are negative with the review’s
  correction to (5.37). Infinitely many uniqueness primes follow under the
  stated case of Dickson’s conjecture.
created: 2026-12-22T05:45:50Z
updated: 2026-12-22T05:45:50Z
---

# Grade of the written review for Problem 456

***

**PASS** for the report on each of Theorem 1.1, Corollary 1.2 and Theorem 1.4.
The first two findings depend on the report’s explicit replacement for (5.37).
The printed estimate itself is **refuted-as-stated**.

Graded on 2026-12-22 05:42:24 UTC by an independent grader (GPT-6). I had a
fresh assignment, took no part in the proof, extraction or review, and had no
other review or grading result. I graded the adjacent `report.md` under
`verification.md` against `subject.md`, frozen 2026-12-22 04:57:19 UTC. I used
only the assigned copies, checking the manuscript on pp. 2–71 and the supplied
external excerpts. I took the p. 1 notation from the extraction and checked it
against §§1–2. No excluded communication or outside search entered my
judgment.

The independent written reviewer (GPT-6) records a separate fresh context,
unchanged frozen inputs, allowed and actual reading, exclusions and no
exposure. These facts and the supplied material support independence. The
report identifies the Statement and May claim under
`wiki/problems/arithmetic_functions/E0456/`, the formulation in `library/arithmetic_functions/turturean_2026_positive_density_equality_set_erdos_problem/theorem_1_4.md`,
and the 71-page May edition supplied as `turturean.pdf`. I found no unresolved
mismatch in the extraction. I did not audit repository storage or posting
history.

## Contract and premises

Each result has a quantified restatement, all ten applicable checklist
headings with explicit dispositions, an adversarial test, a derivation of the
vulnerable steps and a scoped verdict. The checks are mathematical. No
executable evidence, sampled inference or replay is asserted. No native
L-claim is consumed. I grade Theorem 1.1 before its corollary. Theorem 1.4 is
independent of both.

I checked the external interfaces at statement depth.

- Fan–Pomerance, arXiv:2401.10427v5, `fan.pdf` pp. 1, 3, 5, Theorem 2,
  supplies natural densities for individual positive levels with total mass
  one. The tail is a finite complement since 2 always contributes. Partial
  summation preserves its density for harmonic weights. Restricting to
  multiples of fixed $L$ costs at most $L\log(LS)/\log S$. The fixed
  multiplier and weighted estimates are deductions.
- Vaughan, November 2005, `vaughan.pdf` pp. 1–3, supplies the maximal sum over
  reduced classes and endpoints. At $Q\le\sqrt T/\log^{B+8}T$, the second
  error is $O(T/\log^{B+2}T)$. Dropping higher prime powers costs $O(Q\sqrt
  T\log^2 T)$. Partial summation on a fixed terminal fraction costs a factor
  $O(1/\log T)$ on these and the $O_B(T/\log^B T)$ error. This handles
  individual small moduli and both sums over distinct multiples below. The
  faulty first progression error on p. 2 is unnecessary. At modulus one this
  gives $\sum_{p\le y}(\log p)/p=\log y+O(1)$ and $\sum_{p\le y}1/p=\log\log
  y+O(1)$, enough for the product comparisons.
- Richert, 1976, `richert.pdf` printed pp. 107–113, 133–137, gives the
  framework of (9.33), (11.4)–(11.7). The report independently obtains the
  needed inequality with the full squarefree error. It avoids the missing
  subscript in (9.15) and the prime-set ambiguity in (11.7). Neither the
  unavailable original Brun–Titchmarsh page nor the exact Mertens constant is
  required. The single-form sieve gives the weaker estimate actually consumed.
  No proof of the external distribution theorems is certified here.

## Theorem 1.1

**PASS — refutation-failed for the conclusion with the corrected derivation.**

### The shell defect and its repair

I compared (5.31)–(5.32) and (5.37) on pp. 30–31. At $X=256,\ K=3,\
\delta=4/5,\ s=e=S=307$, one has

$$
\log256<5.6<4\sqrt2<5.66<8(0.69)+51/307<\log307 .
$$

The last inequality uses $\log(1+t)>t/(1+t)$. Trial division by primes through
17 for 307 and through 31 for 1229 gives no zero remainder. The only prime
divisor first appears at 307, well within the normality bound for $A_1=6/5$.
Thus $4^{-9/10}w_A(307)/(307\log307)>0$ contributes while the printed upper
sum is zero.

I checked the extension to arbitrarily large shells. The increments of
$(2n)^{5/4}/\log2$ increase without bound with second differences
$O(n^{-3/4})$, so they spend arbitrarily many steps in each successive
interval $[m+1/8,m+1/6]$ for large $m$. Such runs force a fractional part in
$(0,1/2)$. The resulting even $k$, dyadic $X$ and $K=k-1$ leave all
$3X/2<e\le2X$ above the missing threshold. With $T=2kX+1$, $kX^{1/4}$ lies
below the maximal estimate’s cutoff for any fixed saving. The population with
$ke+1$ prime is $\gg X/\log X$. Divisibility by $d\le X^{1/4}$ has main
probability $\varphi(k)/\varphi(kd)$ with negligible summed error. The square
exclusions cost at most $1-1/(4\cdot3)+o(1)$, including $O(X^{7/8})$ integers
for the large squares. For distinct primes through $X^{1/8}$ the joint main
probabilities factor, even at primes dividing $k$. Thus the truncated variance
through $Y$ is at most $\log\log Y+O(1)$. Only boundedly many larger factors
fit. Chebyshev over the geometric blocks in $\log\log Y$ costs $O(1/\log\log
X_0)$, which can be made less than $1/24$. Positive squarefree normal mass
remains.

Use $K<k\le(\log(2X))^\delta$ in the shell majorant. Lemma 5.11 applies with
any fixed $\delta'\in(\delta,1)$ for large $X$. Its largest prime has $X/f\ge
X^{1/r}/2$, so the two-prime sieve loses only $O((\log\log X)^2)$ beyond the
inverse log square. The other $r-1$ factors give the elementary symmetric sum
bound. The normalized mass of multiples contributes another inverse log and a
factorial sum over $j$ extra small factors, also when $S<2X$ by using
$\min(2X,S)$. Writing $L=\log\log X,\ v=A_1/2<1$, I obtain

$$
\sum_{r+j\le A_1L+O(1)}\frac{(L+C)^{r+j}}{r!\,j!}
\le v^{-A_1L-O(1)}e^{2v(L+C)}.
$$

The corrected $k$-sum costs $O((\log X)^{\delta(1-\alpha)})$ by the mean of
$h$. The net log exponent is $-1-c(A_1)+\delta(1-\alpha)$, strictly below $-1$
before absorbing powers of $L$. For the witness parameters $c(6/5)>0.18$ and
$\delta(1-\alpha)=0.08$. The dyadic tail starts at $2X>\exp(K^{1/\delta})$.
This proves the summable bound needed for (5.40)–(5.41) uniformly in $S$.
Markov applies on the normal set after controlling its complement.

### Other essential checks

The finite divisor expansion gives $\mu_{A,S}(d\mid s)\ll_A w_A(d)/d$ and
bounded positive moments of $w_A$. The valuation union costs $O(L\sum_p
p^{-J}/(p-1))$ before weighting. Hölder therefore controls both exceptional
sets in Appendix C. For fixed $B$, $\varphi(m_d)=jd\mid L_Bs$ with $j\le B$
bounds the possible prime bases and exponents off those sets. For the
remaining squarefree divisors, assigning primes to covering powers and merging
identical bases proves the partition minimum in both directions. Every
partition above ratio $B$ permits the factor $B^{-(1-\alpha)}$. The dyadic
product exceptions sum uniformly since $q\beta>2^q-1$. The Mellin integral
converges at zero for $\beta<\lambda$, and the large-coefficient damping uses
$\lambda=\alpha\delta>\log2$. The chain sum converges by comparison with
$\sum_q q^{-1-\alpha+\epsilon}$, $\epsilon<\alpha$. Together with the
fixed-multiplier bound and corrected shell argument this proves tightness of
the exponent in (5.15). For $d=eh,\ e=\mathrm{rad}(d)$, $m_e\le m_d\le
h\,\mathrm{rad}(h)m_e$ and $R_s(d)\le hR_s(e)$. Bounding $Q=s/\mathrm{rad}(s)$
first by its finite logarithmic moment leaves a loss at most $\sigma(Q)$ in
the sum. This verifies the limit order in Proposition 4.8.

For $j$ forms each squarefree residue remainder is at most $2j^{\omega(d)}$.
The Selberg weights have modulus at most one by including $ut$ for all $u\mid
d$ in $G$. Each least common multiple has at most $3^{\omega(d)}$
representations. Hence the full error is $O_j(z^2(1+\log z)^{3j-1})$. With
$z=Z^{\min(1/2,\eta/4)}$ this is negligible against $Y/\log^j Z$. The weighted
subset mean of $\log d$ for primes below $z^{1/(4j)}$ is at most $(\log
z)/4+O_j(1)$, giving $1/G\ll_j W(z)$. The normalized tail has a uniform
positive lower bound from $\nu(p)\le j$ and absence of obstruction. Leading
coefficients as well as determinants matter. In the applications $Z=\sqrt
x/3,\ Y\ge\sqrt x/2$ suffice. For $t,at+1$ the direct level $Y^{1/4}$ works
even for unrestricted $a$. For $qt+1$ the same level with $Y=T/q$ leaves
$O(z+1)$ small values and multiplier $q/\varphi(q)$.

In Appendix A the moduli $bd$ are distinct for fixed $b$. The chosen $C>A+B+8$
permits the $\Lambda(d)$ loss. For $d=q^a$, the normalized summand differs
from $(\log q)/q^a$ by at most $(\log q)/(q^a(q-1))$, summable over $q,a$.
Thus the small-divisor main term consumes half the total asymptotically. The
transition costs $O(X\log\log X/(\varphi(b)\log X))$, and powers above $\sqrt
X$ with exponent at least two cost $o(X/\varphi(b))$ by the convergent tail.
At $X=bx,\ \eta=3/4$ this yields $\gg\kappa x$ triples with absolute constant.

Peeling under $m_{sP}<p_{sP}$ forces $q=aP+1$ to occur once, and $d=s/(a,s)>1$
since otherwise $q$ contradicts minimality of $p_{sP}$. The reverse size test
uses $m_d<bd\le bs<P$. At primes dividing $s$, one root becomes two exactly at
saturation, giving the ratio $(\ell-2)/(\ell-1)$, zero at 2. Elsewhere
degeneracies divide $bc(bd-c)$. The line average’s main factors are bounded by
$1+2A/\ell^2+A^2/\ell^3$, with endpoint cost $O_A((\log H)^{2A})$. Larger
primes cost at most $\exp(AC_\kappa/\log H)$, eventually at most two. Summing
first for fixed $c$ gives $O_A(H^2d/m_d)$ or the empty range. The residual
$d/\varphi(d)\le w_2(s)$ is absorbed.

Choose $M$ by the weighted tail before choosing $\kappa$ to make the
$O(M\kappa^2x)$ loss small. Retain only $b\le H$. Each $n$ has at most one
$P>\sqrt n$. The diagonal and shifted-line bounds give $\sum R(n)^2\ll
x(H/\log x+H^2/\log^2x)$. Cauchy–Schwarz then yields $\gg_\kappa x$ distinct
equality cases for every sufficiently large $x$.

## Corollary 1.2

**PASS — refutation-failed** with the preceding qualification. Removing any
$o(x)$ integers leaves at least $cx-o(x)$ equality cases. They violate strict
inequality and have ratio exactly one, so even the threshold two rules out
divergence in density. No limiting density for equality is needed.

## Theorem 1.4

**PASS — refutation-failed.** For $M=8\ell$, every earlier totient is less
than $M$ and $\varphi(M+1)=M$. Any other eligible index divides $M/r$ for some
prime $r\mid M$. The witness $3(2\ell+1)=6\ell+3\le M$ has totient $4\ell$,
and 15 covers 8. For $\ell=2$ there is just one maximal proper divisor. The
triple permits residues 1 modulo 2 and 2 modulo 3, and excludes at most three
classes at every larger prime. Infinitely many simultaneous prime inputs give
distinct outputs by injectivity. Only this infinitude is conditional.

This grade covers the written findings including the explicit correction. It
gives no blanket validation of the printed intermediate estimates, no ruling
on any revised text, no formal replay and no unconditional answer to the third
question.
