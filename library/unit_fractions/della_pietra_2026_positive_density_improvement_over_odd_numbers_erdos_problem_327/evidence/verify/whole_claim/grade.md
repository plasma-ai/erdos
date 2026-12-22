---
name: unit_fractions/della_pietra_2026_positive_density_improvement_over_odd_numbers_erdos_problem_327/evidence/verify/whole_claim/grade
title: "Problem 327 — grade of the two finite density arguments"
desc: |
  PASS on 22 December 2026 for both refutation-failed verdicts on
  the revised proof of Problem 327. No change to either result.
created: 2026-12-22T05:02:36Z
updated: 2026-12-22T05:02:36Z
---

# Problem 327 — grade of the two finite density arguments

***

**Graded 2026-12-22 04:46:43 UTC.**

**Grader.** Independent mathematical grader (GPT-6), in a fresh context distinct
from the author and the independent reviewer (GPT-6). I had no part in
developing either proof or writing the report. I used only this packet and my
own deductions and calculations. All paths below are relative to this packet
unless given as the original source paths.

**Report graded.** `review.md`, examination ending 2026-12-22 04:43:10 UTC, with
`util/check_parameters.py`. I applied the whole-claim and Erdos-specific rules
in `docs/verification.md` to the freeze of 2026-12-22 04:33:26 UTC identified by
`../../assets/whole_claim/subject.md`.

| Assigned conclusion | Contract and independence | Mathematical verdict accepted |
| --- | --- | --- |
| Corollary 4.3, second question | **PASS** | **refutation-failed** |
| Theorems 1.2 and 1.1, first question | **PASS** | **refutation-failed** |

I accept the common estimates and the located rough set construction first, then
Corollary 4.3, then the mixed estimate and Theorems 1.2 and 1.1. There is no
unsupported essential step in either derivation. The first argument in problem
order uses the located set and its actual admissibility. A numerical bound on
the maximum for multiplier 2 alone would be insufficient.

## Scope and contract

I checked both extracts from `wiki/problems/unit_fractions/E0327/_index.md` and
`wiki/problems/unit_fractions/E0327/claims/2026_07_29_della_pietra.md` in the
subject, the 30 July 2026 revision of Della Pietra in `327.pdf` pp. 1–13 through
the proof of Theorem 1.1, p. 14 errata and p. 15 references, `327.py.txt` and
`327-cert.py.txt` as text, and `breteche.pdf` pp. 1–5. The latter is de la
Bretèche and Tenenbaum, arXiv:2403.19320v6, 4 August 2025. The supplied second
target appears explicitly in Corollary 4.3 on p. 8. The start of p. 2 describes
the set construction and the even-endpoint theorem. This locator difference in
the assignment creates no ambiguity about the proposition reviewed.

The reviewer records a fresh isolated refutation assignment, no participation in
authorship or earlier use, the authorized and actual reading, an unchanged
frozen subject and no excluded exposure. The supplied alternative derivation of
Proposition 2.1 is disclosed mathematical material under examination. The report
checks it. I found no sign of disqualifying exposure. Both claims have
identifiable restatements, weakest steps, concrete attempted refutations,
premises, limitations, explicit verdicts and separate checklist findings. I
checked the coverage of quantifiers, exceptions, circularity, termination,
heuristics, finite evidence, changes of model, uniformity, extrema,
consequences, hypotheses, composition, numerical certification, controls,
reruns, caches and fidelity. Inapplicable items are accounted for. No native
L-claim is consumed, including by a consequence. No conditional or pending
standing is needed.

## Common proof audit

- Splitting $\log Y$ and factoring at exact prime powers before dropping
  coprimality costs at most $(1+C_1+C_2)Y\sum_{m\le Y}g(m)/m$. The Euler upper
  bound and Mertens then give Proposition 2.1 for $Y\ge2$. Only 1 occurs
  below 2. The binomial coefficient estimate, factorial expansion with total
  floor error $O(Y)$, convergent higher powers and partial summation in the
  report suffice for the prime estimates. The book citation is dispensable.
