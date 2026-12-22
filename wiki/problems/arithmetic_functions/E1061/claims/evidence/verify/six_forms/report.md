---
name: problems/arithmetic_functions/E1061/claims/evidence/verify/six_forms/report
title: "Focused review of the uniform six-form estimate"
desc: |
  Independent review of the six-form estimate from two external theorems
  and of its use on one retained plane.
created: 2026-12-22T04:46:47Z
updated: 2026-12-22T04:46:47Z
---

# Focused review of the uniform six-form estimate

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer, GPT-6. Examination began
2026-12-22 04:19:28 UTC. I received the proof as a refutation target in
a fresh context, with no role in its construction or in grading. I had
no exposure to earlier verdicts, author discussions, private plans or
other reviews. I used only the supplied extraction. There was no outside
search or consultation. The subject was read as supplied and left
unchanged. This review is mathematical. All checks are below.

**Subject.** The record index identifies the supplied snapshot. The target is
`six_forms.md`, lines 1–526, as examined on that date (file timestamp 04:07:09
UTC). I checked (1), its independent proof including (2)–(5), its relation to
the stated outside theorem and the transfer to a single retained plane through
the final scale check. `subject.md` dates the main extraction to 03:43:50 UTC
and `literature.md` dates the literature supplement to 04:07:06 UTC, both on
2026-12-22. The plane source is Li, *A resolution of Erdős Problem 1061 on the
sum-of-divisors function*, 24 June 2026, version 1, especially §§3–4,
Definition 5.4, §§6–7, (8.2) and Appendix A.1–A.3. The supplied text is
[Li v1](https://arxiv.org/pdf/2606.25849v1).

**Read set.** The allowed set was `subject.md`, `verification.md`,
`six_forms.md`, the premise files, the literature supplement, and for
application context only, `proof.pdf` pp. 1 and 3–25. I read the three
top-level texts and `literature.md`, compared the second copy of
`verification.md` to the identical top-level contract, and consulted these PDF
pages. Numbers here are PDF pages.

| File | Pages read for the review |
| --- | --- |
| `proof.pdf` | 3–19, 23–25 |
| `bienvenu.pdf` | 1–6, 16, 22 |
| `inverse.pdf` | 1–5, 113 |
| `inverse-erratum.pdf` | 1–6 |
| `mobius.pdf` | 1–4 |
| `distribution.pdf` | 2–3, 6, 12, 14–15, 61–64, 69, 72 |
| `distribution-erratum.pdf` | 1–3, 8–9 |

The file inventory also counted lines in `guy-b15.png` and the supplementary
file inventory. I did not inspect their contents. I did not open PDF p. 2 of
Li, any other file or any external link. The mathematical excerpt in
`subject.md` was part of the supplied text. No computational claim, program,
finite search or cached result enters this assessment.

## Restatement

For each fixed $A,B,L,c>0$ and each $\epsilon>0$, one threshold in $N$
must work for every six-tuple of integer affine maps
$\psi_i(n)=\ell_i n+b_i$ on $\mathbb Z^2$ with all fifteen row
determinants nonzero,
$\sum_i(\|\ell_i\|_1+|b_i|/N)\le L(\log N)^B$, and every convex
$K\subset[-N,N]^2$ of area $V\ge cN^2(\log N)^{-A}$ on which every
map is at least $N^{9/10}$. Require, for each prime $p$, at least one
residue pair on which all six values are units. Let $\beta_p$ be the
fraction of such pairs divided by $(1-1/p)^6$. The product converges
to a positive number for each system. With $\Lambda'$ equal to $\log p$
at a prime $p$ and zero otherwise, the absolute difference between
$$
\frac{\sum_{n\in K\cap\mathbb Z^2}\prod_i\Lambda'(\psi_i(n))}
     {V\prod_p\beta_p}
\quad\text{and}\quad 1
$$
must be at most $\epsilon$. The systems, exceptional primes and bodies
can vary at every scale. The independent derivation is conditional on
the two specified literature inputs below.

For the application fix $\tau>0$. For all sufficiently large $T$,
uniformly for any one retained plane with $q,Z\le(\log T)^\tau$,
the number of its integral points over $\mathcal R_T$ with six
pairwise distinct prime coordinates is $\gg_\tau T^2/(q^2\log^6 T)$.
Here and below I assume the retained parameter restrictions themselves,
listed in the transfer check. I also check that the scale (8.2) fits
this assertion with $\tau=\kappa+1$ for fixed $\kappa>0$ in the stated
ranges.

## Premises and source boundaries

I used the following printed statements and checked the interfaces
against the papers themselves. Page numbers from here on are printed
pages unless marked otherwise. I take the two deep theorems as external
premises. I did not independently verify the proofs of either theorem or
of their errata.

* **Inverse theorem, claims checked.** Green, Tao and Ziegler, *An inverse
  theorem for the Gowers $U^{s+1}[N]$-norm*, Ann. of Math. 176 (2012),
  (1.1) and interval definition p. 1232, Conjecture 1.2 p. 1233,
  Theorem 1.3 p. 1235. The theorem gives that conjecture for all integers
  $s\ge3$. At $s=4$, for every $0<\delta\le1$, any 1-bounded complex
  function on $[J]$, $J\ge1$, of interval $U^5$ norm at least $\delta$
  has normalized correlation in modulus at least $c(4,\delta)>0$
  with $\overline{F(u^n x)}$. The spaces lie in a finite family of
  compact $G/\Gamma$ with connected simply connected nilpotent Lie
  group of step at most four, discrete cocompact lattice and fixed
  smooth Riemannian metrics. $|F|\le1$ and its Lipschitz constant is
  at most $C(4,\delta)$. Conjugating $F$ is harmless. The source
  divides the zero-extended group norm by the norm of the indicator
  in a cyclic group of order at least $32J$. I check the cube-count
  normalization below. The supplied six-page inverse erratum (2024)
  imposes filtration conditions, replaces the use of the incorrect
  Proposition 8.3 via its Proposition 3.1 and a revised deduction of
  Proposition 7.3, and corrects further internal steps. It retains
  the quoted conclusion. I do not use the disputed Proposition 8.3.
* **Möbius orthogonality, claims checked.** Green and Tao, *The Möbius
  function is strongly orthogonal to nilsequences*, Ann. of Math. 175
  (2012), Theorem 1.1 and first remark pp. 542–543. For a nilmanifold of
  dimension $m\ge1$ with a degree $d\ge1$ filtration, a $Q$-rational
  Mal'cev basis ($Q\ge2$), a polynomial orbit $g(n)$ for that filtration
  and a real $[-1,1]$-valued Lipschitz function in its basis metric,
  the bound on $|\mathbb E_{n\le X}\mu(n)F(g(n)\Gamma)|$ is
  $\ll_{m,d,J} Q^{O_{m,d,J}(1)}(1+\|F\|_{\rm Lip})(\log X)^{-J}$
  for every $J>0$, integer $X\ge2$, ineffectively. The bound is uniform
  in the orbit. For $g(n)=u^n h$, the first left difference is $u^k$
  for increment $k$, the next the identity. This uses the lower central
  filtration with $G_0=G_1=G$ and degree the step. Real and imaginary
  parts give the complex estimate. One can add a circle with constant
  function for a point space. All products used have a fixed bounded
  number of factors from finite lists.
* **Metric and rationality, definitions and relevant claims checked.**
  Green and Tao, *The quantitative behaviour of polynomial orbits on
  nilmanifolds*, Ann. of Math. 175 (2012), Definitions 1.1, 1.2(iii),
  1.8 and 2.1–2.4, pp. 466–467, 470, 478–479, and Appendix A,
  pp. 525–528, 533, 536. I use the existence of an adapted Mal'cev
  basis for the lower central filtration as stated after Definition
  2.1, the exponential diffeomorphism and the polynomial coordinate
  facts of Lemmas A.2(i) and A.3. In such a basis the successive
  central layers give the nesting property. The coordinates of
  $[\exp(tX_i),\exp(vX_j)]$ are polynomials integral on integer pairs
  by the lattice definition. Interpolation makes their coefficients
  rational. Their $tv$ coefficients are the structure constants by
  the leading Lie bracket and the identity differential of the
  coordinate change. Thus a fixed finite $Q$ works. This argument
  avoids assuming that Proposition A.9 alone constructs a basis
  without its weak-basis hypothesis.

  For the metric, writing $\psi$ for basis coordinates, an increment
  $a$ moves any point of the compact quotient by at most
  $C|\psi(a)|_\infty$ in the fixed smooth metric, by smoothness near
  the identity and bounded diameter elsewhere. Apply this both ways
  to each link in a chain of lifts, then take the infima in Definition
  2.2. The smooth distance is bounded by $C d_{\mathcal X}$. This
  gives the needed direction for the Lipschitz norm, uniformly over
  the finite list. In particular a large starting translation need
  never be composed into the observable. The 2014 distribution
  erratum, Ann. of Math. 179, pp. 1175–1177, 1182–1183, identifies
  the multiparameter error, gives the equal-side version and leaves
  the one-variable Theorem 1.19 used in the Möbius paper unaffected.
  Theorem D.2 on p. 1343 of the inverse paper uses $[N]^k$. No
  unequal-side equidistribution result is required here.

* **Comparison only, claims checked.** Bienvenu, *A higher-dimensional
  Siegel–Walfisz theorem*, Acta Arith. 179 (2017), pp. 79–81, 83–84.
  The size in Definition 1.1 uses absolute values also on the
  constants divided by $N$. At $d=2,t=6$ the row condition implies
  finite complexity. Together with positive local densities this
  gives admissibility. Proposition 2.1 states the prime-supported sum
  as $\beta_\infty\prod_p\beta_p(1+o_{d,t,A,B,L}(1))$ for size
  $\le L$, convex body in $[-N,N]^d$ of volume $\gg N^d\log^{-A}N$
  and all values at least $N^{9/10}$. Here $\beta_\infty=V$ and
  $A+1$ absorbs $c$ once $c\log N\ge1$. The asymptotic convention
  p. 83 and dependence in the statement cover varying input systems.
  A violating sequence would satisfy those same fixed bounds. If
  a convex body is required closed, taking closure preserves the
  inequalities and changes the sum by $O(N\log^6 N)$ by the boundary
  estimate below. The definition uses $d,t\ge2$. I draw no conclusion
  for a parameter equal to one. The cited papers match the references
  on pp. 94, 100 and Li pp. 24–25. I do not use Bienvenu's proof or
  infer the large-shift estimate (2) from his (5.9), whose displayed
  residue range alone would not give it.

No native claim or pending ledger entry is a premise. No batch ordering
is required. The one-plane deductions below are checked directly.
Standard background used includes Fourier inversion for smooth compactly
supported functions, the zeta Euler product and simple pole at one,
finite-dimensional separation, polynomial approximation,
Stone–Weierstrass and elementary Lie group calculus. The review does
not claim a derivation of these general facts.

## Weakest steps and independent derivations

### 1. The majorants, especially products of dependent tests

For the divisor estimate at lines 94–154 the actual condition needed
is $y_i\equiv b_i\bmod D$ with $(b_i,D)=1$. I read $L_i$ as integral
on the integer lattice, as in every use. Integral slopes alone would
not suffice if arbitrary fractional constants were allowed inside $L_i$.
For instance $b=1$, $L(z)=z-1/D$ would give $y=Dz$. This potential
obstruction is absent in the proof. Each shift is either in the outside
integer $b_i$ or an integer multiple of $D$.

In dimension $k$ the grid boundary count follows by assigning a boundary
point to a supporting normal with specified largest absolute component
and sign. Solving the supporting inequalities of two points assigned to
the same class for their height difference bounds it by the sum of the
other coordinate differences in absolute value. Thus in one projected
grid column only $O_k(1)$ cells meet the class. This gives
$O_k((H/s)^{k-1})$ cells at mesh $s\le H$, also for half-open cuts by
taking closures. For one tuple of divisors the lcm is at most $R^{2m}$.
Each complete period cell has the exact residue density by the Chinese
remainder theorem. The error per tuple divided by $H^k$ is
$O_k(R^{2m}/H)$ before coefficients. There are at most $R^{2m}$ tuples
with coefficients $O_m((\log N)^m)$. Thus the stated condition on
$\gamma$ more than suffices even on a very thin cut, with additive
error in units of the full cube. A cyclic linear expression with bounded
coefficients has only boundedly many wrap choices since its oscillation
is $O(M)$. Each simultaneous choice cuts out a convex region and
preserves slopes and coprimality. No coprimality of $M$ and $D$ is used.

Here is my check of the normalization. Associate one slot with a single
$S$ and two slots with a square. After extracting one $\log R$ per
argument, the corresponding cutoff functions are $-u\chi(u)$ and
$\chi(u),\chi(u)$, with a further $1/c_\chi$ for the square.
With $z_j=(1+it_j)/\log R$, the absolute local series off $D$ is
$\le1+C_m p^{-1-1/\log R}$ because any nonempty selection forces at
least one zero. Its product is at most a fixed power of $\log R$ by
comparison with $\zeta(1+1/\log R)$. Thus insertion of the Fourier
integrals and extension by zero of the cutoffs permit absolute
interchange. Rapid decay pays all extracted log powers for
$\max|t_j|>\sqrt{\log R}$.

Off $D$ the signed local factor is
$$
1-\sum_j p^{-1-z_j}
+\sum_{\{j,k\}\ {\rm same\ square}}p^{-1-z_j-z_k}+O_m(p^{-2}).
$$
The error includes every choice involving two distinct arguments,
even if imposing more zeros costs no additional powers of $p$. This
is the point where pairwise independence suffices. Expanding the product
of the inverse zeta factors for slots and positive zeta factors for
squares gives the same first-order terms. At $p>w$ the comparison
factors are bounded away from zero and their accumulated relative error
is $O_m(1/w)$. At $p\mid D$ the true factor is one. Removing the
corresponding zeta factors costs
$\rho_D^{-m}(1+o(1))$, since at zero the local product is
$(1-1/p)^m$ and the summed log variation is
$O_m(\log D/\sqrt{\log R})=o(1)$. This cancels exactly the
$\rho_D$ normalizations, even for moduli with high powers.

On the retained frequency range the zeta pole leaves $1+it_j$ per
single and $(1+it_j)(1+it_k)/(2+it_j+it_k)$ per square before
$1/c_\chi$. The denominator has real part two. Rapid decay controls
the integrated absolute errors. Differentiation at zero gives
$-(-u\chi(u))'|_{u=0}=1$. Integrating
$e^{-(2+it_j+it_k)v}$ for $v\ge0$ in the reciprocal denominator
turns the other integral into $\int_0^\infty\chi'(v)^2\,dv=c_\chi>0$.
Thus each mean is the volume fraction plus $o(1)$. Expanding $\nu$
preserves this.

Now work on $\mathbb Z/M$ as in (2), with $r=5$. The full cube rows
$(1,\omega)$ have a unit two-column minor for every distinct pair.
The fixed-$x$ punctured rows $\omega\ne0$ are independent in pairs
too, since binary nonzero vectors with proportional rows have the
same support and are identical. These two cases give (3) by expansion
and the uniform boundedness of $T_f$ by domination. Indeed at a prime
above $R$ the square weight equals $(\log R)/c_\chi$, and the added
constant in $\nu$ controls the $-1$. Thus $|f|\le C_0\nu_0$ for
fixed $\gamma$, and the positive full cube also bounds
$\|f\|_{U^5}=O(1)$.

The highest risk in (4) is a dependence on the degree of the approximating
polynomial. For $m$ tests replace their increments by $h+k^{(j)}$.
They are jointly independent uniform conditional on $h$. At fixed
$k$ the mixed cube bound gives $\|b\|_{U^5}$ times 31 norms of
products at translated vertices. The bound follows by the substitution
$x=\sum u_i^0$, $h_i=u_i^1-u_i^0$, which has constant fibre size,
and reflecting one coordinate at a time by Cauchy–Schwarz. Conjugations
can be absorbed in individual vertex functions. Apply Hölder to the 31
norms and an extra factor 1, all with exponent 32. For a given nonzero
$\omega$, the possible unbounded entries in that moment have rows
$$
 (1,\alpha,0,\ldots,\omega\text{ in block }j,\ldots,0).
$$
Different $\alpha$ differ in a binary coordinate and different blocks
differ wherever $\omega$ is one. There are at most $32m$ such rows,
all with leading entry one. In particular coincident shifts on a
diagonal set of $k$ have not been discarded. The divisor estimate
bounds the full moment with a smaller fixed $\gamma_m$. These entries
are copies of the actual $f$, so changing the dominating weight here
leaves $C_0,\nu_0$ and the test range unchanged. This gives (4) for
every fixed $m$, also after expanding real and imaginary parts.

For completeness, failed simultaneous approximation would give a finite
obstruction by compactness of $[-C_0,C_0]^M$. Separating the vector of
pairings from the compact convex image enlarged by a closed
$\epsilon$ cube and normalizing the separating functional in $\ell^1$
gives a signed sum $P$ with coefficient mass one and
$\mathbb E fP>C_0\mathbb E|P|+\epsilon$. On its fixed range approximate
absolute value to less than $\epsilon/(4C_0)$ by a fixed polynomial.
In each degree the expanded coefficient mass from $P$ is at most one.
By (4) and (3) the polynomial paired with $\nu_0-1$ gives $o(1)$,
including the constant term by the mean estimate. The approximation
error times $C_0$ is at most $(2+o(1))\epsilon/4$. This contradicts
$|f|\le C_0\nu_0$. The order of choices is fixed initial majorant,
fixed accuracy, polynomial, finitely many auxiliary powers, then
large $N$. Along any bad sequence take successive accuracies tending
to zero only after their thresholds. Since $f$ is real,
$\mathbb E gT_f=\|f\|_{U^5}^{32}+o(1)$, whereas the mixed bound is
$\|g\|_{U^5}\|f\|_{U^5}^{31}$. A fixed positive lower bound therefore
passes to the bounded $g$.

### 2. From a cyclic obstruction to an actual Möbius sum

A failure of (2) would give a fixed lower bound along a subsequence.
By the norm triangle inequality from the mixed bound, one of sixteen
consecutive intervals $I$ has $\|g1_I\|_{U^5(\mathbb Z/M)}\gg1$.
For vertices in $I$, every square relation has integer discrepancy
at most $2(|I|-1)<M$, hence zero. The differences of adjacent vertices
along each direction are then constant as integers. This bijects the
supported cyclic cubes with integer cubes in $I$, including repeated
vertices. If $C_I$ counts these cubes, the normalized interval norm
to power 32 of $g/C_0$ on $I$ is
$$
 \frac{M^6}{C_I C_0^{32}}\|g1_I\|_{U^5(\mathbb Z/M)}^{32}.
$$
It is bounded below since $C_I\le M^6$. In the inverse paper the same
integer cubes occur in both numerator and denominator of the norm
ratio with its larger ambient group. This avoids any requirement that
$M\ge32|I|$. Shifting the origin of $I$ changes the starting point,
and $|I|/M$ stays positive. The inverse theorem thus gives (5) with
a fixed lower bound and a finite family independent of $N$.

I checked the missing-vertex argument in the noncommutative case.
For the upper face indexed by $A\subseteq[5]$ put a constant from
$G_{|A|}$ on that face. A commutator with face $B$ is supported on
$A\cup B$ and belongs to the indicated subgroup, including the empty
face by normality. In increasing cardinality order every suffix subgroup
is normalized by earlier factors. Consequently arbitrary products collect
in that order. Evaluation at subset $A$ is the product of already
recovered proper-subset factors followed by its own factor. This gives
uniqueness. Linear orbit cubes are present by taking the constant lift
$u^n h$ and multiplying on the left by singleton faces $u^{h_i}$.

Compact reduction here is essential. If the projected lattice logarithms
did not span the abelianization, a nonzero real linear functional
annihilating them would give a surjection from the compact quotient
onto $\mathbb R$. Iterated lattice commutators project to the iterated
brackets of these spanning vectors in each $G_j/G_{j+1}$ by the
leading commutator term. They span because every bracket of length
$j$ modulo the next layer depends only on the abelianized entries.
Choose a basis among these projections. Right lattice multiplication
reduces this layer into a compact parallelepiped. Lift that set by an
exponential section and apply the same argument to the remaining
factor in $G_{j+1}$. This proves compact reduction at each level
(the adapted basis also gives it directly). Right multiplication by
a lattice face at $A$ leaves all earlier evaluations fixed and reduces
the factor at $A$. Hence the image of the whole subgroup in the product
quotient is compact.

For two lifts agreeing in the quotient except at the final vertex,
their pointwise first-inverse-times-second lies in the cube subgroup
and has lattice entries at all proper subsets. Recovery in order puts
each corresponding factor in the lattice. The last group is $G_5=1$.
Thus the remaining entry agrees too. Reflection to the opposite
corner preserves the subgroup by expanding a reflected face indicator
as a signed sum of ordinary face indicators on subsets, using powers
of one group element. Projection away from zero is therefore a
continuous injection of a compact space into a Hausdorff space,
with continuous inverse on its image.

Products of Lipschitz functions on the other coordinates separate
points there, contain constants and are closed under conjugation
after taking finite sums. Stone–Weierstrass gives uniform approximation,
and a finite uniform net for the equibounded Lipschitz family makes all
counts, coefficients and Lipschitz bounds fixed at a fixed accuracy.
Smooth the cutoff on $I$ while still pairing against bounded $g$.
In the first half use small positive increments of total size at most
$M/10$, in the second half small negative ones. All vertices are actual
integer representatives on this support. Smooth increment weights
of integral one have discrete means $1+o(1)$. Insert the vertex
approximation **on the support**, then regard its other-vertex sequences
as functions of their representatives on the whole cyclic group.
Only now replace the smooth cutoffs by finite Fourier sums. The added
off-support error is uniformly small because the other factors are
bounded and the number of terms is already fixed. The finite interval
choices permit fixed smooth cutoffs with arbitrarily small edge losses.

Every Fourier mode in $(n,h)$ factors over the nonzero vertices, since
$n=(n+h_1)+(n+h_2)-(n+h_1+h_2)$ and each $h_i=(n+h_i)-n$ in the
group. A character is a rotation on a circle with a fixed observable.
After scaling the finitely many products, a 1-bounded test therefore
pairs with $g$ by a fixed positive amount. The approximations for both
real and imaginary parts transfer that lower bound to $f$. All accuracy
choices here depend on the fixed lower bound, with no complexity
growing as the approximation of $f$ by $g$ improves.

The pairing of this test with $\rho_D S-1$ is $o(1)$ by (3) and the
mixed bound. Replacing $\Lambda'$ by $\Lambda$ costs
$O(\sqrt Y\log^2 Y/M)=o(1)$ for $Y=N\log^C N$, by injectivity of the
progression and counting higher powers. For fixed increments, each
representative $n+\omega\cdot h$ changes its wrap at most once as
$n$ runs over $[M]$. On each of the resulting boundedly many pieces
the other vertices give one product nilsequence in $n$, with the
shifts in the starting points.

In $\Lambda-S$, Möbius inversion leaves a weight
$-\mu(d)\log d(1-\chi(\log d/\log R))$ for $dl=Dn+a$, supported
on $d\ge R^\eta$ for some fixed $\eta>0$. Fix $l\le Y/R^\eta$.
There is no contribution unless $(l,D)=1$. On the interval cut out
by the piece and $R^\eta\le d\le Y/l$, the congruence indicator is
$$
 D^{-1}\sum_{j=0}^{D-1}e^{2\pi i j(d-a l^{-1})/D}.
$$
Its coefficient mass is one. For a factor $F(u^n x')$ the sequence
$F((u^{l/D})^d u^{-a/D}x')$ agrees at the required integers, with
$u^v=\exp(v\log u)$. The exponential is global and these powers lie
in one commuting one-parameter subgroup. Orthogonality holds over
all integer $d$ for the extended sequence times a circle character
with fixed Lipschitz bounds. It is immaterial how far $a$ is from
its least residue.

All prefix endpoints in subtraction and partial summation can be
taken $\ge R^\eta-1$, so their logarithms are comparable to $\log N$.
The smooth logarithmic factor has sup norm and total variation
$O(\log N)$ by differentiation. The resulting bound per $l$ is
$O_J((Y/l)\log^{1-J}N)$. Summing and dividing by $M$ costs
$O_J(\log^{2+2C-J}N)=o(1)$ for fixed $J>2+2C$. The bound is uniform
before averaging over the increments. This contradicts the lower
pairing and proves (2) with the stated quantifiers.

### 3. Returning from local averages to the six-form sum

Put $q_{ij}=\ell_i(-\ell_{j,2},\ell_{j,1})^t$. Its absolute value
is the absolute row determinant. Each is $O_L(\log^{2B}N)$ off the
diagonal. Primes in $(m,2m]$ divide $\binom{2m}m\le4^m$.
Dyadic summation gives $\sum_{p\le w}\log p=O(w)$, so the chosen
$D$ (small primorial times all fifteen absolute determinants) and
$D(1+\max\|v_j\|+\max|q_{ij}|)$ are bounded by fixed powers of
$\log N$. Take $E$ as at lines 365–367.

The trimmed strips have total area $O(NU)$ and contain $O(N(U+1))$
lattice points by slicing along a nonzero integer slope, where
$U=N/\log^{A+10}N$. The weighted loss relative to $V$ is
$O(\log^{-4}N)+o(1)$. The translations have size
$O(N/\log^{A+14}N)$ and change each value by the same order of
magnitude by the bound on $Dq_{ij}$. The symmetric difference lies
within the translation distance of the boundary. The grid count
above, with mesh one plus that distance, bounds the changed lattice
count by $O(N(1+DH\max\|v_j\|))$. Even with six log factors the
error is $o(V)$ uniformly per translation. On the translated region
the arguments stay between $U/2$ and $N\log^{O(1)}N$.
This proves transfer to the average over $h\in[H]^6$ with the base
point in $K_0$. Injectivity of the map from $h$ to translations is
unnecessary.

If a base value shares a prime with $D$, its translated value still
does and exceeds $D$, so the prime product is zero. Otherwise expand
the normalized weights into $1+f_i$. For a nonempty term put a present
factor last. All factors may be scaled as in the proof with the
fixed power chosen for 192 rows. At stage $j\le5$ let $B_j$ be the
copies of the eliminated factor and $V_j$ their majorant product.
Since both omit $h_j$,
$$
 |\mathbb E B_j P|^2\le
 (\mathbb E V_j)\mathbb E_{\ne j} V_j
               |\mathbb E_{h_j}P|^2 .
$$
Indeed take the absolute value after the inner averaging and apply
Cauchy–Schwarz with weight $V_j$. The next expression keeps $V_j$
once and duplicates every other factor in that coordinate. The
previously introduced weights are duplicated too. This accounts for
$2^5$ vertices of form 6 and $2^4$ vertices of each earlier weight.
Each first factor is $1+o(1)$ by the same row test as follows.

In $\mathbb E P_6 W^k$ for $k=0,1,2$, number the copies of the last
variable independently for the $k$ copies of $W$. A row uses one copy
of each variable except the one with its own index. Different indices
omit different variables. Copies for a common index choose different
coordinates somewhere, including the final variable between the two
copies of $W$. Since every used entry is a unit off $D$, support
differences prove pairwise independence there. The same reasoning
applies at each intermediate stage. Constant-one factors can simply
be left out. At most $32+2(5)(16)=192$ rows occur, so
$4\cdot200\gamma<1/2$ suffices. All three moments equal $1+o(1)$,
hence
$$
 (\mathbb E P_6|W-1|)^2
 \le \mathbb E P_6\ \mathbb E P_6(W-1)^2=o(1).
$$
This controls the error against the unbounded last cube. An
unweighted mean estimate for $W$ alone would have been insufficient.

Reflect both copies for each negative coefficient. Put
$s_j=|q_{6j}|$, $P=\prod_{j\le5}s_j$, $P_j=P/s_j$. Conditioning
separately on residues of each copy modulo $P_j$ leaves ranges of
length $H/P_j+O(1)$. Dropping their final incomplete blocks of length
less than $L'$ as in line 434 loses proportion $O(\log^{-35}N)$
over ten choices. Even $O(\log^{32}N)$ pointwise costs $o(1)$ here.
On full blocks write each reflected variable as
$m_j^b+P_j(c_j^b+u_j^b)$ with $1\le u_j^b\le L'$ and an integer
origin $c_j^b$ (possibly $-1$). The additive shift of the last form
at a vertex is
$$
 a_\omega=\psi_6(n)+D\sum_{q_{6j}<0}q_{6j}(H+1)
 +D\sum_{j\le5}s_j(m_j^{\omega_j}+P_j c_j^{\omega_j}).
$$
The remaining term is $DP\sum_j u_j^{\omega_j}$. The shift depends
on the vertex. Since every prime of $P$ divides $D$,
$(a_\omega,DP)=1$ and $\rho_{DP}=\rho_D$. The sums attain every
integer from 5 to $5L'$, so extension to $[5L']$ loses at most
$4DP$ at the lower end. Eventually $U/2-4DP>N^{4/5}$. Both $DP$
and $N/(5L')$ are at most fixed log powers. One fixed $C$ works
in (2) for every vertex, block, residue and admissible base point.

For a function $G$ on the cyclic group of order $5L'$, its pullback
$G(\sum u_j)$ has full box norm equal to $\|G\|_{U^5}$ by the same
constant-fibre map as before. To restrict coordinate $i$, average
first over the two copies of another coordinate. Their contributions
form an absolute square in the remaining variables. The product of
all indicators for $i$ reduces to the two indicators for its two
copies, between zero and one outside that square. Repetition contracts
the full box norm. The normalization on the smaller box then costs
$5^{10/32}$ per vertex norm, and the sums on the box are genuine
representatives. Mixed box Cauchy–Schwarz therefore bounds each
block average by $5^{10}$ times the product of 32 vanishing norms,
up to fixed rescaling. The mixture uses probabilities of blocks, so
no log-power count multiplies the qualitative error. Taking the 32nd
root gives the required $o(1)$ for each nonconstant expansion term.

Finally each residue class has
$V_0/D^2+O(N/D+1)$ points in $K_0$ of area $V_0\sim V$. The error
relative to a single class main term is
$O((ND+D^2)/V_0)=o(1)$. The fraction of good classes equals
$\prod_{p\mid D}(1-1/p)^6\beta_p$, since each class modulo $p$
has the same number of lifts to every $p$-power. Thus after multiplying
by $\rho_D^{-6}$ the main term is
$V\prod_{p\mid D}\beta_p(1+o(1))$. The local error is relative
before this multiplication.

For $p\nmid D$ a single zero event has probability $1/p$ and two
specified zeros probability $1/p^2$. The union is between
$6/p-15/p^2$ and $6/p$, which yields the missing product
$1+O(\sum_{n>w}n^{-2})=1+O(1/w)$. For each fixed system this also
proves convergence, with only finitely many exceptional primes.
Admissibility forbids an identically zero form, so even at an
exceptional prime each zero set has size at most $p$. The lower
bound for $p>6$ is
$(1-6/p)(1-1/p)^{-6}=1-15/p^2+O(p^{-3})>0$.
For $p\le6$ one good pair gives $p^{-2}(1-1/p)^{-6}$. These bounds
have absolutely positive product, making every earlier additive
$o(V)$ negligible in the asserted units. This closes (1).

## Strongest attempted refutation

I tried to make the qualitative $U^5$ saving fail by combining a
growing singular series, many residue and block choices, and a
far-translated progression. For example let $d$ be the product of
primes up to a slowly growing $t\ge5$, small enough that
$d=o(\log^B N)$. Use $1+d(n_1+j n_2)$ for $1\le j\le6$ on
$[N/2,N]^2$. For any fixed positive $A,B,L,c$ these eventually
qualify. Off $d$ all determinants are units and $p>6$. At $p\mid d$
the factor is $(1-1/p)^{-6}$, whose product grows without bound
already by comparison of the expanded reciprocal Euler product with
the harmonic sum up to $t$. A uniform additive $o(V)$ conclusion
cannot be obtained just by multiplying an unspecified relative error
by this product. Similarly an estimate restricted to the least
positive shift would leave the $a_\omega$ above untreated.

The attack fails for the requested **relative** estimate. The
unbounded factor multiplies a common main term and its relative error.
All local refinement choices are averaged with their true weights.
The sole log-power comparison for the translated Möbius sum is paid
by choosing $J>2+2C$ after the scale exponents are fixed. The
independent norm argument uses the whole translated interval, including
its large offset. Neither the number of blocks nor the singular series
requires a rate from the inverse theorem.

## Transfer to one retained plane

I take Li's Definition 5.4 as a hypothesis on one choice. Thus
$W=508P_0$, $P_0=2\cdot3\cdot5\cdot7\cdot11\cdot31\cdot127$,
$q\in[Q,2Q]$ is squarefree, $q\equiv1\bmod W$, $q\ge q_0$,
$\sum_{p\mid q}1/p\le M_0$, and $Z\ge Z_0\ge100$. The triple
$(A,B,C)\in(W\mathbb Z)^3$ has $qZ^2\le A<2qZ^2$ and
$qZ\le B,C<2qZ$. For $p\mid q$ all factors of
$ABC(462C+15A)(31A-462B)(15B+31C)$ are units. For $p\nmid Wq$
none of the three pairs in (5.4)–(5.6) vanish simultaneously within
the pair. These are arithmetic assumptions only. The bound on the
sum of reciprocal primes is not used here.

**Slopes and positivity.** Write $(\alpha,\beta,\gamma)=(A,B,C)/q$,
$b=(-\beta,-\gamma)$, $t_2=1+462\beta$, $t_4=1+462\gamma$,
$U=31\alpha-t_2$, $V=15\alpha+t_4$, $E=31V-15U=15t_2+31t_4$.
These symbols are local to this check. Reading (3.2)–(3.7), express
each row as $c b+a e_r+d e_s$. The triples $(c,a,d)$ are
$$
 (1,1/15,0),\ (t_2,0,\alpha),\ (1,0,1/31),\
 (t_4,-\alpha,0),\ (1,0,0),\ (E,-U,V)/508 .
$$
The constants in the same order are $-1,-t_2,-1,-t_4,-1,-E/508$.
Using $(a_i-\beta c_i)(d_j-\gamma c_j)-
(d_i-\gamma c_i)(a_j-\beta c_j)$, I get the following determinants
in increasing second index for each first index. Put
$J=15\beta+31\gamma-1$ and $H=\alpha+\beta-\gamma$.

$$
\begin{aligned}
1:\ &-(15\alpha\beta-\alpha+\gamma t_2)/15,\quad
 -J/465,\quad -\gamma V/15,\quad-\gamma/15,\quad -VJ/7620,\\
2:\ &\beta U/31,\quad\alpha H,\quad\alpha\beta,\quad HU/508,\\
3:\ &-(31\alpha\gamma-\alpha-\beta t_4)/31,\quad
 \beta/31,\quad-UJ/15748,\\
4:\ &\alpha\gamma,\quad-HV/508,\\
5:\ &-(\beta V+\gamma U)/508 .
\end{aligned}
$$

Here $U\ge31Z^2-924Z-1>0$, $H\ge Z^2-Z>0$.
The difficult numerator is
$\alpha(31\gamma-1)-\beta(462\gamma+1)$, minimized first at
$\alpha=Z^2,\beta=2Z$ on the closed bounding box and then at
$\gamma=Z$, yielding $31Z^3-925Z^2-2Z>0$. The other factors have
fixed strict signs. An invertible lattice change multiplies every
determinant by the same nonzero determinant.

Write $r=-\rho$, $T\le\rho\le2T$, $|s|\le10^{-5}\rho$.
The three small coordinates $x_1,x_3,x_5$ are $\asymp ZT$ by the
lower coefficient $Z-1/15-2\cdot10^{-5}Z$ and constant $-1$.
For $x_2,x_4$ the respective lower coefficients after allowing $s$
are at least $462Z^2-10^{-5}(1850Z^2+2Z)$ and
$463Z^2-10^{-5}(1848Z^2+2Z)$. Constant losses are at most $1+924Z$
and upper bounds are $O(Z^2T)$. To check $x_6$, put $t=x_5$,
$y_i=x_i-t$ for $i\le4$. Then
$y_2=\alpha s+462\beta t$, $y_4=-\alpha r+462\gamma t$,
$t+1=-\beta r-\gamma s$. Hence
$ry_2+sy_4+462t(t+1)=0$. Expanding (3.7) gives precisely this as
$15x_1x_2+31x_3x_4-508x_5x_6$, so $x_6\asymp Z^2T$ too.

**Integral parametrization.** Use $r=15y_1,s=31y_3$.
For integral $y_1,y_3,t$, (4.3) fixes $t$ and integrality of
$y_2,y_4$ requires (4.4)–(4.5). The two congruences are equivalent
on (4.3), since $B$ times the second numerator minus $C$ times the
first is $-A(15By_1+31Cy_3)$ and both $B,C$ are units modulo $q$.
The final condition is one congruence modulo 508 on the numerator
of (3.7). These conditions are necessary and sufficient, with unique
lift by the displayed formulas.

For the homogeneous directions let $15Bc+31C=qk$. Solving first for
$y_1\bmod q$ gives the basis
$v_1=(c,1,-k)$, $v_2=(q,0,-15B)$ in $(y_1,y_3,t)$.
Projection to $(y_1,y_3)$ has index $q$. The numerator
$\varphi=31Ay_3+462Bt$ has $\varphi(v_2)=-6930B^2$, a unit modulo
$q$ since every prime of 6930 divides $W$. Its kernel modulo $q$
has index $q$ with basis $v_1+zv_2,qv_2$, choosing
$\varphi(v_1)+z\varphi(v_2)\equiv0$. The final direction index is
the order $\delta$ of an image in $\mathbb Z/508$, giving projected
index $\Delta=q^2\delta$, $\delta\mid508$.

For nonemptiness choose $s_0\equiv3918\bmod W$ and
$31Cs_0\equiv-1\bmod q$ by coprimality. Then $y_1=0$,
$y_3=qs_0$, $t=-1-31Cs_0$ is a lift before the final test since
$q\mid t$. Both $y_2=31As_0+462Bt/q$ and $y_4=462Ct/q$ vanish
modulo $W$. The first five residues are $(-1,-1,3917,-1,-1)$.
The final numerator is $31\cdot3916+16=121412=508\cdot239$
modulo $W$. After division its residue is 239 modulo $P_0$.
In the prime order in $P_0$, the residues of 3917 are
$(1,2,2,4,1,11,107)$ and of 239 are $(1,2,4,1,8,22,112)$.
This proves simultaneous avoidance at $p\mid W$, including the
primes lost from the numerator when dividing.

For the projected lattice take a shortest nonzero vector, primitive
in that lattice, and extend it to a basis. Subtract a nearest multiple
of the first from the second. Its projection on the first has length
at most half the first length, and the second length is no smaller
than the first. Thus the sine of the angle is at least $\sqrt3/2$.
As the first length is at least one, both lengths are $O(\Delta)$
and the minimum singular value is $\gg1$ by the determinant. Centering
a translate gives a base point of projected norm $O(\Delta)$. The
unique lift gives a bijection with $\mathbb Z^2$. The map to $(r,s)$
has absolute determinant $15\cdot31\Delta$ and bounded inverse linear
norm. Consequently the convex inverse image lies in
$[-C_1T,C_1T]^2$ for $T\gg\Delta$ and has area
$3\cdot10^{-5}T^2/(15\cdot31\Delta)$ by integrating the width in
$s$. The row expressions above and centered basis bounds give
$O(Z^2\Delta)$ for slopes and constants. Values at zero and differences
at the two unit vectors show that they are integers.

**Other local tests.** For $p\nmid Wq$ the map to $(r,s)$ is invertible
modulo $p$. The constants $-1$ protect three forms. Zero forms for
$x_2,x_4$ require respectively $t_2=\alpha=0$ and $t_4=\alpha=0$.
For $x_6$ the constant gives $E=0$, then the row requires $U=V=0$,
which already implies $E=0$. These are exactly the excluded pairs
after clearing $q$.

For $p\mid q$ the projected map alone is singular. In the exact
lift the congruences give
$(15y_1,31y_3,462t)=\lambda(C,-B,A)$ and
$Cy_2-By_4=-A(t+1)$. With $w=y_2$ the two precondition directions
above have $(\lambda,w)$ changes $(-31/B,*)$ and $(0,-6930B^2)$.
The second uses $\varphi(qv_2)/q$ **before** reducing. Both diagonal
entries are units. Multiplication of both directions by $\delta$
puts them in the final lattice while preserving rank modulo $p$.
This proves surjectivity on the special plane after lifting, without
assuming that ambient reduction of the triple preserves division by
$q$. The $\lambda$ coefficients of $x_1,x_3,x_5$ are
$C/15+A/462,-B/31+A/462,A/462$ and the $w$ coefficients of
$x_2,x_4,x_6$ are $1,C/B,(15B+31C)/(508B)$. All are units by
(5.3). Thus for $p\nmid W$ each coordinate has at most $p$ zeros
out of $p^2$ and $p\ge13$. This proves admissibility with Li's
normalization (6.1), and (6.6)–(6.9) follow by the local product
bounds already proved.

**Scale and count.** Uniformly $T/\Delta\to\infty$ for the allowed
$q$. With $N=\lceil C_1T\rceil$, area is $\gg T^2/q^2$ and the
coefficient sum is $O_\tau(\log^{4\tau}N)$. The minimum
$\gg ZT$ exceeds $N^{9/10}$ eventually. Li's exponents $2\tau+2$
and $4\tau+2$ suffice, with $2\tau+3$ after absorbing the area
constant in the comparison theorem. One threshold gives relative
error at most $1/2$ and a weighted sum $\gg_\tau T^2/q^2$.
Each positive weight product is $O_\tau(\log^6 T)$, hence division
gives the asserted order before collisions. Pairwise nonproportionality
makes each equality a genuine line. Each line meets the box in
length $O(T)$ and distinct lattice points have separation at least
one. All fifteen losses together are negligible by
$q^2\log^6 T/T=o(1)$. At $T=(Y/(C_h Z^3))^{1/2}$,
$\log T=\tfrac12\log Y+O_\kappa(1+\log\log Y)$ for
$1\le Z\le\log^\kappa Y$. Therefore $q\le2\log^\kappa Y$ and such
$Z$ are covered by $\tau=\kappa+1$ eventually, uniformly.

## Checklist verdicts

| Audit item | Finding |
| --- | --- |
| Quantifiers and scope, almost all versus all | Sound. A subsequence with error bounded away from zero suffices for contradiction. Every admissible base point and every retained plane in range is covered eventually. |
| Circularity and termination | Sound. The independent proof uses neither (1) nor Bienvenu's norm estimate as a premise. The five Cauchy–Schwarz steps and finite layer reductions terminate by dimension or step. There is no termination assumption. |
| Model and convention changes, relaxed averages | Sound. The cyclic and integer cube counts, bounded test approximation, actual shift, prime powers, geometry and weighted return to the original lattice were checked above. |
| Finite and statistical overreach | Absent. Counts and averages are identities or inequalities. No sampling inference, heuristic independence or finite verification extrapolation enters. |
| Exceptional sets | Accounted for. Every exceptional prime divides $D$. Bad base classes have zero product, discarded geometry and block ends have weighted bounds, and prime-power and collision losses are uniform. |
| Uniformity over infinite families | Sound. Constants may depend on $A,B,L,c$ and the fixed accuracy, or on $\tau$ in the application and $\kappa$ for the scale change. The norm proof fixes log powers and the lower obstruction first. No orbit element, shift, determinant or specific body enters the threshold independently. |
| Extremal conclusions | Sound in the claimed units. Positive product and uniform relative estimates give the supremum bound directly. The example above supplies nonempty families eventually. For fixed $N$ the count and weights are bounded, and $V\prod_p\beta_p$ is bounded below. No attainment or sharpness assertion is used. |
| Consequences and composition | Sound within scope. The normalized sum gives the weighted bound, division gives the prime count, collision removal preserves it and (8.2) fits the parameter ranges. Retention is assumed. No conclusion about the number of planes follows here. |
| Computation | Inapplicable as an executable check. The exact residue arithmetic and determinant expressions are given above. No numerical enclosures, iteration caps or failure exits are used. |
| Reproduction | Inapplicable. No program, rerun instruction or numerical coverage claim is a premise. |
| Source and verdict fidelity | The cited statements and corrections support the specified external interfaces. There is no earlier verdict quoted or relied on. |

For clarity, the remaining named patterns in the contract have the
following dispositions.

* **Model-class transport instead of entailment** is inapplicable to
  axiom classification. For the actual model changes, the estimates
  above prove the implications in the needed direction.
* **Carrying hypotheses and inventory bounds** is satisfied. The finite
  family, fixed metrics, fixed moments, integer shifts and retained
  parameter exclusions were used explicitly. No uniform upper bound on
  the singular series was assumed.
* **Composition inheriting unproved premises** is addressed by keeping
  the two external inputs explicit. The one-plane argument assumes
  membership in the retained set and proves its needed interfaces.
* **Reproducibility notes, verifier quotations, certified brackets,
  harness legs with no failing input and gates over cached outputs**
  are each inapplicable. There is no such note, quotation, numerical
  routine, harness or gate. Correlated samples are likewise inapplicable.
* **Verdict words** are written in full. Evidence coverage is confined
  to the named proof and the single-plane implication.

## Verdict and limits

**refutation-failed** for (1) under the two stated literature inputs,
its independent derivation in `six_forms.md` and its application on
one retained plane. The ingredients needed from the two papers are
present in their statements with the source qualifications described
above. The integrality convention in the divisor estimate matters and
holds at every use. I found no essential unsupported step within scope.

I have not verified the external proofs in full, Bienvenu's general
argument, existence or abundance of retained planes, counting across
planes, subsequent core or multiplier arguments, historical readings,
or the overall problem claim. This focused assessment supplies no
separate grading decision.
