---
name: problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/grade
title: "Problem 301 — grade of the independent lower-bound review"
desc: |
  Grade for Problem 301. The result excludes the proposed half-density
  asymptotic.
created: 2026-12-22T04:50:11Z
updated: 2026-12-22T04:50:11Z
---

# Problem 301 — grade of the independent lower-bound review

***

**PASS** for `report.md` under the whole-claim contract in `verification.md`.
I accept **refutation-failed** for Theorem 1.1, the negative answer to the
half-density asymptotic question, and the positive proportional improvement
over the open-left half interval. I found no unsupported essential deduction.
This verdict uses the range and limit qualifications below.

## Subject and independence

Independent grader (GPT-6), examining the packet on 2026-12-22 at 04:42–04:44
UTC. The independent reviewer (GPT-6) records a fresh refutation assignment,
examination from 04:36 UTC, no authorship, an unchanged extraction, the
permitted and actual reading, and no excluded exposure. I worked in a separate
fresh context, distinct from the reviewer and the author, with no part in
constructing either the proof or the report. My mathematical inputs were
confined to the supplied packet. Its contents match the stated reading
boundary and I found no evidence of a breach. The independence judgment rests
on that record and the material supplied.

The freeze at 2026-12-22 04:33:26 UTC in `subject.md` identifies the Statement
of `wiki/problems/unit_fractions/E0301/_index.md` and Claim of
`wiki/problems/unit_fractions/E0301/claims/2026_07_30_della_pietra.md`. I
checked these against the 30 July 2026 draft in `301.pdf`, pp. 1–8 and
references on original p. 10, including §§2–7. I read `breteche.pdf`
(arXiv:2403.19320v6, 4 August 2025), `301.py.txt` as inert text, the direct
analytic input in `subject.md`, `report.md`, `check_window.py` and
`verification.md`. The index identifies the supplied files and their
locations.

The report identifies its subject, reading limits, independent derivations,
executable check and reproduction instructions. It restates the exact eventual
quantifier and distinctness convention, addresses the ten problem-specific
items and the canonical modes and named patterns, rederives the three weakest
steps, and attempts a substantial independent attack on the decisive
logarithmic saving. Its premise record, full verdict words and scope match the
evidence. This is one source claim with two consequences. No local claim,
pending premise, batch order, statistical inference or prior verdict enters
the proof.

## Checks of the derivation

### 1. Every length and both boundaries.

Length one would repeat a denominator, and the empty sum is impossible. For
$k\ge2$ at most one term equals $1/N$, with every other term greater. Thus
$ak<N$, excluding $k\ge3$ on the entire chosen interval and forcing $a<N/2$
for $k=2$. With $b<c$ divide by their gcd $g$ to get coprime $r,s$ and
$grs=a(r+s)$. Then $r+s\mid g$ gives unique $t=g/(r+s)$, with $a=trs$,
$b=tr(r+s)$, $c=ts(r+s)$. Oddness forces even endpoints. The bound $c/a<3$
gives $r<s<2r$, so $r=1$ is impossible. Both $r,s\ge L$, while $t=1$ is
allowed.

### 2. One variable.

Splitting $\log Y$ in the weighted sum and factoring exact prime-power
divisors before dropping coprimality gives $(1+C_1+C_2)Y\sum_{m\le Y}g(m)/m$
as an upper bound for $\log Y\sum_{m\le Y}g(m)$. The Euler majorant times the
Mertens product gives Proposition 2.1 since $(1-1/p)(1+S_p)\le 1-1/p+S_p$. The
unit handles $1\le Y<2$. The review's binomial estimate gives the prime bound
and the comparison with exponent $1+1/\log Y$ changes the log product by
$O(1)$. The higher-power sum is uniformly summable because any increasing
weight occurs only at $p\ge3$ with $z/p\le2/3$. Thus the book [5] is
dispensable. At a weighted prime the linear coefficient is $z-1$ or
$\gamma-1$. On successive log-log intervals the exceptional bounds have ratio
$\exp(z-1-A\log z)<1$. The rough version carries $\rho_L$. **Displays (4) and
(5) are valid here for $Y\ge L$** and fail without restriction at $Y=1$. For
$1\le Y<L$ there are no regularity failures, and the only rough integer is the
unit, covered by $Y(\log(3Y))^{\gamma-1}$ up to a constant. For $L\le Y<x$ the
residual bound with cutoff $Y$ implies this same second term. These cases
close both lemmas.