- The $z$ moment has uniformly summable higher powers because weighted primes
  are at least 3 and $1<z<2$. The rough version retains
  $\rho=\prod_{p<L}(1-1/p)\asymp1/\ell$, where $\ell=\log L$, for $Y\ge L$.
  Below $L$ there are no failures. Right endpoints of the geometric grid in
  $\log(\log x/\ell)$ dominate all smaller counts in each grid interval. The
  strictly negative exponential rate makes the union bound summable, including
  the separate initial interval. For a decreasing weight $r^{\Omega_L}$ the
  ranges $D\ge x$, $L\le D<x$ and $D<L$ give the reported two-term bound, also
  when 2 is separately excluded. The term involving $\log(3D)$ is needed all the
  way down to $D=1$.
- I checked the external statement and application, **claims checked**, §2 and
  Theorem 3.1, especially (2·7) and (3·1)–(3·4). For $U,V,mU+V$ with $m=1,2$ the
  product is primitive of degree 3, norm at most 2, with identity factor matrix.
  Both tuple weights factor across coprime component products even with the gcd
  and support conditions, and are at most 1. Thus $A=B=1$, both geometric
  parameters $1/2$ and $\epsilon=1/5000<1/4500$ work uniformly. The nonnegative
  sums fit in $[1,P]^2$ with $P=\lceil4X/\delta\rceil$, $x_j=y_j=P$ in (3·3).
  The size hypothesis holds eventually and bounded smaller blocks cost a fixed
  constant. This justifies the actual wedges despite the broader wording
  on p. 3. The truncated sum goes to $2P$ and the sieve to $P$. Neither the
  introductory translation nor the denominator in (4·4) is used.
- At odd $p$ the union of the three lines has $3p-2$ points. Two vanishing forms
  force the origin, killed by the gcd. The exact valuation condition and the
  unit test on the other forms give $(1-1/p)^2p^{-e}$ for one positive
  valuation. Removing the product cutoff is an upper bound by nonnegativity and
  the Chinese remainder theorem. The local sum is $1+(1-1/p)^2\sum r_i/(p-r_i)$,
  with error from $1+\sum r_i/p$ bounded by $3/p^2$ since $r_i(2-r_i)\le1$. At 2
  the source factor is $1+1/16+1/12+1/32=113/96$, and odd support in the mixed
  case forces the factor 1. I get the same coefficients below and above $L$,
  respectively $1/2,5/4$ and $1,R$ where $R=\alpha+\beta+s$. Including the root
  product gives $X^2y^{-7/4}\ell^{-3/4}$ and $X^2y^{R-3}\ell^{1-R}$ for
  $y=\log X$ on blocks beginning at $L$.
- I checked the independent marked-point sieve as well. Survival majorizes the
  actual weight pointwise, including zero weight at the origin. Divisor
  inversion gives $\lambda_1=1$ and the main quadratic form $1/H$. For periods
  $[d,e]\le D^2$, incomplete squares cost $O(P[d,e])$ before coefficients and
  $O(PD^6)=O(P^{7/4})$ overall. The unrestricted product mean of $\log r$ is at
  most $3\log z+O(1)<\tfrac12\log D$ for $z=P^{1/100},D=P^{1/8}$ eventually. At
  least half the mass therefore remains. The omitted primes cost a bounded
  factor uniformly in $L$. This second argument supplies both bounds even
  without appealing to the external theorem.

## Corollary 4.3

The target is $f_2(N)\ge c_2N$ for every sufficiently large integer $N$, with a
single positive $c_2$. Inclusion-exclusion at fixed $L$ and the relative rough
tail let $K$ be chosen before $L$. Taking $\delta=1/2$ gives at least $N\rho/4$
regular rough integers in $[N/2,N]$ eventually.

