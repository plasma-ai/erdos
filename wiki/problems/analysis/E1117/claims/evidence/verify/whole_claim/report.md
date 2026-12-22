---
name: problems/analysis/E1117/claims/evidence/verify/whole_claim/report
title: "Problem 1117 mathematical review"
desc: |
  Review for Problem 1117. The upper-limit proof uses a restricted
  approximation estimate. The lower-limit proof allows countably many
  exceptional radii.
created: 2026-12-22T04:35:21Z
updated: 2026-12-22T04:35:21Z
---

# Problem 1117 mathematical review

***

## Subject and independence

**Reviewer.** Independent adversarial mathematical reviewer, GPT-6. I had no
role in producing either argument or the extraction, no prior work on these
claims in this context and no contact with authors or other reviewers. I was
asked to find a counterexample, error or missing essential deduction in each
written proof and in the answers. I used a fresh, isolated context. The
mathematical reasoning and witnesses are in this report. Neither claim has a
computational leg.

**Subject.** Frozen 2026-12-22 at 04:21:45 UTC, examined 2026-12-22 from 04:22
through 04:28 UTC. Under `wiki/problems/analysis/E1117/` I read the frozen
extracts of `_index.md` lines 25–40, `claims/1968_01_01_herzog_piranian.md`
lines 29–33 for the first mathematical assertion only, and
`claims/2026_09_05_gu.md` lines 32–47. The convention throughout is a single
fixed nonzero entire function other than $cz^m$ ($m$ a nonnegative integer,
including constants). Counts are of distinct exact maximizers on a circle of
positive radius. Both limits are at positive infinity.

**Isolation and reading.** I read the supplied unchanged extraction
`subject.md`, its contract `verification.md` and the following packet copies.
The allowed read set was this extraction, contract and the portions of the
seven supplied PDFs specified in the extraction. The mathematical read set was
confined to these written subjects and inputs. I located sections by their
headings and formulas and checked typesetting where text conversion lost signs
of conjugation. Peripheral text in these extracts, including bibliographic
entries, played no role. I did not consult a repository, other work, excluded
discussions or assessments, external materials or network sources. I ran no
supplied code and made no change to the frozen inputs. There was no
substantive outside exposure. I received no prior-cycle attacks and claim no
second cycle.

- `ps.pdf`, arXiv 2607.09462v1, (1.1), the count, class definition and Theorem
  1.1, §§2 and 4, and the shared §3 arguments at Observation 3.1 and
  Proposition 3.3. I examined the proof of the existence and exact-count
  conclusion. I do not assess the historical attribution or construction,
  interpolation theorem or finite-order conclusion. I checked the growth
  argument insofar as it supplies a uniform bound on fixed left portions of
  the tracts.
- `rem.pdf`, arXiv 1106.3439v3, Definition 1.6, Theorems 1.7 and 2.1,
  Proposition 3.1, Theorem 3.4, the assumptions, construction and proof around
  Corollary 4.5 and the dependence remark. `ps20.pdf`, arXiv 1911.05408v2,
  (3.1), Theorem 5.1, Observation 5.2 and the crosscut argument around and
  following (5.3).
- `gu.pdf`, Zenodo 22548958 v6, `erdos-1117-maximum-modulus-points.pdf`,
  Theorem 1.1, footnote 1, §§2–5 through its proof. Sharpness in Remark 5.1 is
  outside this assessment. `gross.pdf`, dated 4 April 2015, p. 1. `brs.pdf`,
  arXiv 0704.2712v2, pp. 3–5, especially p. 4. `ag.pdf`, 21 June 2012, Chapter
  II selections within pp. 113–119 on normal curves, normalization, finite
  maps and proper images, especially (7.7), (7.9), (7.12), (8.1) and (8.8).

Neither proof consumes a native claim or ledger row. Neither answer assumes
the other. There is no pending standing, dependency ordering or conditional
antecedent to import. For each answer I checked the external statements at the
listed interfaces, with further proof reading specified below. I take ordinary
foundational results in complex analysis, topology and real analysis as
mathematics, with their uses specified in the derivations. I do not certify
recursively the cited literature. Grading and any acceptance decision belong
to separate roles.

## Common convention check

The maximum is positive and attained by compactness and the identity theorem.
Write $f^\#(z)=\overline{f(\bar z)}$. If the modulus is constant on a circle,
then $f(z)f^\#(r^2/z)$ is a positive constant throughout $\mathbb C^*$ by the
identity theorem. The second factor has order $m$ at infinity, where $m$ is
the order of $f$ at zero. Thus $f$ grows like a constant times $z^m$ at
infinity and is a polynomial of degree $m$ by Cauchy estimates. Its zero at
the origin exhausts the degree. Otherwise a nonconstant real analytic function
$\theta\mapsto |f(re^{i\theta})|^2$ can equal its maximum only finitely often
modulo $2\pi$. This verifies the parenthesis and the second paper's footnote,
including $m=0$. Including the identically zero function would change the
question. The extraction excludes it.

## First answer — unbounded upper limit

### Restatement and scope of verdict

There exists one nonzero nonmonomial entire $f$ such that for every $K>0$ and
every $R>0$ some $r>R$ has $\nu_f(r)>K$. The construction seeks at least
$2n+1$ distinct global maximizing points on each of the circles of radii
$e^{x_n}$, for one choice of all parameters.

**The written proof has a defective citation at Theorem 2.2.** Its assertion
of a universal $M/|z|$ error throughout every normalized model is false at
that generality. Below I give a witness and separately derive the error and
continuity assertions for exactly the §4 models. This distinction affects what
can be claimed about the proof as printed. It does not give a counterexample
to the first answer.

### Premises and weakest step 1 — the precise approximation interface

