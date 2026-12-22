---
name: problems/arithmetic_functions/E1061/claims/evidence/verify/whole_claim/report
title: "Problem 1061 whole-proof review"
desc: |
  Independent review of Li’s counting argument and the separate proof of the
  six-form estimate. The combined argument survived the attacks.
created: 2026-12-22T04:46:47Z
updated: 2026-12-22T04:46:47Z
---

# Problem 1061 whole-proof review

***

## Subject and independence

**Reviewer** — GPT-6 in a fresh, independent refutation role. Examination on
2026-12-22 UTC. The commission fixed the complete packet at 04:07:09 UTC that
day. I did not construct the proof, supplement or extraction. I assessed the
fixed inputs as supplied. I saw no earlier assessment, authors' private
reasoning, status text, sibling verdict, search result or other excluded
communication. No network access, build, live-tree extraction or comparison
with a moving checkout entered the review. My independent reasoning and
counterchecks are below. The proof is mathematical and requires no
computational certificates.

The packet below is my complete read set. The base extraction was frozen at
03:43:50 UTC and the literature supplement at 04:07:06 UTC. I use the input
names listed in the record index and the original repository-relative names in
the extraction for the source material.

* I read the mathematical extraction in `subject.md`, covering
  `wiki/problems/arithmetic_functions/E1061/_index.md` (both Statements),
  `wiki/problems/arithmetic_functions/E1061/claims/2026_06_24_li.md` (Claim and
  Depends on), and the mathematical summary and result pages `_index.md`,
  `theorem_1_1.md`, `remark_1_2.md`, `theorem_1_3.md` in
  `library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/`.
  I checked the selected Guy B15 paragraph in `guy-b15.png` against the
  formulations.
