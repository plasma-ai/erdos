---
name: problems/discrete_geometry/E0352/claims/evidence/verify/whole_claim/report
title: "Problem 352 — Independent review of the area-one triangle bound"
desc: |
  Review for Problem 352. The estimate gives a triangle of area one at measure
  74 and above, including infinite measure. It does not assert sharpness.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 352 — Independent review of the area-one triangle bound

***

## Subject and independence

A fresh, isolated mathematical reviewer (GPT-6), with no part in constructing
the argument or using it in earlier work, tried to refute the whole written
claim. The subject was frozen on 2026-12-22 at 00:54:48 UTC. Examination began
on 2026-12-22 at 00:55 UTC.

- Question — `wiki/problems/discrete_geometry/E0352/_index.md`, Statement.
- Target — `wiki/problems/discrete_geometry/E0352/claims/2026_12_16_yxchen_leo.md`,
  Claim. The measure is planar Lebesgue measure. The threshold includes equality
  and infinite measure.
- Proof — board `mo-218508`, notes 2752965 and 2752966, in the supplied frozen
  version. Both the weighted estimate for bounded Borel sets and its geometric
  consequence are under review. Sharpness is outside scope.

The allowed and actual reading consisted of the two frozen written subjects
for Problems 348 and 352 (each labelled `subject.md`) and their identical
verification rules (each labelled `verification.md`). The extracts stayed
unchanged throughout the review. The other subject has no role in this proof.
There was no access to prior judgments, author discussions, private reasoning,
outside sources or search results. The locations above identify the supplied
extracts. I did not compare them to a live board or a different edition.
All independent checks are mathematical and appear below. There are no
computational inputs.

## Restatement

For every bounded Borel set $A$ in the plane of area $M$, form the weighted
integral $I$ below. Then $|M^2-I|\le 74M$. In fact the notes give one
absolute constant $C<74$ in place of $74$. For every Lebesgue measurable
$A\subseteq\mathbb R^2$ of measure at least $74$, there are three points
of $A$ with unsigned triangle area exactly $1$. Thus $c=74$ works in the
printed existential question. The integral estimate itself only needs to
hold for bounded Borel sets.

## Weakest steps and independent verification

### 1. The count, its normalization and the Fourier difference estimate

Fix a bounded Borel $A$ inside a disk of radius $R$ about zero. For
$0\le\theta<\pi$, let $n=(\cos\theta,\sin\theta)$ and let $e$ be its
positive quarter turn. Put $f=1_A$, $F_s(u)=f(sn+ue)$ and $w(s)=\int F_s$.
With $d$ signed, use
$$
a(s,d)=\frac{\int F_s(u)F_s(u+d)\,du}{w(s)},\qquad
I=\int |d|a(s,d)\frac{w(s+2/d)+w(s-2/d)}2\,dd\,ds\,d\theta.
$$
Set $a=0$ when $w=0$ and omit $d=0$. The numerator then vanishes wherever
$w=0$. Borel measurability and integration of nonnegative functions give
jointly measurable quantities. We have $0\le a\le1$, with support in
$|s|\le R$, $|d|\le2R$, and $w\le2R$ on $|s|\le R$, zero outside.
These bounds control the division even for arbitrarily short slices.

Writing an ordered pair as $x=sn+ue$, $y=x+de$ gives volume element
$ds\,du\,|d|\,dd\,d\theta$. The half-circle and both signs give each
nonzero difference once. Integrating $f(x)f(y)$ gives $M^2=\int |d|aw$.
If $I>0$, some nonzero $d$ gives a positive numerator and a positive
shifted slice. One can choose $u$ with both base points in $A$ and a point
of $A$ on that shifted line. Base $|d|$ and height $2/|d|$ give area $1$.
This uses the original indicator, so no replacement on a null set is needed.

Use $e^{-2\pi i x\xi}$ for the Fourier transform. Let $W(s,z)$ transform
$F_s$ in $u$ and put $H=w+|W|^2/w$ where $w>0$, zero elsewhere.
For fixed $z$, $|W|\le w$ and $0\le H\le2w$ ensure square integrability
in $s$. Transforming the overlap in $d$ gives $|W|^2/w$ by changing
variables $v=u+d$, also valid with the zero convention. Consequently
$\widehat H(\xi,z)=\widehat a(\xi,z)+\widehat w(\xi)$, with the first
term on the right transformed jointly in $s,d$.