**Models and ends.** Write $H=\{u+iv:u>-14\log^+|v|\}$ and
$S=\{|\Im z|<1/2\}$. Reading the negatively oriented chamber intervals as
segments between their displayed endpoints, as confirmed by their slices in
§4, $V$ lies in the half-strip $x>-2$, $|y|<\pi/2$. The blocks are locally
finite, with successive starts at least two units apart. Every real point
$x>-2$ belongs to the main passage. Each chamber joins the clean strip on the
right through its positive gate. The regions between tunnel and chambers on
the right half of a block also open to the right. They offer no route around
the tunnel from the left. All remaining walls attach to the exterior through
the chamber walls at the left, even when a gate opens fully. Thus the open set
is connected and its spherical complement connected, so it is simply
connected. The exponential is one-to-one and $T=\exp V$ is contained in the
right half-plane, omits zero, and contains $z_0=e^{-1}$.

Here the end normalization really is the positive-derivative normalization. A
Riemann map from the disk onto $V$ taking zero to $-1$ with positive
derivative is real-symmetric by uniqueness. It sends the real diameter
increasingly onto $(-2,\infty)$. To check nonreal approaches, use the
classical continuous boundary extension theorem for a simply connected domain
with locally connected spherical boundary. The finite boundary is a locally
finite polygonal network. At infinity the walls of all sufficiently far blocks
attach to the two outer edges, which meet at infinity, and cuts in the clean
strips give connected boundary neighborhoods there. The fiber of infinity on
the disk boundary is connected, being the intersection of the nested closures
of inverse images of connected right tails cut in clean strips. It cannot
contain an arc, since after a Möbius change making the image bounded a
constant boundary arc gives constancy by reflection. Thus this fiber is the
single right endpoint. The analogous assertion for $H$ follows from its Jordan
boundary on the sphere. This proves both directions of the end correspondence,
including the inverse escape condition in `rem.pdf` Definition 1.6 (its stray
$f$ denotes the model map). It also proves that finite wall limits in $H$
cannot be infinity. The map $G:V\to H$ with $G(-1)=1$ and the indicated right
end is unique, symmetric and has positive derivative at $-1$. Hence
$\Psi=G\circ\log$ on $T$ sends real points to real points.

**Metric and strip inputs, claims checked.** With curvature $-1$, Proposition
3.1 of `rem.pdf` gives conformal invariance and $1/(2d)\le\rho\le 2/d$ on
simply connected proper domains with boundary distance $d$. Theorem 3.4 there
has defective point notation, including repeated real coordinates and a
displayed difference that does not explicitly take extrema. Its height $2\pi$
and error $2\log 32$ scale to height one and $(\log 32)/\pi$. I use the more
explicit Theorem 5.1, (5.2), of `ps20.pdf` as the external strip distortion
theorem. For ordered maximal vertical crosscuts whose images join opposite
sides of $S$, the gap from the supremum on the first to the infimum on the
second is at least $\int ds/\theta(s)-(\log32)/\pi$ when the integral is at
least $1/2$. Here $\theta$ is the shortest separating vertical length. Extrema
at endpoints are interpreted as limits. In the uses below, the central
vertical component separates at each intermediate real part. A chamber or bay
attaches on just one side of its wall and cannot bypass it. The cuts meet the
real axis, have distinct upper and lower end approaches along locally straight
walls, and their images join the strip boundaries in the right order by
symmetry and separation of the real ends. Thus the hypotheses hold even for
the passage cut, which is only one component of its vertical section.

**Cauchy construction, statements checked and proof partially verified.**
Theorem 1.7 of `rem.pdf` gives an asymptotic approximation for an individual
model and allows real symmetry. It does not give uniform constants over
models. Corollary 4.5 uses $\alpha(t)=1-13\log^+|t|+it$,
$\gamma=\Psi^{-1}\circ\alpha$ and the Cauchy integral $h_C$ with kernel
$g(\zeta)/[2\pi i(\zeta-z)]$, $g=\exp\Psi$. It gives $f=g+h_C$ on the
component $\widetilde T$ to the right of the upward contour, and $f=h_C$ on
the other side. The right side in $H$ pulls back to this component because
escape in $H$ implies escape in $T$ and its only finite separating boundary is
the contour. The construction gives an entire function with bounded singular
set and

$$
|h_C(z)|\le M_5,\qquad |h_C(z)|\le
M_6\max(1,|z_0|,\operatorname{dist}(z_0,\partial T))/\max(1,|z|).
$$

Since $0\notin T$ the maximum in the numerator equals one. The distance in
Standing Assumption 4.2 is printed as zero, impossible at an interior point.
The proof of Corollary 4.5 uses one, obtained by translating the nearest
boundary point to zero and scaling $z_0$ to one. This affine normalization
cancels in the Cauchy integral. It introduces no discontinuous choice into the
resulting formula.

I checked the uniform estimates directly against Theorem 2.1 there. Put
$q=\max(1,|t|)$, $l=\log q$. The boundary graph of $H$ is 14-Lipschitz. Along
the horizontal segment from $\alpha(t)$ to $1+it$ the boundary distance is at
least $(1+l)/\sqrt{197}$. The hyperbolic length is bounded independently of
$t$. A path in the right half-plane through $q$ and $q+it$ gives
$d_H(1,\alpha(t))\le C+2l$. The distance of $\alpha(t)$ to the boundary is at
most $1+l$. Integrating the lower density bound along a path gives
displacement from a starting point of boundary distance $d$ at most
$d(e^{2D}-1)$ within hyperbolic distance $D$. A fixed small ball at
$\alpha(t)$ thus has real parts at most $2-4l$. These verify the configuration
estimates of §4.1 there, including both signs of $t$ and bounded one-sided
speeds.