* The paper is [Li v1](https://arxiv.org/pdf/2606.25849v1), arXiv:2606.25849v1,
  24 June 2026. I read `proof.pdf` p. 1 and pp. 3–25 inclusive, using the two
  specified text ranges. For p. 2 I used only the supplied mathematical
  excerpts from `erdos1061_public_v15.tex`, lines 137–183 and 190–211. I
  excluded PDF p. 2.
* I read all of `six_forms.md` as a separate mathematical argument, including
  its hypotheses and transfer. I read the review contract and applicable
  checklist in `verification.md`, checked that the copy in the literature
  supplement agrees, and read `literature.md` with the designated substitution
  of the six-form excerpts. The supplementary file inventory is not evidence
  for any mathematical step.
* For `bienvenu.pdf` I read print pp. 79–96 and 100, including a visual check
  of the size formula. I read both errata in the literature supplement
  throughout and the primary journal statements, definitions, and selected
  proof passages detailed under Premises. Those PDFs, the preceding texts and
  the historical crop exhaust my mathematical read set. I did not inspect
  status, other reports, other editions, external links or excluded contexts.

The subject is the ordered count of **all** positive pairs, including
imprimitive pairs, with the weak perimeter bound. It includes the asserted
quantitative core theorem, the consequences for the two formulations, and the
uniform six-form estimate actually used. There is no separate claim here to the
full range of a general theorem on linear forms.

## Restatement

Write $\sigma(n)=\sum_{d\mid n}d$. For real $x$ let $S(x)$ count ordered
positive integer pairs with $a+b\le x$ and $\sigma(a)+\sigma(b)=\sigma(a+b)$.
For every **fixed** real $\kappa>0$ and all sufficiently large $x$ the bound is
$S(x)\gg_\kappa x(\log x)^{3\kappa-5}$. In particular, for every fixed real
$R>0$, the quotient by $x(\log x)^R$ tends to positive infinity. There is no
finite positive linear asymptotic. Unordered pairs number exactly $S(x)/2$.

There is one absolute $c_0\in(0,1)$. For each fixed $\kappa>0$ there are
$c_\kappa>0$, $Y_\kappa\ge3$, $Q_\kappa\ge1$, $Z_\kappa\ge100$ such that
**every** real $Y\ge Y_\kappa$, $Q_\kappa\le Q\le(\log Y)^\kappa$, $Z_\kappa\le
Z\le(\log Y)^\kappa$ gives at least $c_\kappa YQ^2Z/(\log Y)^6$ different
ordered coprime positive pairs $(u,v)$ with $c_0Y\le u+v\le Y$. They fail the
equality themselves and satisfy it after scaling by 3600. The exhibited pairs
have $u=15p_1p_2$, $v=31p_3p_4$, $u+v=508p_5p_6$ with six distinct primes above
127.

The supplementary assertion fixes $A,B,L,c>0$. For any six integral affine
forms $\ell_i n+b_i$ in two integer variables with pairwise independent rows,
$\sum_i(\|\ell_i\|_1+|b_i|/N)\le L\log^B N$, any convex $K\subset[-N,N]^2$ of
area $V\ge cN^2/\log^A N$ on which all values are at least $N^{9/10}$, and all
$\beta_p>0$, the weighted count is
$$
 \sum_{n\in K\cap\mathbb Z^2}\prod_{i=1}^6\Lambda'(\ell_i n+b_i)
 =V\prod_p\beta_p(1+o(1)),\qquad
 \beta_p=(1-1/p)^{-6}\Pr_{n\bmod p}(\forall i,\ \ell_i n+b_i\ne0\bmod p).
$$
Here $\Lambda'$ is $\log p$ on positive primes only, zero elsewhere. The
relative error tends uniformly to zero as $N\to\infty$ with the four bounds
fixed. The supplementary deduction assumes GI(4) and Möbius orthogonality in
the senses checked below.

## Primary proof outside the prime-pattern estimate

**Algebra and geometry.** In §2 the divisor sums are $31\cdot40\cdot156$,
$31\cdot13\cdot31\cdot32$, $127\cdot13\cdot31\cdot128$ respectively. Dividing
by $3600(15,31,508)$ componentwise gives $806/225$. The shifted products cancel
because the quadratic part vanishes by (2.2) and the linear part 462 cancels
the constant $15+31-508$. This proves sufficiency with the stipulated distinct
large primes. The reduction need not parametrize all solutions.

For $t=x_5$, solving the linear equation leaves
$508x_6=15(y_1+y_2)+31(y_3+y_4)-416t-462$. The mixed terms disappear in the
quadratic equation, leaving $15y_1y_2+31y_3y_4+462t(t+1)$. Skew symmetry makes
the graph isotropic and its last row fixes $t=-1-\beta r-\gamma s$. The first
two rows give $y_2=\alpha s+462\beta t$ and $y_4=-\alpha r+462\gamma t$,
verifying (3.2)–(3.7) and Appendix A.1. The change uses the affine slice
$\zeta-t=1$ in the homogeneous split quadric. In (3.9) the worst $s$ costs at
most $2\varepsilon Z|r|$ in the small forms, and at most
$\varepsilon(1850Z^2+2Z)|r|$ in the large ones $x_2,x_4$. The constant losses
$1$ and $1+924Z$ leave uniform positive multiples of $ZT,Z^2T$ respectively for
$T\ge10$, $Z\ge100$. Equation (2.2) then gives $x_6\asymp Z^2T$ with no sign
ambiguity.

I checked all fifteen minors in Lemma 3.2 and A.2 by using $l=(-\beta,-\gamma)$
and writing rows 1 through 5 as
$$
 l+e_1/15,\quad (1+462\beta)l+\alpha e_2,\quad
 l+e_2/31,\quad (1+462\gamma)l-\alpha e_1,\quad l .
$$
Put $D_1=31\alpha-462\beta-1$, $D_2=15\alpha+462\gamma+1$, $E=31D_2-15D_1$.
Then $508\ell_6=El+(-D_1,D_2)$. For instance the five minors against this last
scaled row are
$$
 -D_2 J/15,\quad D_1 H,\quad -D_1 J/31,\quad -D_2 H,\quad
 -\beta D_2-\gamma D_1,
\quad J=15\beta+31\gamma-1,\quad H=\alpha+\beta-\gamma.
$$
The first five rows give the other entries by bilinearity with
$\det(l,e_1)=\gamma$, $\det(l,e_2)=-\beta$. The risky factor in pair $(3,4)$ is
$(31\gamma-1)\alpha-(462\gamma+1)\beta$, minimized at
$\alpha=Z^2,\beta=2Z,\gamma=Z$ since $31Z^2-924Z>0$. Its minimum
$31Z^3-925Z^2-2Z$ is positive. The same bound on $31Z^2-924Z$ gives $D_1>0$ and
$H\ge Z^2-Z$. These computations also give A.3–A.7.

**Parameter count.** In Lemma 5.1 the squarefree indicator expanded over
$e^2\mid q$ admits just $(e,W)=1$ and one residue class modulo $We^2$.
Truncation and integer endpoints each cost $O_W(\sqrt Q)$, leaving positive
density $W^{-1}\prod_{p\nmid W}(1-p^{-2})$. Summing $H(q)$ over the progression
costs at most $\sum_{p\le 2Q, p\nmid W}(Q/(Wp^2)+1/p)=O_W(Q)$. Markov at the
stated fixed $M_0$ preserves positive density even with squarefreeness.

In Lemma 5.2 and Proposition 5.3, disjoint full blocks modulo $qM_P$ avoid any
reliance on a small relative error from rounding. The scaled sides have lengths
$qZ^2/W+O(1)$ and $qZ/W+O(1)$ twice. For $p\mid q$ each of six forbidden linear
conditions removes at most $p^2$ triples. Squarefreeness, $p\ge13$ and $H(q)\le
M_0$ give density at least $\exp(-12M_0)$. For $p\nmid Wq$ each bad pair has
rank two, by the independently prescribed $A,B$ or $A,C$ or, given $A$, the two
coordinates $B,C$. The small-prime product has the fixed lower bound
$\prod_{p\nmid W}(1-3/p^2)>0$. Thus the block lower constant in (5.14) can be
taken independently of $P$ once $Z\ge10WM_*$. For the tail I allowed even
numerators outside $W\mathbb Z$. Per prime the bound is $O(q^3Z^4/p^2+q^2
Z^3/p+qZ^2)$. A divisibility witness is either $A$ or $31A-462B-q\ge
q(31Z^2-924Z-1)>0$, so $p\ll qZ^2$. Even counting one prime per integer in the
last term costs only $O(1/q)$ relatively. The full relative loss is
$O(1/P+\log(qZ)/(qZ)+1/q)$. The choices $P$, then $Z_0$, then $q_0$ work for
arbitrarily unequal heights. The fractions are individually reduced by (5.3).
The slice spans its graph since its difference space has dimension two and the
slicing functional equals one there. This proves Lemma 5.5 including different
denominators.

### Weakest step 1 — exact lattice and reduction at denominator primes

Eliminating $t$ from (4.3) requires $15By_1+31Cy_3\equiv0\bmod q$, one index
$q$ condition. The graph lifts $y_2,y_4$ in (4.7) are forced and their
divisibility tests agree by subtracting the cross multiples in Lemma 4.2. In
the homogeneous hyperplane take the vector with $y_3=1$, $y_1=c$,
$15Bc+31C=qk_0$, and the vector $(q,0,-15B)$. Subtracting the first times $y_3$
leaves a multiple of the second, so the basis is primitive. On the second
vector the numerator of $y_2$ is $-6930B^2$, a unit modulo $q$. Hence the
additional kernel has index exactly $q$ even if $q$ has many factors. The last
affine congruence has direction index $\delta\mid508$. This proves
$\Delta=q^2\delta$ once nonemptiness is known.

The witness $s\equiv3918\bmod W,\ 31Cs\equiv-1\bmod q$ exists by coprimality.
Taking $(y_1,y_3,t)=(0,qs,-1-31Cs)$ gives $q\mid t$ and integral first five
entries reducing to $(-1,-1,3917,-1,-1)$ modulo $W$. The sixth numerator is
$31\cdot3916+16=508\cdot239\bmod W$. Since $W=508P_0$ and
$\gcd(3917\cdot239,P_0)=1$, this checks the last congruence and the local unit
test even at 2 and 127.

Reduction of the projected $(y_1,y_3)$ **loses rank** at $p\mid q$. To test
whether this destroys §6.2, let $v_1,v_2$ be the preceding basis and add $zv_2$
to $v_1$ to kill the numerator modulo $q$. Together with $qv_2$ this spans the
pre-final kernel by its determinant. In the lift over $\mathbb Z[1/508]$ the
equations give $U=\lambda(C,-B,A)$ and $Cy_2-By_4+A(t+1)=0$ modulo $p$. In
$(\lambda,y_2)$ the first direction has first entry $-31/B$ and the second
direction is $(0,-6930B^2)$. Division by $q$ occurs **before** reduction. This
is a basis over $\mathbb F_p$. Multiplying the directions by $\delta$ puts them
in the final kernel while preserving rank, and a common affine origin exists.
This also verifies the use of Lemma 6.2, Lemma 6.3 and Corollary 6.4. The
slopes in the two free coordinates are the six nonzero entries on p. 14 by
(5.3), in particular $(15B+31C)/(508B)$ for $x_6$.

For $p\nmid Wq$ the projected parametrization and the scaling by $15,31$ are
invertible. Constants $-1$ protect three forms. At vanishing constant the other
two among the first five become $\alpha s$ or $-\alpha r$. The sixth is
identically zero exactly when $D_1=D_2=0$ by the row identity and
$E=31D_2-15D_1$. These are precisely the exclusions in (5.4)–(5.6). Thus
outside $W$, at least $p^2-6p$ points survive for each $p$. In (6.6)–(6.9) the
uniform lower product follows since
$\log((1-6/p)(1-1/p)^{-6})=-15/p^2+O(p^{-3})$. Convergence of each actual
product also follows by the minor test below.

For Lemma 4.4 a shortest nonzero vector is primitive in the lattice. Extend to
a basis and reduce the parallel component of the other vector to at most half
the shorter length. The sine is at least $\sqrt3/2$, the longer length is
$O(\Delta)$ and the inverse matrix norm is $O(1)$ by the determinant. Center
the projected affine origin in this basis. Then it has size $O(\Delta)$. The
pullback of (3.9) is in $[-C_1T,C_1T]^2$ for $T\gg\Delta$, and has area
$3\varepsilon T^2/(465\Delta)$. Substitution of the graph formulas into the
centered parametrization gives coefficients and constants $O(Z^2\Delta)$,
integral by evaluation at the origin and basis steps.

## Strongest attack — the uniform prime estimate in the cited source

I checked the exact statement against Bienvenu, *A higher-dimensional
Siegel–Walfisz theorem*, Acta Arith. 179 (2017), 79–100, DOI
10.4064/aa8600-10-2016. The hypothesis on the size really uses absolute values
around $\psi_i(0)/N$ (p. 80). The local weight on pp. 79–80 is $p/(p-1)$ times
the unit indicator. Definition 1.1 requires finite complexity and nonzero local
factors. Lemma 1.2 on p. 81 follows here since the two-row determinants are
nonzero integers, and outside their finite prime support individual zero lines
have probability $1/p$ and pair intersections $1/p^2$. Bonferroni gives
$\beta_p=1+O(p^{-2})$ there. For all admissible systems of this size the same
lower bound as in §6 works at all $p>6$ even for exceptional primes, since a
nonzero constant has no zeros. Each $p\le6$ gives at least
$p^{-2}(1-1/p)^{-6}$. This independently proves convergence, positivity and a
uniform lower bound.

Proposition 2.1 on p. 84 takes an admissible $\Psi:\mathbb Z^d\to\mathbb Z^t$,
size $\le L$ in Definition 1.1, a convex body in $[-N,N]^d$ of volume $\gg
N^d\log^{-A}N$ and all outputs $\ge N^{9/10}$. It asserts the
**prime-supported** product sum equals $\beta_\infty\prod\beta_p$ times
$1+o_{d,t,A,B,L}(1)$. The p. 83 conventions and the explicit discussion of
growing coefficients and product support the uniform relative reading. Here
$\beta_\infty$ is exactly the volume. Replacing $A$ by $A+1$ absorbs the fixed
volume constant once $c\log N\ge1$. A sequence of violating data would violate
that asymptotic. Thus Li's Proposition 7.1 is a correct unpacking for
$(d,t)=(2,6)$. His generic “positive integers” includes 1 whereas Definition
1.1 has $d,t\ge2$. I do not validate that extension. No dimension-one case
enters.

**The printed proof of the outside premise has real gaps.** I tried to
invalidate the six-form assertion by following the reductions beyond the cited
statement.

* On pp. 85–86 the lower size on $K$ does not carry to boxes merely meeting it.
  Take the coordinate forms and $K=[N^{9/10},N]^2$. The first grid box of side
  $M\asymp N/\log^{A+1}N$ meets $K$ and contains $(1,1)$.
* In Proposition 5.3, (5.7) p. 92, take $d=1,q_1=1,b=1,c=-2\lceil X\rceil$. The
  formal size bounds allow this. All arguments of the prime weight are
  negative, so the product of the two centered factors is 1 using zero
  extension, or undefined without it. This disproves the unrestricted auxiliary
  estimate under the natural extension. It says nothing adverse about positive
  arguments on Li's regions.
* Even with positive arguments the $a_\omega$ on p. 93 can be of order
  $\widetilde W N$, and further translations occur on passing to boxes.
  Equation (5.9) on p. 94 takes only $a\in[Q'\widetilde W]$. Reducing a large
  $a$ moves the interval. A qualitative norm estimate over a much longer
  initial interval gives no requisite rate after restricting to a fraction
  $\log^{-C}N$. Also $Q'\widetilde W$ need not be $w$-smooth when the minors
  have primes above $w$.

Thus the citation has the right **statement**, but I do not use the printed
derivation as independent proof coverage for it. The decisive test is the
translated estimate with the full offsets. The following check of the separate
derivation resolves that issue in the consumed range. This is independent of
Bienvenu's reductions, and is not part of Li's preprint.

## Supplementary derivation of the six-form estimate

### Weakest step 2 — uniformity of the shifted cyclic weight

Use the notation of `six_forms.md` lines 73–192. All powers of logarithms and
numbers of variables are fixed before the limit. Here $w=\log\log N$, $D$
contains every prime up to $w$, $D\le\log^C N$, $\rho_D=\varphi(D)/D$,
$R=N^\gamma$. I checked the input for every $M$ in $[N/\log^C N,N\log^C N]$ and
unrestricted integer offset $a$ coprime to $D$ such that $N^{4/5}\le Dn+a\le
N\log^C N$ on $[M]$. Throughout, the cyclic representatives are $1,\ldots,M$.

**Divisor estimate.** The smooth square $V_R$ at a prime above $R$ equals $\log
R/c_\chi$. Thus $|f|=|\rho_D\Lambda'(Dn+a)-1|\le C_0\nu_0$ for $\nu_0=(1+\rho_D
V_R(Dn+a))/2$ with fixed $C_0$ for each sufficiently small fixed $\gamma$. For
$m$ terms $\rho_D S$ or $\rho_D V_R$ of lines 81–99, at most $R^{2m}$ divisor
tuples contribute, each with period the least common multiple, at most
$R^{2m}$. The weights are $O_m(\log^m N)$. Supporting hyperplanes grouped by
sign and largest normal component give a Lipschitz graph over each group of
projected boundary points. Hence a grid of side $s$ in dimension $k$ in a box
of side $H$ has $O_k((H/s)^{k-1})$ cells touching the convex boundary. Partial
cells therefore cost $O_m(R^{4m}\log^m N/H)=o(1)$ after normalization for
$4m\gamma<1/2$. This absolute error works on small convex pieces and all wrap
partitions with boundedly many pieces.

With $z_j=(1+it_j)/\log R$, Fourier inversion of $e^u\eta(u)$ leaves local
factors 1 at $p\mid D$. At other primes a single selected slot contributes
$-p^{-1-z_j}$, both slots of one square contribute $p^{-1-z_j-z_k}$, and all
selections spanning at least two arguments total $O_m(p^{-2})$ by rank. Even
the sum of absolute terms is bounded globally by a fixed power of
$\zeta(1+1/\log R)$, so the extension to all divisors and Fourier integration
are legitimate and the tail beyond $\sqrt{\log R}$ is negligible. For $p>w$
comparison with the inverse zeta factors per slot and a positive zeta factor
per square has relative error $O_m(p^{-2})$. Restoring omitted primes gives
$\rho_D^{-m}(1+o(1))$, since $\sum_{p\mid D}\log p/(p-1)\le\log D=O(\log\log
N)$ and $|z_j|\ll1/\sqrt{\log R}$. This cancels every $\rho_D$. Near the pole,
after extracting one $\log R$ per argument, the single integral is
$-(-u\chi(u))'|_{u=0}=1$. The square integrates
$(1+it_j)(1+it_k)/(2+it_j+it_k)$ against the two transforms. Integrating the
reciprocal as a Laplace integral gives $\int_0^\infty\chi'(u)^2du=c_\chi$,
canceling the normalization. Rapid decay controls all polynomial factors. In
particular there is no signed-density approximation with uncontrolled relative
error after cancellation.

On the cyclic group each bounded-coefficient vertex reduction splits into
finitely many convex pieces with the same slopes and offsets changed by
multiples of $D$. The distinct cube rows $(1,\omega)$ are independent in pairs
over every field. Expanding the centered cube now proves (3) with $r=5$, and
positivity gives $\|f\|_{U^5}=O(1)$ and $\mathbb E\nu_0=1+o(1)$.

**Bounded replacement, lines 194–247.** At fixed $x$ the 31 nonzero binary rows
in $h$ still have different supports, so $\mathbb
E_h\prod_{\omega\ne0}|f(x+\omega h)|=O(1)$ uniformly. This bounds the
exceptional test $T_f$. To check (4) I let all tests share increments $h$
shifted by independent $k^{(j)}$. Given $h$ the shifted increments are
independent uniform. For fixed shifts the cube Cauchy–Schwarz inequality leaves
$\|b\|_{U^5}$ times 31 vertex norms. The inequality follows from box
Cauchy–Schwarz after setting $x=\sum u_i^0$, $h_i=u_i^1-u_i^0$, which gives a
uniform tuple on any cyclic group. Hölder with exponent 32 and one dummy factor
suffices. In a single such moment the relevant rows are
$$
 x+\alpha\cdot h'+\omega\cdot k^{(j)},\qquad \alpha\in\{0,1\}^5 .
$$
They have first coefficient 1 and differ either in $\alpha$ or a nonempty
separate block. Rank survives even modulo 2. One may use a smaller fixed
$\gamma_m$ here to dominate the actual prime factors in that moment. It does
not alter the original $\nu_0,C_0$ or the test range. This avoids a circular
dependence of the bounded replacement on the degree of a polynomial
approximant.

If simultaneous approximation in all real test pairings within $\epsilon$ by
$|g|\le C_0$ were impossible, compactness leaves a finite obstruction.
Separation in that finite real vector space, normalized by the sum of absolute
coefficients, gives a combination $P$ with $\mathbb E fP>C_0\mathbb
E|P|+\epsilon$. Majorization bounds the left side by $C_0\mathbb E\nu_0|P|$.
Approximate absolute value on the fixed test range within $\epsilon/(4C_0)$ by
a polynomial of fixed degree. Its pairing with $\nu_0-1$ is $o(1)$ by (3), (4)
and the coefficient normalization, including the constant term. The two
approximation errors cost at most $(2+o(1))\epsilon/4$. This contradiction
proves the simultaneous approximation. Along a putative bad sequence choose
$\epsilon\downarrow0$ slowly. Since $\mathbb E fT_f=\|f\|_{U^5}^{32}$ and
$|\mathbb E gT_f|\le\|g\|_{U^5}\|f\|_{U^5}^{31}$, the bounded model has norm
bounded below.

**Detection, lines 249–322.** One of 16 intervals retains a fixed positive
lower norm by the triangle inequality. Every modular square within it lifts
exactly because the absolute integer defect is less than $M$. Squares determine
the entire cube, so the cyclic numerator counts just the internal integer
cubes. Dividing by the count of these cubes instead of $M^6$ can only increase
the normalized norm. This is the interval convention of GI(4) even though $M$
itself need not exceed 32 times the interval length. Apply GI(4) to $g/C_0$ and
absorb translation and conjugation. The resulting correlation on $[M]$ loses
just a bounded factor.

I checked the conversion back to tests on the compact nilmanifold. With the
lower central filtration $G_0=G_1=G$, $G_5=1$, collect face factors in
increasing cardinality. Interchanging two factors creates a commutator
supported on their union in the requisite group. Any suffix is normalized by
preceding factors, including the empty face. Evaluation on successive subsets
recovers the ordered factors. Constant and singleton faces realize a linear
orbit cube by putting the powers before a common base lift. The compactness
argument in lines 279–288 works because lattice logs span the abelianization
(otherwise a real linear functional would be unbounded on a compact quotient).
Their iterated brackets span each successive lower central quotient, and
lattice commutators have those leading terms. Reducing by a spanning basis in
each layer, then the deeper layers, gives compact representatives. Right
multiplication by a lattice face changes no earlier factor. Thus the cube image
is compact. If two lifts agree modulo the lattice at every proper subset, the
first inverse times the second has all proper factors in the lattice, and the
last factor is trivial. Reflection preserves the subgroup by expansion into
subfaces, proving unique continuous recovery at zero.

Products of Lipschitz functions on the other vertices separate the compact
projection and are closed under conjugation and linear combinations after
taking their span. Stone–Weierstrass and a finite uniform net of bounded
Lipschitz functions give a fixed finite approximation at any fixed accuracy.
Smooth the interval endpoints and average increments in the indicated positive
or negative short ranges. No wrap occurs on the support. After insertion,
trigonometric approximation is safe even off that support because the vertex
functions and $g$ are bounded. Characters of the base and increments split over
nonzero vertices by $n=(n+h_1)+(n+h_2)-(n+h_1+h_2)$. The finite list, fixed
rescalings and bounded coefficient sums preserve a fixed correlation for at
least one test. The real and imaginary pairings transfer it to $f$. No inverse
theorem has been applied to primes.

**Orthogonality, lines 324–354.** The pairing with $\rho_D S-1$ is negligible
by (3) and the norm bound on tests. Prime powers contribute at most
$O(\sqrt{Y}\log^2Y/M)=o(1)$ with $Y=N\log^C N$. For fixed increments the test
product on the cyclic representatives is a product nilsequence on each of
boundedly many intervals. Using $\Lambda(y)=-\sum_{d\mid y}\mu(d)\log d$, the
remainder has $y=dl=Dn+a$, $d\ge R^\eta$ for fixed $\eta>0$. For fixed $l$ and
each such interval we impose $dl\equiv a\bmod D$ by additive characters with
total coefficient mass one. Composing a linear orbit with $(dl-a)/D$ yields the
orbit of $u^{l/D}$ with starting point shifted by $u^{-a/D}$. Real powers exist
on the simply connected nilpotent group. No varying Lipschitz cost comes from
left-translating functions. The characters add only a fixed circle. Prefix
subtraction and partial summation above $R^\eta$ cost $O_J((Y/l)\log^{1-J}N)$,
since the smooth weight has size and variation $O(\log N)$ and $\log d\gg\log
N$ there. Summing over $l$ costs $O_J(Y\log^{2-J}N)=o(M)$ for $J>2C+2$. The
bounds are uniform in all test shifts. This contradicts the transferred
correlation and proves (2) with the actual offsets.

### Weakest step 3 — six weighted forms and relative normalization

In lines 358–389 take $v_j$ perpendicular to $\ell_j$. The integers
$q_{ij}=\ell_i v_j$ vanish just on the diagonal. The stated $D$ includes every
prime dividing a nonzero determinant. It is polylogarithmic by the coefficient
bound and $\sum_{p\le w}\log p=O(w)$ from the central binomial coefficient
bound on each dyadic range. For $U=N/\log^{A+10}N$, the discarded strips have
total area $O(NU)$ and $O(N(U+1))$ lattice points by slicing. The translations
by $D\sum v_jh_j$ move both positions and values by $O(N/\log^{A+14}N)$ for the
chosen $H,E$. Their symmetric difference is confined to a convex boundary strip
of that thickness. Both errors, charged even at $O(\log^6 N)$ per lattice
point, are $o(V)$. On the retained set every translated value is $\ge U/2$ and
$\le N\log^{O(1)} N$. If one initial residue is bad modulo $D$, all translated
products vanish since the values exceed $D$.

For each fixed good $n$, expand the six normalized weights about 1. In any
nonconstant term relabel a present factor as 6. Divide by constants to use the
positive majorants and assign 1 to missing factors. At step $j=1,\ldots,5$ the
copies of factor $j$ omit $h_j$. Applying weighted Cauchy–Schwarz to the other
variables leaves one product of its majorants and doubles every remaining
factor in $h_j$. Its cost is the mean of that majorant product, $1+o(1)$ by the
row check below. After five steps the power is 32. The factor 6 cube is
independent of $h_6$, which is averaged in the remaining weight $W$. For the
cube majorant $P_6$ this gives $\mathbb E P_6W^k=1+o(1)$ for $k=0,1,2$. In the
square the two lower families have independent copies of $h_6$. Different forms
omit different coordinates, and copies within a form choose different active
variable copies. All these support differences persist outside $D$, where the
coefficients before multiplication by $D$ are units. Thus no repeated or
proportional row occurs. The maximal count is $32+2\cdot5\cdot16=192$, so one
fixed $\gamma$ suffices. By positivity and Cauchy–Schwarz, $\mathbb E
P_6|W-1|=o(1)$, justifying removal of the lower weights without a boundedness
assumption on the primes.

Reflect negative coefficients in both copies. For $s_j=|q_{6j}|$, $P=\prod
s_j$, splitting each coordinate modulo $P/s_j$ makes all slopes $DP$. The
common block length $L'$ of lines 432–434 is at least $N/\log^{O(1)}N$. Ten
remainders together cost $O(\log^{-35}N\log^{32}N)=o(1)$. On full blocks,
offsets may depend on the vertex, but each is congruent to the initial good
value modulo $D$. Since $\operatorname{rad}(P)\mid D$, all are units modulo
$DP$ and $\rho_{DP}=\rho_D$. Sums cover $5,\ldots,5L'$, so extending down to 1
loses at most $4DP$, retaining the $N^{4/5}$ requirement. Apply (2) with
$M=5L'$. On the full cyclic group the box norm of a function of the sum equals
its $U^5$ norm. Multiplying by a coordinate indicator contracts the box norm by
first integrating both copies of another coordinate to get an absolute square.
Restricting all ten averages thus costs at most $5^{10/32}$ per vertex norm.
Mixed box Cauchy–Schwarz gives uniform $o(1)$ on each block and hence also in
the weighted average. This proves every centered term is negligible.

Each residue class in $K_0$ has count $V_0/D^2+O(N/D+1)$ by the cell argument.
The error is uniformly relatively small since $D$ is polylogarithmic and
$V_0\sim V$. The good classes weighted by $\rho_D^{-6}$ give exactly the finite
local product by the Chinese remainder theorem, including repeated prime powers
in $D$. The complement product differs from 1 by $O(1/w)$ by the minor test.
The absolute lower product absorbs the earlier $o(V)$ errors. This proves (1)
without an assumed upper bound on the singular series.

## Premises and corrections

There is no consumed native ledger row, pending promotion, or internal batch
dependency. The frozen Depends on section is empty of wiki premises, and I find
no implicit reliance on one. The order of deduction is the two external results
below, the separate six-form argument, the prime count on a plane, the core
theorem, and the multiplier count. In the original route Li instead invokes
Bienvenu directly. I verified Bienvenu's statement, Lemma 1.2 in the required
case and the specialization, inspected the printed proof only in part and found
the limitations above. The additional argument proves the needed case without
relying on that proof. It does not prove Proposition 2.1 in all dimensions.
Elementary background used throughout includes unique factorization, Fourier
inversion for smooth compact support, the zeta pole, finite-dimensional
separation, compactness, Stone–Weierstrass and the exponential and commutator
calculus of simply connected nilpotent Lie groups.

### The two literature interfaces

**GI(4).** `inverse.pdf`, Green–Tao–Ziegler, Ann. of Math. 176 (2012),
1231–1372, DOI 10.4007/annals.2012.176.2.11. I checked (1.1) and the interval
convention on p. 1232, the definition of nilmanifold and Conjecture 1.2 on p.
1233, and Theorem 1.3 on p. 1235 asserting it for $s\ge3$. For $0<\delta\le1$,
all integers $N\ge1$, a complex function of modulus at most one on $[N]$ of
$U^5[N]$ norm at least $\delta$ correlates in absolute normalized mean by $\ge
c(4,\delta)>0$ with $F(g^nx)$ on one of a fixed finite family of
step-at-most-four nilmanifolds. The Lie groups are connected, simply connected,
with discrete cocompact lattice. The smooth metrics are fixed, $|F|\le1$, and
the Lipschitz constant is $\le C(4,\delta)$. Conjugating $F$ has no cost.
Extension by zero to a cyclic order at least $32N$ followed by division by the
indicator norm gives the internal cube average to power $1/32$, since all
square relations lift, including degenerate cubes. This matches lines 50–61 and
exactly the bounded invocation in (5).

**Möbius orthogonality.** `mobius.pdf`, Green–Tao, Ann. of Math. 175 (2012),
541–566, DOI 10.4007/annals.2012.175.2.3. Theorem 1.1 pp. 542–543, footnotes
1–3 and the first remark require dimension $m\ge1$, degree $d\ge1$, a
$Q$-rational Mal'cev basis for $Q\ge2$, a polynomial sequence for the
filtration, and real $F$ into $[-1,1]$. For all $J>0$, $U\ge2$ integral, the
absolute normalized Möbius sum is at most
$$
 O_{m,d,J}\left(Q^{O_{m,d,J}(1)}(1+\|F\|_{\rm Lip})(\log U)^{-J}\right).
$$
The constant is ineffective. It is independent of the polynomial coefficients
and of the starting point. On the lower central filtration the orbit $g^nh$ has
first difference $g^k$ and higher differences trivial. The direct product and
circle are again allowed, with a circle also covering the point case. Splitting
real and imaginary parts and rescaling gives lines 62–68. Every space needed
once the correlation cutoff is fixed belongs to a finite list of fixed
products. Thus the limits in (2) require no quantitative inverse bound.

**Basis and metric check.** The companion `distribution.pdf`, Green–Tao, Ann.
of Math. 175 (2012), 465–540, DOI 10.4007/annals.2012.175.2.2, Definitions 1.1,
1.2(iii), 1.8, 2.1–2.4 (pp. 466–467, 470, 478–479) gives the descending
filtration with $G_0=G_1=G$, the norm as supremum plus Lipschitz constant, and
rationality as bounded rational heights of the structure constants. I used the
companion's descending inclusions for the typographically reversed symbols in
the Möbius footnote. See the remarks on p. 478 and A.4, A.9, A.15 on pp. 528,
533, 536–537. A.9 alone presupposes a rational weak basis. Here is also a
direct qualitative check. The compact lower central reductions above imply that
the image of $\Gamma\cap G_j$ modulo $G_{j+1}$ is discrete. Otherwise bring
lifts of a convergent sequence into a compact set using compact representatives
in $G_{j+1}$, contradicting discreteness. These full lattices admit integral
bases. Lifting their bases in increasing level and taking logarithms gives
triangular Mal'cev coordinates by successive reduction, with integer
coordinates exactly on $\Gamma$. The coordinate polynomials of commutators of
$\exp(nX_i),\exp(mX_j)$ are integer-valued on integer pairs and hence rational
by finite differences. Their $nm$ coefficients give the Lie bracket constants
up to the commutator convention. Thus a fixed finite $Q$ exists. A
right-invariant Riemannian distance on the group is bounded by a fixed multiple
of the coordinate edge length in Definition 2.2, locally by smoothness and
globally by traversing the one-parameter factors. Sum over chains and descend
to the quotient. Smooth distances on the compact quotient are comparable, so a
fixed smooth Lipschitz bound suffices for the Mal'cev metric. This direction
needs no claim that the metrics coincide.

### Adversarial inspection of the literature boundary

The two main theorem **statements are checked against the primary sources**. I
rely on the literature for them, with the supplied corrections. I partially
verified proof passages, not the complete inverse theorem, factorization
theory, or all prerequisites of the Möbius theorem. The following distinctions
matter when treating those results as external premises.

* I read the supplied six-page 2024 `inverse-erratum.pdf` in full against
  selected original passages on pp. 1241–1246, 1251, 1253, 1260–1262,
  1264–1265, 1268, 1270, 1274–1277, 1309–1310, 1337–1344, 1352–1355 and 1359.
  Section 2 tightens filtrations, in particular $G_0=G_1$ for degree. Section 3
  **does not reinstate Proposition 8.3**. Equation (8.4) dropped conjugation of
  $g_1(n)$ by the lattice representative of $g_0(n)$. Instead (corrected)
  Proposition 3.1 handles a translated tensor with its conjugate. The lower
  multidegrees split into the two downsets bounded by $(0,s-1)$ and $(1,s-2)$.
  E.8(iv), E.4 and E.5 then give a factor depending on $k,n$ and a lower-degree
  factor in $n$ for fixed $h,k$. The first Cauchy–Schwarz introduces $h,h+k$.
  Moving the degree $s-1$ factor to $n+h$ costs a derivative of degree $\le
  s-2$. The next Cauchy–Schwarz eliminates that factor and $f$ and produces the
  quadruple $(h,h'+k,h+k,h')$, in the order of Proposition 7.3. The abbreviated
  scalar language on erratum p. 4 should allow components of vector
  nilcharacters as in E.5. For a unit vector $\psi$ the exact replacement is
$$
 \psi_i(n)=\sum_j\big[\psi_i(n)\overline{\psi_j(n+h)}\big]\psi_j(n+h).
$$
  The bracket is lower degree by E.8(iv). Also keep $1_{[N]}(m-h)$ on changing
  variables to $m=n+h$. It can be approximated on the enlarged interval in mean
  to any fixed accuracy by smoothing the two endpoints on a circle of period,
  say, $20N$. It is degree one, allowed since $s\ge3$. Keeping both
  restrictions after squaring restricts the final $n$ to $[N]$ and the shifted
  argument to $[N]$ as needed. Section 4 corrects the kernel on p. 1309 to a
  normal subgroup with annihilation on the top intersection, adjusts the
  filtration and restores the $d!$ tensor powers on p. 1359. These are internal
  corrections, with no altered statement of GI(4).

* **Additional step-count check.** On pp. 1340–1341 the full group of
  polynomial maps semidirect the shift can have step $s+1$ even with $G_0=G_1$.
  For the circle with $G_i=\mathbb R$ through $s$, commuting $t^s$ with the
  shift $s$ times gives a nonzero constant. Tautness alone does not prove the
  printed step bound. Here is my independent remedy for the lifting interface
  in C.2. For a rational degree filtration with $G_0=G_1=G$ (restrict the
  ambient group to $G_0$ if necessary), let $\mathfrak g_i=\log G_i$ and put
$$
 H_j=\left\{t\mapsto\exp\left(\sum_{i=0}^{s-j}t^i X_i\right): X_i\in\mathfrak g_{i+j}\right\}.
$$
  Taylor expansion B.9 and Baker–Campbell–Hausdorff put a polynomial $g$ in
  $H_0$. That formula gives $[H_i,H_j]\subset H_{i+j}$ and $(T^a h)h^{-1}\in
  H_{j+1}$ for $h\in H_j$, where $T^a h(t)=h(t+a)$ and $H_{s+1}=1$. Indeed
  shifting and subtracting lowers the ordinary degree by one, and every
  remaining bracket contains a difference. Use **$H_1\rtimes_T\mathbb R$**. Its
  commutators of length $j\ge2$ lie in $H_j$, so its step is at most $s$. It is
  connected and simply connected in these exponential coordinates. The maps in
  $H_1$ taking integral arguments into $\Gamma$ form a lattice stable under
  integer shifts. To see discreteness evaluate at $0,\ldots,s-1$. For
  cocompactness reduce these evaluations in order by right multiplication by
  $t\mapsto\gamma^{\binom ti}$ at step $i$, with $\gamma\in\Gamma\cap G_{i+1}$.
  Earlier evaluations are untouched and the $i$th modulo $G_{i+1}$ is bounded
  by interpolation of the earlier logarithms since the higher coefficients
  vanish there. Compact representatives in $G_{i+1}$ finish that step. This
  lattice semidirect $\mathbb Z$ is cocompact by first reducing time to $[0,1]$
  and reducing the map after undoing that bounded real shift.

  Set $b(t)=g(t)^{-1}g(t+1)\in H_1$ and let $c$ be the constant map $g(0)$.
  Translate the point represented by $(c,0)$ by powers of
  $(c,0)(b,1)(c,0)^{-1}$. At integer time $n$ the time coordinate reduces to
  zero and the map is $c\,g(t)^{-1}g(t+n)$ by telescoping. Evaluation at zero
  modulo $\Gamma$ gives $g(n)\Gamma$. This evaluation is smooth on the compact
  zero-time fibre, hence Lipschitz, and the composed bounded function extends
  with fixed Lipschitz bound by extending real and imaginary parts and
  projecting to the closed unit disk. The space depends only on the filtered
  nilmanifold. Thus the step-count error does not require a step-five inverse
  input, which would have been inadequate for the missing-vertex argument.

* I read all of `distribution-erratum.pdf`, Ann. of Math. 179 (2014),
  1175–1183, DOI 10.4007/annals.2014.179.3.8. Compare the companion pp. 476,
  480, 519–521, and inverse D.2 on p. 1343. Permuting coordinates in the old
  proof of 8.6 can change the horizontal character. The erratum proves the
  equal-side version. Averaging over directions in $[L]^t$, fixing a common
  small horizontal character on a positive fraction, recovering coefficients at
  the origin by recurrence and isolating monomials by spanning evaluation
  vectors avoids that permutation. In pp. 1181–1182 the size after pigeonholing
  is $\gg\delta^{O(1)}L^t$ and the density for Lemma 3.2 is $|Q'|/L^t$, as
  follows from the preceding count. The printed $L^d$ and denominator $N^t$
  cannot be used literally. The constant term in (3.1) is irrelevant to the
  positive-degree smoothness bound. In the proof of Proposition 2.3 the
  preliminary appeal on p. 1178 is to 2.2. The recurrence argument needs large
  side relative to inverse density, provided in §3 (for small $N$ the desired
  smoothness bound is trivial). In fact a blanket one-hit recurrence bound with
  arbitrary tiny tolerance fails for an arbitrary interval containing one
  irrational value, as in the small-$N$ wording of companion Lemma 3.2 p. 484.
  No such regime is needed here. The inverse theorem uses $[N]^k$ in D.2. The
  Möbius proof uses **one-variable** Theorems 1.19 and 2.9 even on product
  nilmanifolds. No unequal-side distribution theorem enters. I also compared §4
  with companion pp. 484, 495, 506–507, 512–513. At Lemma 7.8 the necessary
  inclusion is $[G,G]\subseteq\ker\widetilde\eta_2$, reversed in the erratum's
  sentence. It follows from the vanishing of $\eta_2$ on commutators on p. 512
  and continuity of its real lift on the connected commutator group.

* I read Möbius pp. 541–554, with particular attention to §§2–3, and checked
  the cited companion interfaces including pp. 480–484, 488–490, 519 and
  537–538. I would not use every intermediate sentence literally. In the claim
  on p. 547 metric comparison A.17 alone does not identify lattices under
  rational conjugation. The required polynomial-loss transfer follows from
  Theorem 2.9. If the conjugated orbit fails total $\xi$-equidistribution on a
  progression of length $\ge\xi N$, apply 2.9 there with tolerance a small
  power of $\xi/M$ to accommodate basis heights. A nonzero character of size
  $(M/\xi)^{O(1)}$ has smoothness of the same size. Pull back by conjugation,
  clearing polynomially bounded denominators of its rational matrix in the two
  bases to obtain an integral nonzero character. Undo $n\mapsto a+rn$ with
  $|a|=O(N)$ and $r\ll1/\xi$. In degree $i$ the contribution from degree $j\ge
  i$ after clearing $d!r^d$ is bounded by $(M/\xi)^{O(1)} N^{j-i}(\xi N)^{-j}$.
  Hence the resulting phase varies little on an initial segment of length $\gg
  N(\xi/M)^{O(1)}$. Its exponential is a mean-zero test of Lipschitz norm
  $(M/\xi)^{O(1)}$. This contradicts total $M^{-B}$-equidistribution for
  $\xi=M^{-cB}$ with $c$ sufficiently small and $B$ large.

  In applying Proposition 3.1 p. 548 to an initial interval on p. 549 one needs
  a dyadic piece, since the displayed hypothesis is on $(N,2N]$. Discard the
  initial $O(\epsilon N)$ points with a sufficiently small absolute constant,
  then one of the remaining dyadic pieces of scale $\gg\epsilon N$ has
  correlation $\gg\epsilon$. This costs only allowed powers. In (3.12) subtract
  the constant phase at zero and center the circle test there. More
  importantly, subtraction on p. 553 gives $k^j-k_0^j$, not $(k-k_0)^j$. With
  $k'$ fixed, apply companion Lemma 4.5 on $[2K]$ to $q\beta_j k^j$ in the
  interval centered at $-q\beta'_j(k')^j$, of length
  $O(\delta^{-O(c_1)}(K/N)^j)$ and density $\gg\delta^{O(c_1)}$. Type II has
  $K\gg N^{1/3}$, $K/N\ll N^{-1/3}$ and (3.4), so the large-length and
  small-tolerance conditions hold. The top binomial coefficient $j!q\beta_j$
  then has a bounded-by-$\delta^{-O(c_1)}$ multiple within
  $\delta^{-O(c_1)}N^{-j}$ of an integer. Taking the product of the finitely
  many multipliers gives (3.11) directly. In the analogous small-$K$ Type I
  case $K\le\delta^{-O(c_1)}$ one actual positive $k$ in (3.10) suffices by
  absorbing $k^j$ into the multiplier. These checks address specific proof
  vulnerabilities. They are not a recursive proof of all external results.