For a displacement $(Z,v)$ of $(W,w)$ with $w>0$, the derivative is
$2\operatorname{Re}(\overline W Z)/w+(1-r^2)v$, $r=|W|/w$.
Its square is at most $(4|Z|^2+v^2)(r^2+(1-r^2)^2)\le4|Z|^2+v^2$.
The cone $|W|\le w$ is convex and $H$ is continuous at its vertex.
Integration along the segment gives the same inequality for differences,
including zero endpoints.

For $b>0$, $z\ne0$ and any $g\in L^2(ds)$, Plancherel gives
$$
\int Q|\widehat g|^2\,d\xi
=\frac{1}{2b^2z^2}\int_0^\infty e^{-t}
 \|g(\cdot+bzt/(2\pi))-g\|_2^2\,dt,
\qquad Q=\frac{\xi^2}{1+b^2\xi^2z^2}.
$$
Indeed the shift contributes $2(1-\cos(bz\xi t))$, and integration of
the cosine gives $1/(1+b^2z^2\xi^2)$. Thus the squared difference bound
passes to $Q$ with factors $4$ for $W$ and $1$ for $w$. The omitted
$z=0$ has measure zero. All energy integrals here are nonnegative.

For $w$, integration of $Q$ in $z$ gives $\pi|\xi|/b$. Since
$\widehat w(\xi)=\widehat f(\xi n)$, signed polar coordinates yield
$\int |\xi||\widehat w|^2\,d\xi\,d\theta=\|f\|_2^2=M$.
For $W$, $\widehat W(\xi,z)=\widehat f(\xi n+ze)$. Rotate the two
frequency coordinates to a fixed vector of length $\rho$. With
$c=b\rho^2/2$, its angular weight integrates to
$$
\int_0^\pi \frac{\rho^2\cos^2 t}{1+c^2\sin^2(2t)}\,dt
=\frac{\rho^2}{2}\int_0^\pi\frac{dt}{1+c^2\sin^2(2t)}
=\frac{\pi\rho^2}{2\sqrt{1+c^2}}\le\frac\pi b.
$$
Rotation changes the starting angle only. The first equality averages
quarter-turns. The second reduces by periodicity to twice the integral of
$1/(1+(1+c^2)u^2)$ over $u\ge0$ by the tangent substitution. The two
bounds and planar Plancherel give $\int Q|\widehat H|^2\le5\pi M/b$,
integrated in $\theta,\xi,z$.

### 2. Cancellation under the second transform

In the $s$ pairing, averaging the opposite translations gives
$\cos(4\pi\xi/d)$. Set $L=4\pi$, $\lambda=L|\xi|$ and
$K(x)=|x|(1-\cos(1/x))$, $K(0)=0$. Then
$$
M^2-I=J(K),\qquad
J(\phi)=\int \widehat a_s(\xi,d)\overline{\widehat w(\xi)}
             \lambda\phi(d/\lambda)\,dd\,d\xi\,d\theta.
$$
Here $\widehat a_s$ transforms $s$ alone. The multiplier for $K$ is
bounded by $2|d|$. The support in $d$ and Plancherel in $s$ give absolute
integrability by Cauchy–Schwarz. The frequency $\xi=0$ can be omitted.

Take real even $\phi\in H^1(\mathbb R)$ with continuous representative
zero at $0$. Write $U=\|\phi\|_2$, $V=\|\phi'\|_2$. The original
pairing still converges absolutely. Indeed
$|\lambda\phi(d/\lambda)|^2\le\lambda|d|V^2$ by integrating the
derivative. In particular,
$$
\int_{|d|\le2R}
 |\widehat w|^2|\lambda\phi(d/\lambda)|^2\,dd\,d\xi\,d\theta
\le 4R^2 LM V^2.
$$
The other factor $\widehat a_s$ is in $L^2$.