In $T$, integrating the lower density bound controls both changes of log
boundary distance and changes of $\log|z|$ by twice hyperbolic length. The
starting boundary distance is bounded below since $V$ contains the fixed disk
$D(-1,1)$. Hence $|\gamma|\le Cq^4$ and
$\operatorname{dist}(\gamma,\partial T)\ge c q^{-4}$. The bound on
$|(G^{-1})'(\alpha(t))|$ follows by density invariance since $\rho_V\ge1/\pi$
and $\rho_H(\alpha(t))$ is bounded above. Thus $|\gamma'|\le Cq^4$. On a disk
of radius $c' q^{-4}$ at $\gamma$ the upper density bound gives the small
hyperbolic displacement just used, so $|g|\le e^2q^{-4}$. On the contour
$|g|=e q^{-13}$. After $\tau=\operatorname{sgn}(t)|t|^4$ for $|t|\ge1$ and
$\tau=t$ otherwise, these are precisely linear position growth, speed
$O(|\tau|_+^{1/4})$, decay $O(|\tau|_+^{-13/4})$ and local decay
$O(|\tau|_+^{-1})$ on radii comparable to $|\tau|_+^{-1}$ as required by
Theorem 2.1, with exponents $1/4,1$. The factor $1/4$ in the printed speed
formula does not apply for $|t|<1$ and the speed constant must be enlarged.
The contour is simple, piecewise smooth, proper and clockwise about the right
side. I rely on that theorem's entire extension and uniform integral estimate,
not on a reconstruction of its full proof. Reflection reverses the contour and
conjugates $i$ to $-i$, so the Cauchy construction itself is real-symmetric.

### Strongest attack — the difference between the two domains

Corollary 4.5 controls $h_C$. On $T\setminus\widetilde T$ away from the
contour the error in (2.3) is $h_C-g$. This is a genuine problem for the
unrestricted merger of results in `ps.pdf`. Consider the half-strip $x>-2$,
$|y|<1$ with two slits $0\le x\le L$, $y=\pm1/2$ joined at $x=L$ to the outer
walls by the vertical segments $1/2\le|y|\le1$, for $L>3$. These simply
connected symmetric domains have one right end and satisfy the model
normalization. The two long side rectangles open only at their **left**. For
the normalized map $\phi=\psi^{-1}G$ to $S$ ($\psi:S\to H$ sends zero to one
with positive derivative), the middle cut $x=1$, $|y|<1/2$ separates both
rectangles from the right end. Its image has real parts bounded above
independently of $L$. Indeed $\phi(1)$ is bounded by the hyperbolic length of
$[-1,1]$ divided by $\pi$, with distance to walls at least $1/2$. Across the
two flat slit sides near that cut, Schwarz reflection gives local extensions
with $|\Im\phi|\le3/2$ on disks of a fixed small radius, using the middle side
of each wall. The interior harmonic gradient estimate bounds $|\phi'|$ there
and along the cut uniformly. The whole left component therefore maps into a
left half-strip with fixed right edge. The map $\psi$ is bounded on that
closed half-strip, including its left end mapping to zero. Consequently
$|g(e^z)|$ is bounded below by a fixed positive constant in the upper side
rectangle. Approach $p=L+3i/4$ from inside it. Since $e^p\in\partial T$, the
exterior and interior estimates of (2.3) and continuity of $f$ would force
$\limsup_{z\to p}|g(e^z)|\le 2Me^{-L}$ along the approach. A universal $M$ is
impossible.

**Recheck on precisely the domains in use.** In §4 of `ps.pdf` the chambers
open on the right and have bounded horizontal length. For $x=\Re z$ large
choose a clean cut $b\in[x-3,x-1]$ outside every block. Apply (2.8) between
$-1$ and $b$. As $\theta\le\pi$ and $\phi(-1)=0$, every point on the right of
the clean cut satisfies

$$
\Re\phi(z)\ge (x-2-\log32)/\pi .
$$

To ensure the required bound up to the edges of $S$, apply the very same strip
estimate in $\log H$ with principal logarithm. Every vertical section of
$\log H$ is one interval containing the real axis, of length at most $2\pi$.
Indeed on an upper semicircle beyond angle $\pi/2$, the real part strictly
decreases and the boundary threshold increases weakly. Reflection gives the
lower half. These cuts separate both ends and map across $S$ under
$\psi^{-1}\circ\exp$. Cuts at $u=\log |G(z)|$ and $u+8$ have integral at least
$8/(2\pi)>(\log32)/\pi$. Hence

$$
\Re\phi(z)\le\psi^{-1}(e^8|G(z)|),\qquad
|G(z)|\ge e^{-8}\psi(\Re\phi(z))\ge c e^{x/2}
$$

for large $x$, by (2.9) below. In the omitted region $G(z)=a+iv$ satisfies
$-14\log^+|v|<a\le1-13\log^+|v|$. Thus $|G(z)|\le C\max(1,|v|)$ and
$|g(e^z)|=O(e^{-13x/2})$ there, uniformly. Bounded positive $x$ costs only a
fixed increase in $M$ since $|g|\le e$ in this region. Taking one-sided limits
handles the contour. This proves the exact error bound used for all §4
parameters, including before the choice of gaps. It is an additional
justification of a missing specialization in the printed citation.

Even the weaker direct reading suffices for every sign test. One always has
$|f|\le |g|+M_6/|\zeta|$ on $T$ for $|\zeta|>1$ and the lower bound
$|f|\ge |g|-M_6/|\zeta|$ wherever $\Re\Psi>1$. The passage points with
$\Re G>3$ and the open chamber centers with $c_n L_n>1$ are in that latter
region. No lower bound on the omitted region is needed.

### Weakest step 2 — uniform growth, gate comparisons and parameter dependence

