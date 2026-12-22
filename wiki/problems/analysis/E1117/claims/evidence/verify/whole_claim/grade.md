---
name: problems/analysis/E1117/claims/evidence/verify/whole_claim/grade
title: "Problem 1117 independent grade"
desc: |
  Grade for Problem 1117. The upper-limit proof uses a restricted
  approximation estimate. The lower-limit proof allows countably many
  exceptional radii.
created: 2026-12-22T04:35:21Z
updated: 2026-12-22T04:35:21Z
---

# Problem 1117 independent grade

***

**First answer — PASS.** The report correctly finds a defect in the printed
proof and supplies a sound specialization for the §4 construction. The
mathematical existence claim with that derivation survives,
**refutation-failed**. The unrestricted universal estimate of Theorem 2.2 in
`ps.pdf` is **refuted-as-stated**. This grade does not accept that theorem or
the printed deduction from its citation.

**Second answer — PASS.** The written countable-exception theorem and the
negative answer to the lower-limit question survive, **refutation-failed**.

## Record and independence

Graded 2026-12-22 04:31:25 UTC by the independent grader (GPT-6), in a fresh
isolated grading context, distinct from the authors, preparer and reviewer. I
did not construct either argument, the extraction or the report. I graded
`report.md` (independent adversarial reviewer, GPT-6, 2026-12-22, 04:22–04:28
UTC) against `verification.md` and the frozen reading packet identified in
`subject.md` at 2026-12-22 04:21:45 UTC. File names below refer to that
packet. The repository extracts are under `wiki/problems/analysis/E1117/` in
`_index.md` lines 25–40, `claims/1968_01_01_herzog_piranian.md` lines 29–33
(mathematical assertion only) and `claims/2026_09_05_gu.md` lines 32–47.

The review records a refutation charge for both arguments, no prior
participation or related work in its context, unchanged supplied extracts,
allowed and actual reading, and no outside communication, searches or
substantive exposure. Its attacks can be derived from these inputs. I see no
excluded material or evidence of influence. I checked those facts against the
packet and the report, without independent access to a history of the
reviewer's activity. My own reading was confined to the supplied contract,
subject, report and their seven local PDF inputs. I have no evidence of a
change of subject. Neither proof consumes a native claim or the other proof.
There is no pending premise, computational leg, prior-cycle requirement or
grading order.

Both parts give identifiable restatements, separate checklist judgments, three
weakest steps with derivations, real attacks, premise boundaries and explicit
verdicts. The common convention is one fixed nonzero entire function other
than a scalar multiple of a nonnegative integral power, positive radii,
distinct exact maximizers and limits at positive infinity. Compactness and the
identity theorem give a positive attained maximum. Constant modulus on a
circle makes $f(z)f^\#(r^2/z)$ constant on $\mathbb C^*$. Its second factor
has order $m$ at infinity, forcing polynomial growth of degree $m$ for $f$,
whose zero of order $m$ at zero then forces a monomial. Otherwise the real
analytic maximum level on the circle is finite.

## First proof and repair

I checked `ps.pdf` (arXiv 2607.09462v1), (1.1), Theorem 1.1, §2, the shared
comparisons of §3 and §4 through Corollary 4.6 and the conclusion. I compared
`rem.pdf` (arXiv 1106.3439v3), Definition 1.6, Theorems 1.7 and 2.1,
Proposition 3.1, Theorem 3.4 and §4 through Remark 4.6, and `ps20.pdf` (arXiv
1911.05408v2), (3.1), Theorem 5.1, Observation 5.2 and the second crosscut
claim after (5.3). I checked the external theorem statements and their
applications, the Cauchy construction and the crosscut argument. I rely on the
Cauchy integral and distortion theorems at their stated interfaces.

