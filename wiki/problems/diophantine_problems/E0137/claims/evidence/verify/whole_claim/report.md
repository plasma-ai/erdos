---
name: problems/diophantine_problems/E0137/claims/evidence/verify/whole_claim/report
title: "Problem 137 — adversarial review of the written proof"
desc: |
  Adversarial review of An's written proof for every length, with five
  independent computations and explicit spectral premises.
created: 2026-12-22T05:52:07Z
updated: 2026-12-22T05:52:07Z
---

# Problem 137 — adversarial review of the written proof

***

## Subject

**Reviewer.** Independent mathematical reviewer (GPT-6). I had a fresh,
isolated assignment to find a false statement, missing step, failed source
application or counterexample. I did not construct the argument, build on it in
an earlier assignment or see an author's working discussion. I am not grading
this record.

**Freeze.** 2026-12-22 04:52:30 UTC. Examination on 2026-12-22 UTC, completed
at 05:07:42 UTC. The native extracts are the Statement in
`wiki/problems/diophantine_problems/E0137/_index.md` and the Claim and its
consequence in
`wiki/problems/diophantine_problems/E0137/claims/2026_12_15_an.md`. The proof
subject is the
[15 December 2026 edition](https://github.com/dawncx0825/jsp-000141-erdos-137/tree/fa8a96390240e6954f7cbcb3d6704800e3310b6e)
of Xiru An, *Powerful products of consecutive integers*, `137.pdf`, Theorems 1,
2, Lemma 3, Corollary 4, Theorem 5 and the arguments and finite claims in
§§1–5. The scope includes every start and every length in the question.
Multiplicity means the exponent in the **whole integer product**.

**Independent checks.** The derivations below and the five programs in the
appendix are the evidence. The appendix gives exact rerun instructions. All
five use only constants from the mathematical problem and proof. The optional
comparisons read frozen text after generating the data in question. No run of
the source programs is needed.

## Independence and reading boundary

I was allowed the frozen assignment (`subject.md`), review contract
(`verification.md`), written subject, inert inputs and the three specified
source excerpts. I read those instructions and the mathematical extracts as
supplied. Nothing in the frozen sources was changed during my review. I had no
excluded communication, advocacy, sibling findings, plans, outside research,
network access or other mathematical material. I did not inspect the
repository, the later formal development or any claim standing text. Paths
below refer to the specified editions, with `inputs/` and appended `.txt` on
non-text filenames used only in the inert extraction.

I read the whole written paper including the image of p. 10. For the two
[14 December 2026 OpenAI preprints](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints),
the supplied bounds were pp. 7–14, 71–92 and 183–202 of *Absolute spectral
height inequalities on the projective line* (`height.pdf`, H), and pp. 7–18 and
159–180 of *The Erdős–Mollin–Walsh conjecture and gaps in powerful
progressions* (`gaps.pdf`, G). I searched inside these excerpts and read the
relevant statements, definitions, local derivations and proof portions,
principally H pp. 7–13, 73–74, 90, 188, 193–199 and G pp. 10, 12, 14–15,
160–162, 165–168, 178–179. I read both supplied pages of Brown,
[arXiv:2303.05395v1](https://arxiv.org/abs/2303.05395v1), `sylv1.pdf`. These
are original page numbers.

I examined `verify.sh` and `proof/` files `audit.py`, `block.cpp`,
`checkblocks.py`, `combine.py`, `constants.py`, `gauss.cpp`, `interval.py`,
`long.py`, `middle.cpp`, `mixed.py`, `odd.cpp`, `small.cpp` and `verify.py` as
data. I read `results/g84.txt`, `results/interval.txt`, `results/middle.log`,
`results/o135.log`, `results/s62.log` and the group totals in
`results/b80.log`. The independent programs also compared all rows of
`certificates/rules17.txt`, `results/g84.txt` and `results/b80.log`. No script,
link or executable in the source material was run. I make no finding about
whether the author's build and shell command run verbatim on any particular
system.

## (a) Restatement

For each integer $a\ge1$ and integer $k\ge3$, some prime $p$ has
$\sum_{i=0}^{k-1}v_p(a+i)=1$. The absence of such a prime is exactly the
definition of powerful in the question, since every positive exponent would
then be at least two. Thus the answer would be **no**. Length two cannot be
included because $8\cdot9=2^3 3^2$.

Write $P(n)=\prod_{v_p(n)=1}p$ and $P_5$ for this product omitting 2 and 3. The
auxiliary equivalence concerns **all** integers $N\ge2$. Exactly $N=2,3,49$
have $P_5((N-1)N(N+1))=1$. The proof must still exclude powerful blocks of
lengths 3–12, 13–17 and all lengths from 18 onward. No upper bound on the start
is an initial hypothesis.

## (b) Checklist verdicts

| Audit item | Finding |
| --- | --- |
| Quantifiers and scope, including almost-all versus all | Survives. The small-center fallback, starts through 48, the cutoff at 44 bits, and endpoints 12/13, 17/18, 34/35, 127/128 and 511/512 are accounted for below. No density exception, limit superior or limit inferior is used. |
| Termination and circularity | Survives. Cone norms increase under a fixed cap, a primitive target has decreasing coordinate sum, and the induction for the prime sum strictly decreases its argument. No equivalent form of the conclusion is a premise. |
| Heuristics, correlations and exceptional sets | Inapplicable. The score merely chooses a center. No inference uses random sampling, density or an independence model. |
| Model and convention changes, including model-class transport | Survives. The source gains, marked lines, local normalizations and common-block intersection are transferred explicitly below. There is no claim classifying an axiom system or certificate class. |
| Finite and statistical overreach | Survives. A finite test is used only after an analytic or combinatorial reduction, including the nonsquare and Gaussian branches. No statistical extrapolation is used. |
| Uniformity, including extrapolation over an infinite family | Survives. Constants in the first bound are independent of $N$. In the second, $q,r,W,F$ vary with $k$. The proof for $k\ge512$ is analytic. Frequency sums have bounded support for each application and the contact sums are finite. |
| Extremal claims in their own units | Survives. The attainable length-two example proves sharpness. For odd $m$, $b_*$ is only an upper bound. Slope and gap were evaluated separately in the stated units at the indicated heights. |
| Consequences, inventory and hypotheses | Survives. A simple prime in one term need not suffice. I checked the repeated-class obstruction, each remaining length range, both directions of Theorem 2 and the final negation of powerfulness. Each finite inventory and its covering property are derived below. |
| Composition and premise strength | Survives on the identified external statements. The G progression theorem and its finite tables do not imply the needed triple classification by themselves. The new local and global specializations and finite searches are essential. |
| Computation and certified brackets | Survives for the independent calculations. All decisions use integer or rational comparisons, with outward logarithm bounds, integer roots corrected in both directions and no exhausted numerical cap. Periods are exactly $p^2$. |
| Falsifiability | Survives. A wrong cell or smaller endpoint gap fails `rates.py`. A new surviving center, a missing lifted residue or a changed count fails `centers.cjs`. An additional Gaussian solution or incorrect norm identity fails `gaussian.py`. A residue without an eligible index or a final powerful left neighbor fails `blocks.cjs`. A surviving product fails `middle.py`, which also rejects $8\cdot9$ as a positive witness case. Python requires assertions enabled, and failed checks give nonzero exits. |
| Reproduction, caches and coverage | All mathematical searches were recomputed. No cached list supplied coverage. The optional row comparisons are separate. The literal author command in §5 was outside the permitted execution scope, so that software reproducibility claim remains untested. |
| Source and verdict fidelity | Source statements and specializations checked as described below. No verifier quotations or prior standing were supplied for review. No verdict is inferred from a source's assertion of success. The mathematical verdict is written in full. |

## (c) Three weakest steps and independent derivations

### 1. Selecting half the automorphisms while changing the coefficient field

Use natural logarithms and $H_N=\log N$. For $N\ge2^{44}$, put
$F=\mathbf Q(\sqrt3)$, $\zeta=e^{\pi i/6}$, $U=((1,\zeta),(1,\zeta^{-1}))$ in
row notation, $L(z)=(z,1)U$, $z^6-z^{-6}=2iN$, $P=[L(z)]$ and $E=F(P)$. The
equation gives two reciprocal moduli for $z$, neither one. Complex conjugation
in split coordinates sends a ratio to its inverse conjugate. Thus $P$ is
nonreal. The twelve ratios are $\zeta^{2j}z,\zeta^{2j+1}/z$, $0\le j<6$. A sign
change of $i$ inverts the solution set. The row swap in the matrix cancels that
inversion over $F$. Conjugating the corresponding monomial transformations in
the split basis changes their matrix in the original basis only by a scalar.
This is the field argument in G Lemma 15.6 and yields the required totally
imaginary Galois $E/\mathbf Q$, with at least two distinct conjugates over $F$.

At an embedding use its own image of $U^{-1}$. Its determinant has modulus one.
Changing the lift from $F$ just interchanges split coordinates, giving a
conjugation-compatible metric invariant in height under ${\rm Gal}(E/F)$. At
finite places $U$ is integral unimodular and $z$ a unit. At infinity the two
moduli are $\exp(\pm2h)$, $12h=\log(N+\sqrt{N^2-1})$. Subtracting
$\tfrac12\log|z|$ from the log norm and using the product formula gives
$h(P)=h+\tfrac12\log(1+e^{-4h})$. Similarly each twelfth-root flag has height
$h_0=\tfrac12\log2$ and is defined over $F$. Hence
$2h(P)\le(H_N+\log2)/6+0.00009$ since $N^{-1/3}<0.00009$.

Let $e=[E:\mathbf Q]$, $q=3/25,\ l=3/10$. In $t=1/u$ the two intervals
$(q,l),(l,1)$ have orders $1,2$, so $R=2-l-q$. Choose the order profile $a$ on
precisely the $e/2$ automorphisms $g$ fixing $F$, and set $\Lambda_g=g^{-1}P$
there. Only $g\Lambda_g$ is the evaluated line. H (10.6) is therefore
satisfied, including identical values on all lifts of the chosen embedding. H
(10.1) gives total marked mass $R/2$, distributed uniformly on the $F$-orbit.
It is disjoint from the flags. Since every complex conjugation fixes $F$, the
orders themselves are allowed envelopes. One class for the two intervals of
each fixed $g$ meets Definition 9.13. No clipping term remains. For any
conjugation the selected graph consists of $e/4$ unordered pairs, with opposite
vertices in distinct classes. Thus the normalized form is $(C_P+D_+)/2$ by H
pp. 193–195, including the positive reflection and the single negative
same-mark cross term.

In H (10.7) only the identity embedding on $F$ contributes. Its local gain
equals $(V_v-C_v/2-\delta_v\int a^2dR/4)/2$. In fact the two differences in
(10.8) are equal. Subtracting half the contact change from the volume change
exactly cancels the change in the different. The surviving different is that of
$F$, whose discriminant is 12, so $\sum n_v\delta_v=(\log12)/2$,
$n_v=[E_v:\mathbf Q_p]/e$. Substitution into H (10.5) and multiplication by two
yields

$$
\sum n_v(V_v-2w_v h(\alpha_v))
\le R h(P)+(C_P+D_+)/2+\tfrac12\sum n_v C_v+
(\log12)\int a^2dR/8 .
$$

In particular the flag term doubles. Retaining an undoubled flag term would
give an unjustified gain.

**Local comparison.** For a shift $j$ at $v\mid p$, H §6.2 picks the component
with residue embedding ${\rm Fr}^{-j}\bar\iota_v$ on the underlying $F_w$.
Applying $\phi^j$ to the first factor sends it to the zero-shift component,
multiplies the bracket valuations by $p^j$, and carries the kernel generator to
$\pi_w-[\pi_w^\flat]$ for compatible roots. In
$A_{\rm inf}\otimes_{W(k_w)}\mathcal O_{F_w}$ the two maps to G's
$A_{\iota_v(F_w)}$ agree on Witt constants. Each nonzero residue lift satisfies
its prime-to-$p$ root of unity equation and is fixed by its residue. Modulo
$\pi_w$ the resulting map is the identity on the tilt. Both modules are
complete, separated and $\pi_w$-torsion free. Successive lifting gives
surjectivity and repeated division of a kernel element gives injectivity.
Evaluation, the compatible generator and the algebraic lifts then agree. No
extra different factor enters the local derivative. Finally
$p^{-j}du_0/u_0^2=du/u^2$ at $u=p^ju_0$.

In the selected integral chart, after the shifts $x=uw_v$, the two zeroth
entries are brackets of valuations $x/2,\nu(s)-x/2$. Let $r$ be their minimum.
Their quotient in ascending divisibility order is integral. Eliminating with
the smaller entry and multiplying its column by the kernel generator leaves
second-layer valuations $r$ and at least $d\log p-r$, including when the second
column is the pivot. The two-layer lower bound is $\min(x,d\log p,2c\log p-x)$
for $\nu(s)\ge c\log p$. The single layer gives $\min(x/2,c\log p-x/2)$. The
calculation holds first at value-group shifts, then by continuity. Interleaving
other slots restricts the kernel, so it cannot lower these minima. The scalar
contact is still payable.

**Local inputs.** I checked G (3.3)–(3.4), (15.9) and (15.11) at denominator 1.
Put $m=v_p(N),r_p=v_p(N^2-1)$. At $m\ge2$ the pairs $(c,d)$ for $p>3,3,2$ are
respectively $(m,m-1),(m-1,m-3/2),(m-1,m-1)$. Indeed
$y=z^6=iN+\eta,\ \eta^2=1-N^2$ is close to a sign. Taking the sixth root loses
$v_p(6)$. In the boundary case $p=m=2$, solve $u^2+u=(y/\epsilon-1)/4$ in an
unramified extension by separable reduction and take the cube root of $1+2u$
near 1. This gives the required unramified ratio. The determinant with $L(t)$
is $-i(z-t)$ for the chosen twelfth root $t$, so a primitive flag and its
unimodular completion give the same closeness. At odd primes transferring to a
bracket loses the valuation of a uniformizer. At 2 write $s=\pi^{2(m-1)}u$. The
differentiated power term gains at least one unit from the even exponent and
the unit-lift term is integral before multiplication by $\pi^{2(m-1)}$. This
explains the full $m-1$.

At $m<2$ take $c=0,d=-\Delta$. For $p>3$ the loss is $\tfrac12{\bf1}_{r_p=1}$.
The square-root coefficient has valuation at least $r_p/2-1$ when $r_p>0$, and
a unit square root is unramified. The sixth-root derivative is a unit. For
$2\nmid N$, $r_2\ge3$ pays the square-root loss, leaving at most 1 from the
sixth root. For $3\nmid N$ use $a_p=\min(3/2,r_3/2)$, and for $p\in\{2,3\}$
with $m=1$ use $a_p=1$. In these cases G p. 168 gives unramified $y$ within
valuation $a_p$ of $\omega^6$, with $\omega$ the prime-to-$p$ lift of the
residue of $z$. The first unit binomial coefficient has degree $p$, so
$v(z-\omega)\ge a_p/p$. Lifting this difference gives sixth-power defect at
least $a_p$ before losses $1/2+1$. The resulting costs are $(3/2-r_3/2)_+$ and
$1/2$ respectively. Integral chart changes with unit denominator preserve these
defect bounds. These checks require only the local parts of G, not its global
stability margin.

**Costs and stability.** In the normalization $2/R$, active weights are
$wc\log p$ with $(w,d_0)=(1/4,2/3)$ for $p>3,m\ge3$, and $(11/50,1/2)$
otherwise. In every case $d/c\ge d_0$. For $z_0=w/d_0$ the order-two integral
is $d_0(z_0-l)-w\log z_0$, since $w/l\le2-d_0$ and $l\le z_0\le1$. Splitting
the order-one integral at $w\in[q,l]$ gives $w-q+(w/2)\log(lq/w^2)$, even
though part of the integrand can be small. The subtracted cost before scaling
is $w\log2$ per unit of $c\log p$. These are $Z,Y$ in An's notation. The
inactive loss is at most $D\Delta\log p,\ D=2(1-l)/R$.

For $f(x)=x\log x,\ f(0)=0$, the diagonal on $(a,b)$ of order $r$ contributes
$r^2[f(b)-f(a)-f(b-a)+(b-a)(\tfrac12\log12-\Gamma)]/2$
to $C$ with $\Gamma=\gamma+\log(2\pi)$. Integrating $f''(x)=1/x$ shows the
adjacent pair subtracts $rs[f(d-a)-f(c-a)-f(d-b)+f(c-b)]/2$ for $b=c$, counted
once. Reflection adds the mixed difference $rs[f(b+d)-f(b+c)-f(a+d)+f(a+c)]/4$
over ordered pairs. For contact the selected slot repeats on its component
precisely at shifts differing by a multiple of the residue degree. The weight
in H (6.3) at the larger frequency is $(\log p)/e_p$ after changing measure.
For $h'=p^{jf_p}<25/3$, its overlap is $(\min(b,d/h')-\max(a,c/h'))_+$, charged
$rs$ times. At 2 and 3, $e_p=2,f_p=1$. Both 5 and 7 are inert since 3 is
nonsquare in either residue field. The ratios are therefore 2, 4, 8 and 3 only.
In particular 8 contributes on $(3/25,1/8)$. These terms produce exactly An's
$C$.

If $\log P(N)\le0.3H_N$, summing the $c\log p$ costs gives total flag mass at
least $(11/50)(0.7H_N-\log6)$. For each individual flag the determinant with
the point is nonzero. Its product formula with the active local improvements
gives the first assertion of G Lemma 15.8, hence flag mass at most
$(h(P)+h_0)/4$. This is less than half the lower bound on total flag mass at
$44\log2$ and has smaller slope. No use is made of the lemma's stronger
conclusion requiring weights at least the proximity. The marked orbit has size
at least two. Thus stability holds separately for flags and marks and hence for
the total.

Let $A=Y-1/6,\ K=C/R+(\log2)/6+0.00009$. The resulting inequality is

$$
A H_N+(Z-Y)\sum_{p>3,\ m_p\ge3}m_p\log p
\le K+\sum_{p=2,3}L_p\log p+Y\log P_5(N)+\tfrac D2\log P_5(N^2-1).
$$

Indeed $L_p=D\Delta,Y+D/2,Y$ for exponents $0,1,\ge2$ respectively. The last
case loses one copy of $Y$ from $c=m-1$. For the weaker bound (3) one can
charge $D\log2+(D/2)\log3$ outside the unrestricted simple-factor terms. If
$3\nmid N$, then $r_3\ge1$ and the worst loss at $r_3=1$ has its other half
already in $P(N^2-1)$. The $m=1$ case already charges $Y$ to $P(N)$. Also
$Y<D/2$, and this fixed cost plus $K$ is below $51A\log2$. For the large-$P(N)$
exception $0.3Y>A$ suffices, and below $2^{44}$ the constant alone suffices.

For numerical verification `rates.py` reduces each log argument to $[1,2]$ and
uses 24 odd terms through degree 47 on scale $10^{22}$. At $z\le1/3$, a
truncated power computed by repeated multiplication by $z^2$ misses by less
than $9/8$ units. Each log term misses by less than four units, and the
geometric tail is below one unit. The lower endpoint plus 100 units suffices
per reduced log. Rational subtraction and multiplication keep the signs
explicit. Convexity of $1/x$ on each unit interval puts $\gamma$ above
$H_{256}-\log256-1/512$ on summing the trapezoid bound to infinity. The four
alternating terms for $\arctan(1/5)$ and one upper term for $\arctan(1/239)$
give the stated lower bound for $\pi$ by Machin's identity. I get
$K<0.406544,\ A>0.0429098,\ 0.2095765<Y<0.21,\ Z>0.2316007,\ Z-Y>A/2,\ Y+D<25.6A$.
The program directly checks all nine caps and five increments with strict
inequalities.

### 2. The exceptional centers and the search after a repeated prime is allowed

If $P_5(N^3-N)=1$, coprimality of $N$ and $N^2-1$ and $\gcd(N-1,N+1)\mid2$
force both simple-factor terms to vanish. Conversely this vanishing suffices.
$P(N)\mid6$ ensures the small-$P$ condition in the height range. The three
exponent categories at 2 and 3 give the following safe caps on the left side
divided by $A\log2$, using $\Delta\le1$ for $m=0$.

| $m_2$ against $m_3$ | 0 | 1 | at least 2 |
| --- | ---: | ---: | ---: |
| 0 | 67.1 | 58.5 | 42.1 |
| 1 | 61.7 | 53 | 36.7 |
| at least 2 | 51.3 | 42.7 | 26.4 |

These exclude centers only above the validity threshold. For $N=cb^3x^2$ take
$c=P(N)$, each odd exponent at least three contributing once to the squarefree
$b$, and put the remaining even powers into $x^2$. This is unique with
$\gcd(c,bx)=1$. For example, exponent five requires the same prime in $b$ and
$x$. Imposing $\gcd(b,x)=1$ would be wrong.

For centers divisible by 2 or 3 the maximum applicable cells, rounded up and
allowing all smaller centers, give $B=52,62,59,53$ for $c=1,2,3,6$. For centers
coprime to 6 and nonsquare, $c=1,b\ge5$. Above the threshold the extra gain
gives $Nb^{3/2}<2^{67.1}$. Below it $Nb^{3/2}\le N^{3/2}<2^{66}$. Squaring
gives $b^9x^4<3\cdot2^{133}$ since $2^6<3^5$, so $b<2^{15}$ and
$N^2\le3\cdot2^{133}/125$. All these intervals are searched inclusively.

**Independent enumeration.** `centers.cjs` solves $f x^2=\pm1\bmod p$,
$f=cb^3$, and lifts the nonzero roots one digit by solving
$2frh=-(fr^2\mp1)/p\bmod p$. It strikes entire progressions of $x$, cancelling
just the appropriate $p^2$ progressions. This attacks both a modular-inverse
bug and an off-by-one at a root bound. Small ranges use direct remainders. At a
prime dividing $f$ there are no such roots. All powers and center tests use
BigInt or exact bounded integers. For example $g=f\bmod p^2,\ r<p,\ p<8192$
give $gr^2<2^{52}$ and the lift is checked again in BigInt. The packed counts
use fewer than 64 low events and at most 1014 high events, and a 64-bit-sized
$N+1$ cannot have 256 distinct squared prime divisors. The shortcut that
directly tests a square or cube applies only after all primes from 5 through
8192 have been excluded as divisors. Otherwise the program strips powers in
order and rejects singletons. When the next prime has fifth power larger than
the remaining cofactor, it has at most four prime factors counted with
multiplicity. The only allowed partitions are empty, $2,3,4,2+2$, precisely
squares or cubes. The prime list extends beyond the necessary fifth root.

| branch | generated | eligible | after 43 | after $N+1$ | after both |
| --- | ---: | ---: | ---: | ---: | --- |
| 1 | 145598901 | 115502598 | 23379248 | 13 | none |
| 2 | 1218560924 | 1218560924 | 342580316 | 10 | 2 |
| 3 | 532268245 | 532268245 | 135972865 | 14 | 3 |
| 6 | 17373368 | 17373368 | 2914877 | 0 | none |
| coprime nonsquare, 9644 kernels | 246096943 | 246096943 | 87464562 | 4 | none |

For comparison, the paper's 64-bit inverse trick follows because $p y$ lies in
range for $0\le y\le\lfloor(2^{64}-1)/p\rfloor$. Congruence with an in-range
input then forces equality. Conversely a true quotient lies in that interval.
The error of inverse iteration squares, so six steps suffice from an odd prime.
The large nonsquare bound can be divided by $b^6$ by splitting off $2^{15}$ and
using its quotient and remainder, with the remainder below $b^6<2^{90}$. This
avoids forming $b^9$ in a machine word. My search uses the unsplit inequality.

**Coprime squares.** If $N=x^2$, $x$ is odd and $3\nmid x$. Then $x^2+1$ has
exactly one factor 2 and no factor 3. Thus $M=(x^2+1)/2$ must be powerful. It
is below $2^{84}$ by the table and the small-center fallback. Unique
factorization in the Euclidean Gaussian integers applies to $1+ix$. The factor
$1+i$ occurs once by its norm. An odd Gaussian prime common to both conjugates
would divide 2. An inert prime cannot occur and a split prime occurs on just
one side. Partitioning each remaining exponent into twos and threes and
absorbing a unit by cubing gives
$1+ix=(1+i)T^2S^3,\ M=\mathrm N(T)^2\mathrm N(S)^3$.
Conversely absolute real part one gives the norm equation, and both vector
coordinates are primitive because a common rational divisor would divide the
real part. Odd norms follow from the valuation at 2, also for a reconstructed
solution since $1+x^2$ is even and then $x$ is odd.

One norm is at most 114104 by raising the bound to the fifth power. Negation of
either vector and rotation of $T$ by $i$ preserve the absolute test. For the
omitted real short $S$, primitivity forces $\pm1$, and conjugation changes
$1+i$ to $(1+i)i^3$, moving it to the $S=i$ case. For the free vector the
half-plane for $S$ and quadrant for $T$ include one representative per boundary
up to those symmetries. This is a new Gaussian specialization of G §§16.1–16.2.
I used no pair table from that search.

For a fixed short norm $m$, the free norm $n$ must satisfy
$n^r m^{5-r}\le2^{84}$. In a unimodular cone of nonnegative dot product the sum
ray has smallest interior norm. A mixed nonzero term of uniform weak sign
contributes at least two for positive integer coordinates. A lone endpoint term
would be a pure power, impossible because ${\rm Re}(Az^r)$ has $r$ distinct
zero lines for $A\ne0$. For mixed signs the mediant splits the cone and
preserves unimodularity. An interior primitive target has coordinates $(j-k,k)$
or $(j,k-j)$ after a proper split, or is the tested sum. The strictly
increasing maximal norm on a bounded branch ensures termination.

`gaussian.py` recomputes the binary form directly at the two endpoints and
their sum and difference. For the cubic the two mixed signs are those of
$f(u+v)\pm f(u-v)$ after subtracting twice the corresponding endpoint. This
avoids the original coefficient and Gram recursions. It got 23 and 16 hits, the
same multiset of records, and 20 distinct positive values of $x$. Factoring the
two separate neighbors of $x$, which share at most 2, leaves only 7 with
$1<x\le2^{34},3\nmid x$ and $P_5(x^2-1)=1$. The bound $2^{34}$ covers the table
including smaller centers.

**From centers to blocks.** The reverse checks are
$2^3-2=6,\ 3^3-3=24,\ 48\cdot49\cdot50=2^5\cdot3\cdot5^2\cdot7^2$. Any simple
factor in a single term of a powerful block must occur at another position, so
is less than $k$. For $k\le5$ there are no repeated classes of primes at least
5. For 6–7 use six consecutive positions. For 8–12 take the six between the
repeated 7's, inserting the pair $0,7$ if absent. Repeated 11's can occur only
at both ends of the 12-block, outside these six. The 5-class meets the six in
at most one position or their two ends, leaving an unmarked triple. Centers 2
or 3 force $a\le2$, hence a factorial with a simple prime in its upper half.
For 49 the triple has the sole simple prime 3. Any strict extension includes 47
or 51, giving 47 or 17 with no room to repeat. At length 13 the classes
starting at 3, 5 and 0 for 5, 7 and 11 cover every triple, so this step cannot
simply be extended.

For 13–17 I checked all starts at most 48 by multiplying directly. For larger
starts the complete list of repeated classes depends only on $a\bmod30030$. A
triple of unmarked positions would have center at least 50, impossible.
`blocks.cjs` enumerated actual multiples in each block and found 156, 468, 648,
864 and 876 remaining residues. In every case it found the required inner $j$
by the displayed score, using the smaller $j$ on ties. For $N=a+j$ each
neighbor is unmarked, so $P_5(N^2-1)=1$. Every possible $c=P(N)$ divides
$\gcd(N,6s_j)$, with $d=c/\gcd(c,6)>1$ required by Theorem 2. These are exactly
the divisors enumerated. Stability holds above the threshold since $c\le210$.

The increments $11.4,13.8,17,18.2,25.2$ exceed $(Y/A)\log_2 d$ for
$d=5,7,11,13,35$. The proper cell plus increment rounded up, with minimum 44,
gives $B\le79$. For $t=b/\gcd(b,6)$, the extra gain implies the safe bound

$$
N\le\max(2^{44},2^B/\lfloor\sqrt{t^3}\rfloor).
$$

If $b\ge2^{21}$, then $b^3>2^{44}$ and $t>2^{18}$, so the second alternative
fails as well. For a fixed $c,B,N\bmod30030$, taking the smaller left and right
reaches separately forms the intersection of the possible blocks. This can only
weaken a sieve rejection. Coprimality of $x$ with $c$ is periodic because
$c\mid30030$.

I obtained exactly 9742 distinct rules in 35 groups, 412167 eligible kernel
choices with group multiplicity, 1223273427296 positive $x$ before the residue
filters and 1621650894 after. All modular table indices use reduced squares
below 30030 and products below $30030^2$, with larger arithmetic in BigInt. For
$p\ge17$ there is at most one multiple in the whole block. If the center
residue $j'=N\bmod p$ lies within the left reach $L$, rejection occurs unless
$N\bmod p^2\le L$. For the right reach $R'$, test $p-j'\le R'$ and reject
unless $p^2-(N\bmod p^2)\le R'$. This finds 38535 survivors through 997. I
compared every rule and every survivor and group row by set equality with
cardinality, without using the lists to generate candidates. Primes to 70000
and the unmarked neighbors for 5, 7, 11, 13 leave 143. After stripping all
primes through 70000 from each $N-1$, the residual is below $70000^5$ and
neither square nor cube. Hence there is a simple prime greater than 70000 in
that unmarked neighbor. No case remains.

### 3. One rational mark and the unbounded lengths

Put $m=k-1,\ X=a+m,\ H=\log X$. If $X\le2k$, the integer interval $(X/2,X]$ is
in the block. Bertrand applied to $\lfloor X/2\rfloor$ gives a prime there, and
no second multiple is possible. If $2k<X\le k^2$, all terms exceed $k$, so
Sylvester gives $p>k$ dividing the product. Both $p^2>X$ and $p>m$ matter for
exact multiplicity. Thus one may assume $H>2\log k$.

For each prime remove a largest power $p^{e_p}$ from one position $i_p$,
breaking ties arbitrarily. For every $j\le e_p$ this removes one of at most
$1+\lfloor m/p^j\rfloor$ occurrences of $p^j$. The remainder divides $m!$. If
$e_p=1$, powerfulness requires two positions and $p\le m$. Therefore with
$A_i=\sum_{e_p\ge2,i_p=i}e_p\log p$, $A_*=\sum_i A_i$ and
$W=1+\log(m!)+\sum_{p\le m}\log p$,

$$
0\le A_i\le H,\qquad kH-A_*\le W.
$$

The initial 1 covers $\sum_i\log(X/(X-i))\le km/(2(X-m))<1$. In particular ties
never require removing multiple copies of the maximum.

For H Theorem 2.1 take $E=\mathbf Q$,
$z=m/2,\ r=m/4,\ q=1/(4\sqrt m),\ R=2(1-q)$, order two on $[1,1/q]$, mark
$[X:1]$. The map $(u,v)\mapsto((u-zv)/\sqrt r,\sqrt r\,v)$ has real determinant
one. The primitive mark has height at most $H-\tfrac12\log r$, since
$z^2+r^2\le2Xz$. At each active prime the rows $(i_p,1),(1,0)$ have determinant
$-1$. Distinct positions give distinct flags of heights
$h_i=\tfrac12\log(r+(i-z)^2/r)$, none equal to the mark. Taking
$w_p=2q e_p\log p$ gives total flag mass $2qA_*$, each flag at most $2qH$. Thus
$kH-W\ge2H,\ 2q(kH-W)\ge2$ suffice for stability, including the mark of mass
$R<2$.

For $X-i_p=p^e v$, the bracket product rule gives $p^e\partial v+ep^{e-1}v$
with integral $\partial v$. Its valuation is at least
$(e-1)\log p\ge e\log p/2$. Inactive rational coordinates are integral with
integral first coefficients. H Lemma 2.4 then gives at least $e\log p$ times
$\min(2q/t,1/2,2-2q/t)$ for an active slot at reciprocal frequency $t$.
Integrate the three pieces on $[q,4q/3],[4q/3,4q],[4q,1]$ and subtract $2qh_i$
to obtain

$$
b_i=2q(1+\log(3/(16q))-h_i)
=q\left(2+\log\frac{9m^2}{4(m^2+4(2i-m)^2)}\right).
$$

The ratio is between $9/20$ and $9/4$, giving
$1.18q<b_i\le b_*=q(2+\log(9/4))$. At every prime pay half the scalar pair sum,
namely $F=2\sum_{p^j<1/q}\log p\,(p^{-j}-q)$. This includes primes of weight
zero. The negative reflection can be dropped for an upper bound. The same-mark
diagonal gives at most $C=-2.415(1-q)+q(1+\log(1/q))$ by
$-(1-q)\log(1-q)\le q$. Hence

$$
H\sum b_i-b_*W\ \le\ \sum b_i A_i\ \le\ R(H-\tfrac12\log r)+C+F.
$$

The left inequality follows by charging each nonnegative deficit $H-A_i$ at the
largest rate, including positions with no assigned prime.

For $k\ge512$, let $L=\log k>6$. The prime sum up to $m$ is at most $m\log4$.
For $m=2h+1$ use the primes in $(h+1,2h+1]$ dividing $\binom{2h+1}h\le2^{2h}$
by the equal middle terms. Even $m>2$ reduces to $m-1$, with 1 and 2 direct.
Thus $W\le1+k(L+1.4)$. At $H=2L$ this gives $kH-W>0.7kL$, so both stability
tests hold strictly. The middle expression exceeds $1.18q(kH-W)>4.4L$, since
$k/\sqrt m>22$. With $T=1/q$, $p^{-j}-q\le q\lfloor T/p^j\rfloor$ for $p^j<T$,
hence $F\le2q\log(\lfloor T\rfloor!)\le2\log T$. Also $C<-2$ by monotonicity
and $q\le1/80$. Therefore the right side is at most
$4L-\log r+2\log T-2=4L+\log64-2<4.4L$. The lower slope $1.18qk$ exceeds 2,
while $R<2$, and stability persists. This excludes every larger $H$.

For $18\le k\le511$, `rates.py` encloses the square root of $m$ by integer
square roots after scaling. With $q_0\le q\le q_1$, use $q_0$ in the positive
sum and in each contact subtraction and $q_1$ in $b_*,C$. Use the upper $R$ in
the slope subtraction and the lower $R$ against positive $\log r$ in the gap.
All possible contact powers are below 512. The two stability tests were strict
for all 494 lengths. The minima of the certified slope differences and initial
gaps, rounded down in millionths, were as follows.

| lengths | $H_0$ | slope | gap | minimizers for both |
| --- | --- | ---: | ---: | ---: |
| 18–34 | $32\log2$ | 351016 | 391046 | 18 |
| 35–127 | $18\log2$ | 1189594 | 1789986 | 35 |
| 128–511 | $2\log k$ | 3971441 | 1939466 | 128 |

Because $k-2>0$ and $2qk>0$, both stability tests persist with increasing $H$.
The positive slopes and gaps exclude $H\ge H_0$. The third range is exhausted.
The first two leave starts bounded by $2^{32}$ and $2^{18}$ respectively since
$a\le X$.

`middle.py` works in the reverse direction from the paper's trial of each
start. Consider multiples $np$ with $p\nmid n$. For each such multiple in a
period, every start from $np-\min(p-1,u-1)$ through $np-\max(0,v-p)$ has that
multiple as its sole multiple of $p$ for every length from $u$ to $v$. This
condition is equivalent to the first multiple lying in the shortest block and
the next falling outside the longest. I generated this union as a periodic bit
string by a geometric series, repeated the $p^2$-bit string eight times for
byte alignment, and sliced it at exact starting residues. The initial segment
test was checked over whole periods against direct counts including multiples
of $p^2$. Over $1\le a\le2^{32}$ the 37–97 stage for lengths 18–34 leaves
26292868 starts. Continuing through 10000 leaves 104. At those I formed each
actual product and found a prime of exponent one by direct divisibility.
Repeating the single-length test over every $1\le a\le2^{18}$ for 35–127 left
no unresolved pair.

## (d) Strongest attempted refutation

I tried to break the smallest height margins by forcing costs the one-embedding
reduction might have lost. A nontrivial conjugation leaving the selected set,
two selected pieces forced into different classes at the same automorphism, a
surviving $E$-different, or a missing same-prime overlap would all change this
bound. In particular the cap in the $m_2=m_3=1$ cell is only 53, while the
independent upper calculation is about 52.98324. Rounding the coefficients
first or using an unidentified height convention would be unsafe. The precise
class rule, the local comparison (10.8), the integral uniformizer calculation
and the ratio-8 term all survived. I also attacked the small-center exception
by taking $b$ large relative to $N$, and the Gaussian search by choosing the
omitted real ray. The maximum with $2^{44}$ and the explicit conjugation
restore coverage. The independent searches found no additional center or
surviving block.

## (e) Premises and their standing

There are **no native L-claim premises** in the extracted statement, proof or
consequence. No standing change or batch order is required. The external
reading is as follows.

* **H, preprint, claims checked.** Theorem 2.1 (p. 9) for a finite Galois
  field, a common real determinant-one metric, integral unimodular flags,
  nonnegative finitely supported weights, step orders and marks stable at half
  mass bounds the sum of weighted local gains less flag heights by the
  integrated mark heights plus half $C_P+D_P$. I checked its rational use and
  the local Lemma 2.4 calculation (pp. 12–13), including kernel restriction
  (2.7). I checked the independent-orders Theorem 10.2 (p. 196), the totally
  imaginary Galois, metric, mass, envelope and class hypotheses, and the exact
  inequality (10.5) with gains (10.2). I checked the field-change statement
  Lemma 10.3 (pp. 197–198) and its determinant and different cancellation for
  data (10.6), allowing marks outside the flag field. The formula and local
  proof portions of §6.2, (6.3), (6.17), Definition 9.13 and the
  conjugation-pair counts were examined. The proofs of the two global
  inequalities depend on material outside the excerpts. Their independent
  validity remains an external premise.
* **G, preprint, claims checked with local proof portions verified.** Lemma 2.7
  (p. 10), Definition 2.8 and (3.3)–(3.4) supply the complete relative Witt
  ring, kernel, brackets, comparison maps, algebraic lifts and
  first-coefficient conventions used above. I checked the application of these
  properties without reconstructing the whole Witt theory. For rational
  $N/D>1,\ D=1$ here, I checked the field, metric and wedge arguments of Lemmas
  15.6 and 15.8, (15.5), and the active and inactive rows (15.9)–(15.13) at
  every relevant prime, using the defect transfer of Lemma 15.12. I examined
  the cone method on pp. 178–179 and verified the changed Gaussian argument
  separately. No global G progression bound, assumed power classification or G
  finite computation is used.
* **Published classical input.** Sylvester's theorem as cited by An, *Messenger
  of Mathematics* 21 (1892), is attested by Brown's abstract and §1 in the
  supplied 2023 preprint. I checked that explicit claim, not the original
  published proof. A product of $n$ consecutive integers each greater than $n$
  has a prime divisor greater than $n$. The multiplicity argument is above.
  Even the uses of Bertrand can be obtained from this same statement by
  applying it to the last $\lfloor X/2\rfloor$ terms ending at $X$, all greater
  than their number. For $X=3$ direct inspection suffices. No stronger version
  in Brown is required.
* Ordinary elementary arithmetic, the product formula, finite-field and local
  field basics, Gaussian Euclidean factorization and elementary calculus are
  used in the displayed deductions. The remaining references in An's
  introduction are contextual. I have no independent evidence of publication,
  peer review or acceptance of the two December preprints. Their exact
  statements are readable source premises under the supplied contract. This
  review gives no independent proof of H Theorems 2.1 or 10.2 or of the
  foundations of H Lemma 10.3 and G Lemma 2.7.

## Verdict and grading boundary

**Theorem 2 and the consequence for lengths 3–12 — refutation-failed.**

**Corollary 4 and Theorem 5 — refutation-failed.**

**Theorem 1 and its application to the frozen question — refutation-failed.**

The mathematical verdict uses the external inputs at the stated reading depth.
The length ranges exhaust all $k\ge3$, and the derived simple divisor
contradicts powerfulness exactly. No essential numerical search remains
outstanding. The underlying global height inequalities and the local source
theory retain their preprint status. The later formal proof, literal shell
replay of the source package, and any independent acceptance of those preprints
are outside this verdict. A distinct grader must assess this report and its
independence.

## Appendix — independent executable evidence

These are the exact programs used, embedded so the mathematical checks can be
run from this record alone. Save each code block under its heading in one
directory. From there use the following commands with Python 3.13 and Node.js
26 (tested with 3.13.12 and 26.12.1). Only standard libraries are needed. Each
run recomputes from the mathematical ranges. For the additional comparisons
used here, append `--compare` to the Gaussian and block commands with the three
inert files named in the programs under `inputs/`. The suffix on `b80.log.txt`
reflects the frozen extraction.

```sh
nice -n 19 python3 -I rates.py
nice -n 19 node centers.cjs
nice -n 19 python3 -I gaussian.py
nice -n 19 node blocks.cjs
nice -n 19 python3 -I middle.py
```

### rates.py

```python
from fractions import Fraction as Q
from functools import cache
from math import isqrt

assert __debug__
S=10**22
def kernel(a,b):
    # Return a lower bound for S*log(a/b).
    assert b<=a<=2*b and b>0
    t=a-b
    v=a+b
    f=S*t//v
    s=0
    for d in range(1,48,2):
        s+=2*f//d
        f=(f*t*t)//(v*v)
    return s

# The omitted tail is < one scaled unit. Each intermediate fixed-point
# power misses by < 1+1/9+...=9/8, so each term misses by < 4.
assert 18*S<8*49*3**49
log2=kernel(2,1)
@cache
def log_int(n):
    assert isinstance(n,int) and n>0
    j=n.bit_length()-1
    x=kernel(n,1<<j)+j*log2
    return x,x+100*(j+1)

def lo(r):
    r=Q(r)
    return Q(log_int(r.numerator)[0]-log_int(r.denominator)[1],S)
def hi(r):
    r=Q(r)
    return Q(log_int(r.numerator)[1]-log_int(r.denominator)[0],S)

assert lo(2)<Q("0.693147180559945309417232")<hi(2)
assert lo(Q(1,2))<0<hi(2)
H=sum(Q(1,j) for j in range(1,257))
g=H-hi(256)-Q(1,512)
pi=16*sum(Q((-1)**i,(2*i+1)*5**(2*i+1)) for i in range(4))-Q(4,239)
G=g+lo(2*pi)
assert g>Q(".5772") and pi>Q("3.14159") and G>Q("2.415")
q=Q(3,25)
l=Q(3,10)
R=2-l-q
D=2*(1-l)/R
def signed(x,s):
    return 0 if not x else s*x*(hi(x) if s>0 else lo(x))
def rates(w,d):
    z=w/d
    assert q<=w<=l<=z<=1 and w/l<=2-d
    # Collect all logarithms into one ratio.
    h=l*q/(4*w*w*z*z)
    return tuple((2*(d*(z-l)+w-q)+w*log(h))/R for log in (lo,hi))

y,Y=rates(Q(11,50),Q(1,2))
z,Z=rates(Q(1,4),Q(2,3))
a,A=y-Q(1,6),Y-Q(1,6)
single=adjacent=reflect=contact=0
bands=[(q,l,1),(l,Q(1),2)]
for x,t,n in bands:
    single+=(signed(t,1)+signed(x,-1)+signed(t-x,-1)+(t-x)*(hi(12)/2-G))*n*n/2
    for u,v,m in bands:
        if u==t:
            adjacent+=(signed(v-x,-1)+signed(u-x,1)+signed(v-t,1)+signed(u-t,-1))*m*n/2
        reflect+=(signed(t+v,1)+signed(x+u,1)+signed(t+u,-1)+signed(x+v,-1))*m*n/4
        for p in (2,3):
            d=p
            while d*q<1:
                contact+=max(0,min(t,v/d)-max(x,u/d))*n*m*hi(p)/2
                d*=p
K=(single+adjacent+reflect+contact)/R+hi(2)/6+Q(9,100000)
print("K upper, Y lower, Z lower, A lower",*(float(i) for i in (K,y,z,a)))
assert K<Q(".4066") and a>Q(".0429") and z-Y>A/2 and Y+D<Q("25.6")*a and Y<Q(".21")
assert Y<D/2 and Q(".3")*y>A and 2**44*Q(".00009")**3>1
assert K+D*hi(2)+D*hi(3)/2<51*a*lo(2)
# strict flag test at smallest H, then compare slopes
h=44*lo(2)
assert ((h+hi(2))/12+Q(".000045")+hi(2)/2)/4 < Q(".11")*(Q(".7")*h-hi(6))
assert Q(1,48)<Q(".077")
assert hi(210)<Q(".3")*h
fees=(D,Y+D/2,Y)
for i,limits in enumerate(((671,585,421),(617,530,367),(513,427,264))):
    values=[(K+fees[i]*hi(2)+fee*hi(3))/(a*lo(2)) for fee in fees]
    print("caps",*(float(x) for x in values))
    assert all(10*b<limit for b,limit in zip(values,limits))
for d,k in ((5,114),(7,138),(11,170),(13,182),(35,252)):
    assert 10*Y*hi(d)<k*a*lo(2)
assert 2**6<3**5
assert 2+lo(Q(9,20))>Q("1.18")
assert lo(512)>6 and hi(4)<Q("1.4") and hi(64)-2<Q(".4")*lo(512)
assert Q("2.415")*79/80-(1+hi(80))/80>2
P=[d for d in range(2,512) if all(d%j for j in range(2,isqrt(d)+1))]
for L,U,slope,gap in ((18,34,351016,391046),(35,127,1189594,1789986),(128,511,3971441,1939466)):
    vals=[]
    for k in range(L,U+1):
        m=k-1
        root=isqrt(m*S*S)
        q0=Q(S,4*(root+1))
        q1=Q(S,4*root)
        assert q0*512>1 and q1<Q(1,4)
        h=(32*lo(2) if k<=34 else 18*lo(2) if k<=127 else 2*lo(k))
        W=1+sum(hi(j) for j in range(1,k))+sum(hi(p) for p in P if p<k)
        assert (k-2)*h>W and q0*(k*h-W)>1
        # lower bound for S*sum b_i/q
        B0=k*(2*S+log_int(9*m*m)[0])-sum(log_int(4*(m*m+4*i*i))[1] for i in range(-m,m+1,2))
        R0=2*(1-q1)
        R1=2*(1-q0)
        d=q0*B0/S-R1
        C=-Q("2.415")*(1-q1)+q1*(1+hi(4)+hi(m)/2)
        F=0
        for p in P:
            j=p
            while j*q0<1:
                F+=2*hi(p)*(Q(1,j)-q0)
                j*=p
        bmax=q1*(2+hi(Q(9,4)))
        delta=d*h-bmax*W+R0*lo(Q(m,4))/2-C-F
        assert d*10**6>slope and delta*10**6>gap,(k,float(d),float(delta))
        vals.append((d,delta,k))
    for i in (0,1):
        t=min(vals,key=lambda item:item[i])
        print(L,U,i,t[2],int(t[i]*10**6))

```

### centers.cjs

```javascript
"use strict";
// Independent search in x. Each p has two roots or none at either offset.
// Mark events at intervals p and unmark that same prime's events at p^2.
const check=require("node:assert/strict");
let primes=[], sf=new Uint8Array(1<<21).fill(1);
for(let p=2;p<=8192;p++) {
    if(primes.some(q=>p%q===0)) continue;
    primes.push(p);
    for(let i=p*p;i<sf.length;i+=p*p) sf[i]=0;
}
function root(n,k){
    let x=BigInt(Math.floor(Math.pow(Number(n),1/Number(k))));
    while(x**k>n) --x;
    while((x+1n)**k<=n) ++x;
    return x;
}
const Q=primes.slice(2).map(p=>{
    let rt=new Uint16Array(p), inv=new Uint16Array(p);
    inv[1]=1;
    for(let i=2;i<p;i++) inv[i]=p-Math.floor(p/i)*inv[p%i]%p;
    for(let i=1;i<p;i++) rt[i*i%p]=i;
    return {p,rt,inv};
});
const P=primes.slice(2).map(BigInt), cut=P.map(p=>p**5n);
function clean(n,hard){
    for(const p of [2n,3n]) while(n%p===0n)n/=p;
    if(hard){
        for(let i=0;cut[i]<=n;i++) {
            let p=P[i];
            if(n%p===0n) {
                n/=p;
                if(n%p!==0n)return false;
                while(n%p===0n)n/=p;
            }
        }
    }
    return root(n,2n)**2n===n || root(n,3n)**3n===n;
}
function strike(arr,start,len,d,t,inc) {
    let i=t-start%d;
    if(i<0)i+=d;
    for(;i<len;i+=d)arr[i]+=inc;
}
// Bits 0-5: count of simple primes <=43 on either side.
// Bits 6-15: count for +1 at p>43. Count p^2 events separately.
const size=1<<20, bad=new Uint16Array(size), multiple=new Uint8Array(size);
function search(c,B,odd,expected) {
    let hit=[], count=0, elig=0, sieve=0, plus=0, kernels=0;
    const bound=1n<<BigInt(B);
    for(let b=odd?5:1;b<sf.length;b++) {
        if(!sf[b] || (c%2===0||odd)&&b%2===0 || (c%3===0||odd)&&b%3===0) continue;
        let f=BigInt(c)*BigInt(b)**3n;
        let top=Number(odd?root((3n<<133n)/BigInt(b)**9n,4n):root(bound/f,2n));
        if(!top) break;
        kernels++;
        let skip2=c%2===0||odd,skip3=c%3===0||odd,both=c===1&&!odd&&b%2&&b%3;
        let nc=top-(skip2?Math.floor(top/2):0)-(skip3?Math.floor(top/3):0)+(skip2&&skip3?Math.floor(top/6):0);
        count+=nc-(f===1n);
        let all=top>=20000;
        let marks=[];
        if(top>=256){
            for(let {p,rt,inv} of Q) {
                if(p>43 && !all) break;
                let g=Number(f%BigInt(p*p));
                if(g%p===0) continue;
                // g*r^2 = sign. Lift r by one p-adic digit.
                for(let sign=-1;sign<=1;sign+=2){
                    if(sign===1&&p>43)continue;
                    let r=rt[sign===1?inv[g%p]:p-inv[g%p]];
                    if(!r)continue;
                    let val=((g*r*r-sign)/p)%p;
                    let h=(p-val*inv[(2*g*r)%p]%p)%p;
                    let t=h*p+r;
                    check.equal((BigInt(g)*BigInt(t)**2n-BigInt(sign))%BigInt(p*p),0n);
                    marks.push([p,r,t,p<=43?1:64,sign===-1]);
                }
            }
        }
        for(let start=1;start<=top;start+=size) {
            let len=Math.min(size,top-start+1);
            if(top>=256){
                bad.fill(0,0,len);
                multiple.fill(0,0,len);
                for(let [p,r,t,inc,flag] of marks){
                    strike(bad,start,len,p,r,inc);
                    strike(bad,start,len,p,p-r,inc);
                    strike(bad,start,len,p*p,t,-inc);
                    strike(bad,start,len,p*p,p*p-t,-inc);
                    if(flag){
                        strike(multiple,start,len,p*p,t,1);
                        strike(multiple,start,len,p*p,p*p-t,1);
                    }
                }
            }
            for(let i=0;i<len;i++){
                let x=start+i;
                if(skip2&&!(x&1)||skip3&&x%3===0||both&&(x&1)&&x%3)continue;
                elig++;
                if(top>=256) {
                    if(bad[i]&63)continue;
                    sieve++;
                    if(bad[i])continue;
                }
                let n=f*BigInt(x)**2n;
                if(top<256){
                    let fail=false;
                    for(let p of P) {
                        if(p>43n)break;
                        let mod=n%(p*p);
                        if((mod%p===1n&&mod!==1n)||(mod%p===p-1n&&mod!==p*p-1n)){fail=true;break;}
                    }
                    if(fail)continue;
                    sieve++;
                }
                if(!clean(n+1n,!all||multiple[i]!==0))continue;
                plus++;
                if(clean(n-1n,true))hit.push(Number(n));
            }
        }
    }
    console.log(c,B,odd,kernels,count,elig,sieve,plus,hit);
    check.deepEqual([count,elig,sieve,plus,hit],expected);
    if(odd)check.equal(kernels,9644);
}
check(cut.at(-1)>1n<<64n);
check.equal(clean(5n,true),false);
check.equal(clean(5n**3n*7n**2n,true),true);
search(6,53,false,[17373368,17373368,2914877,0,[]]);
search(1,52,false,[145598901,115502598,23379248,13,[]]);
search(1,135,true,[246096943,246096943,87464562,4,[]]);
search(3,59,false,[532268245,532268245,135972865,14,[3]]);
search(2,62,false,[1218560924,1218560924,342580316,10,[2]]);
```

### gaussian.py

```python
from collections import Counter
import sys
from math import gcd, isqrt
from pathlib import Path

assert __debug__
M=2**84
lim=114104
assert lim**5<=M<(lim+1)**5
hits=[]
def search(a,b,m,r):
    cap=M//(m**(5-r))
    def value(x,y):
        if r==2:
            return a*(x*x-y*y)-2*b*x*y
        return a*x*(x*x-3*y*y)-b*y*(3*x*x-y*y)
    for i,j,k,h in [(1,0,0,1)]+([(0,1,-1,0)] if r==3 else []):
        if abs(value(i,j))==1:
            hits.append((r,m,1))
        stack=[(i,j,k,h)]
        while stack:
            x,y,u,v=stack.pop()
            n=(x+u)**2+(y+v)**2
            if n**r>cap:
                continue
            A=value(x,y)
            D=value(u,v)
            plus=value(x+u,y+v)
            if r==2:
                terms=(A,D,plus-A-D)
            else:
                minus=value(x-u,y-v)
                terms=(A,D,plus+minus-2*A,plus-minus-2*D)
            if abs(plus)==1:
                hits.append((r,m,n))
            if min(terms)<0<max(terms):
                stack.append((x,y,x+u,y+v))
                stack.append((x+u,y+v,u,v))

for r in (2,3):
    for y in range(1,isqrt(lim)+1):
        for x in range(-isqrt(lim-y*y) if r==2 else 0,isqrt(lim-y*y)+1):
            m=x*x+y*y
            if m%2 and gcd(x,y)==1:
                a,b=1,1
                for j in range(5-r):
                    a,b=a*x-b*y,a*y+b*x
                search(a,b,m,r)
    print(r,len(hits),flush=True)
assert Counter(r for r,m,n in hits)==Counter({2:23,3:16})
if "--compare" in sys.argv:
    data=Path(__file__).with_name("inputs")/"results"/"g84.txt"
    assert Counter(hits)==Counter(tuple(map(int,line.split())) for line in data.read_text().splitlines())
xs=set()
for r,m,n in hits:
    t=2*m**(5-r)*n**r-1
    x=isqrt(t)
    assert x*x==t and x>0
    xs.add(x)
def reject(n):
    for p in (2,3):
        while n%p==0:
            n//=p
    d=5
    while d*d<=n:
        if n%d==0:
            if n%(d*d):
                return True
            while n%d==0:
                n//=d
        d+=2
    return n>1
# gcd(x-1,x+1)=2 in the remaining cases
out=[x for x in xs if 1<x<=2**34 and x%3 and not (reject(x-1) or reject(x+1))]
print(sorted(xs),out)
assert len(xs)==20 and out==[7]
```

### blocks.cjs

```javascript
"use strict";
const test=require("node:assert/strict"), fs=require("node:fs");
const M=30030, P=[], sf=new Uint8Array(2**21).fill(1);
function gcd(a,b){while(b){[a,b]=[b,a%b]}return a}
for(let p=2;p<=70000;p++){
    if(P.some(d=>p%d===0))continue;
    P.push(p);
    for(let i=p*p;i<sf.length;i+=p*p)sf[i]=0;
}
function root(n,d=2n){
    let j=BigInt(Math.floor(Math.pow(Number(n),1/Number(d))));
    while(j**d>n)--j;
    while((j+1n)**d<=n)++j;
    return j;
}
const ex={5:114,7:138,11:170,13:182,35:252};
const base=[[671,585,421],[617,530,367],[513,427,264]], outputs=new Set(),groups=new Map();
for(let k=3;k<=17;k++){
    let left=0;
    for(let a=1;a<=48;a++) {
        let n=1n;
        for(let i=a;i<a+k;i++)n*=BigInt(i);
        test(P.filter(p=>p<=71).some(d=>n%BigInt(d)===0n && n%BigInt(d*d)!==0n));
    }
    for(let a=0;a<M;a++) {
        let s=Array(k).fill(1);
        for(let p of [5,7,11,13]){
            let js=[];
            for(let i=0;i<k;i++)if(!((a+i)%p))js.push(i);
            if(js.length>1)for(let i of js)s[i]*=p;
        }
        let best=Infinity,j=-1;
        for(let i=1;i<k-1;i++)if(s[i-1]===1&&s[i+1]===1) {
            if(s[i]===1){best=0;break;}
            let u=[53,68,62,59,62,68][(a+i)%6]+({5:12,7:14,11:17,13:19,35:26})[s[i]];
            if(u<best){best=u;j=i;}
        }
        if(best===0)continue;
        test(j!==-1&&k>=13);
        left++;
        let r=(a+j)%M;
        let g=gcd(r,s[j]*6);
        for(let c=5;c<=g;c++){
            if(g%c || c===6)continue;
            let h=p=>r%p ? 0 : c%p ? 2 : 1;
            let B=Math.max(44,Math.ceil((base[h(2)][h(3)]+ex[c/gcd(c,6)])/10));
            test(B<=79);
            outputs.add([c,B,r,j,k].join(" "));
            let key=100*c+B;
            if(!groups.has(key))groups.set(key,new Int32Array(M));
            let t=groups.get(key), u=t[r]||9999;
            t[r]=100*Math.min(Math.floor(u/100),j)+Math.min(u%100,k-j-1);
        }
    }
    if(k>=13)test.equal(left,[156,468,648,864,876][k-13]);else test.equal(left,0);
}
test.equal(outputs.size,9742);
test.equal(groups.size,35);
function same(out,file) {
    let lines=fs.readFileSync(__dirname+"/inputs/"+file,"utf8").trim().split("\n");
    test.equal(out.size,lines.length);
    for(let row of lines)test(out.delete(row),row);
    test.equal(out.size,0);
}

let total=[0,0,0,0,0],records=new Set();
let pp=P.slice(6).map(p=>BigInt(p*p));
test.equal(pp[0],289n);
function residual(n,l,r) {
    for(let p of [5n,7n,11n,13n]){
        for(let t of [n-1n,n+1n])if(t%p===0n && t%(p*p)!==0n)return;
    }
    for(let i=0;i<pp.length;i++){
        let p=P[i+6];
        if(p<=997)continue;
        let a=Number(n%pp[i]),t=a%p;
        if((t<=l && a>l)||(p-t<=r && p*p-a>r))return;
    }
    total[4]++;
    let y=n-1n;
    for(let d of P){
        let p=BigInt(d);
        if(y%p)continue;
        y/=p;
        test(p<5n || y%p===0n);
        while(y%p===0n)y/=p;
    }
    // For these 143, the stripped cofactor has at most four prime factors.
    test(70000n**5n>y && root(y)**2n!==y && root(y,3n)**3n!==y);
}
function run(key,table){
    let c=Math.floor(key/100),B=key%100, lim=1n<<BigInt(B), a2=new Int32Array(M+1);
    for(let a=1;a<=M;a++)a2[a]=gcd(a,c)>1?-1:a*a%M;
    let bc=0,tot=0,pass=0,after=0;
    for(let b=1;b<sf.length;b++){
        if(!sf[b]||gcd(b,c)>1)continue;
        let f=BigInt(c)*BigInt(b)**3n;
        let cap=lim/root(BigInt(b/gcd(b,6))**3n);
        if(cap<1n<<44n)cap=1n<<44n;
        if(cap<f)continue;
        let end=Number(root(cap/f)),g=Number(f%30030n);
        bc++;tot+=end;
        for(let a=1;a<=Math.min(end,M);a++){
            let z=a2[a];
            if(z<0)continue;
            let id=table[(g*z)%M];
            if(!id)continue;
            let l=Math.floor(id/100),r=id%100;
            next:for(let x=a;x<=end;x+=M){
                pass++;
                let n=f*BigInt(x)**2n;
                if(n<=48n)continue;
                for(let i=0;P[i+6]<=997;i++){
                    let p=P[i+6],v=Number(n%pp[i]),j=v%p;
                    if(j<=l && v>l || p-j<=r && p*p-v>r)continue next;
                }
                after++;
                records.add(["possible",c,B,n,l,r].join(" "));
                residual(n,l,r);
            }
        }
    }
    let row=["group",c,B,bc,tot,pass,after].join(" ");
    records.add(row);console.log(row);
    total[0]+=bc;total[1]+=tot;total[2]+=pass;total[3]+=after;
}
for(let [key,t] of groups)run(key,t);
console.log(total);
test.deepEqual(total,[412167,1223273427296,1621650894,38535,143]);
if(process.argv.includes("--compare")) {
    same(outputs,"certificates/rules17.txt");
    same(records,"results/b80.log.txt");
}
```

### middle.py

```python
from math import isqrt
from functools import cache

assert __debug__
P = [p for p in range(2,10001) if all(p%d for d in range(2,isqrt(p)+1))]

def direct(a,k):
    n=1
    for i in range(a,a+k):
        n*=i
    return any(n%p==0 and n%(p*p)!=0 for p in P)

@cache
def units(p):
    # The multiples p, 2p, ..., (p-1)p in one period
    return ((1<<(p*(p-1)))-1)//((1<<p)-1)

def periodic(p,u,v):
    # Kill a segment immediately to the left of each of these multiples,
    # including its right end if p >= v.
    first=p-min(p-1,u-1)
    last=p-max(0,v-p)
    if last<first:
        return bytes(p*p)
    x=(units(p)*((1<<(last-first+1))-1))<<first
    for d in (1,2,4):
        x|=x<<(d*p*p)
    return x.to_bytes(p*p,"little")

def survivors(mask):
    raw=mask.to_bytes((mask.bit_length()+7)//8,"little")
    for j,byte in enumerate(raw):
        while byte:
            k=byte & -byte
            yield 8*j+k.bit_length()-1
            byte-=k

def verify(u,v,top,first):
    step=min(1<<24,top)
    periods=[periodic(p,u,v) for p in P if first<=p<=251]
    masks=[x*(2+step//(len(x)*8)) for x in periods]
    stage=0
    loose=0
    for a in range(1,top+1,step):
        y=(1<<step)-1
        for x,buf in zip(periods,masks):
            if not y:
                break
            n=(a//8)%len(x)
            y &= ~(int.from_bytes(buf[n:n+step//8+1],"little")>>(a%8))
            if len(x)==97**2:
                stage+=y.bit_count()
        if y:
            for t in survivors(y):
                m=a+t
                for p in P:
                    if p<=251:
                        continue
                    j=(m+p-1)//p
                    if p*j<m+u and p*(j+1)>=m+v and j%p:
                        break
                else:
                    loose+=1
                    for k in range(u,v+1):
                        assert direct(m,k),(m,k)
    return stage,loose

for p in (5,17,37,97):
    for u,v in [(3,3),(18,34),(35,35)]:
        bits=int.from_bytes(periodic(p,u,v),"little")
        for n in range(p*p):
            assert ((bits>>n)&1)==all(sum(t%p==0 for t in range(n,n+k))==1 and all(t%(p*p) for t in range(n,n+k)) for k in range(u,v+1))
assert not direct(8,2)
assert direct(8,3)
s=verify(18,34,2**32,37)
print(s,flush=True)
assert s==(26292868,104)
for k in range(35,128):
    verify(k,k,2**18,2)
print("Verified 35-127")
```