**Strip map.** The normalized symmetric $\psi$ takes $\mathbb R$ increasingly
onto $(0,\infty)$. For $x>0$, $\operatorname{dist}(x,\partial H)=x$.
Invariance and $\rho_S(s)=\pi$ (use $\exp(\pi z)$) give
$\pi/2\le\psi'(s)/\psi(s)\le2\pi$. Integration yields (2.9). The last
assertion of Lemma 2.6 needs more than the particular crosscuts in `ps20.pdf`.
Its second claim after (5.3) is stated for the selected $\sigma_t$, $t\ge2$,
on printed p. 14. I checked its proof for **every** vertical line of $S$. The
target (3.1) is the same $H$. The two endpoints have finite boundary images of
nonpositive real part by the Jordan extension after $\exp(\pi z)$. The
positive real value on the cut therefore gives an interior maximum $M$. For a
nonreal maximizer and its conjugate, the intervening arc maps to a hyperbolic
geodesic (the vertical cut maps to a semicircle under $\exp(\pi z)$). The arc
is in $\Re w\le M$. Translation to the right strictly lowers density by strict
domain monotonicity, since $H+d\subsetneq H$ for $d>0$. Integrating
$\rho_H(M+i\Im w)|d\Im w|$ along the arc lower bounds its length by that of
the straight chord at $M$, strictly if it departs from the line. It cannot be
straight there, since real analyticity would force constant real part on the
entire cut, contrary to the endpoints. This contradicts minimality. Hence the
maximum is $\psi(s)$ on every cut. This verifies the proof of the cited
crosscut fact in its needed range. Also $\psi(b)^{-1}H$ tends in kernel at one
to the right half-plane because its graph shifts left by
$14\log^+(\psi(b)|Y|)/\psi(b)$, uniformly vanishing on bounded $Y$. Normalized
maps $\psi(b+\cdot)/\psi(b)$ therefore tend locally uniformly to
$\exp(\pi\cdot)$, as required in Corollary 2.7.

**Passage and open gate.** On a central separating section at $x>r_0/2$ the
real point has $d_V(-1,x)\ge(x+1)/\pi$ by (2.6). Thus $G(x)>4$ for $r_0$
sufficiently large, since $G(x)>1$ and $d_H(1,4)$ is fixed. This verifies
(4.1) without transferring the thin initial rectangle of Observation 3.1 to
this different geometry. Choose $r_0^*>2(\log M+1)$ large enough also for this
distance test. Outside all translates the error is then below $e^{-1}$,
whereas the central section gives at least $e^4-e^{-1}$, as in the comparison
of Proposition 3.3.

