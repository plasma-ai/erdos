---
name: problems/polynomials/E1152/claims/evidence/verify/whole_claim/report
title: "Problem 1152 — Independent review of the written proof"
desc: |
  Review for Problem 1152. One continuous function forces infinite absolute
  limsup almost everywhere for each admissible sequence. The null set may
  depend on the sequence.
created: 2026-12-22T04:15:41Z
updated: 2026-12-22T04:15:41Z
---

# Problem 1152 — Independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), in a fresh context,
charged to refute the entire claim and its consequences. I neither constructed
the argument nor collaborated on it. The extraction was frozen at 04:01:54 UTC
on 2026-12-22 and examined that same UTC day. I made no changes to the subject
and saw no change to it during review.

**Scope.** The “Statement” and “Formulation” sections of
`wiki/problems/polynomials/E1152/_index.md` and the “Claim” and “Depends on”
sections of `wiki/problems/polynomials/E1152/claims/2026_09_04_gu.md`, as
extracted in `subject.md`. The argument is the anonymous *Almost everywhere
divergence of polynomial interpolation with sublinear excess degree*, Zenodo
version 7, 6 September 2026, DOI 10.5281/zenodo.22549777,
`erdos-1152/paper/PROOF.tex` and `PROOF.pdf` as supplied in the TeX extract
and the print selection. I read the full supplied text, including the
bibliography, and all 15 supplied PDF pages. References to lines below are to
the text file. The subject excludes the blanked declarations. The target is
Theorem 1 with real polynomials, Lebesgue measure, a single function for the
given array and excess, and a sequence-dependent exceptional set, including
its application to both question wordings.

**Reading boundary.** My allowed and actual inputs were `subject.md`, the TeX
extract, the print selection, `verification.md` (the supplied
`docs/verification.md`) and the eight premise readings listed below. I
examined all five image excerpts, the sampling article, the Remez statement on
the scan, and the relevant statements, definitions and proof passages of the
kernel paper. I used no other material, author context, search, earlier review
or sibling opinion. No excluded communication reached me. This review uses
mathematical derivations recorded here. It involves no mathematical program,
formal proof check or numerical experiment.

## Restatement

Fix any triangular array with exactly $n$ different points in $[-1,1]$ in row
$n$, for every $n\ge1$. Repetitions across rows are allowed. Fix any
nonnegative integer sequence $r_n$ with $r_n/n\to0$. There exists a real
continuous $f$ on the interval such that, for **each** sequence of real
polynomials interpolating $f$ at every row with $\deg p_n\le n+r_n$, almost
every $x$ has the following property. For every positive integer $M$ and every
starting index $N$ some $n\ge N$ has $|p_n(x)|>M$. The exceptional set can
depend on the sequence. This is infinite absolute limsup. No rate, eventual
lower bound or common full-measure set is claimed.

For the frozen question fix the array and any $\epsilon(n)\to0$ first. The
same conclusion for the class $\deg p_n<(1+\epsilon(n))n$ implies failure to
converge to $f$ almost everywhere and excludes convergence to any finite value
there.

## Strongest attack — the range of the kernel formula

I found a defect in the **unrestricted** uniformity of a cited external
formula. The interpolation paper needs only two narrower ranges, both
supported by the source. This distinction matters in Lemma 5, lines 394–416.

In the kernel preprint (arXiv:1401.6772v2, hereafter KSSV), Theorem 1.3, pp.
7–8, the leading term in (1.25) divides a determinant of two piecewise vectors
by $x-y$. The claimed remainder is $k(y)^T O(N^{-1})k(x)$ uniformly on bounded
subsets of $\widehat J$. Take a fixed small allowed $\delta>0$ with
$x_*=1+\delta$ in the interior of $\widehat J$ and put $\zeta=f_{N,V}(x_*)>0$.
The ratio of the first to the second component just to the right tends to
$a(x_*)^2$. At $x_*$ the endpoint formula gives instead

