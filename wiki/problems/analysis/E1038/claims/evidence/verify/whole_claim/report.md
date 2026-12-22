---
name: problems/analysis/E1038/claims/evidence/verify/whole_claim/report
title: "Problem 1038 — independent review of the two extrema"
desc: |
  Review for Problem 1038. The infimum is defined by the contact equations.
  The paper's 30-place decimal is rounded. The supremum uses Elbert's
  published theorem.
created: 2026-12-22T04:20:27Z
updated: 2026-12-22T04:20:27Z
---

# Problem 1038 — independent review of the two extrema

***

## Subject and independence

I was the independent mathematical reviewer (GPT-6), asked to refute the
argument in a fresh, isolated context. I did not write or help develop it.
I examined the extraction frozen on 2026-12-22 at 04:03:51 UTC, on the
same UTC date. I used only the supplied text and reading copies, leaving
the frozen inputs unchanged. I received no private mathematical background,
other reviews or substantive outside communications and made no external
searches. I treated the supplied programs as text. I examined the following
material from the allowed packet.

- `subject.md` contains the Statement from `wiki/problems/analysis/E1038/_index.md`
  and the relevant material for `claims/2026_07_15_darvas_peng_tao.md` and
  `claims/1966_01_01_elbert.md` under that problem. I used `verification.md`
  as the review contract.