**Defect and witness.** Corollary 4.5 controls the integral $h_C$ on both
sides of the contour. Its entire function adds $g$ only on $\widetilde T$. On
the intervening part of $T$ the claimed error is $h_C-g$. Theorem 1.7 states
an individual asymptotic, with no common constant at the prescribed radii.

I tested the two slits in the report's half-strip $x>-2$, $|y|<1$. Each slit
attaches to the exterior at its right end. The complement is connected, the
two side passages open only on the left, and there is a unique right end. The
normalized symmetric map to $S$ sends $-1$ to zero. The middle cut at $x=1$
separates both side passages from the right end. Along $[-1,1]$ clearance is
at least $1/2$. The cut's middle has a fixed interior neighborhood, and its
two ends admit reflection from the middle side across straight slit pieces of
fixed length. Those sides map locally to the horizontal boundaries of $S$ by
the straight boundary correspondence, away from the two real ends. The bounded
imaginary part, also bounded after reflection, gives a uniform derivative
bound by the harmonic gradient estimate. Thus the cut has uniformly bounded
real coordinate above in $S$. The portion to its left has the same upper bound
because the entire half-strip farther right is in the opposite component.
Under $\psi$ this left portion is bounded by the Jordan extension at finite
strip edges and at the left end. In particular $|\exp G|$ has a positive lower
bound independent of $L$ as one approaches $p=L+3i/4$ inside the upper
passage. The exponential is injective here, and $e^p$ lies outside $T$ on its
boundary. Continuity at this point and the two inequalities in (2.3) would
give an upper limit at most $2Me^{-L}$. Letting $L$ grow disproves a universal
$M$, even allowing different entire functions.

**Repair on the actual domains.** The block walls attach to the outer edges.
The additional spaces flanking the tunnel open only on the right, as do the
chambers. The central segment separates the real ends throughout each block.
Clean cuts between blocks have connected right tails. Local polygonal
boundaries and these connected boundary neighborhoods at infinity give
continuous spherical boundary extension. The nested closed preimages of the
tails in the closed disk have connected intersection equal to the fiber of
infinity. A nontrivial arc in that fiber would give a constant boundary arc
after a bounded change of coordinates and contradict reflection. Thus the
right end is unique. Symmetry puts it at the positive end of the real diameter
for the map with positive derivative. This gives both escape directions and
the fixed interior normalization for kernel convergence. The segments with
reversed imaginary endpoints use the paper's straight-segment convention.

I independently obtain two sufficient estimates.

1. For $\alpha(t)=1-13\log^+|t|+it$ the horizontal margin over the graph of
   $H$ is $1+\log q$, $q=\max(1,|t|)$. The Lipschitz constant 14 bounds the
   distance below by that margin divided by $\sqrt{197}$. Moving to $1+it$
   costs bounded hyperbolic length, and the right half-plane gives a further
   cost at most $2\log q+1$ to reach one. A small fixed hyperbolic ball at
   $\alpha(t)$ has real part at most $2-4\log q$ by the displacement bound in
   the report. The fixed disk at $-1$ and omission of zero in $T$ give uniform
   starting clearance and $\operatorname{dist}(\zeta,\partial T)\le|\zeta|$.
   Integrating the lower density bound controls the two log distances. This
   gives contour position and speed $O(q^4)$, clearance $\gg q^{-4}$ and the
   local decay $O(q^{-4})$ on disks of that scale. Speed follows also from the
   density ratio for $G^{-1}$ and exponentiation. Contour decay is $eq^{-13}$.
   After the indicated fourth-power substitution outside $[-1,1]$, the
   exponents in Theorem 2.1 are exactly $1/4,1$. The contour is proper by
   inverse escape. The right region pulls back to the clockwise side since its
   finite boundary is the contour. Reflection reverses both orientation and
   the sign of $i$. These checks give one symmetric entire selection with
   uniform integral bound, independently of the inconsistent distance in
   Standing Assumption 4.2. The affine normalization in Corollary 4.5 cancels,
   and $z_0=e^{-1}$ makes the prefactor one. Everywhere on $T$ one has the
   required upper estimate for $|f|$. The lower estimate holds where
   $\Re\Psi>1$, which includes all passage and open-gate points used for lower
   comparisons. This alone suffices.