$$
a(x_*)^2\,\frac{-\operatorname{Ai}'(\zeta)}
                    {\sqrt{\zeta}\operatorname{Ai}(\zeta)}.
$$

Indeed (1.23)–(1.24) give
$\sqrt\zeta/(N^{1/3}\sqrt{\gamma_V^+}d_V(x_*)^2)=a(x_*)^2$. For large fixed
$N$ the denominator is nonzero by p. 31 (4.9), and

$$
\operatorname{Ai}'(\zeta)^2-\zeta\operatorname{Ai}(\zeta)^2
=\int_\zeta^\infty\operatorname{Ai}(v)^2\,dv>0
$$

by p. 4 (1.8) on the diagonal, also discussed on p. 31. Thus even though the
vectors may be tiny, their determinant has a nonzero one-sided limit. Let
$x=x_*$ and $y\downarrow x_*$ from the exterior. The quotient is unbounded for
each such $N$, the stated remainder stays bounded, and the exact kernel (1.5)
is continuous. The same obstruction occurs when approaching the switch from
opposite sides without taking either argument on it. One cannot use (1.25) for
arbitrarily close points in different pieces. A derivative bound within each
piece does not give (3.31) across jumps of the matrix $R_+$.

**Why this does not refute the proof.** In (3.7) of the interpolation paper
both arguments are in a fixed common bulk interval. In (3.8) the distance
between arguments has a fixed positive lower bound. In KSSV's rescaled
coordinates the same two facts hold, since the affine slopes are bounded above
and away from zero. To check these restrictions independently, use KSSV p. 29,
the exact line immediately after (4.7) before expansion of the remainder. With
their constant invertible matrix $A$ from (4.3),
$J_*=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ and $x\ne y$,
it gives

$$
\lambda'_V K_{N,V}(\lambda_V(x),\lambda_V(y))
=\frac{k(y)^T J_* A^{-1} R_+(y)^{-1}R_+(x) A k(x)}{x-y}.
$$

KSSV Theorem 3.9(a,b), p. 26 (3.30), gives $R_+=I+O(N^{-1})$ and
$R'_+=O(N^{-1})$ on the smooth pieces with uniformity in the neighborhood of
the base field and for fixed admissible radii. I use the derivative only along
a single bulk interval. There the matrix product differs from the identity by
$O(|x-y|/N)$ by integration. For separated points the two individual estimates
on $R_+-I$ alone give $O(1/N)$ for the difference, still $O(|x-y|/N)$ with a
constant depending on the separation. This yields exactly the required
restrictions of (1.25). Values at the switches and physical endpoints in the
separated bound follow by continuity of the kernel from within the pieces. One
can also take two small fixed radii and use a radius avoiding the first
argument's switch while the second remains in the bulk. This uses no estimate
across a jump for coalescing arguments. KSSV's proof of Theorem 1.8 on p. 30
likewise stays in a single bulk piece by halving the cutoff. I exclude the
broader uniformity assertion from my verdict.

## Weakest steps

### 1. Equilibrium normalization and the three kernel estimates

Lines 261–417, PDF pp. 4–5. Take the continuous extension $Q(\pm1)=\log 2$ and
interpret (3.2) and (3.3) as zero outside their indicated open supports. The
density in (3.2) is the integral from $0$ to $t$ of the arcsine densities of
radii $a_s=\sqrt{2s-s^2}$. At the moving boundary it starts at zero with
integrable inverse square-root derivative. Tonelli gives mass $t$. For $0<x<1$
the real part of the upper boundary Cauchy transform integrates only up to
$\min(t,1-\sqrt{1-x^2})$. The inverse square-root singularity in $s$ is
integrable, and $|(x+i\varepsilon)^2-a_s^2|\ge|x^2-a_s^2|$ justifies the
limit. At the latter upper limit the substitution $v=1-s$ gives
$\operatorname{arcosh}(1/\sqrt{1-x^2})=\operatorname{arctanh}x$. Below it the
integral is strictly smaller. The real boundary value is the derivative of the
log potential in the interior by subtracting the local density at $x$ in the
principal value integral. The density is Hölder, the potential continuous.
Symmetry and continuity now give the stated constant and inequalities
everywhere. The energy criterion in `subject.md` applies.

Lines 359–362 identify the equilibrium support. KSSV requires both moment
equations (1.11). For any $0<\tau<1$ with $a=a_\tau<b$, the first integral of
$(2Q/\tau)'$ against $dx/\sqrt{a^2-x^2}$ vanishes by oddness. For the second,
integration by parts gives

$$
\int_{-a}^a\frac{x\operatorname{arctanh}x}{\sqrt{a^2-x^2}}\,dx
=\int_{-a}^a\frac{\sqrt{a^2-x^2}}{1-x^2}\,dx
=\pi(1-\sqrt{1-a^2})=\pi\tau.
$$

The middle integral follows by $x=a\sin\theta$ and then $\tan\theta$.
Multiplication by $2/\tau$ gives $2\pi$. Thus (GA)$_2$ holds on the compact
interval, including strict convexity and analyticity in a neighborhood within
the strip. This works also at $\tau=t+\kappa$ and throughout the intervening
compact mass range. Shrink neighborhoods by a finite subcover in mass, using
the continuity of $(F,\tau)\mapsto 2F/\tau$, the positive support margins and
KSSV Lemma 2.4. The common analytic domain can be fixed first.

For mass $\tau=m/s$, dividing the mass-$\tau$ energy by $\tau^2$ gives the
probability problem with $V_s=2Q_s/\tau$. With $\psi_s$ the physical
probability density, KSSV's rescaled density at $\xi=\lambda^{-1}(y)$ is
$\lambda'\psi_s(y)$. Thus $m\psi_s=c_s\beta_{s,y}$ at $y$. The microscopic
shifts $\beta_{s,y}u,\beta_{s,y}v$ in Theorem 1.8 become $u/c_s,v/c_s$ in
physical coordinates. Its normalized answer must be multiplied by
$\beta_{s,y}$, giving (3.6) including diagonal value $\beta_{s,y}$. On the
common bulk, Cauchy estimates control the second derivatives uniformly.
Equations (1.13)–(1.15) average $(V\circ\lambda_V)''$ along segments and then
against arcsine measure to obtain $G_V$. Continuous endpoints and this formula
keep the densities bounded above and away from zero, and close to their base
values. This gives (4.4) with the spare $\gamma$.

The bounded bulk vector and the restricted formula above give $O(1/|x-z|)$ off
the diagonal. Theorem 1.8 on the diagonal and Cauchy–Schwarz on (3.5) give
$O(s)$ at smaller distances. Dividing by $c_s$ gives (3.7). In the endpoint
regions $G_V$ and $\gamma_V^\pm$ have upper and positive lower bounds,
$\widehat f_V$ is uniformly near one by Lemma A.1, and $d_V^{\pm1}$ is
bounded. With $|\zeta|=O(m^{2/3})$, (4.9) and (4.15) of KSSV give
$m^{-1/6}|\operatorname{Ai}'(\zeta)|=O(1)$ and
$m^{1/6}|\operatorname{Ai}(\zeta)|=O(m^{1/6})$. In the exterior away from the
endpoints $\eta_V\ge0$ and the vector is bounded. The other argument remains
in the bulk, so the separated estimate is $O(m^{1/6})$ before division and
$O(s^{-5/6})$ after. This verifies (3.8) uniformly.

### 2. Local polynomial construction, including the region beyond the kernel interval

Lines 423–674, PDF pp. 6–9. Choose the large integer $\rho$ first so the peak
exceeds $10H$ and $C\rho^{-3/2}$ is small. The base density tends uniformly to
$1/2$ on $A$ as $t\uparrow1$. With fixed $t$ one can make $\kappa(\rho+1)$
arbitrarily small and $t+\kappa<1$. In the peak window
$|\theta-\alpha|=O((\rho+1)/s)$, so the normalized Dirichlet quotient to the
sixth power is uniformly above $0.9$ for this choice, eventually. It has
absolute value at most one before powering, by its finite exponential sum. The
reflected argument stays away from $2\pi\mathbb Z$. Evenness gives degree at
most $6k$ and $|\cos\theta-\cos\alpha|\le|\theta-\alpha|$ gives (4.9), with
fixed $\kappa$.

Use half-open boxes. The number of good boxes is at least

$$
s\left(\frac1{8\rho}-\frac{1/4+1/(16\rho)}{2\rho+2}\right)-O(1)
=\frac{3s}{32\rho(\rho+1)}-O(1).
$$

For each, the sine kernel reproduces $g$ because
$\pi\beta_{s,y}>\pi-3\gamma>\pi-4\gamma$. Truncation costs at most
$\sup\beta_{s,y}\int_{|v|>T}|g(v)|\,dv$ in the limiting convolution. Then the
uniform error on fixed $[-R,R]\times[-T,T]$ times the common $L^1$ bound tends
to zero. This avoids requiring the microscopic approximation for unbounded
shifts or any convergence of the varying $g$. For scaled distance $r>2T$ in
$J_1$, the kernel arguments are separated by at least $r/(2c_s)$. Multiplying
the resulting $O_\rho((1+r)^{-1})$ by (4.9) gives (4.10). Off $J_0$ within
$[-b,b]$ the fixed separation gives (4.11).

For the remaining region the correct mass is $D_s/s=(m-1+6k)/s\to t+\kappa$,
incorporating the localization polynomial. The weighted norm on this support
is bounded by the two kernel bounds just checked. On its complement
$\log|H_{s,y}|-sV_\sigma$ is subharmonic with a removable upper singularity at
infinity since $\deg H_{s,y}\le D_s$. Its boundary upper bound is
$\log\|e^{-sQ_s}H_{s,y}\|_{\mathrm{supp}\,\sigma}+sF$. This proves (4.12), the
zero polynomial being immediate. For a support gap of width at least $l>0$ on
either side up to $\pm b$, the defect $Q_s-V_\sigma-F$ starts at zero with
nonnegative outward slope and second derivative at least $c_0$ in the gap.
Hence the defect at $\pm b$ is at least $c_0l^2/2$. Beyond those points it
increases by convexity of the actual outer-node field and $V_\sigma''<0$.
Convexity in this last argument follows from (4.1) on the whole interval,
beyond the neighborhood of holomorphic approximation. It remains valid for
exterior nodes exactly at the ends of $I$.

Choose $T$, then $R$, then $D$ as in (4.5), with (4.10)'s constant independent
of $R,D$. A residue class modulo $\lceil D/(2\rho)\rceil$ retains a positive
fraction. At most one center is within $R$. Its contribution at a node is at
most $(1+o(1))(1+\eta)$ inside the box and at most
$(1+o(1))(C\rho^{-3/2}+\eta)$ outside. The others contribute at most
$1/10+o(1)$ by summing outward on both sides. Summing the remainders from
(4.10), (4.11), (4.14) over $O(s)$ boxes costs $O_\rho(s^{-5}+se^{-cs})=o(1)$.
Each peak still exceeds $2H$ plus the other contributions. The positive ratio
$W(u)/W(0)$ on $(-1,1)$ converts these functions into real polynomials that
vanish at every exterior node and have degree at most $N-s+D_s\le N-1$. There
are $\gg_H s$ disjoint node-free peak intervals of length $\gg h/s$. Lemma 3
with $d=o(s)$ therefore gives a fraction of $2h$ bounded below solely in terms
of $H$.

### 3. From the weak limit to convergence in the holomorphic norm

Lines 874–1048, PDF pp. 11–13. At the specified interior density point the
integrated deviation of the absolutely continuous density from $w$ is $o(h)$
on $I_h$ and the singular mass is $o(h)$. This gives $a_h\sim2wh$ and even
total variation convergence of the normalized rescaled measures to $du/2$. The
log kernel has uniformly bounded $L^1$ norm in its first variable, so their
potentials converge in $L^1$ to $Q-1$. Splitting the potential into the two
integrals gives exactly $A_h+m_0/a_h-\log h=V_{\mu_h}$ where $V=m_0$. The
equality holds on a subset of relative length tending to one. No estimate on
the complement divided by $a_h$ is required.

The convex left sides converge in measure. From any candidate bad sequence
take a subsequence converging almost everywhere. Choose two convergence points
to the left of a given compact interval and two to its right. Their two
secants bound every slope inside, yielding equicontinuity there. Convergence
on a dense set then implies uniform convergence there. Subtract the value at
zero. This also bounds interior first derivatives by slightly wider secants.
On a smaller real compact interval the positive kernels $(u-\xi)^{-2}$ for
$|\xi|\ge1$ are comparable on fixed short neighborhoods of $u$, so their
integral against $d\nu/a_h$ is bounded by a constant times the change in first
derivative. For complex $z$ the modulus of the second derivative is bounded by
this real integral at $\operatorname{Re}z$. Integrating twice from zero gives
local boundedness in the strip, where the primitive exists since there are no
poles and the strip is simply connected. Normality and uniqueness on the real
interval give the claimed holomorphic limit.

Fix a sufficiently small $h$ before passing to rows, avoiding atoms at all
four boundaries. Lemma 9 carries the positive-density setting of Lemma 8, in
particular $a_h>0$. For an unrelated $x_0$ with $a_h=0$ its ratios would be
undefined. Restrictions to the outer set converge weakly since its boundary is
null. For fixed $h$ the denominator in line 1019 is bounded below in modulus
by $h(1-|\operatorname{Re}z|)$, so a finite net gives uniform convergence of
the derivatives on compact sets. Integration on the compact union of segments
from zero gives convergence of the normalized fields on $\overline\Omega_H$.
The two margins of size $\delta_H/2$ and the count margin $\epsilon_H/2$
suffice. Since $s_n/n\to a_h>0$, deletion of any fixed finite $S$ leaves
excess $r_n+\#(X_n\cap S)=o(s_n)$. The intervals can be chosen independently
of $S$ and the thresholds for late rows may depend on it.

## Remaining deductions and attempts to break them

**Localized functions and alternating corrections.** Lines 111–256, pp. 2–3.
Reduce $\Gamma$ modulo $2R_0$ before counting. Distinct residues have a
positive minimum circular separation for that set, with no common separation
assumed. The density $D$ is the number of residues divided by $2R_0$. Scaling
a sampling set by $w/\pi$ gives one for $B_\pi$ of density $D\pi/w$, hence
$D>w/\pi$. Scaling instead by $D$ leaves the norm ratio unchanged and gives
density one and bandwidth $w/D$. Thus $0<\pi-w/D\ll\gamma$ and the sampling
lower bound gives a multiple of $\log R_0$. When the set is nonsampling,
arbitrarily large ratios or a nonzero function vanishing there suffice. For
empty $\Gamma$ the sample condition is vacuous and a large constant works
before localization. One can scale down a witness to a fixed smaller norm,
then take a half-supremum point. Neither extremum needs attainment.

As a cross-check, take $j=\lfloor wR_0/\pi\rfloor$ and map the residues to the
unit circle by $u\mapsto e^{i\pi u/R_0}$. With at most $2j$ images there is a
nonzero polynomial of degree $\le 2j$ vanishing on them. With $M>2j$ images
the sampling article's Theorem 3 gives a norm ratio at least
$C\log(2j/(M-2j))\gg\log R_0$ because $M-2j=O(\sqrt\rho+\gamma R_0+1)$.
Modulating by $e^{-ij\pi u/R_0}$ puts either witness in $B_w$. This
independently checks the scale for the periodic sets used here.

Period translation, phase rotation and conjugate symmetrization preserve the
peak and sample bound. The sinc factor has the required vertical growth bound
by its integral as an average of exponentials. Its fourth power adds at most
$4\gamma$ to the type. Outside the box, $\log R_0\,R_0^{4/9}/\sqrt\rho$ is
bounded, giving the cubic tail and the uniform integral tail. Bernstein's
derivative bound and the clearance $\sqrt\rho$ give a fixed positive length
interval with $g>1$ and the required logarithmic lower bound. For Lemma 3,
$P_Y$ never changes sign on a given peak interval. Thus the signs can force
alternation of $b/P_Y$ there, since the dominant term fixes the sign and
$|b|>H$. The factor $1/2$ gives $|b|\le1$ on the nodes. Every low witness
forces the strict opposite sign for $q=(p-b)/P_Y$ there. If $q=0$ there are no
low witnesses. Otherwise deleting $K-B$ positions leaves at least $K-1-2(K-B)$
changes, each giving a distinct zero. This proves (2.5) even when the
resulting lower bound on high intervals is nonpositive.

**Low node density.** Lines 678–775, pp. 9–10. For a fixed positive length
interval, $M=L/(2\rho)+O(1)$ and (5.1) allows fewer than $M/2+1$ bad boxes.
Selecting one residue class retains $\gg_H N|I^\theta|$ good boxes. A zero
length interval has trivial conclusion. The periodization converges absolutely
and uniformly on a fundamental period by (2.3), which suffices for its
periodic sum. No uniform bound on the tails of the indexed series over all of
$\mathbb R$ is needed. The unreflected coefficient at $k$ is
$e^{-i\pi k a_j/N}\widehat g_j(\pi k/N)/(2N)$
by unfolding, and reflection adds the coefficient at $-k$. Both vanish if
$\pi|k|/N>\pi-4\gamma$. Thus the real even sum has degree $<N$ and is a
polynomial in $\cos\theta$. All reflected centers and nonprincipal translates
have distances $\gg_I N$ on $[0,N]$ with summable cubic tails over periods.
Their total over boxes is $O_I(N^{-2})$ for fixed $\rho$.

Inside one retained box the other principal terms are bounded by (5.3). At a
node outside every retained box, on each side the distances start at least at
$\rho$ and increase by at least $D$. The sum of the tail bounds is at most
$2C\sum_{j\ge0}(\sqrt\rho+jD)^{-3}=O(\rho^{-3/2})$, small by the initial
choice of $\rho$. This checks (5.5) also between boxes and at endpoints. On
the peaks the self term dominates. Reverse the order for increasing $x$, apply
Lemma 3 with $d=o(N)$ and use $|dx|=\sin\theta\,d\theta$. The ratio bound
loses at most a factor of two. The late-row threshold may depend on $I$, the
resulting fraction only on $H$.

**Arbitrary arrays and high potential.** Lines 780–884 and 1050–1075, pp.
10–13. One weakly convergent subsequence suffices by compactness. Deletion
changes integrals against bounded tests by $O(\#S/n)$ under the $1/n$
convention. On a gap the log potential is concave and has the endpoint limits
by monotone convergence on the adjacent side and continuity on the far side.
Outside the extreme support points it decreases toward the support. This gives
$V\ge m_0$ even if the infimum is unattained. The log singularity is
integrable uniformly in the center. Truncating below at $-A$ costs at most
$2e^{-A}$ in the $x$ integral per unit mass, and weak convergence for the
continuous truncated kernel is uniform in $x$. This proves the $L^1$ limit in
(6.2) without a spacing assumption. Every neighborhood of $z$ in the support
retains nodes eventually. For $z_n\to z$ the truncated expression for the log
derivative omits one term $-A/n$, so its upper limit is at most the truncated
potential at $z$. Let $A$ increase.

For finite $V(z)$ use errors $\eta/2$ in both limits and $|x-z_n|\le2$. Off a
set of vanishing measure the resulting growth on $A_{z,\eta}$ is at least
$e^{2\eta n}/2\ge e^{\eta n}$ eventually. The cardinal polynomial divides
every interpolant of those data, leaving $T(z_n)=1$ and degree at most
$r_n+\#S+1$. If the low set has length at least $\alpha>0$, after removing the
exceptional set there remains length at least $\alpha/2$ eventually. Use Remez
on $[-1,1]$ with any fixed $0<\lambda<\alpha/2$. With $z'=4/\lambda-1$ and
$d=r_n+\#S+1$, the upper bound on $|T(z_n)|$ is at most
$He^{-\eta n}(2z')^d\to0$, independent of the choice of interpolant. Thus a
density point yields intervals with at least half their length high for all
sufficiently late rows.

Take countably many source potentials approaching the infimum and rational
positive $\eta$, allowing a repeated minimizing source. This covers
$\{V>m_0\}$ even for $m_0=-\infty$ with finite sources. If a source has
potential $-\infty$, use the derivative limit there and the countable sets
$\{V\ge-j\}$, $j\in\mathbb N$, whose union has full measure by integrability.
Take density points in each of these countable covers. At finite minimum and
zero density use sufficiently small interior intervals with $\sin\theta$ ratio
at most two and strict slack in (5.1), since $|I^\theta|\ge|I|$ and
$\nu(I)=o(|I|)$. Choose continuity endpoints before passing to rows and use
$\#Y_n/n\to1$. The positive finite density case is the third derivation above.
The excluded differentiation, density and endpoint sets are null. Taking the
minimum of three positive fractions proves Proposition 10 without intersecting
exceptional sets indexed by finite node deletions.

**Finite common low sets.** Lines 1080–1157, p. 14. Restrict the fine cover to
intervals inside the interior of a cell. Vitali and a finite initial segment
give disjoint intervals covering at least half its length. Choose later rows
successively with $S$ the set of all previously assigned nodes. The forcing
property on the remaining nodes holds for every completion on old nodes. This
handles even nested arrays. Each cell therefore loses at least fraction
$c_*=c_H/2$ in the union of high sets. For already chosen rows every possible
common low set has at most $B=2+2\sum d_j$ boundary points by the roots of
$p_j\pm H$. Constant polynomials give either the full interval or the empty
set. A mesh smaller than $\delta/(8B)$ works even counting two cells per
boundary. Carry out the new construction in **all** cells before selecting any
interpolants. Whenever the old low set has length at least $\delta$, cells
wholly in it account for at least $3/4$ of its length. Each batch multiplies
the length by at most $1-3c_*/4$ until it drops below $\delta$, after which it
cannot increase. A fixed finite number as in (7.3) suffices and every batch
uses finitely many rows. For $\delta>2$ any one row suffices. Linear extension
of the consistent finite data keeps the unit bound.

**Stability, density and conclusion.** Lines 1161–1243, p. 15. For a fixed
finite witness the sum of cardinal norms in Lemma 12 is finite even if nodes
nearly collide. Subtracting the interpolation of the perturbation stays in the
degree class since $n-1\le n+r_n$, and carries the height-$M$ low set into the
height-$H$ low set. In any ball choose a polynomial $h$ inside and
$\varepsilon$ below its distance to the complement. Start rows beyond both $N$
and $\deg h$. For every interpolant of $h+\varepsilon g$, subtraction and
division yield an admissible one of $g$ and $|p_n|\le M+1$ forces $|q_n|<H$.
This proves density of the required interiors. Baire applies in the complete
real uniform norm space to countably many triples. Fix the polynomial sequence
after choosing $f$. For each $M,N$ the same tail low set has measure less than
$1/k$ for all $k$, hence zero. The countable union over $M,N$ proves infinite
limsup. A universal exceptional set would fail, since at any one extra point
one may impose interpolation there too using degree at most $n$.

## Premises and source fidelity

**Local dependencies.** None. I derived this from the theorem, intermediate
deductions and consequence sentences. The two frozen wiki sections give the
target and context. No local result, pending standing, batch order, computer
certificate or formal verification enters the reasoning. There are no
conditional hypotheses beyond the stated array and excess assumptions. The
following are the external inputs and reading limits.

- **Sampling, claims checked.** Olevskii and Ulanovskii, *On irregular
  sampling in Bernstein spaces*, C. R. Acad. Sci. Paris I 353 (2015), 47–50,
  DOI 10.1016/j.crma.2014.10.018. I read pp. 47–50, including the proof
  sketch, without independently verifying the sampling theorems. Page 47
  defines $B_\sigma$ by $|f(x+iy)|\le C_f e^{\sigma|y|}$ and $K$ by the
  real-line supremum divided by the sample supremum in the least-bound sense.
  Page 48 gives the Beurling criterion for uniformly discrete sets, sampling
  for $B_\pi$ iff $D^->1$, and Theorem 1 (1) for $D^-=1$,
  $K\ge C\log(\pi/(\pi-\sigma))$ for $0<\sigma<\pi$, with absolute $C>0$.
  These are precisely the rescaled inputs at lines 162–180. Their functions
  already satisfy the bound needed in the construction. Theorem 3 (2) on p. 48
  concerns $M>n$ distinct unit-circle points and polynomials of degree
  $\le n$, with ratio at least $C\log(n/(M-n))$, used only for my cross-check.
  The cited 2018 Steklov edition, including the attribution and bandwidth of
  its Lemma 4.1, was unavailable and unread. The 2015 primary statements and
  the full construction in lines 147–211 suffice without that attribution.
- **Kernels, claims checked and proof partially verified.** Kriecherbauer,
  Schubert, Schüler and Venker, *Global asymptotics for the
  Christoffel–Darboux kernel of random matrix theory*, arXiv:1401.6772v2, 1
  September 2015. I checked p. 3 (1.5), pp. 6–8 (1.11)–(1.25), Remark 1.1 and
  Theorem 1.3(a,b), p. 10 Theorem 1.8, pp. 13–17 (2.1)–(2.3), Lemmas 2.1, 2.4
  and Remark 2.2, and the relevant proof passages in §§3–4 and Appendix A,
  particularly pp. 18–29, 30–31 and 34–39. The precise restricted kernel
  identity, its limitation and the estimates used are given above. I checked
  the reduction from the regional matrix estimates and the bulk scaling. I
  rely on the source for its regional Riemann–Hilbert estimates, without an
  independent proof of the full steepest descent argument.

  In detail, the kernel sums degrees $0,\ldots,N-1$ for $e^{-NV}dx$ with both
  half-weights on $J$. I read $p_0,\ldots,p_{m-1}$ in lines 327–332 in this
  standard Christoffel–Darboux sense, as an orthonormal basis of $\Pi_{m-1}$.
  Bare orthonormality of arbitrary functions would be insufficient. The
  compact, real analytic, strictly positively curved base field must satisfy
  the two interior moment equations verified above. The sup norm is on bounded
  holomorphic functions real on the real slice of a complex neighborhood of
  $J$. Lemma 2.4 gives a ball with (GA)$_1$ and $C^1$ support endpoints with
  bounded derivatives. Definition 1.2 and Lemma 2.1 give rescaled density
  $\sqrt{1-x^2}G_V(x)/(2\pi)$ in the support coordinates, mass one and the
  signed derivative of the equilibrium defect. Theorems 1.3(b), 1.8 and 3.9(b)
  allow a common smaller neighborhood and fixed positive cutoff below their
  uniform upper bound. In Theorem 1.8, for $x\in[-1+\delta,1-\delta]$,
  $|u|,|v|<c_\delta N$, the kernel at $\lambda_V(x+u/(N\rho_V(x)))$ and its
  $v$ counterpart, multiplied by $\lambda'_V/(N\rho_V(x))$, equals
  $\sin(\pi(u-v))/(\pi(u-v))+O((1+|u|+|v|)/N)$ uniformly. Only bounded shifts
  are needed. The real Airy orders are checked directly against p. 31 (4.9),
  (4.15), so the separate DLMF reference was unnecessary and unread.

- **Remez, claims checked.** Remes, *Sur une propriété extrémale des polynomes
  de Tchebychef* (1936), PDF p. 2 right leaf, p. 93 (1)–(4). A polynomial of
  degree $\le d$ bounded by $k>0$ on a set of length at least $\lambda$ in a
  closed interval of length $l$, $0<\lambda<l$, has maximum at most
  $kT_d(2l/\lambda-1)$. I checked the statement and power formula against the
  scan and used only this upper bound at lines 841–850. I did not verify the
  extremizer proof.
- **Classical background, derivations checked.** In `subject.md`, “Additional
  classical background”, the Gaussian shift has exponent
  $\varepsilon y^2-(|\xi|-\sigma)|y|$ at the stated height. The resulting
  compactly supported bounded transform is integrable, so inversion and Fubini
  give the sine convolution with the stated $\pi$ convention. Integrating
  $i\xi e^{-i\lambda_j\xi}$ on the bandwidth interval and dividing by
  $2\sigma$ gives $(-1)^j/(\sigma\lambda_j^2)$. The absolutely convergent
  half-integer expansion has sum of absolute coefficients $\sigma$ by
  evaluation at the endpoint, giving the derivative bound. The signed energy
  argument cancels the constant term by zero mass. Truncated Gaussian
  integrals are dominated by $|\log r|$, integrable for finite-energy
  competitors since the constructed potential is continuous. Strict Fourier
  positivity gives uniqueness. I used the standard arcsine transform,
  elementary Fourier uniqueness, complex maximum and compactness principles,
  weak compactness, differentiation, density, Vitali, polynomial approximation
  and Baire in their usual forms as indicated above.
- **Question and historical comparisons, claims checked.** The 1999 booklet,
  item 2.42 (PDF p. 5), asks for almost-everywhere divergence with the strict
  bound. The online wording is assessed as frozen in `subject.md`, without
  accessing the website. Lines 75–91 match the comparisons on p. 71 (1.1) and
  p. 73 (3.1), Erdős–Vértesi (1980), and p. 232 (1)–(4) and p. 233 (5)–(6),
  Erdős–Kroó–Szabados (1989). The proofs, the 1981 correction and the
  background book are outside the supplied excerpts and were unread. The EV
  result concerns the unique degree $<n$ Lagrange sequence on arbitrary
  distinct rows, contained in the present class. The EKS theorem has degree at
  most $\lfloor n(1+\epsilon)\rfloor$ and error
  $O(E_{\lfloor n(1+\epsilon)\rfloor}(f))$ under its angular count and spacing
  conditions. Suitable arrays exist. For $\theta_{j,n}=(j-1/2)\pi/n$ the count
  in any angular interval is at most $n|I|/\pi+1$ and the scaled spacing is
  $\pi$, giving both conditions. Polynomial approximation makes the error tend
  to zero. Applying the printed theorem at $\epsilon/2$ gives the strict
  fixed-$\epsilon$ wording of the claim. Neither comparison is a premise of
  Theorem 1.

**Degree consequence.** For any admissible integer degree, strict inequality
implies $\deg p_n\le n+\lceil n\epsilon(n)\rceil-1$. Replacing the excess by
its positive part enlarges the class and
$0\le r_n/n\le\max(0,\epsilon(n))\to0$. If the original bound is at most $n$,
any admissible polynomial is the unique Lagrange interpolant, and for a
smaller bound there may be none. The larger class is always nonempty. Infinite
absolute limsup answers both formulations. Even if the question allows complex
coefficients, taking real parts preserves interpolation and the degree bound
and gives $|p_n|\ge|\operatorname{Re}p_n|$.

## Checklist

- **Quantifiers and scope — sustained.** The function precedes the sequence,
  the null set follows it, and the conclusion is a limsup. Density,
  differentiation and endpoint exceptions were retained. Only eventual rows on
  a subsequence are needed.
- **Circularity and termination — sustained.** Neither the EV case nor any
  equivalent divergence claim enters the construction. The number of batches
  is bounded in advance by (7.3).
- **Model and convention changes — sustained.** The transformations back to
  real polynomials, the half-weights, normalization of mass, real signs and
  arccosine Jacobian are checked above. No relaxed convergence replaces
  interpolation. No axiom-system or certificate-class classification is
  involved.
- **Finite and statistical overreach — absent.** Counting, separation and
  measure contraction are deterministic for every admissible choice. No
  sampling experiment, independence of random events or extrapolation from
  finitely many arrays is used.
- **Uniformity — sustained in the ranges used.** Constants for the positive
  fractions depend only on $H$. Thresholds may depend on fixed intervals, the
  sequence and prior finite deletions. The kernel switch counterexample limits
  only the stronger external claim. The proof uses a single bulk piece or
  separated arguments.
- **Extremal conclusions — sustained.** The infimum of the potential may be
  unattained or $-\infty$. Sampling witnesses use strict slack. Actual
  interval lengths and absolute thresholds are controlled. There is no sharp
  rate claim.
- **Consequences and composition — sustained.** The finite inventory is
  realizable by a continuous function of norm at most one. Perturbation uses
  only finitely many cardinal norms at a time. All analytic inputs needed at
  the subsequent steps, the degree rounding and both comparisons are addressed
  above.
- **Computation — inapplicable.** No numerical bounds, finite search,
  certified brackets, iteration caps or test harness are used. Failing-input
  and exit-status requirements have no computational object here.
- **Reproduction — inapplicable.** No rerun, cache, count of passed checks or
  executable coverage claim supports the proof.
- **Source and verdict fidelity — sustained for the mathematical claim with
  the stated source limits.** The broader KSSV assertion fails as described.
  The ranges actually invoked follow from the identified source estimates. The
  2018 attribution and the external record metadata were not independently
  checked. No prior verifier ruling was supplied or relied on. Verdict words
  are written in full.

## Verdict

**refutation-failed** for Theorem 1 and its affirmative consequence for
Problem 1152. I found no missing essential deduction in the written argument
under the standard polynomial and interval conventions described above. The
defect in unrestricted KSSV (1.25) concerns pairs that the argument never
uses. This verdict covers the written proof with the stated literature
dependencies and does not certify the full external papers, bibliographic
history or a formalization.