For each oriented witness write $b=gu,c=gv$ with coprime $u,v$. Then $x=u+v$
divides $2g$, so $2b=uxd$. By $\Omega(v)\le\Omega(u)$, $u=1$ would imply $v=1$,
contradicting distinctness. Thus $u\ge L$ before enlargement. The single
possible factor 2 of $x$ explains the extra unit in the exponent in (9).
Complete additivity handles overlap with $d$. The replacement
$4^{-\Omega(u)}\le2^{-\Omega(u)-\Omega(v)}$ is in the required direction. Every
deleted point is charged, including ties.

I obtain the two normalized block bounds with factors $4^K\ell^{-M}y^{M-5/2}$
and $4^K\ell^{1/4-M}y^{M-7/4}(\log(3N/X^2))^{-3/4}$, $M=A\log4$. The first sums
to $O(4^K\ell^{-3/2})$. For the second, $ux\le2N$ gives endpoint logarithm at
least $\log(3/2)$, with bounded difference from $\log(3D)$. The report's
$(77,21)$ is a valid tie with $D=1$. Splitting at $y=(\log N)/4$ yields
$O((\log N)^{M-3/2})$ before the fixed prefactors because $M-7/4>-1$ and the
decreasing endpoint power is integrable. With $M<3/2$, choose $L$ and then $N$
to charge at most $N\rho/16$ to each loss. The remainder has size at least
$N\rho/8$, and any conflict would have lost its endpoint of larger or equal
$\Omega$. Hence $c_2=\rho/8$ is absolute after fixing $L$. This disproves the
universal $o(N)$ bound in the finite convention.

## Theorems 1.2 and 1.1

For odd $a$ the mixed divisor $a+2b$ is odd. In reduced coordinates $a=gw,b=gu$,
the integer $x=2u+w$ is coprime to $uw$ and divides $g$. The unique inverse is
$t=g/x$, with $a=twx,b=tux$. The case $a=b$ is included. If $u=1$, then
$3\le x\le2+2/\delta<L$ contradicts $x\mid b$ and roughness. The smallness of
$x$ is needed for the alternative wording on p. 9. The examples $(35,7)$ outside
the ratio bound and $(15,5)$ with smaller $L$ are valid. For bounded
$2<L\le2+2/\delta$ the finitely many pairs $u<L,w\le2u/\delta$ cost
$O_\delta(N)$, absorbed by $O_\delta(N\ell^{-2})$. The final construction uses
$L>6$.

The first erratum is sound for the constrained points with blocks starting at
$L$. The second erratum's assertion that equality must be abandoned is false.
Since $w<x$, $\Omega_L(w,x)=\Omega_{\ge L}(w)$. The printed inequality still
follows, and even its extra $q_o$ is fixed. The report correctly distinguishes
this error from an essential change to the proof. The faithful box
specialization, order of restricting the blocks, and two limiting operations are
sufficient clarifications. Neither target needs a changed statement or a new
unproved premise.

Write $M=A_b\log q_b+A_o\log q_o$, $E=M+R+s-4$, $H=M+R-3$. After extracting
$Nq_b^{K_b}q_o^{K_o}$, I get $\ell^{-E-3}\sum y^E\ll\ell^{-2}$ and
$\ell^{1-R-M}\sum y^H(\log(3N/X^2))^{s-1}$. The latter vanishes for fixed $L$.
At the low end the three cases $H>-1$, $H=-1$, $H<-1$ give respectively powers
$(\log N)^{H+s}$, $(\log N)^{s-1}\log\log N$ and $O_L((\log N)^{s-1})$. The high
end costs $O((\log N)^{H+s})$ because the endpoint stays positive and $0<s<1$.
Here $H+s=E+1<0$. The normalized bounds are independent of both offsets.