- For Darvas–Peng–Tao (DPT), *A solution to a problem of Erdős–Herzog–Piranian*,
  I read the conventions and theorem in `dpt-1-f.png`, `dpt-1-mu.png`,
  `dpt-2.png` and the full supplied proof from §2 through Appendix C in
  `dpt-3.png`, `dpt-4-27.pdf`, `dpt-28.png`. Printed page numbers below
  refer to `papers/erdos1038/Erdos_1038.pdf`, pipeline-math edition
  [20 July 2026](https://github.com/Pengbinghui/pipeline-math/blob/0804de278fdf1d355aea7b584ac5b67e0955f27b/papers/erdos1038/Erdos_1038.pdf).
- I read the six sources named under “Certificate inspection” from
  `papers/erdos1038/certificates/` in that edition (packet `certificates/`
  with `.txt` appended), `arb-7.png`, `arb.pyx.txt`, `tao-1.png`,
  `tao-2.png`, `tao-3.png`, `tao-7.png`, `tao-8.png`, `elbert-299.png`
  and `elbert-320.png`. I did not use license text as evidence.

The scope is the exact infimum for both classes, including all numerical
premises and the transfer, and the strict polynomial supremum conditional
only on the identified literature result. Independent reasoning follows.
The adjacent `check.py` is my complete independent numerical proof, with
all rational inputs embedded. I ran it with Python 3.13.12. From its
directory the rerun command is

```sh
nice -n 19 python3 -I -B "$(pwd -P)/check.py"
```

It imports only `math.isqrt`, takes no data files and reads no log or
cache. Its endpoint and forcing outputs below are conservative lower bounds.
I did not run or compile third-party code.

## Restatement

For every integer $n\ge1$ allow every $f(x)=\prod_{i=1}^n(x-t_i)$,
$t_i\in[-1,1]$, allowing coincidences. Measure lengths on the whole real
line by Lebesgue measure. For every Borel probability $\mu$ supported in
that interval use $U_\mu(x)=-\int\log|x-t|\,d\mu(t)$, allowing $+\infty$.
The claims are

$$
\inf_f |\{x:|f(x)|<1\}|
=\inf_\mu|\{x:U_\mu(x)>0\}|=D,\qquad
\sup_f |\{x:|f(x)|<1\}|=2\sqrt2 .
$$

Here $D=X_q(u)-X_q(v)$ at a solution of (A.8)–(A.10) furnished by
Lemma A.1. In detail, with the three centers in (A.9) reproduced as
exact decimals in `check.py` lines 129–132, take $q,u,v$ within
$10^{-30}$ of the respective centers, with $0<u<q<v<1$. Set

$$
\Lambda(t)=\log\frac{1+t}{1-t},\quad
p=\frac{\log(2/(1-q^2))}{\Lambda(q)},\quad
X_q(t)=1-\frac{2(1-q^2)}{1-t^2},\quad
F(t)=\Lambda(t)-p\log\frac{q+t}{|q-t|}.
$$

Write $r_*=X_q(u)$, $z_*=X_q(v)$, $\alpha=2q^2-1$,
$C_*=(r_*u\Lambda(u)-z_*v\Lambda(v)-Dp\Lambda(q))/(v\Lambda(v)-u\Lambda(u))$.
The denominator is positive by monotonicity of $t\Lambda(t)$.
The equations are $F_R=F(u)=0$, $F_L=F(v)=0$ and

$$
K=\frac{v(z_*+C_*)F'(v)}{X_q'(v)}
 -\frac{u(r_*+C_*)F'(u)}{X_q'(u)}=0.
$$

This includes existence of such a solution, and §7 gives a
probability attaining $D$. No polynomial attainment of the infimum or
uniqueness assertion is required. The decimal on p. 2 needs a qualification
separate from this definition.

## Strongest attack

I tested the last printed digit by contracting the two implicit roots
independently of the supplied bisection and checking a much shorter
sign change in the third equation. I obtained

$$
1.834430475762661711090753635124783
< D <
1.834430475762661711090753635124789 .
$$

Thus the literal prefix $1.834430475762661711090753635125\ldots$
on p. 2 and in the extracted claim is **refuted-as-stated** if the
ellipsis means the digits continue from that prefix. The final 5 is
correct for rounding to 30 places. The shorter prefixes on p. 24,
including those of the other seven constants, check out. The proof uses
the root definition and comparisons with slack, so this finding does
not change the extrema. The original parameter box alone is too wide
to certify the long display.

The strongest attack on the exact lower bound was to remove the
minimality assumption in the cited normalization and then allow all
endpoint degeneracies in the dual measure. Tao's printed signs and DPT's
strict chain on p. 16 cannot simply be taken over. The following
derivations cover those cases. For the supremum I tested repeated roots
and the lost point at the origin directly.

## Weakest steps and their derivations

### 1. Transfer and normalization without a minimizer

DPT pp. 3–5, Lemmas 2.1–2.4. Truncating the kernel above at $M>0$
costs at most $2e^{-M}$ in $L^1([-2,2])$, uniformly in the probability,
by integrating $-\log|s|-M$ on $|s|<e^{-M}$. The truncated convolutions
converge by weak convergence and bounded convergence. This also proves
local integrability and finiteness almost everywhere. Positive sets are
open by increasing continuous truncations, and contained in $(-2,2)$.

For $|x|<1$ one has $|x-t|\le1-xt$ on the support, with equality only
at $t=\pm1$. If $x\ne0$ has the same weak sign as the mean, Jensen
gives $\int\log|x-t|\,d\mu\le\log(1-x\int t\,d\mu)\le0$.
Equality would require mean zero, endpoint support and constant distance,
which cannot coexist. This proves the needed version of Tao's Lemma 3.2
for every probability. After reflection the zero set, except for null
sets, is in $(0,1]$ by this fact and strict monotonicity on the two
outer rays. Mixing in $\varepsilon\delta_{-1}$ as in (2.3) sends those
zeros to the negative side. The strict positive indicators converge
almost everywhere as $\varepsilon\downarrow0$. Fubini applied to the
affine equation in $\varepsilon$ excludes a positive-length zero set for
almost every mixing parameter. The only common zeros possible for the
two terms are $0,-2$. Choose a decreasing sequence of good parameters.

For each resulting probability, approximate weakly by equally weighted
atoms, e.g. by discretizing a fine partition and rounding the masses to
multiples of $1/N$ with total rounding error tending to zero. Outside
$|U|\le\eta$ any indicator mismatch costs at least $\eta$ in potential
error. Send the approximation error to zero, then $\eta$ to zero on
$[-2,2]$, then diagonalize in the mixing parameter. This step is essential
because the eventual extremizer has a zero plateau. For empirical measures
$U=-\log|f|/n$ including the singular values, so both extrema transport in
both directions (Corollary 2.3). For any two compactly supported
probabilities, adding $\log R$ for a positive upper bound $R$ on their
mutual distances makes the kernel nonnegative. Tonelli and subtraction
prove (2.6) even with coincident atoms.

DPT pp. 5–6, Lemma 3.1 and Tao pp. 7–8. In a finite atomic example
every positive component contains an atom, by convexity between atoms
and zero endpoint values. Replacing the atoms within one component by
their weighted mean only decreases the potential outside it by convexity
in the source point. The new positive set lies in the old one. Each
nontrivial operation decreases the number of distinct atoms, so even
if components split this terminates. Reflect to nonpositive mean.
The component containing $(-1,0)$ now contains the leftmost atom, since
an atom at $-1$ is interior to the positive set and all other atoms
are to the right of this component. Translate this atom to $-1$.
The translated support stays in $[-1,1]$ and the mean is still
nonpositive. Apply the strict Jensen argument again **after** translation
to guarantee $r\ge0$.

Write $m=\mu\{-1\}$. There must be another atom, since one atom gives
length 2. Thus $r<1$ and every other atom lies to the right of $r$.
At the right endpoint,

$$
1\le\int|r-t|\,d\mu\le (1+r)m+(1-r)(1-m)=1-r+2rm .
$$

For $r>0$ this gives $m\ge1/2$. For $r=0$, $U(0)=0$ forces support on
$\{-1,1\}$ and the mean gives the same conclusion. Now
$U(-\sqrt2)\ge0$ from $(\sqrt2-1)(\sqrt2+1)=1$ and $m\ge1/2$.
Strict increase left of $-1$ gives $\ell\le-\sqrt2$, hence $r<\alpha$
by length. Tao p. 8 prints a minus before $2rm$ and says an atom at
$-1$ gives negativity immediately to its left. The correct signs are
plus and positivity. No numerical exclusion of an endpoint minimizer
or minimization of variance is needed here.

### 2. Dual measure, rearrangement and the endpoint atom

DPT pp. 6–8. For $\ell>-1.708$ set $c=1.071-b$, $w=1.395-b$,
$\Gamma=(-10^{-4}-\log(-1-\ell)-w\log(1+b))/\log(1+c)$.
This makes the potential of $\delta_\ell+w\delta_b+\Gamma\delta_c$
exactly $10^{-4}$ at $-1$, by cancellation. The
uniform estimates below and (2.6), after normalization, give (3.5).
Since $U_\mu(\ell)=0$ at the non-atomic endpoint, at least one of
$b,1.071-b$ is positive for $\mu$ for each $0\le b\le1.836+\ell$.
The reflected and original lanes are disjoint and have the same
length, so their combined positive length is at least $1.836+\ell$.
Adding $(\ell,0)$ gives the contradiction. The $E_\nu$ in this last
inclusion on p. 7 must read $E_\mu$ by Lemma 3.1. The range after
(3.2) resolves the malformed bracket on p. 6.

Continuity of $b-1-|E_\mu\cap[\alpha,b]|/2$ gives a zero $\beta$
between 1 and $1+|E_\mu\cap[\alpha,\infty)|/2$.
Put $h=2(\beta-1)$ and $z=r+h-D$. Disjointness from
$(\ell,r)$ gives $r+h<D-1.708$ and $z=r+h-D<\ell$. If $\beta=1$
and positive, openness contradicts $h=0$. For $\beta>1$ positivity
would extend back through 1 by distance comparison and to $2-\beta$
by reflection, since $|2-x-t|\le x-t$ for $x\ge1,t\le1$. As
$2-\beta>\alpha$, openness would add length beyond the already counted
$2(\beta-1)=h$. Hence $\beta$ is safe even when charged by an atom.

DPT pp. 8–10. For a finite disjoint union $T=\bigcup_j(u_j,v_j)$
in $[\alpha,\beta]$ use

$$
S(w)=\frac{w+C}{(w-z)(w-r)}
  \sqrt{\frac{w-\alpha}{w-\beta}}
  \prod_j\sqrt{\frac{w-u_j}{w-v_j}},
$$

with each root tending to 1 at infinity. In (4.2) the upper lip
of each individual cut has factor
$-i$ times a positive square root. Exactly one such factor gives jump
$-2\pi i\rho$ in the density intervals and two give negative real
continuation in the holes. Touching holes can be merged because the
common factor cancels with the branch fixed at infinity. Interpret
(4.3) and (4.6) on open pieces or almost everywhere. At a shared
endpoint the raw product can read $0\cdot\infty$, without defining
a density pointwise there. Meeting $\alpha$ gives a zero, meeting
$\beta$ gives a pole with positive residue as on p. 9. The residues at
$z,r$ are strictly positive for $1\le C<-z$. All remaining singularities
are at worst inverse square roots. Closing the slit contour for
$S(\zeta)/(\zeta-w)$ gives the sum of residues divided by $w-p$
and the jump integral with kernel $1/(s-w)$ divided by $2\pi i$.
The small circles at nonpoles cost $O(\sqrt\varepsilon)$ and the large
circle tends to zero. This proves (4.4), including continuation across
the holes, and $wS(w)\to1$ gives total mass one.

For clarity, the density belongs to $L^{3/2}$ for each fixed finite
configuration. Hölder with the locally $L^3$ logarithm gives continuity
of its potential, also at cut endpoints. On interior density intervals
one can integrate $-\Re S(x+i\varepsilon)$ along any compact subinterval
and take the limit. The derivative tends uniformly to zero there by the
explicit boundary values, proving constancy without needing a singular
integral theorem. The sign of $-S$ is nonnegative on $(-1,r)$, negative
on $(r,\alpha)$, positive in holes. The atom at $r$ gives $+\infty$
there, as does any atom at $\beta$. This proves the minimum assertion,
including $r=0$, $\beta=1$, and the empty union.

DPT pp. 11–16. Take disjoint contours around the left and right
support groups avoiding the observation point $x$, enclosing the
whole moving interval. Use $-\log(x-w)$ on the left and $-\log(w-x)$
on the right with the real branches at the enclosed real points.
The contour stays uniformly separated from moving endpoints.
Differentiating (4.2) multiplies $S$ by
$[(w-v)^{-1}-(w-u)^{-1}]/2$ for rightward translation. Cauchy's
formula gives the difference of the kernels (5.1), including the
coincident value $1/(x-t)$ before the factor $1/2$.

In (5.5) the numerator is $\xi-1-\log|\xi|$, with a removable quotient
at 1. Write $a(u)=u(u-1-\log u)/(u-1)^2$ and
$b(v)=v(1+v+\log v)/(1+v)^2$. The expression
$\log u-2(u-1)/(u+1)$ has derivative $(u-1)^2/[u(u+1)^2]$
and hence the sign of $(u-1)^3$. This makes $a'$ positive,
with $a'(1)=1/6$. Inserting $\log(25/12)>2(13/37+(13/37)^3/3)$ yields
$a(12/25)>1/3$. For $v\le1/2$, $\log v\le v-1$ gives $b(v)\le2/9$.
For $v>1$, $\log v>(v^2-1)/(v^2+1)$ follows by differentiating,
so $b(v)>a(v)$. At $x=-1$ the two ratios are respectively above
$12/25$ and below $1/2$, and $S(-1)\le0$ means the weighted right
mass dominates the weighted left mass in (5.5). This gives strict
increase of $K_{-1}$. For $(r+\beta)/2<x<\alpha$, every right
ratio is smaller than both left ratios, which exceed one, and
$S(x)>0$ reverses that mass comparison. This proves strict decrease
of $K_x$. The $s$ in (5.7) must range over the right-hand integral.

Moving successive components left for $-1$ and right for $x$ therefore
lowers the respective potentials. At collisions the products converge
uniformly on the fixed contours, including contact with either outer
endpoint. Merging changes no measure. There are finitely many moves,
and interior starting configurations of equal length approximate
boundary ones by redistributing the positive slack $\beta-\alpha-h$.
The limit $x\uparrow\alpha$ is valid by the continuity just proved.
These are the two separate inequalities of Corollary 5.4 for the
**same** $C$, with no need for a single worst arrangement.

### 3. The primitives, exact contact and certified signs

DPT pp. 24–28. I checked (B.6) by one primitive for all poles. On
a cut $[a,b]$ put $m=(a+b)/2$, $d=(b-a)/2$ and choose
$Q=\sqrt{(w-a)(w-b)}\sim w$. Set $Y=(m-w-Q)/d$. Then

$$
w=m-\tfrac d2(Y+Y^{-1}),\qquad
Q=-\tfrac d2(Y-Y^{-1}),\qquad dw/Q=dY/Y.
$$

For $\Im w>0$, $|Y|>1$ by continuity from infinity since the unit
circle maps to the real cut, and $\Im Y<0$ by the formula for $w$.
For any real pole $p$ off the cut, set $P=Y(p)$,
$H_p=(Y-P)/(Y-1/P)$. It has neither zeros nor poles there, hence
admits a holomorphic logarithm tending to zero at infinity.
Use $\log(-Y)$ for the basic primitive. This fixes the imaginary
constant in (B.8), which a bare principal $\log Y$ would miss.
For $p<a$, $P=J_{a,b}(p)>1$ and $Q(p)<0$. Factoring $w-p$ gives

$$
\int\frac{dw}{(w-p)Q}=\frac{\log H_p}{Q(p)},\quad
\int\frac{Q\,dw}{w-p}=Q+(p-m)\log(-Y)+Q(p)\log H_p.
$$

Indeed the second identity follows from the first by dividing
$Q^2$ by $w-p$ and using $Q'=(w-m)/Q$. Also
$(\log J)'=1/Q(p)$ on the left, verifying (B.2).

For the right compression $(a,b)=(\alpha,\beta-h)$ the transform is
$\sum g_p Q/(w-p)$ over $z,r,\beta$ with
$g_p=(p+C)/\prod_{t\ne p}(p-t)$ on these three poles. Partial
fractions give $\sum g_p=0$, $\sum p g_p=1$. The assembled primitive
therefore has real normalization $\log(2/d)$ relative to
$\int\operatorname{Log}(w-s)d\lambda(s)$ at infinity, which has the
same derivative. At $w=a$, $Y=1$ and $|H_p|=|P|$. For $p=\beta$,
$\log|P|=2\operatorname{artanh}\sqrt{h/(\beta-\alpha)}$ and
$Q(p)\log|P|=2h\Phi(h/(\beta-\alpha))$. Negating the real part
and adding $\log(2/d)$ gives precisely (B.4). If $h=0$, the
$\beta$ primitive becomes $Q+(\beta-m)\log(-Y)$ directly by
$Q(\beta)^2=0$ in the division, with no residue or terminal term.

For the left compression $(a,b)=(\alpha+h,\beta)$ the transform is
$(1+\sum B_p/(w-p))/Q$ for $p=z,r$ with
$B_p=(p+C)(p-\alpha)/(p-p')$, where $p'$ is the other pole.
Both compressed transforms follow by squaring the root products in
(4.2) and using their normalization. At $-1$, $Y=J(-1)$ and
$J(z)>Y>J(r)>1$. The first primitive gives (B.5) with exactly
the indicated absolute values, including at $h=0$. Boundary passage
follows by monotone convergence after a constant shift of the log
kernel. No analytic conclusion here depends on symbolic simplification.

At $h=0$, put $J(X_q(t))=(1+t)/(1-t)$ and
$\sqrt{(\alpha-X_q(t))(1-X_q(t))}=t(1-X_q(t))$.
The absolute ratio in (B.5) becomes
$J(X_q(t))|t-q|/(t+q)$. Thus the constant terms are $p\Lambda(q)$
for $R$ and $(p-1)\Lambda(q)$ for $L$. With weights
$A_v=v(z+C)/D$, $A_u=-u(r+C)/D$ the remaining terms are
$\sum A_t\Lambda(t)$ for $R$ and
$\sum A_t(\Lambda(t)-\log((q+t)/|q-t|))$ for $L$.
Subtracting $(p-1)R/p$ from $L$ leaves
$(A_v F_L+A_u F_R)/p$. The slope of $R$ is positive, and solving
for its zero gives (A.3). This algebra holds locally with $q,p,D$
fixed, $z=r-D$, $u,v$ the two inverse coordinates and $C=C_0(r,0)$.
At contact both $F$ terms vanish, so all derivatives on the weights
vanish from the product rule. The inverse derivatives $1/X_q'(t)$
leave exactly $K/(pD)=0$. This proves both identities in Lemma B.1,
including the derivative **along** $C_0$.

#### Independent arithmetic

All bounds below come from running `check.py`. Its integer scale is
$S=10^{64}$. Floor and ceiling enclose interval products, reciprocals
of either sign away from zero, and integer square roots after rescaling.
For logs (lines 7–35) remove a power of 2 to reduce the argument to
$[1,2]$ and use the same series for $\log 2$. For
$t=(x-1)/(x+1)\le1/3$ use 70 terms of $2\operatorname{artanh} t$.
In units $1/S$, flooring $t$ costs less than one, flooring its computed
square costs less than two including input error. Each odd-power error
is bounded inductively by $4/9+2/3+1<4$. Flooring each quotient
costs at most one more. The omitted series is at most
$2(1/3)^{141}/(141(1-1/9))<1/S$. This proves the 701-unit allowance.
All printed raw integer bounds are in those same units.

**Contact (lines 128–178).** The full (A.9) box gives $0<p<q<1$,
$0<u<q<v<1$, $0<r_*<D-1.708<0.127$, $D<1.836$,
$D<\alpha+\sqrt2$, the compression slack and the kernel ratio
comparisons. For (A.11) the signed face margins in (A.13) exceed
$2.5\cdot10^{-31}$ and those in (A.14) exceed $7.3\cdot10^{-29}$.
The numerator in (A.15) changes sign once, from positive to negative,
strictly before $q$ because $pq(1-q^2)>0$. With $F_R(0)=0$
and divergence to $-\infty$ at $q$, this yields one nonzero root.
$F_L$ increases from $-\infty$ to $+\infty$. Both roots are simple,
so they vary continuously.

For a $q$ interval and central $t_0=u_0$ or $v_0$, enclose the root
by $t_0-F(q,t_0)/F_t(q,[t_0-10^{-30},t_0+10^{-30}])$.
This uses the mean value theorem after the face proof, with derivative
intervals of strict sign. Substituting $t/X'_q(t)=-(1-t^2)^2/(4(1-q^2))$
gives $\kappa(q_-)>1.72\cdot10^{-30}$ and
$\kappa(q_+)<-1.72\cdot10^{-30}$. The same signs hold at offsets
$\pm10^{-35}$ with magnitudes above $1.6\cdot10^{-34}$. The intermediate
value theorem gives a solution there, and enclosing the roots over that
whole shorter interval gives the decimal bound above. The subsequent
proof works for any contact in the full box. Each then yields the same
infimum, so uniqueness of the triple need not be assumed for the decimal
conclusion.

**Three atoms (lines 181–221).** Write $s=-\ell$ and
$c=1.071-b$. Enlarge to $0\le b\le0.422$,
$1.414\le s\le\min(1.708,1.836-b)$. The geometry in (3.4) follows
even with this rounding. The denominator $\log(1+c)$ is positive,
and $\Gamma$ decreases with $s$. When $|x-c|>1$ both $x,b<0.071$,
so $x+s\le1.779$, $|x-b|\le0.071$, $|x-c|\le1.071$.
The direct interval bound gives $\Gamma>0$, $U>2.83$ there.
Otherwise $-\log|x-c|\ge0$ and the potential decreases in $s$,
so only the maximal $s$ is needed. Subdivide the rectangle in $b,x$.
Use the greatest distances in each box, capping the last at one in
this case. Singular distances only improve the lower bound.
All 1,238 terminal boxes succeeded by depth 24, giving
$\Gamma>0.085$ and $U>3.06\cdot10^{-6}$ in this calculation.
This eliminates an entire coordinate of the supplied cube proof.

**Endpoint square (lines 224–457).** I regrouped (B.4)–(B.5) around
$C=-z$, a purely algebraic evaluation. Put $\delta=D-h$, and on the
left cut let $W(p)=dJ(p)$. Since $W+d^2/W=2(m-p)$,
the ratio inside each left log in absolute value equals

$$
\frac{2|1+p|}{W(-1)}
\left(1-\frac{d^2}{W(p)W(-1)}\right)^{-2}.
$$

Multiply its log by $(\alpha-p)/\sqrt{(a-p)(b-p)}$ at $z,r$ to
obtain $U,V$. Then $L(-z)=-\log(W(-1)/2)-V$ and
$L_C=(U-V)/\delta$. On the right cut use
$A,B=\sqrt{(a-p)(b-p)}\log J(p)/(\beta-p)$ at $z,r$ in order
and $T=2h\Phi(h/(\beta-\alpha))/(\beta-r)$. Then

$$
R(-z)=-\log(d/2)-B-T,\quad R_C=(A-B)/\delta-T/(\beta-z),
\qquad -z-C_0=R(-z)/R_C.
$$

The code uses $Q_0=L(-z)-(-z-C_0)L_C$ and
$L_1=L(-z)+(z+1)L_C$. The two cuts have equal $d$.
These formulas avoid numerical differentiation and subtraction of
nearly equal Joukowski coordinates.

For every box, normalize its centered variables to have absolute value
at most $1/2$. Retain bivariate coefficients of total degree through
5, enclosing the sum of absolute values of all other coefficients
on the unit polydisk by a scalar. In a product, all discarded
coefficient pairs and both input tails are charged, with the
tail-tail term charged once. For a composition at center $a$ with
nonconstant part of norm $s$, if outer coefficients obey
$|c_k|\le M/R^k$ for $k>5$, the extra error is at most
$M(s/R)^6/(1-s/R)$, requiring $s<R$. For reciprocal, square root
and log use $R=a>0$ and $M=1/a,\sqrt a,1$ respectively, from
the geometric, binomial and log series. For $\Phi$ use
$R=1-a$, $M=1/(1-a)$ by coefficient domination by $1/(1-t)$.
Coefficient $k$ is the sum of
$\binom{j+k}k a^j/(2j+2k+1)$ over $j\ge0$. Centers are checked in
$[0,1/2]$. For $j\ge112$, $k\le5$ the term ratio is at most $3/4$,
so $4(112+k)^k2^{-112}$ encloses the remainder.

For value, first derivative and pure second derivative, the factors
multiplying the tail at half radius are at most
$2^{-6},6\cdot2^{-5},30\cdot2^{-4}$ respectively. The degreewise
bounds decrease from degree 6 onward. Differentiate retained monomials
directly and divide by the corresponding physical scales. Thus
the whole box, including its edges, is covered. On four boxes
partitioning $[0,0.127]^2$ at depth 2 I get

$$
R_C>0.692,\quad -z-C_0>0.585,\quad (Q_0)_h>0.0305,\quad
-(L_1)_r>0.120,\quad (L_1)_h-(L_1)_r>0.0759 .
$$

The entire line $h=0$ needs one interval for $(Q_0)_{rr}>3.24$.
The boundary evaluation gives $L_1(D-1.708,0)>0.00578$.
These are the seven required inequalities. The inputs for $\alpha,D$
are the full (A.9) enclosures, with no decimal substitution.

## Composition and sharpness

DPT pp. 16–18. Lemma B.1 and strict convexity give $Q_0(r,0)\ge0$
on the full interval. Increase $h$ to get $Q_0(r,h)\ge0$.
When $C_0>1$ the gap puts $C=C_0$ strictly below $-z$. Otherwise
$C=1$ gives $R\ge0$ by the slope. Along $(r+h-t,t)$ the derivative
of $L_1$ is positive by (6.6), so
$L_1(r,h)\ge L_1(r+h,0)\ge L_1(D-1.708,0)>0$.
Here $-z\ge1.708$. This proves Proposition 6.2 even though the
strict chain $0<r$, $1<\beta$ on p. 16 does not follow from (6.1).
For example $r=h=0$ satisfies (6.1). The calculations cover both
equalities. Positivity at the two compressed endpoints, Corollary 5.4
and Proposition 4.3 give positivity in the weak sense everywhere
on $[-1,1]$ for the chosen dual measure.

Use $T=\operatorname{int}(E_\mu\cap[\alpha,\beta])$. It has length
$h$ and finitely many components. The density charges no positive
part of $U_\mu$ except possibly a null set of endpoints. The atom at
$r$ sees zero, any atom at $\beta$ sees at most zero and the positive
mass at $z<\ell$ sees a strictly negative potential. Hence
$\int U_\mu\,d\lambda<0$, contradicting (2.6). The finite atomic
lower bound reaches every probability by §2.

DPT pp. 18–22. The proposed extremizer is

$$
p\delta_{-1}+
\frac{(s+1-2pq)\mathbf 1_{(\alpha,1)}(s)}
{\pi(s+1)\sqrt{(s-\alpha)(1-s)}}\,ds
$$

where the density is set to zero off that interval. Its numerator
on the interval is at least $2q(q-p)>0$.
In (7.8) the normalized root is $-2q$ at $-1$, giving residue $p$.
On the upper cut it is $i\sqrt{(s-\alpha)(1-s)}$, so the jump gives
exactly the proposed density. The same contour and continuity arguments
as above give mass one and a common potential on $[\alpha,1]$.
Using $1-X_q(y)=2(1-q^2)/(1-y^2)$ gives the derivative
$-2/(1-y^2)+2pq/(q^2-y^2)$ along $X_q$. Integrating gives (7.10)
with the same constant on both sides of $q$, since removal of
$-p\log|y-q|$ leaves a common limit by $X'_q(q)\ne0$ and continuity
of the remaining potential at $-1$. The asymptotic $-\log|x|+o(1)$
forces the constant to be $\log(2/(1-q^2))-p\Lambda(q)=0$.
The derivative switches from negative to positive exactly once
on $(0,q)$ and is negative on $(q,1)$. Thus the only nonzero
zeros there are $u,v$. The atom itself is positive infinite.
The decreasing coordinate gives the whole interval $(z_*,r_*)$,
of length $D$. On $x>1$ the potential strictly decreases from zero.
The empirical approximation therefore gives the sharp polynomial
infimum as well.

For the supremum, Elbert's upper bound applies to each degree.
$f-1$ and $f+1$ are nonzero polynomials, so the difference of the
closed and strict sets is finite even with multiple roots.
For $f=x^2-1$ the strict condition is $0<x^2<2$, giving two
intervals of total length $2\sqrt2$. The same witness raised to
any positive integer power works in each even degree. No passage
from a degreewise bound to equality in each degree is used.

## Certificate inspection

I inspected all of the following as source only. No supplied run,
runtime environment or successful command is certified by this review.

- `contact_existence.py` lines 34–129, 132–264 use exact rational
  inputs and enclosing Arb conversions. “Exact Arb point” is inaccurate
  for non-dyadic rationals. The signs, bisection directions, parameter
  formulas and comparisons match Appendix A. The 80 steps preserve
  already justified brackets. An ambiguous midpoint raises and the
  resulting $K$ signs must still be proved. The exported box uses
  (A.11) for $q$, wider faces for $u,v$. It is computed directly.
- `erdos1038_forcing_exact.py` lines 56–161, 165–307 map the whole
  cube onto the stipulated domain, bound singular logs from below by
  farthest distances, select the larger coefficient for a potentially
  negative lower bound and split covering rational children on failure.
  The depth 34 limit raises. The identity at $-1$ needs the separate
  algebra above.
- `erdos1038_exact_endpoint_certificate.py` lines 36–198, 201–273,
  276–485 import the parameter enclosures. The two coordinates
  called `phi` and `psi` below the cut are $-dJ,-d/J$, with root
  $-\sqrt{(a-p)(b-p)}$. Substitution gives the two affine coefficients
  of each of (B.4) and (B.5), with the correct signs at both poles.
  The product Hessian has both cross terms, the unary rule has both
  chain terms. For $|y|\le t<1$, omitted coefficients after $N$ terms
  are bounded in absolute sum by $t^N/((2N+1)(1-t))$ for the value,
  $t^{N-1}/(2(1-t))$ for the first derivative and the derivative of
  that bound for the second, by $n/(2n+1)<1/2$. The gradient and
  Hessian enclosures bound deviations from center values and directional
  derivatives by integration along a segment. Convexity is checked
  separately over the whole line and the boundary separately at its
  interval argument. Depth 22 raises. The worker option is serial.
- `symbolic_endpoint_verifier.py` lines 39–94, 100–160, 166–316,
  322–445 check rational identities, derivatives, residues, jumps
  and real ordering. Some reductions are direct restatements, e.g.
  the density squares at 227–231 and 351–355. DPT p. 25 overstates
  the script's coverage of holomorphic branches and (B.8). Its $y$
  is real and its primitive contains $\log y$. My upper-half-plane
  argument supplies the analytic justification and proper normalization.
  The defect in the description has no bearing on the real potential.
- `symbolic_contact_verifier.py` lines 21–66, 72–178, 183–264,
  269–340 check the positive substitutions, ratio signs, log rewrites,
  residual and derivative bookkeeping. The chain rule is entered by
  hand at 318–323. The derivation above checks it independently,
  including fixed $D$ and division by $X'$.
- `run_all_certificates.py` lines 16–60 schedule contact, forcing,
  endpoint with `--workers 1`, symbolic endpoint, symbolic contact.
  Defaults are 384 bits and 50 series terms, versus 40 standalone.
  The driver inherits environment overrides, saves combined output
  and requires zero return status and a `PASS:` substring. This is
  a weak text check, since an early marker suffices, but an explicit
  failure exit still stops the driver. It invokes fresh processes.

## Premises and reading depth

There are no consumed native L-claim rows in the frozen statements,
proofs or consequences, hence no standing or batch ordering dependency.
The infimum and the application of the supremum premise are independent.
No uniqueness, numerical minimizer test or unchecked asymptotic estimate
is assumed.

- DPT Theorem 1.1 and Corollary 2.3, edition and scope above.
  **Proof verified for the exact mathematical conclusions** through
  independent rederivation and recomputation, subject to the precision
  and description findings. No claim of formalization or software replay.
- Terence Tao, *Superlevel sets of logarithmic potentials*, 27 December
  2025, pp. 1–3, 7–8. **Proof verified for the consumed parts**
  using the derivations above. The truncation description, strict
  half-interval positivity by mean sign (Lemma 3.2), component
  replacement and endpoint normalization are the relevant interfaces.
  Lemma 2.1 there assumes strict negativity on a whole interval and
  excludes the opposite nonnegative support inclusion. DPT uses its own
  integral form, proved above. I did not rely on vague convergence
  preserving a truncated superlevel length on p. 2, existence of a
  minimizer in Lemma 3.1, or any unsupplied part of Tao.
- Á. Elbert, *Über eine Vermutung von Erdős betreffs Polynome, II*,
  Studia Scientiarum Mathematicarum Hungarica 3 (1968), pp. 299–324.
  **Claims checked, proof not reviewed.** Page 299 defines $F_n$
  as the monic products with each root in $[-1,1]$ and $E_n$ as
  the supremal total length for $|f|\le1$ on the real line. The
  final paragraph of §2 on p. 320 affirms (0.1), $E_n\le2\sqrt2$
  for all $n\ge1$, with equality for even $n$ at $(x^2-1)^{n/2}$
  and strict inequality for odd $n$. The published conclusion in
  precisely this class suffices. I did not reconstruct its proof or
  the earlier result cited there.
- Johansson, *Arb: Efficient Arbitrary-Precision Midpoint-Radius
  Interval Arithmetic*, arXiv:1611.02831v1 §5 p. 7, and python-flint
  0.8.0 `src/flint/types/arb.pyx` lines 151–214, 327–352, 500–529,
  750–769, 818–838 and 2530–2544. **Claims and supplied binding
  excerpts checked.** Inclusion, directed endpoints and union support
  the intended source reasoning. Actual Arb operations, comparisons,
  Python dispatch and SymPy 1.14 simplifications are outside that
  inspection. My numerical conclusions require only ordinary Python
  integer semantics and exact integer square root.

## Checklist verdicts

| Audit item | Infimum and transfer | Supremum |
| --- | --- | --- |
| Quantifiers, almost all, exceptions | Survives. All probabilities and positive degrees are covered. Null exceptional sets affect length only. Atoms and all boundary parameters were accounted for. | Survives for all degrees. The discarded level set is finite. |
| Circularity and termination | Survives. Contact precedes convexity, each replacement reduces the atom count and each compression uses finitely many moves. | Survives by the independent literature premise and explicit witness. No induction involved. |
| Model and convention changes | Survives by perturbation, diagonal approximation and the empirical identity. No axiom-system classification is involved. | Survives by finite equality sets in precisely Elbert's class. No model classification is involved. |
| Finite and statistical overreach | Survives. Certified boxes enclose continua, with no density or sampling inference. | No sampling. The universal bound is the premise, the witness establishes attainment. |
| Uniformity and carried hypotheses | Survives by uniform truncation error and certified parameter ranges. Contours and density estimates need only hold for a fixed finite configuration or fixed finite endpoint motion. | The same constant applies to every degree by (0.1). |
| Extremal conclusions | Survives in real-line length by the dual contradiction and the single positive interval of length $D$. | Survives in the same units with the two strict intervals. |
| Consequences and composition | Both parts of Corollary 2.3 survive. The two choices of $C$ and atom at $\beta$ close the lower bound. The literal long decimal prefix fails separately. | Degreewise upper bounds and the degree-two example give the global maximum. |
| Computation, brackets and failures | Survives independently. Wrong face signs, a nonpositive coefficient, uncovered box or wrong boundary sign fail. Capping either subdivision at depth zero leaves a failed box. Limits 48 and 24 raise on exhaustion. No periodic data. | Inapplicable. The transfer and witness use exact algebra. |
| Reproduction and caches | Independent numerical legs rerun from embedded inputs. Symbolic steps proved by hand. No cache gate. Original commands unexecuted, so no verdict on their runtime success. | No computation to reproduce. |
| Source and verdict fidelity | Exact theorem matches. Printed signs, script coverage and decimal qualification are recorded above. No earlier verifier ruling supplied or relied on. | Definitions and conclusion checked directly against the two scanned pages. No verifier quotation used. |

## Mathematical verdict and limits

My verdict is **refutation-failed** for the exact DPT infimum, including
its measure version and passage to polynomials, and **refutation-failed**
for the strict supremum given Elbert's stated theorem. The verdict
**refuted-as-stated** applies only to the interpretation of the p. 2
decimal as a literal prefix.
The supported 30-place approximation is
$D\approx1.834430475762661711090753635125$.
The separate software claims are limited to the source inspection
above. This review makes no finding about an actual third-party run.