The literature identities agree with Bienvenu [6], [7] p. 100 and Li [4], [5]
p. 25. The general prime-equation literature and auxiliary references in the
introductions supply no additional local premise for the supplementary route.

## Composition and consequences

**From the estimate to cores.** For fixed $\tau>0$ and retained
$q,Z\le\log^\tau T$, choose $N=\lceil C_1T\rceil$ as in (7.3). Then
$T/\Delta\to\infty$, the area is $\gg T^2/q^2$ and the size numerator is
$O(Z^2q^2)=O_\tau(\log^{4\tau}N)$ including constants. The real minimum $\gg
ZT$ exceeds $N^{9/10}$ eventually. The parameter tuple
$(2,6,2\tau+3,4\tau+2,L_0(\tau))$ in (7.7) works uniformly using the volume
slack. With relative error at most $1/2$, (6.9) gives (7.8). Each logarithm is
$O_\tau(\log T)$ by the upper bound $O(Z^2T)$. The fifteen collisions are
genuine lines, each with $O(T)$ points by unit separation in the bounding
square. Their relative cost $O_\tau(q^2\log^6 T/T)$ tends uniformly to zero.
This proves the lower bound in Proposition 7.2 in the specified region.

Two distinct matrices differ by a nonzero skew matrix of rank two, so their
graph intersection is a line through zero. The level-one slice meets it at most
once. The original coordinates determine $(U,V)$ and conversely $x_6$ is fixed.
Thus for multiplicity $m\ge1$ the excess $m-1\le\binom m2$ is chargeable to
pairs of distinct planes even in a many-way intersection. In (7.9), (8.8) the
sums of excesses are over points present, excluding multiplicity zero.