Between $x_n=R_n+1/4$ and the clean cut $x'_n=R_n+3/2$, the center is the only
through route. Its tunnel section has length $t_n$ over a real interval of
length $1/2$. With $a_n=\sup_{\gamma_n}\Re\phi$, $b_n=\phi(x'_n)$, (2.8) gives
$b_n-a_n\ge1/(2t_n)-(\log32)/\pi$. Its integral hypothesis holds since
$t_n\le1/4$. As $a_n>0$, $b_n$ tends uniformly to infinity as $t_n$ shrinks.
Once the gap exceeds one the upper bound for $\sup_{\gamma_n}\Re G/G(x'_n)$ is
$\exp[-(\pi/2)(b_n-a_n-1)]$. It tends uniformly to zero. For a fully open gate
join its center slice point horizontally to the clean line at $x'_n$, then
vertically to the real axis. The length is at most $5/4+\pi/2$ and clearance
at least $\min(1/4,1/(2n))$ since the next block starts no earlier than
$R_n+2$. Thus its image translated by $-b_n$ lies in a fixed compact
hyperbolic ball of $S$ depending on $n$ only. The positive minimum of
$\Re e^{\pi\eta}$ there and Corollary 2.7 give the lower bound $c_n G(x'_n)$
at every such center once $b_n$ is large. No positive lower bound on $c_n$
across all $n$ is needed. Choose $L_n$ with $c_n L_n>1$ and
$e^{c_nL_n}-e^{c_nL_n/2}>2M e^{-x_n^\flat}$, where
$x_n^\flat=r_0^*+2(n-1)+1/4$. Then choose $t_n$ to force this ball comparison,
$G(x'_n)\ge L_n$, and passage ratio at most $c_n/2$. The exponential
difference increases with $G(x'_n)>0$. Subtracting the two errors leaves a
strict positive gap for $f$ uniformly in every other choice. This justifies
the infinite induction.

**Bound on fixed portions.** Proposition 4.2 chooses gaps at least five after
the first and $R_n\ge20\sum_{k\le n}1/t_k$, possible successively after the
tunnels are fixed. On the real axis the length-five neighborhoods
$[R_n-2,R_n+3]$ have clearance at least $t_n/2$. Elsewhere from $-1$ onwards
it is at least one. For large $t$, summing up to the last $R_N<t+5$ gives
$d_V(-1,t)\le2(t+1)+20\sum_{k\le N}1/t_k<3t+7\le4t$. These constants are
uniform in all gates. Take two consecutive clean cuts as in Lemma 2.8, each
$B$ to $B+3$ beyond the preceding coordinate, $B>2\log32$. Their separating
integral is at least $B/(2\pi)>(\log32)/\pi>1/2$. The intervening vertical cut
at $c$ in $S$ separates all points of real part at most $t$ in $V$ from the
second cut. Since $\phi(-1)=0$ and the real point of that second cut has
distance at most $4(t+2(B+3))$ from $-1$, $0<c\le4(t+2(B+3))/\pi$. For
$\Re z\le t$ this bounds $\Re G(z)$ by $\psi(c)$. Taking $t$ large enough for
a given $T$ proves the required gate-independent $L_T$. This part of the proof
depends only on conformal maps, so it can be used in proving continuity of the
entire functions.

**Small gates and endpoints.** For a gate of width $s\le1/(4n)$ in the fixed
chamber, $u=\Re G$ is bounded above by $L_{R_n+1}$ throughout. At every finite
wall approach its limsup is at most zero, by the end and inverse conditions
above. Harmonic measure therefore majorizes $u/L_{R_n+1}$ by the measure of
the gate. The two endpoints have zero harmonic measure, and the function being
majorized is bounded above. The bound $K_{n,m}s$ is uniform up to the ends of
the opposite slice. In fact the right-hand supporting half-plane containing
the rectangle gives the larger harmonic measure of the same interval by the
maximum principle, with Poisson kernel at most $1/(\pi(3/4))$ on that slice.
Thus choose $0<\varepsilon_{n,m}<\min(1/(4n),1/(K_{n,m}L_{R_n+1}))$. Then the
entire-function chamber supremum is at most $e+e^{-1}$ and the passage
supremum is at least $e^4-e^{-1}$. The bounds do not assume the other gates
are bounded away from zero.

At each endpoint on $x_n$ a fixed half-disk lies within the relevant passage
or chamber, since the endpoints are on the interiors of the horizontal walls.
Its semicircular arc has the same uniform upper bound and the diameter has
nonpositive boundary limsup. The harmonic measure of the arc tends to zero at
the midpoint of the diameter by boundary regularity (equivalently map the
half-disk to a disk). This proves the uniform bound $\Re G\le2$ on short
terminal intervals. They can be chosen symmetrically, retaining all centers.
Since some passage point has $\Re G>3$, its retained maximum is at least
$e^3-e^{-1}>e^2+e^{-1}$, which strictly excludes the deleted ends.

**Continuity.** On the closed product $\Delta^*$ all gates remain positive.
Every compact in the limiting $V$ meets only finitely many block neighborhoods
and stays a positive distance from their walls. Coordinatewise convergence
eventually preserves its inclusion. Every limiting wall point has wall points
of the varying domains approaching it, even at a fully open gate. Hence no
larger domain containing the base point is the kernel of any subsequence. The
fixed interior, positive-derivative kernel theorem specified in the packet
applies by the symmetry and end check. It gives local convergence of $G$ and
its inverse, including derivatives, by composing with fixed disk charts. This
inference does not assume that arbitrary boundary-point normalizations are
continuous under kernel convergence.

For the Cauchy construction $\gamma_j,\gamma'_j$ then converge on bounded
parameter intervals away from the fixed derivative corners. On $\Re\zeta<-1$
the denominators stay at least one since every $\gamma_j$ is in the right
half-plane. The integrable bound $Cq^{-9}$ above gives convergence of
$f_j=h_{C,j}$ there. The family is locally bounded on the whole plane by $M_5$
plus $\exp(L_T)$ on $|\zeta|\le e^T$, by the fixed-portion bound and the
Cauchy formula on the two sides. This includes the contours by continuity.
Normal families and the identity theorem give local uniform convergence
everywhere to the selected $f$. This supplies the needed proof of Observation
2.3 for these tracts. Pointwise existence of real-symmetric approximants alone
would leave that selection unsupported.

### Weakest step 3 — simultaneous exact ties

On each fixed starred segment the change in the maximum is bounded by the
supremum norm of the change in $f$ on its exponential image. Reflection gives
equal upper and lower chamber maxima. At $1/n$ the center is retained, so the
chamber maximum exceeds even the full passage supremum. At $\varepsilon_{n,m}$
the chamber maximum is at most $e+e^{-1}<e^3-e^{-1}$. For finitely many
coordinates fix every other coordinate at its lower endpoint. The negative
chamber-minus-passage differences are continuous, nonnegative at the lower
faces and nonpositive at the upper faces. This is precisely the
Poincaré–Miranda conclusion used in Lemma 2.4, also obtained from Brouwer by
clamping the identity plus these differences to the finite box. A fixed point
has each difference zero, including on the faces by their signs. Exhausting
the pairs and taking a diagonal compact subsequence yields a single gate
vector. Each fixed equation holds eventually along the subsequence and
survives by continuity.

Every retained maximum at $x_n$ now equals the same attained value
$\Lambda_n\ge e^3-e^{-1}$. The discarded ends give at most $e^2+e^{-1}$ and
the rest outside the translates gives less than $e^{-1}$. The passage and $2n$
chamber slices cover this section of $V$ exactly. Periodicity accounts for the
translates and the width $\pi<2\pi$ ensures the chosen points remain distinct
under exponentiation. There are at least $2n+1$ actual circle maximizers.
Their coexistence with a strictly smaller value elsewhere also rules out the
zero function and every monomial independently of class membership. The radii
diverge since $R_n\ge r_0+2(n-1)$. This yields the stated upper limit.

### First checklist and verdict

| Audit item | Finding |
|---|---|
| Quantifiers and scope, almost-all upgrades, exceptional sets | Satisfied for the first answer. One function works at every selected index. No assertion covers all large radii or discards an exceptional set. |
| Circularity and induction assuming termination | Satisfied. Uniform estimates let each tunnel be fixed before the gaps and small gates. The conformal bound precedes use of continuity. |
| Model and convention changes, entailment, relaxed convergence | Satisfied at the restricted interface derived above. Real parts control the strict face signs. The equations equate entire-function maxima. No axiom-system extension is being classified. |
| Finite or statistical overreach, averages and correlated samples | Absent. The countable diagonal argument uses compactness and continuity. There is no sampling. |
| Uniformity over infinite families and inventory hypotheses | The unrestricted Theorem 2.2 fails by the long side rectangle. Uniformity for the actual family is proved above. Ball, gap and endpoint constants may depend on the index as indicated. Every gate vector used is realizable. |
| Extremal conclusions in the original units | Satisfied. Attainment, endpoints, outside values, exponential injectivity and radii were checked separately. No sharpness claim is needed. |
| Consequences and composition with premises | As printed, Corollary 4.5 alone leaves a gap. The restricted derivation closes it. The exact counts imply the claimed upper limit and nonmonomiality directly. |
| Computation, certified brackets, caps and failing inputs | Inapplicable. There is no numerical routine or harness. |
| Reproduction, rerun claims and cached gates | Inapplicable. No program, cache, counts of runs or computational reproduction claim is used. |
| Source and verdict fidelity, verifier quotations | The distortion and crosscut ranges and the discrepancy in the approximation domain are identified above. No previous verdict is an input. The historical assertion is excluded. Verdict words are given in full. |

**Verdict on the scoped mathematical answer and §4 construction with the
checked specialization — refutation-failed.** **The frozen first proof as
printed is defective at the appeal to the merged general theorem.** The
positive verdict covers the mathematical answer with the restricted inference
justified here. It is not a finding that all the printed implications follow
from their citations. The unrestricted universal estimate in Theorem 2.2 is
**refuted-as-stated**. This separate negative finding concerns the auxiliary
generalization. The displayed derivation supplies the specific bound and
continuity actually used without changing the construction or the shooting
argument. I would not describe the general theorem or the citation as
verified.

## Second answer — a finite lower limit

### Restatement

For every fixed nonzero entire nonmonomial $f=z^m(c_0+c_k z^k+O(z^{k+1}))$,
$m\ge0$, $k\ge1$, $c_0c_k\ne0$, there is a countable $E_f\subset(0,\infty)$
such that every positive $r\notin E_f$ satisfies $\nu_f(r)\le2k$. Thus for
each such $f$, $\liminf_{r\to\infty}\nu_f(r)\le2k<\infty$, ruling out
divergence to infinity. No common exceptional set, eventual pointwise bound or
upper-limit bound is asserted.

### Premises

The manuscript's Theorem 1.1 matches the claim. I checked its proof through
§5. I used no native premise or result of the first proof. The following are
the non-elementary external interfaces.

- **Implicit continuation, claims checked.** `gross.pdf` p. 1 attributes to
  Stoïlow the Iversen property for an entire relation $F(z,w)$ with
  $F(a,b)=0$, $F_w(a,b)\ne0$. Every path starting at $a$ admits an arbitrarily
  close path along which the implicit germ continues, with pointwise error at
  most the chosen tolerance. This supplies dense attainable first coordinates
  by taking a path to the center of any desired disk and tolerance smaller
  than its radius. I rely on the stated theorem, not a proof in the note. The
  separate question about almost every ray is never needed.
- **Tract growth, claims checked.** `brs.pdf` p. 4 Definition 2.1 requires an
  unbounded domain with unbounded complement, boundary consisting of piecewise
  smooth curves, and a function holomorphic inside and continuous on the
  closure, of boundary modulus $a>0$ and larger modulus inside. Equation (2.3)
  extends $\log(|Q|/a)$ by zero to a subharmonic function. Theorem 2.1 (2.4)
  gives its circular maximum divided by $\log R$ tending to infinity through
  all large $R$. Continuity follows at each boundary point. I did not inspect
  its proof elsewhere. No logarithmic covering, global holomorphy of $Q$,
  finite order or exceptional-set estimate from Theorem 2.2 is required.
- **Complex curves, claims checked.** In `ag.pdf` Chapter II, (7.9) and (7.12)
  give a proper finite normalization of a complex space, isomorphic over its
  regular part with dense inverse image there. By (7.7) a normal curve is
  smooth. I read the local normalization argument and the description of
  fibers by branches, without verifying its underlying sheaf-theoretic
  results. Theorem (8.8) gives analytic image for a proper holomorphic map,
  and (8.1) gives equal dimensions for a finite surjection. I rely on those
  statements. Their use below is for reduced curves and restrictions to closed
  components. I use the usual local analytic facts that nonzero plane
  hypersurfaces are pure curves, have locally finitely many irreducible
  branches, and their reduced singularities are isolated. Locally these follow
  by taking a generic finite Weierstrass projection and removing the isolated
  zeros of its reduced polynomial's discriminant. The covering and common
  degree estimate are separate deductions checked below.

### Weakest step 1 — the same component must reach the small chart

Put $f=z^m h$, $A=m+zh'/h$, $B=A^\#$. Near zero $A-m=(kc_k/c_0)z^k+O(z^{k+1})$
and the conjugate expansion holds for $B$. In particular both are nonconstant.
Factoring out $z^k$ and taking a holomorphic $k$-th root of the nonvanishing
factor gives a coordinate $\chi$ with $A-m=\chi^k$. Shrink to a disk in this
coordinate with compact closure in its chart and radius $\delta^{1/k}$,
$0<\delta<1$. The $k$ roots counted with multiplicity satisfy
$|z|\le C|\lambda-m|^{1/k}$ since $\chi^{-1}(\xi)/\xi$ extends across zero and
is bounded there and on the closed disk. The conjugate chart gives the same
control. Avoiding the countably many nonzero critical-value moduli for $B-m$
makes its level $\delta$ locally smooth. Poles and zeros do not lie on that
level.

One concrete coprime representation $A=p/q$ takes $q$ entire with simple zeros
just at the distinct nonzero zeros of $f$ (Weierstrass product, or $q=1$ if
none). Each such logarithmic-derivative pole is simple with nonzero residue.
Hence $p=Aq$ is entire and shares no zero with $q$, and $q(0)\ne0$. Then
$F=p(z)q^\#(w)-p^\#(w)q(z)$ is entire and nontrivial. At a fixed coordinate, a
pole forces a pole in the other coordinate and otherwise the other variable
belongs to a discrete level of a nonconstant meromorphic function. Thus no
component is horizontal or vertical. The pole pairs are isolated in the curve
locally, and so are points on each component with $B'(w)=0$ off poles.
Consequently each component has a smooth point with
$F_w=-q(z)q^\#(w)B'(w)\ne0$.

Continuation cannot jump components at a crossing. Along successive analytic
elements the graph lies in the chosen closed analytic component on an open
overlap. Its inverse image in a connected parameter disk is analytic and
contains an open set, so the entire next element lies there. Compact path
chains suffice, including a final element at the endpoint. The Iversen
property therefore reaches some $z_0$ in the open punctured chart
$V\setminus\{0\}$ on this very component $X$. Here $0<|A(z_0)-m|<\delta$ and
the corresponding $w_0$ is finite and pole-free.

Let $U$ be the component of $|B-m|<\delta$ containing $w_0$. In $V\times U$,
$\chi(z)^k=B(w)-m$ projects properly and finitely to $U$. The roots above a
compact subset stay in a strictly smaller closed coordinate disk, and the
relation is closed there. The point $(z_0,w_0)$ is smooth since $A'(z_0)\ne0$.
The local curve's irreducible component $Y$ there lies in $X$ by agreement on
a neighborhood and the analytic identity principle. It is closed relative to
the local curve. Its projection remains proper with finite fibers and is
nonconstant since a vertical fiber is finite. It is open, as one sees by
passing to its normalization and using the ordinary open mapping theorem on
each nonconstant branch. Properness gives closed image, hence all of connected
$U$. This gives a lift in the required component for every $w$ even at a
branch value. The original dense projection alone would not give these lifts.

### Weakest step 2 and strongest attack — escape of the second coordinate

The main threat to a bound from the origin chart is a component on which
$z\to0$ only with $|w|$ growing as fast as $1/|z|$ or faster. For example the
entire relation $zw=1$ has dense first projection yet never has small product.
I tested whether the proof actually excludes that behavior, especially for a
tract with no finite root and possibly bounded complement. The distinction is
necessary. On the exterior of a disk, $Q(w)=w$ at boundary radius one has only
logarithmic growth of $\log|Q|$.

If $B(b)=m$ anywhere in $U$, choose a sequence in $U$ approaching $b$ avoiding
zero and the discrete level. Each lift has $z\ne0$ and $z\to0$ while $w$ stays
bounded. Otherwise $Q=\delta/(B-m)$ is holomorphic on $U$ and continuous at
all its finite boundary points. They have $|B-m|=\delta$ by continuity and
openness of the sublevel set, with poles impossible. Locally a regular level
cuts a neighborhood into two sides, so the boundary is a locally finite union
of smooth curves. Here $|Q|>1$ inside and equals one on the boundary. The
maximum principle excludes bounded $U$.

The complement cannot be bounded either. If $f$ has a nonzero zero, take
arbitrarily large circles avoiding its zeros and enclosing that zero. The
angular mean of $A$ is the contour integral of $f'/f$ divided by $2\pi i$. The
mean of $B$ is its conjugate by angle reversal. Thus the mean of $B-m$ equals
the real integer $n(R,f)-m\ge1$, impossible if the circle were all in the
sublevel with $\delta<1$. If there is no nonzero zero, $B-m$ is nonconstant
entire and its maximum modulus is unbounded, with the same consequence. This
covers polynomials, zero-free functions, multiple zeros and $m=0$. Also $w=0$
cannot be in a root-free $U$ because $B(0)=m$.

The direct-tract theorem now applies exactly with $a=1$. For all sufficiently
large $R$ the maximizer of the extended subharmonic function on $|w|=R$
belongs to $U$. With $u_R$ the value, $u_R/\log R\to\infty$. A lift on $Y$ has

$$
0<|zw|\le C\delta^{1/k}\exp(\log R-u_R/k)\longrightarrow0
$$

because $k$ is fixed. In both cases the common value is finite and differs
from $m$. Thus Lemma 3.1 gives the small products **after** the required
exclusions on every component. The reciprocal-escape attack fails at the tract
and mean tests.

### Weakest step 3 — a total degree bound, including coincident component images

A discrete deletion could in principle remove the only small products or break
continuation between the counted sheets. Here all deleted points are locally
discrete on each component by the nonconstant coordinates and meromorphic
levels, and the small-product sequence avoids them. To see connectivity
precisely, the normalization of an irreducible curve is connected. If
disconnected, the proper images of a component and of the other components
would be closed analytic subsets covering the curve. Each misses regular
points covered by the other since the map is one-to-one over the regular
locus, dense upstairs. This contradicts irreducibility. Removing the inverse
image of any locally finite set preserves path connectivity of a connected
surface, by detouring around finitely many points along a compact path. Its
image thus remains irreducible under discrete deletion, since a connected
Riemann surface cannot be the union of two proper analytic subsets. This
justifies passing from $\mathcal X$ to $\mathcal X^*$.

For a compact subset of
$\mathcal B=\mathbb C^*\times(\mathbb C\setminus\{m\})$, $|s|$ is bounded
above and below away from zero, and $\lambda$ stays bounded and separated from
$m$. If $z$ or $w$ escapes to infinity the other tends to zero along a
subsequence, forcing $\lambda\to m$. A coordinate tending directly to zero has
the same consequence. A finite pole contradicts bounded $\lambda$. Thus the
inverse image lies in bounded closed annuli, and every limit belongs to it by
the defining equations and compactness of the target set. This proves
properness. At a fixed $(s,\lambda)$ the possible $z$ form a compact subset of
the discrete level of $A$, and $w=s/z$ is unique. Hence the fibers are finite.

The proper image and each restricted component image are analytic. Each latter
image is irreducible by taking inverse images of a putative decomposition, and
is one dimensional by finite surjectivity. The family of images is locally
finite since a compact target neighborhood pulls back to a compact meeting
finitely many source components. Hence their union is pure one dimensional and
each distinct image is an irreducible component, with every component so
obtained. Several source components may map to the same target component.

On the normalization of the source the map to the ambient surface has a
locally discrete set of points where both coordinate derivatives vanish, since
it is nonconstant on every component. This description suffices over smooth
image points. Source singularities and target singularities are locally
finite. Properness of both normalization and $\Phi$ makes the additional
images locally finite, including near singular values of the image. Thus the
set $T$ in Proposition 4.2 can be taken locally finite in $\Gamma$. Over
$\Gamma_i\setminus T$ the **whole** inverse image maps by a proper local
biholomorphism. Around a base point take disjoint inverse neighborhoods of the
finitely many preimages. Extra sheets arbitrarily nearby would, by properness,
accumulate at one of those preimages outside its neighborhood, impossible.
This proves the covering assertion. The base is connected by normalizing
$\Gamma_i$ and deleting the locally finite inverse image of $T$, including all
component intersections. The total number of preimages is therefore constant
there.

Take $\eta$ with the disk of radius $\eta$ in both charts. At $0<|s|<\eta^2$
every preimage has a coordinate of modulus less than $\eta$. The small $z$
coordinates give at most $k$ possibilities since they force
$|\lambda-m|<\delta$, and each determines $w$. The small $w$ coordinates
likewise give at most $k$. Overlap only decreases the bound. This count is for
all source components together. By Lemma 3.1 each target component meets this
open region, and a nonempty open part of a curve cannot lie in the locally
finite set $T$. Hence the constant degree on each punctured component is at
most $2k$. This survives the possibility of many components and many-to-one
coincidences. For instance $f=e^{z^k}$ has the branches $w=\omega z$ with
$\omega^k=1$, and opposite choices of $z$ at fixed product can even share the
same $\lambda$ for even $k$. Counting separately and then ignoring overlapping
images would not justify the result.

### From the degree to maxima and the lower limit

For $x=\log r$, $v(x)=\log M(e^x,f)$ is finite and convex by Hadamard's
three-circles theorem applied on arbitrary positive annuli. The left and right
slopes at different nondifferentiability points give disjoint nonempty open
intervals, each containing a rational. Thus their set $N$ of base points is at
most countable. At a maximizer $z=e^{x+i\theta}$, $f(z)\ne0$. Angular
differentiation gives $-\Im A(z)=0$. The fixed-angle radial log modulus is
differentiable locally and touches $v$ from below. For $x\notin N$, equality
of derivatives gives $\Re A(z)=v'(x)$ for every maximizer without choosing a
differentiable family of maximizing angles. Strict increase of $M(r,h)$
follows by the maximum principle because $h$ is nonconstant. For the convex
function $v(x)-mx$ a left secant therefore has strictly positive slope bounded
above by $v'(x)-m$. In particular the common real value $\lambda$ is strictly
above the deleted $m$.

I checked the conjugations in (3.1) and (5.3). The second coordinate is
$\bar z$, so $B(\bar z)=\overline{A(z)}=\lambda$ and $z\bar z=r^2$. Each
maximizer gives a distinct point in one fiber of $\Phi$. Other complex points
in the fiber only enlarge its size. A locally finite subset of the
second-countable curve $\Gamma$ is countable. Therefore $e^N$ together with
$\sqrt{s}$ for positive real first coordinates $s$ of points of $T$ is a
countable set of radii. For every other positive radius the total fiber bound
applies. This discards no uncountable family by projecting the exceptional
points, even if their projected radii are dense. Every $(R,R+1)$ for $R>0$ has
a point outside the exceptional set. Consequently every tail infimum is at
most $2k$, giving the claimed finite upper bound on the lower limit. Countably
many escaping exceptional radii are compatible with the first answer.

### Second checklist and verdict

| Audit item | Finding |
|---|---|
| Quantifiers and scope, almost-all upgrades and exceptional sets | Satisfied. The only excluded radii needed are the two countable sets specified above for each fixed $f$. Both the exact count and lower-limit consequence are checked. |
| Circularity and induction assuming termination | Absent. The small-product lemma precedes the global degree argument. Neither uses a bound on maxima. No termination assumption occurs. |
| Model changes, entailment and relaxed convergence | Satisfied. The complex correspondence may have extra points but admits the explicit injection from actual maxima by conjugation. No formal classification or axiom-system comparison applies. |
| Finite or statistical overreach, averages and correlated samples | Absent. The angular mean is the exact argument principle. No finite sample or probability inference is used. |
| Uniformity and inventory hypotheses | Satisfied. Charts and constants depend on the fixed function. The tract growth limit need only hold per component. A single $\eta$ and total fiber count give the common bound, without a bound on the number of components. |
| Extremal conclusions in original units | Satisfied. Maxima exist and are finite in number. Distinct maximizing points inject into a single fiber, and every tail contains a radius obeying the bound. Sharpness was not used. |
| Consequences and composition | Satisfied. Continuation stays on the component, the tract hypotheses hold, the punctured surface is connected, and properness prevents extra sheets. The degree bound and countability suffice independently of any claim about exceptional radii. |
| Computation, certified brackets, caps and failing inputs | Inapplicable. These are analytic deductions with no numerical enclosure or harness. |
| Reproduction, rerun claims and cached gates | Inapplicable. No computational claim, executable or cache is involved. |
| Source and verdict fidelity, verifier quotations | Satisfied. I checked the theorem, footnote, conjugations and the exact external hypotheses against the specified editions. No earlier verification ruling is an input. Verdict words are written in full. |

**Verdict on the second written proof, the countable-exception theorem and the
negative second answer — refutation-failed.** I found no unsupported essential
deduction at the stated external-premise boundaries. This is a mathematical
review, without a grade or formal verification.