2. For the stronger restricted error, choose a clean $b\in[x-3,x-1]$ for large
   $x$. From $-1$ to $b$ the separating widths are at most $\pi$. Equation
   (5.2) of the earlier strip paper gives $\Re\phi(z)\ge(x-2-\log32)/\pi$ at
   $\Re z=x$. In the principal $\log H$ each vertical section is a single
   separating interval of length at most $2\pi$ by monotonicity on the left
   half of the circle. Both ends correspond under $\psi^{-1}\circ\exp$, and
   the gap for cuts eight units apart is positive since
   $8/(2\pi)>(\log32)/\pi$. Using the real point of the second cut gives
   $|G(z)|\ge e^{-8}\psi(\Re\phi(z))\gg e^{x/2}$. On the omitted side,
   $-14\log^+|v|<\Re G\le1-13\log^+|v|$ with $v=\Im G$, hence $|v|\gg e^{x/2}$
   for large $x$ and $|g(e^z)|=O(e^{-13x/2})$. Bounded positive $x$ and
   one-sided limits cause no loss of uniformity. This proves the report's
   specialization before the parameter choices.

**Remaining composition.** The explicit strip theorem matches the crosscut
order and scale, unlike the ambiguous displayed formula in the other citation.
Symmetry and separation give opposite-side endpoints, including for the
central cut alone. The real-axis growth rate of $\log\psi$ is between $\pi/2$
and $2\pi$ by density invariance. The earlier crosscut claim is stated only
for selected cuts. Its argument works for every vertical cut because finite
endpoints have nonpositive real part, the cut is geodesic, and projecting an
arc between conjugate off-axis maxima horizontally onto their chord strictly
shortens hyperbolic length. Indeed translation right decreases density and the
projected variation dominates the chord. A straight subarc would force
constant real part on the whole cut. Rescaling $H$ at $\psi(b)$ gives the
right half-plane in kernel, so the normalized limit is $e^{\pi\xi}$.

The half-unit tunnel yields a gap at least $1/(2t_n)-(\log32)/\pi$. The
open-center paths have the claimed clearance and length. The translated
compact strip ball therefore gives a positive lower ratio depending on $n$,
while the passage ratio tends uniformly to zero. The exponential gap can
dominate both errors before choosing gaps or other gates. The enlarged block
intervals give the length bound $2(t+1)+20\sum_{k\le N}1/t_k<3t+7$. The two
further clean cuts bound $\Re G$ on each fixed left portion independently of
gates. The supporting half-plane on the chamber side of the gate line has
Poisson density at most $4/(3\pi)$ on the slice. The maximum principle gives
the small-gate bound and the fixed half-disks exclude terminal pieces
uniformly. These estimates use the finite-wall limit and the fixed-portion
bound, without presupposing parameter continuity.

On the closed product of positive gate intervals, local finiteness and
convergence of the walls give kernel convergence even at a fully open gate.
The fixed normalization gives convergence of inverses and derivatives. The
left half-plane integral has integrable majorant $Cq^{-9}$, and the
fixed-portion bound gives local boundedness of the entire family. Normal
families and uniqueness extend convergence to the plane. Thus the signs
concern continuous maxima of the entire functions. Clamping the signed
differences added to the identity gives the finite box result by Brouwer.
Compactness and continuity preserve every equation for one vector. The deleted
ends and exterior are strictly smaller, and periodicity and strip width give
at least $2n+1$ distinct actual maximizers at $e^{x_n}\to\infty$. The smaller
exterior value excludes monomials directly.

## Second proof