With $T^2=Y/(C_hZ^3)$ the absolute perimeter interval follows with
$c_0=c_h/C_h$. Uniformly $\log T=\frac12\log Y+O_\kappa(\log\log Y)$ and
$T/q^2\gg_\kappa\sqrt Y/\log^{7\kappa/2}Y$, so $\tau=\kappa+1$ works, including
$q$ near $2Q$. At least a constant times $Q$ denominators supply $\gg q^3Z^4$
planes each. The incidences are $\gg_\kappa T^2Q^2Z^4/\log^6T$. The upper bound
$O_W(Q^4Z^4)$ for the number of planes implies a relative excess at most
$$
 O_\kappa(Q^6Z^7\log^6 T/Y)=O_\kappa((\log Y)^{13\kappa+6}/Y)=o(1).
$$
Dividing the remaining lower bound by eight suffices since
$u/15,v/31,(u+v)/508$ determine the three unordered prime pairs uniquely.
Coprimality holds since $15,31$ are coprime and all six primes are distinct and
above 127. This gives (8.11).

For (8.12)–(8.13), eliminating $p_1p_2$ gives $32-24\cdot31/15=-88/5$ and
$24\cdot508/15-896=-416/5$. The remaining linear and constant terms are exactly
$24(p_1+p_2+1)+32(p_3+p_4+1)-896(p_5+p_6+1)$. Their absolute size $O(Z^2T)$ is
negligible beside the negative term of order $Z^3T^2$, because $ZT\to\infty$
uniformly. Choose the threshold with strict slack in the discrepancy
inequality, which is possible by Lemma 8.1 even though (8.14) displays a weak
inequality. This establishes the failure at scale one and the §2 identity at
3600. A coprime multiplier of the core relative to $uv(u+v)$ could only
multiply the nonzero discrepancy by its divisor sum. The construction makes no
minimality or uniqueness claim about 3600.