### 3. Three forms.

I checked §2 and Theorem 3.1, (3·1)–(3·4), of the supplied preprint at
statement and application depth. The product $RS(R+S)$ is primitive of degree
three and norm one, with three distinct irreducibles, identity exponent matrix
and two variables. Coprime tuple products make both the gcd restriction and
the weights factor, so $0\le F\le1$ gives (2·1) with $A=B=1$. The two source
exponents $1/2$ give the ceiling $1/4500$ for the chosen $1/5000$. For
$m=\lceil X\rceil-1$, $(m,8m]^2$ contains the needed region. The nine boxes
with upper endpoints twice their side lengths satisfy the integer and size
conditions uniformly for large $X$. Bounded $X$ has $2<L\le X$ and costs only
a constant. The theorem uses the backward intervals and denominator $p^2$,
giving $1-(3p-2)/p^2$ for each $p>3$ in the root product up to $\min x_j$.

In (2·7) all quotients must be units at a prime of the tuple. Two positive
valuations force the third, killing the gcd weight. On each axis an exact
valuation $e$ and an independent unit give density $(1-1/p)^2p^{-e}$ by an
invertible linear change. At $p<L$ only the sum axis survives. At $p\ge L$ the
three weights are $\gamma,\alpha,\beta$. Thus the factors are $1+1/p-1/p^2$
and $1+\sigma/p+O(p^{-2})$ respectively, with $\sigma=\gamma+\alpha+\beta$.
Both small primes cost bounded factors. Dropping the product restriction
retains the prime cutoff $x_1+x_2$ from (3·4), essential for a finite bound.
Combining the two products gives (9) uniformly even when $L$ approaches $X$.

### 4. Independent attack.

The earlier forward intervals also fit these boxes after shifting the base.
The $p^r$ in (4·4) would lose the logarithmic saving if substituted into
(3·3). The review's second proof avoids that issue. At each pair, omitting
multiplicities and gcd exclusions gives an upper bound. Its random selection
is a pointwise identity for the resulting product. The square majorizes the
empty selection. For the squarefree support, inversion gives

$$
\lambda_d m_d=\mu(d)h(d)G^{-1}
  \sum_{j\le D/d,\ (j,d)=1}h(j).
$$

Hence $\lambda_1=1$ and $|\lambda_d|\le d$ by $m_p\le3/p$ and $p\ge5$. The
divisor expansion of $m_{[d,e]}$ diagonalizes the main term to
$\sum_b h(b)/G^2=1/G$. Residue errors sum to $O(BD^6+D^8)$ since
$[d,e]\le D^2$. At $D=\lfloor X^{1/20}\rfloor$ this is smaller than
$X^2/\log^3X$. For $z=D^\eta$, choosing fixed small $\eta$ bounds the mean of
$\log d$ by $\frac12\log D$, so the retained mass is at least half. The local
deficits are $2/p+O(p^{-2})$ below $L$ and $(3-\sigma)/p+O(p^{-2})$ above.
This gives (9) also when $z<L\le X$, since the three logarithms are then
comparable. This independently proves the block estimate without relying on
Theorem 3.1.

### 5. Composition.

At $x=r+s$ the head and smaller endpoint count the common factors $t,r$ twice
with different weights. Additivity holds even for repeated primes. The
residual range $Y=N/(rx)$ is used only for $Y\ge1$. Since $2X^2<rx<12X^2$, the
ratio $\log(3N/X^2)/\log(3Y)$ lies between one and $1+\log12/\log3$,
sufficient for the negative power. Writing $y=\log X$, $\ell=\log L$,
$U=\log N$, $H=M+\sigma-3$, $E=H+\gamma-1$, the normalized block bounds are

$$
y^E\ell^{-E-3},\qquad
y^H\ell^{-H-2}(\log3+U-2y)^{\gamma-1}.
$$

The first sums to $O(\ell^{-2})$ uniformly. At fixed $L$ the second tends to
zero. Up to $U/4$ this follows by summing $y^H$ with factor $O(U^{\gamma-1})$,
allowing a logarithm at $H=-1$. Above $U/4$ the last argument stays above
$\log6$ and its powers sum to $O(U^\gamma)$, giving $O(U^{H+\gamma})$ with
$H+\gamma=E+1<0$. No uniform decay in $N$ over changing $L$ is needed.