I checked `gu.pdf` (Zenodo 22548958 v6), Theorem 1.1, footnote 1 and §§2–5
through the proof, including the printed conjugations. The external statements
match `gross.pdf` (4 April 2015), p. 1, `brs.pdf` (arXiv 0704.2712v2), pp.
3–5, Definition 2.1, (2.3) and Theorem 2.1, and `ag.pdf` (21 June 2012),
Chapter II, pp. 113–119, (7.7), (7.9), (7.12), (8.1) and (8.8). I checked
these as external premises, without independent proof coverage of the
underlying literature.

- The leading term of $A-m$ is $(kc_k/c_0)z^k$. Taking a local root of the
  unit gives both charts and the uniform root bound. The logarithmic poles are
  simple off zero. Coprime denominators leave only pole pairs at poles and no
  constant-coordinate components. Thus every component admits an implicit germ
  with $F_w\ne0$. The Iversen property yields dense projection for that germ.
  On overlaps analytic continuation cannot leave its closed analytic
  component. At the reached punctured chart point $A'\ne0$. The local
  component lies in the original component and surjects onto $U$ by compact
  control of all roots, closedness and openness on normalization. Density by
  itself would not suffice.
- A root in $U$ yields the required sequence avoiding the deleted values.
  Otherwise regular level boundaries, continuity there and the maximum
  principle give the boundary conditions and unboundedness for
  $Q=\delta/(B-m)$. On arbitrarily large zero-free circles enclosing a nonzero
  zero, the angular mean of $B-m$ is the integer $n(R,f)-m\ge1$. With no such
  zero the nonconstant entire $B-m$ is unbounded. Both cases exclude bounded
  complement. The direct-tract maximum grows faster than $\log R$, so
  $R\exp(-u_R/k)\to0$ for fixed $k$. The lifted points have nonzero
  coordinates and common value different from $m$. This defeats the
  reciprocal-escape concern on every component.
- Removing a locally finite set preserves connectedness on each connected
  normalization. Proper images of disjoint normalization parts would split an
  irreducible curve since each contains regular lifts unique over their
  images. Thus the required irreducibility survives deletion. Inverse images
  of compact subsets of the stated target avoid zero, infinity and poles by
  the product and the separation of $\lambda$ from $m$. They are closed there,
  and the discrete $A$ level gives finite fibers. Proper images of components
  are irreducible curves, locally finite by compact pullback. The simultaneous
  zeros of both derivatives on normalized source branches are locally finite.
  Properness preserves local finiteness of their images and those of source
  singularities. Deleting these and target singularities gives a proper local
  biholomorphism over each connected punctured target component. Properness
  prevents extra sheets near a finite fiber. The degree counts **all** sheets
  even for coincident images. Every target component meets the open
  small-product region away from the exceptional points. There the
  alternatives $|z|<\eta$ or $|w|<\eta$ contribute at most $k$ points each in
  the whole fiber. Hence the total degree is at most $2k$.
- Convexity gives countably many nondifferentiability points by disjoint slope
  intervals. Angular stationarity and radial contact give a common real
  $\lambda=v'(x)$, strictly greater than $m$ by the positive left secant for
  $\log M(e^x,h)$. The map $z\mapsto(z,\bar z)$ injects the maximizers into
  the single fiber at $(r^2,\lambda)$. Exponentiating the exceptional
  logarithms and taking square roots of positive first coordinates of the
  countable exceptional image set removes only countably many radii. Each tail
  contains a remaining radius. This proves $\liminf\nu_f\le2k$ for each fixed
  function and leaves exceptional upper-limit behavior unrestricted.

## Limits

No historical construction or attribution, interpolation, finite-order
conclusion, sharpness, formal proof or prior assessment is graded here. The
first PASS covers the report's specific derivation and its negative finding on
the general estimate. It does not represent a review of a later edited paper.
Both grades concern these frozen inputs only. No native tier, public filing,
ordinary-clone availability or verification of unrelated source results is
asserted.