**From cores to the limit.** The prime support in §9 has exactly eleven
members, the five fixed primes and the six variable primes. Hence even
$2^{-11}$ is a uniform lower bound for $\varphi(P)/P$, and the absolute
inclusion-exclusion error is at most $2^{11}$. For instance $X_0=2^{23}$
suffices for a lower count $2^{-12}X$ for each $X\ge X_0$. Coprimality with $P$
allows cancellation of the common factor $\sigma(g)$, with no assumption of
squarefree $g$. The resulting gcd is exactly $3600g$, recovering both the
multiplier and then the ordered core. For fixed $\chi>1/c_0$ the closed shells
are disjoint and the number of integers $j$ with $\sqrt x\le\chi^j\le
x/(3600X_0)$ is $\log x/(2\log\chi)+O(1)$. The floored choices in §9 eventually
exceed both fixed lower thresholds uniformly and have size $\asymp_\kappa(\log
Y_j)^\kappa$. Each shell supplies $\gg_\kappa Y_j(\log Y_j)^{3\kappa-6}$ cores,
each with $\gg x/Y_j$ admissible multipliers. The logarithms are comparable
even when $3\kappa-6$ is negative. This proves (9.3) for every sufficiently
large real $x$. A single $\kappa>(R+5)/3$ makes the normalized lower bound
diverge.