For each angle and each $\xi\ne0$, Plancherel in $d$ gives the multiplier
$\lambda^2\widehat\phi(\lambda z)$, real and even. Also
$\widehat\phi\in L^1$ by Cauchy–Schwarz with weight $1+z^2$.
Adding $\widehat w$ to $\widehat a$ costs exactly
$|\widehat w|^2\lambda\phi(0)=0$ after the $z$ integration by Fourier
inversion. Its absolute integral over all variables is at most
$LM\|\widehat\phi\|_1$. This calculation needs no unweighted joint
$L^2$ bound for $\widehat H$.

The remaining pairing with $\widehat H$ is absolutely integrable by the
weighted estimate and the identity
$$
\begin{aligned}
\int \frac{|\widehat w|^2\lambda^4
              |\widehat\phi(\lambda z)|^2}{Q}\,dz\,d\xi\,d\theta
&=\int |\widehat w|^2
 \left(\frac{\lambda^3}{\xi^2}U^2+
        \frac{b^2\lambda}{4\pi^2}V^2\right)d\xi\,d\theta\\
&=L^3M\left(U^2+\frac{b^2}{4\pi^2 L^2}V^2\right).
\end{aligned}
$$
This follows from $y=\lambda z$ and the transform of $\phi'$. In
particular the apparent singularity $1/\xi^2$ leaves only $|\xi|$.
Multiplying by $5\pi M/b$ bounds $|J(\phi)|^2$. Taking
$b=2\pi L U/V$ yields $|J(\phi)|\le\sqrt5 LM\sqrt{UV}$. Vanishing
of either norm forces $\phi=0$ in $H^1(\mathbb R)$, so the division
has no exceptional nonzero case.

### 3. Summability, the numerical margin and the endpoint

Use $y=1/|x|$ and split at $2\pi$ and $6^j2\pi$ for integers $j\ge0$.
Each even piece vanishes near $x=0$ and has zero trace at its finite cut
points. The piece reaching infinity decays as $O(1/|x|)$. For $x>0$ the
derivative on a piece is $1-\cos y-y\sin y$. Squaring and changing
variables leaves $\sin^2 y$ plus the derivative of
$-(1-\cos y)^2/y$, with zero endpoint values, also at $y\downarrow0$.
Thus extension by zero introduces no jump, and the norms on each
$y$ interval satisfy
$$
U^2=2\int (1-\cos y)^2 y^{-4}\,dy,\qquad
V^2=2\int\sin^2 y\,dy.
$$
These are finite, as required for the preceding estimate.

On $(0,2\pi)$ we get $V^2=2\pi$. For $g(t)=(1-|t|)_+$, the transform
with kernel $e^{-ity}$ equals $2(1-\cos y)/y^2$ and its squared integral
is $2\pi\int g^2=4\pi/3$. Restricting the integral gives $U^2\le\pi/3$.
On $(B,6B)$ with $B=2\pi6^j$, there are $5\cdot6^j$ full periods, so
$V^2=5B$. At distances $t\in[0,\pi]$ from each period midpoint $m$,
$(m-t)^{-4}+(m+t)^{-4}$ increases and $(1+\cos t)^2$ decreases.
The integral of their product is at most the integral of the weight
times the mean $3/2$ of the other factor, by integrating the nonpositive
product of their differences at two arguments. This gives
$U^2\le3\int_B^{6B}y^{-4}\,dy=(1-6^{-3})B^{-3}$.

The partial sums lie between $0$ and $K$ and tend to $K$ pointwise.
The integrable majorant from the original $d$ pairing therefore applies.
Summing $(U^2 V^2)^{1/4}$ gives, for $M>0$,
$$
\frac{|M^2-I|}{M}\le C=
4\pi\sqrt5\left[
 (2\pi^2/3)^{1/4}+
 \frac{5^{1/4}}{\sqrt{2\pi}(1-1/\sqrt6)}\right].
$$
Using $25/8<\pi<22/7$, $\sqrt5<2237/1000$, $5^{1/4}<3/2$,
$(2\pi^2/3)^{1/4}<161/100$ and $1-1/\sqrt6>59/100$ gives
$$
C<\frac{88}{7}\frac{2237}{1000}
 \left(\frac{161}{100}+\frac{60}{59}\right)