## Numerical evidence

The seven exact inputs in (22), the submitted text and the independent checker
agree. The positive-series tail in the submitted text has the correct first
omitted power and denominator. I did not run that code. I inspected and reran
the reviewer's own `check_window.py` from this directory with
`/usr/bin/nice -n 19 /usr/bin/python3 -I -B -S "$PWD/check_window.py"`. The
degree-24 exponential lower sum and the next term times $26/25$ enclose the
true value on $[0,1]$. All four logarithms lie inside that interval. Strict
comparisons preserve the bracket and a tie within the uncertainty raises. The
five reported lower bounds reproduced exactly, and each of the five single
changes specified in `report.md` gave status 1 on its intended row.

I cross-checked directly using $t=1-1/x$ and $-\log(1-t)=\sum_{j\ge1}t^j/j$.
The omitted tail after 100 terms lies strictly between zero and
$t^{101}/(101(1-t))$. The last margin is
$-1-E=3-A_h\log q_h-A_t\log q_t-2/(q_hq_t)-1/q_h-1/q_t$. Both endpoints of
each interval have the same floor in units of $10^{-18}$.

| Row in Table 1 | Reviewer lower bound | Floor of direct enclosure |
| --- | ---: | ---: |
| 1 | 4999833341 | 4999833341 |
| 2 | 4273057203458 | 4273057203459 |
| 3 | 211199868963107 | 211199868963110 |
| 4 | 218077141807696 | 218077141807699 |
| 5 | 317439143911264 | 317439143911265 |

All five strict inequalities follow. Changing only $A_h$ to $1.00001$ also
made this independent check reject the first row with status 1.

The separate calculation is in [check_margins.py](check_margins.py). From its
directory run `nice -n 19 python3 -I -B -S check_margins.py`.

## Limits, deletion and conclusions

Take $K_h$ first, using the uniform rough exceptional estimate.
Inclusion–exclusion gives $N\rho_L/6+O(2^{\pi(L)})$ in the open low interval,
hence at least $N\rho_L/12$ regular heads eventually. For
$K_t=\lceil c\log\log L\rceil$ the top loss relative to $N\rho_L$ is
$O((\log L)^{1-c\log z_t})$. The conflict ratio has limsup in $N$ bounded by
$O(q_h^{K_h}(\log L)^{-1+c\log q_t})$. Both exponents are negative. Choose $L$
large, then take all sufficiently large $N$ at that fixed $L$.

This is a two-stage smallness assertion. The review's countercheck of a
stronger fixed-$L$ interpretation works. The binomial lower bound on prime
counts gives two primes $r<s$ in $[L,L^{3/2}]$ with $s/r\le5/4$ by
subdivision. Then $r+s<L^2$ for large $L$, so each of $rs,r(r+s),s(r+s)$ adds
at most two counted factors. The indicated interval for $t$ has length at
least a quarter of $W=N/[s(r+s)]$. Lowering both thresholds by two leaves a
positive proportion of rough $t$ for sufficiently large admissible choices.
Each gives a distinct incident head with the stated endpoints. Consequently
one cannot infer $o(N)$ deletions for every fixed choice.

Deleting only heads costs at most $E_N$ and removes all relations. With the
top loss and conflicts each at most $N\rho_L/48$, the gain above $N/2$ is at
least $N\rho_L/24$. If the claim's pronoun covers all involved elements,
deletion costs at most $3E_N$ and each tolerance can be tightened to $1/96$,
giving the same gain. The two $1/48$ estimates alone do not prove that
variant. The full top interval has $\lfloor N/2\rfloor+1$ entries, and
$(N/2,N]$ has $\lceil N/2\rceil$. Thus the improvement over the latter is at
least $N\rho_L/24-1/2$, eventually a positive proportion. The finite maximum
satisfies $\liminf f(N)/N\ge1/2+\rho_L/24$, excluding convergence to $1/2$.

This private grade covers the supplied source argument and the two
consequences only. It does not certify a general estimate, a separate upper
bound, finite proxy experiments, the full proof or journal text of the
external theorem, the book attribution, historical priority, formal
verification or a native claim tier. A durable filing would need the report,
independent check and frozen inputs available with the record.