**Scope of the resolution.** For $m=2^vm_0$ with $m_0$ odd,
$\sigma(2m)-2\sigma(m)=\sigma(m_0)>0$. Swapping therefore gives the exact
factor two. The supplied Guy crop (3rd edition, B15 p. 105, last paragraph)
explicitly includes nonprimitive pairs and uses $q+r<x$. The strict count
dominates the weak count at $x/2$, so has the same divergence conclusion. This
answers the linear-versus-higher question for both Statements. It gives a lower
bound, leaving the exact order, a full asymptotic, the separate density of
represented sums and primitive-only questions undetermined.

## Checklist

1. **Quantifiers and scope — survived.** Every allowed height and all
   sufficiently large $x$ are covered. Positive-density parameter subsets
   suffice by construction. There is no almost-all upgrade, growing $\kappa$,
   or discarded exceptional sequence of $x$.
2. **Circularity and termination — survived.** The supplemental estimate uses
   no prime-pattern asymptotic. The bounded model is obtained before inverse
   detection. The number of Cauchy–Schwarz steps is fixed and group collection
   terminates by finite subset order. No induction assumes the target.
3. **Model and convention changes — survived.** I checked the affine slice,
   integral image, exceptional fibres, prime support, cube conventions,
   restricted intervals and transfer from averages back to the actual convex
   set. No classification by syntactic similarity is used. The cited hypotheses
   entail the applications with the restrictions above.