=\frac{3051071144}{41300000}<74.
$$
For $M=0$, $w=0$ almost everywhere in $s$ at each angle, hence $a=0$
there and $I=0$. For $M>C$ we have $I\ge M(M-C)>0$.

For any measurable set of area at least $74$, intersections with increasing
closed squares exhaust its measure, even if infinite. Some intersection
has measure greater than $C$. By inner regularity it has a compact subset
of measure still greater than $C$. The count on that subset gives the
three required points in the original set. This argument includes equality
at $74$ without assuming a compact subset of area $74$ exists.

## Strongest attack

I tried to invalidate the Fourier pairing by the added term constant in $z$.
For $M>0$ this term is generally outside joint $L^2$, and the scaled test
function alone could demand an uncontrolled third frequency moment. A direct
global unweighted Plancherel argument there would be insufficient. The
fixed-frequency calculation in step 2 makes the extra term absolutely
integrable against the test function and kills it exactly. The reciprocal
weight reduces both moments to the available first moment. A second attack
at equality would work against a bound with only $C=74$. The strict
rational margin in step 3 rules it out.

## Premises and ledger

The statement, both notes and the consequence consume no local theorem
rows. There is no standing, stale or pending dependency to resolve and no
order of acceptance between problems. The two notes are the argument
under test. Reading depth is **proof verified** for the weighted estimate
in note 2752965 and its use, kernel bounds and conclusion in note 2752966,
in the supplied version only. No separate literature result is invoked.
Standard measure and Fourier theorems used here are Tonelli and Fubini
for nonnegative or absolutely integrable functions, change of variables,
Plancherel in one and two dimensions, inversion for the continuous
$H^1$ representative with integrable transform, the one-dimensional
Sobolev fundamental theorem, dominated and monotone convergence, and
Lebesgue inner regularity on finite-measure sets. Their applications and
hypotheses are checked above. There is no unproved geometric assumption.

## Checklist

- **Quantifiers and exceptional sets — satisfied.** Every measurable set at
  or above the threshold is covered. Null coordinate axes are discarded
  only in integrals. No density exception or almost-all conclusion is
  promoted to a pointwise assertion.
- **Circularity and termination — satisfied.** The inequality is derived
  for any bounded Borel indicator before extracting points. No induction
  or assumed termination enters.
- **Model and convention changes — satisfied.** Signed lengths, the half
  circle, Fourier normalizations and the two possible heights give the
  stated count. Positivity supplies actual points. There is no inference
  from a limiting or relaxed configuration. Axiom-system classification
  and model-class comparisons are inapplicable.
- **Finite and statistical overreach — absent.** Polar integration and
  the period inequality are exact. No finite tests, probabilistic
  heuristics, samples or independence assumptions enter.
- **Uniformity and inventory — satisfied.** The disk radius only bounds
  supports and justifies integration. The final constant is independent
  of radius, shape and measure. The countable pieces cover all nonzero
  arguments including zero-valued boundaries. Their bounds are summable.
- **Extremal conclusions — satisfied within scope.** The ratio is checked
  directly for $M>0$, and $M=0$ separately. The area is exactly one.
  There is no assertion of an optimal threshold or attained extremum.
- **Consequences and composition — satisfied.** The positive count, strict
  margin, compact approximation and infinite-measure reduction each
  preserve the claimed conclusion. No missing premise remains.
- **Computation — inapplicable.** Only exact inequalities and analytical
  integrals are used. There is no numerical enclosure, capped iteration,
  computational test or failure exit to audit.
- **Reproduction — inapplicable to code.** There is no rerun claim,
  test harness or cache-based gate. The arithmetic and derivations are
  included here.
- **Source and verdict fidelity — satisfied for the extracts.** The notes
  support both the bound and the stated scope. There is no earlier
  verifier quotation to check. No external publication or standing is
  inferred. The verdict is written in full.

## Verdict

**refutation-failed.** The full written argument establishes the weighted
estimate and answers the printed question affirmatively, including measure
exactly $74$ and infinite measure. I found no unresolved mathematical step
within that scope. This review makes no sharpness, formal verification,
grade or tier assertion.