The order of choices is valid. After fixing $K_b$, set
$K_o=\lceil c\log\ell\rceil$ at the final $L$. Relative to $N\rho$ the
nonregular odd loss and the main mixed loss decay as $O(\ell^{1-c\log z_o})$ and
$O_{K_b}(\ell^{c\log q_o-1})$ as $L$ grows. Then $N$ grows with all parameters
fixed. The odd projection costs at most the number of mixed pairs against the
original source. The two losses of $N\rho/32$ leave a gain of $N\rho/16$ from
the $N\rho/8$ doubled survivors. Parity excludes odd conflicts, doubling
converts even conflicts exactly to multiplier 2, and the projection removes
every mixed conflict. With $\eta=\rho/16$ the floor bound
$(1+\eta)\lfloor X/2\rfloor\ge(1/2+\eta/4)X$ holds for $X\ge2(1+\eta)/\eta$.
This covers both endpoint parities and gives a positive proportional gain over
$\lceil X/2\rceil$ eventually.

## Exact arithmetic and reproduction

I reran `util/check_parameters.py` with the stated Python flags and absolute
paths. Its rational degree-32 exponential lower bound and geometric remainder
starting at degree 33 are valid on $[0,2]$. The 64 certified bisections give
width $2^{-63}$, and row 4 correctly reverses the interval. Its method avoids
the supplement's logarithm substitution and tail indexing. I reproduced the five
one-at-a-time parameter failures at the indicated rows and both the
shortened-bisection and inconclusive-exponential failures. All seven exited
nonzero. In particular $A_o=1.16311$ still gives a positive margin but fails the
printed stronger bound.

I independently used $v=1-1/x$ and $\log x=\sum_{i\ge1}v^i/i$ by integration.
Past degree 180 the positive remainder is at most $v^{181}/(181(1-v))$. My
rerunnable calculation follows. It uses plain Python 3 with the standard library
and no input files.

```python
from fractions import Fraction as F
def bounds(x):
    v = 1 - 1/x
    low = sum(v**i/i for i in range(1, 181))
    return low, low + v**181/(181*(1-v))

a,b,d,o,z,c = map(F, ("1.000001","2.48933","1.16312","1.34288","1.34305","3.3912"))
f,j,k,h = map(bounds, (F(4),b,o,z))
def rows(i):
    return (a*f[i]-F(5,2), d*h[i]-z+1, c*h[i]-1, 1-c*k[1-i],
            a*j[i]+d*k[i]+1/b+1/o+2/(b*o)-4)

for l,u in zip(rows(0),rows(1)):
    print(l*10**14//1, -((-u*10**14)//1))
```

The resulting integer enclosures in units of $10^{-14}$, in Table 1 order, agree
with the rerun.

| Quantity | Lower | Upper |
| --- | ---: | ---: |
| $A_b\log4-5/2$ | -111370425258575 | -111370425258574 |
| $A_o\log z_o-z_o+1$ | 427305720 | 427305721 |
| $c\log z_o-1$ | 21119986896 | 21119986897 |
| $1-c\log q_o$ | 21807714180 | 21807714181 |
| $E$ | -100040772374271 | -100040772374270 |

All five strict one-sided printed margins follow, as do the required signs. The
bases satisfy $1<q_o<z_o<2$ and $q_b>1$. Since $A_b>1$, a source moment base
arbitrarily close to 1 from above exists by differentiation.

## Limits

I inspected the supplied wrapper and target as inert text only. The supplement's
250-term bound follows from its positive odd-power series with $0<v\le3/5$. Its
loops do not prove uniformity. The constant prime-2 comparison, one-pass
dictionary and denominator test cannot establish their advertised general
conclusions. The report supplies direct proofs instead. No supplied program
execution, historical priority, earlier release, variants manuscript, other
literature proof, published edition, single infinite set, formal verification or
repository filing is certified. The external theorem's statement and actual
hypotheses were checked, with its full proof outside scope. This grade is for
the two mathematical verdicts and the retained private report only.