4. **Finite and statistical overreach — survived.** The counts are
   deterministic. Congruence densities use complete periods, and Markov and the
   collision bounds require no independence of samples. No finite check is
   extrapolated and no exceptional primes are dropped.
5. **Uniformity — survived for the consumed ranges.** Fixed logarithmic
   exponents, the sieve thresholds, the separate choices of majorant, the
   finite Lipschitz nets, the large translated offsets and the relative
   normalization are accounted for above. No bounded upper product or
   quantitative decay rate for GI(4) is needed.
6. **Extremal conclusions — survived.** The exact ordered and unordered ratio
   and the lower bound in the stated normalization were checked directly. There
   is no asserted optimal exponent, minimum multiplier or matching upper bound
   to verify.
7. **Consequences and composition — survived with the supplied separate
   proof.** The actual factor inventory, incidence losses, coefficient and
   volume bounds and both multiplier steps were checked separately. No omitted
   native premise is needed. The inaccurate unrestricted auxiliary claims in
   the outside literature are not links in this derivation.
8. **Computation — inapplicable as a computational warrant.** Exact algebra,
   counting and inequalities are given above. There is no numerical enclosure,
   cap, sampled experiment, harness leg or exit-code claim.
9. **Reproduction — inapplicable to executable checks.** There is no generator,
   cached gate, build, or claimed numerical rerun. The independent arguments
   and counterexamples are recorded here.
10. **Source and verdict fidelity — qualified as above.** The paper states the
    extracted conclusions. The two-dimensional six-form case matches the cited
    theorem. The dimensional overstatement and proof-level issues do not extend
    the result. No quotation of an earlier verifier or external certification
    is relied on. The mathematical verdict below is written in full.

## Verdict and limits

**refutation-failed** for the frozen Problem 1061 claim, including the
quantitative core theorem, the shell bound, the unordered convention and the
consequences stated above, on the combined mathematical record. The
supplementary six-form estimate also survived as an implication from the two
specified literature theorems. The source checks support using those theorems
as external premises. The original Li argument specializes the correct printed
statement of Bienvenu. I would not certify the printed proof of that outside
premise on this inspection. The separate derivation supplies the consumed
estimate despite the indicated gaps, and I do not attribute it to Li. This
review supplies neither full independent proof coverage of the deep inputs nor
a verification of the cited theorem in unrelated dimensions. It makes no
grading or tier decision.
