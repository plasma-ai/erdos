---
name: problems/polynomials/E1039/claims/evidence/verify/whole_claim/report
title: "Problem 1039 — independent review of the written proof"
desc: |
  Review for Problem 1039. The assessment covers the unrestricted asymptotic
  and the exact guarantee at a zero.
created: 2026-12-22T04:55:01Z
updated: 2026-12-22T04:55:01Z
---

# Problem 1039 — independent review of the written proof

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), charged to refute the
whole argument. I had a fresh context, no authorship or collaboration on the
subject and no prior work using it. I did not see author working material,
advocacy, standing, other reviews or outside search results. No excluded
communication reached me.

**Subject.** Frozen 2026-12-22 04:37:38 UTC. Examination on 2026-12-22 UTC,
04:47:49 through 04:51:13. I read the supplied extraction of the
Statement in `wiki/problems/polynomials/E1039/_index.md` and the Claim in
`wiki/problems/polynomials/E1039/claims/2026_09_06_geng_qiu.md`. I checked
Geng and Qiu, *From log 2 to π/2: The Sharp Asymptotic Inradius of Polynomial
Lemniscates*, [arXiv:2609.06461v1](https://arxiv.org/pdf/2609.06461v1),
§§1–7, conclusion and references. The subject includes the sharp universal
radius for disks centered at a zero, the asymptotic infimum for unrestricted
centers, the proposed example, and the all-degree application to the question.

**Read set.** The allowed and actual mathematical and review inputs were the
private copies `subject.md`, `verification.md` and `geng-qiu.pdf` (the portions
above, pp. 1–17). I relied on the frozen extraction as supplied and made no
changes to it. I did not compare it to a live checkout. The abstract,
verification discussion, declarations, formalizations, linked sources and
other repository material were outside the review. The proof is identified
by immutable edition because no repository path for the PDF was supplied.
The independent arguments and witnesses are below. This is a written
mathematical review with no computational evidence, code or rerun steps.

## Restatement

For every integer $n\ge1$, take all monic complex polynomials $p$ with $n$
zeros in $|z|\le1$, counted with multiplicity. Write $\Omega_p=\{|p|<1\}$.
Let $\rho(p)$ be the supremum of radii of open Euclidean disks contained in
$\Omega_p$, with center anywhere in $\mathbb C$, and $R_n$ its infimum over
these polynomials.

- For each $p$ at least one of its zeros centers such a disk of radius
  $T_n=2^{1/n}-1$. No larger radius works universally with this restriction.
  In particular $\rho(p)\ge R_n\ge T_n>(\log 2)/n$ in every degree, and
  $nT_n\to\log 2$.
- For every $\varepsilon>0$ there is $N_\varepsilon$ such that for all
  $n\ge N_\varepsilon$ and every such $p$, $n\rho(p)\ge\pi/2-\varepsilon$.
  The model $z^n-1$ has $n\rho(z^n-1)\to\pi/2$. Thus $nR_n\to\pi/2$,
  equivalently $R_n=(\pi/2+o(1))/n$.

The word “largest” in the question causes no change. The nonempty open
sublevel set lies in $|z|<2$ by the product formula. Distance to its closed
complement is 1-Lipschitz, has positive maximum on $|z|\le2$, and vanishes
off the set. A maximizing point centers the open disk of that radius.
The closed-disk supremum is the same by shrinking. No minimizer over
polynomials is needed. The problem's inverse-degree lower bound is affirmative.
The asymptotic describes the worst case. For example $z^n$ has radius 1
for every $n$, also the upper bound for any $p$ by the Cauchy estimate
$1\le r^{-n}$ on an inscribed disk of radius $r$ about any center.
For $n=1$ every sublevel set is a unit disk, so $R_1=1<\pi/2$.

## Proof review and independent checks

### Finite product and sharp restricted radius (§2)

I checked the conjugations and the exponent of every paired factor. In
Lemma 2.1, for one factor with parameter $a$ in the open disk, put
$d=1-|a|^2$. The coefficient recursion on p. 3 follows by expanding the
geometric denominator. At step $k$ the identity

$$
|-a u_k+d t_{k-1}|^2+d|u_k+\bar a t_{k-1}|^2
=|u_k|^2+d|t_{k-1}|^2
$$

with $t_{-1}=0$ gives the telescoping norm identity. A finite input has
geometrically decaying $t_k$ eventually. The contribution of its omitted
tail for a general input to $\sqrt d\,|t_k|$ is bounded uniformly by the
tail's $\ell^2$ norm, from the very same finite identity. Thus the
coefficients $b$ of the finite Blaschke product have norm 1. As a second
check, the Taylor series converges absolutely on the unit circle. Each
factor has modulus 1 there. Integrating the squared modulus leaves just
$\sum |b_m|^2=1$ by Fourier orthogonality.

For $\lambda=B(0)$, $h=e_0-\bar\lambda b$, $S_m=\sum_j v_j^m$,
one has $\sum_m S_m h_m=\sum_j(1-\bar\lambda B(v_j))=n$ and
$\|h\|^2=1-|\lambda|^2$. All series converge absolutely in these pairings
since $|v_j|<1$. In the specified real inner product the second vector is
$\bar h$. Squaring the pairing and applying Cauchy–Schwarz gives (2.2),
since $\|S\|^2=\sum_{i,j}(1-\bar v_i v_j)^{-1}$. Repetitions are allowed.
For unit $u_j$, the log product $L$ has
$aL'=n^2-\sum_{i,j}(1-a\bar u_i u_j)^{-1}$, the sum being real by symmetry.
Taking $v_j=\sqrt a\,u_j$ bounds this by $-n^2a^n/(1-a^n)$.
Integration from zero by continuity proves (2.1), including $a=0$.

I tried to break the boundary reduction in (2.4). Arbitrary radial movement
can decrease the product. For $n=2$, $a=1/2$, $u_2=1$, moving $u_1$ from
$1/2$ to 1 decreases it from $9/16$ to $1/4$. The maximum modulus argument
means choosing a maximizing boundary point for each variable with the others
fixed. This works because the variable factors equal the squared modulus of
a polynomial in that variable. Iterating gives a boundary tuple with at least
the initial product. Dividing out the diagonal $(1-a)^n$ there is legitimate.
This existential reading is all the proof uses.

With $\lambda=e^\gamma$, $a=\lambda^{-2}$, $\eta=\lambda-\lambda^{-1}$,
the surplus in the factor comparison is
$2-a-|u_i|^2-|u_j|^2+a|u_i u_j|^2$, equal to the stated nonnegative
defect expression. The squared modulus over unordered pairs uses each
ordered off-diagonal factor exactly once. The extra factor is
$\lambda^{n(n-1)}$, giving (2.3) because
$\lambda^{n-1}(1-a^n)/(1-a)=\sinh(n\gamma)/\sinh\gamma$.
Scaling the variables by $A_0>0$ adds $A_0^{n(n-1)}$.

For $t>0$ put $A=1+t$. In Proposition 2.3 expansion of the crossed factors
gives the difference $-(z_i-z_j)(w_i-w_j)$ from the diagonal pair.
With $X=|z_i-z_j|$, $Y=|w_i-w_j|$, the slack in the squared pair
bound against $(XY+t^2)^2$ equals $t^2(\sqrt A X-Y/\sqrt A)^2$.
The two regularizers $t/\sqrt A$ and $t\sqrt A$ correspond to the same
$\lambda=\sqrt A$ at scales 1 and $A$. Including all $n$ diagonals yields

$$
\left(\prod_i |p(w_i)|\right)^2
\le t^{2n} A^{2n(n-1)}
\left(\frac{1-A^{-n}}{1-A^{-1}}\right)^{2n}=(A^n-1)^{2n}.
$$

At $t=0$ the left side vanishes. Empty pair products work at $n=1$.
The model with zeros $\zeta_j^n=1$ and $w_j=A\zeta_j$ realizes equality.

If every zero-centered open disk of radius $T_n$ failed, one bad point
per index would give $t=\max |w_i-z_i|<T_n$ by finiteness, so the product
would be both at least 1 and strictly below 1. Conversely for the model,
$2^{1/n}\zeta_j$ lies on the level 1 exactly $T_n$ away from each respective
zero. This defeats every larger proposed universal radius. Symmetry gives
inclusion at every model zero, as also used in Figure 1. Finally
$T_n=\exp((\log 2)/n)-1$ gives the strict lower bound by convexity and
the limit by differentiation at zero.

## Weakest steps

### 1. From small disks to a uniform complex logarithm (§§3–4)

Fix $C>0$, $q=C/n$ and assume $\rho(p)\le q$. Completing the square gives

$$
n^{-1}\sum|z-z_j|^2=|z-\mu|^2+1-V,\qquad
V=n^{-1}\sum(1-|z_j|^2)+|\mu|^2,\qquad \mu=n^{-1}\sum z_j .
$$

For $|z-\mu|^2<V$ the product of the squared distances is below 1 by
arithmetic–geometric mean. Thus $0\le V\le q^2$, also when $V=0$.
A single outlying root cannot evade this average, since every radial
defect is nonnegative and their squared-radius defects sum to at most
$C^2/n$. This gives $|z_j|\ge r_0=\sqrt{1-C^2/n}$ when $n>C^2$.

On that open zero-free disk $h=\log|p|$ is harmonic by the real parts of
the factor logarithms, $h(0)\le0$, and $M(s)=\max_{|z|\le s}(-h(z))$
is nonnegative and nondecreasing. For $0\le a<b<r_0$, $d=b-a>q$,
$|z|\le a$, the radius bound alone does not exclude a disk of radius $q$.
Instead for each $0<\eta<d-q$ there is $w\in B(z,q+\eta)$ with $h(w)\ge0$.
Harnack on $B(z,d)$ applied to $U=h+M(b)\ge0$ gives

$$
U(z)\ge\frac{d-q-\eta}{d+q+\eta}U(w)
\ge\frac{d-q-\eta}{d+q+\eta}M(b).
$$

There is no division by $U(z)$ or $M(b)$. Letting $\eta$ decrease to zero
gives $M(a)\le 2q M(b)/(d+q)$ as in (3.4), even with varying $w$.
Under (3.5), $r_0\ge7/8$, $q\le1/256$.
For $|z|\le3/4$ the same choice of $w$ for small $\eta$ gives
$-h(z)\le h(w)-h(z)\le n(q+\eta)/(r_0-3/4)$ by the triangle inequality
and $\log(1+x)\le x$. Hence $M(3/4)\le8C\le16C$.

Each contraction over $3q$ halves the bound. Starting at $3/4$, the
radii after $\lfloor n/(4C)\rfloor$ and $\ell=\lfloor n/(12C)\rfloor$
steps are respectively at least 0 and $1/2$. Thus
$\sum(1-|z_j|)\le-h(0)\le b_n=16C\,2^{-\lfloor n/(4C)\rfloor}$
and $M(1/2)\le E=16C\,2^{-\ell}$. The first inequality uses
$1-t\le-\log t$ for each positive modulus.

The angular information requires more than radial closeness. The analytic
logarithm $G=-\sum\log(1-z/z_j)$ with $G(0)=0$ has coefficients $A_k/k$
for $A_k=\sum z_j^{-k}$, and $e^{-G}=p/p(0)$. On $|z|<1/2$,
$\Re G=h(0)-h(z)\le E$. For any holomorphic $f$ on $|z|<R$ with
$\Re f\le M$, $M>0$, vanishing to order at least $m\ge1$, the quotient
$f/(2M-f)$ is analytic, of modulus at most 1 by subtraction of squared
moduli, with the same vanishing. Schwarz and inversion give
$|f|\le2M\theta/(1-\theta)$, $\theta=(|z|/R)^m$. For $G$ take $m=1$,
so $|G|\le6E$ up to $3/8$. This proves the Borel–Carathéodory instance
without an extra premise. Cauchy yields
$|A_k|\le96Ck(8/3)^k2^{-\ell}\le96Ck(2/3)^K$ for $1\le k\le K$
because $K=\lfloor n/(24C)\rfloor$ and $\ell\ge2K$.

I tested whether an uncontrolled tail of the logarithm contributes a
factor of $n$ near the circle. Set $R=1-b_n$, $m=K+1$ and
$T=-zG'/n$. For $|z|<R$, this is the mean of $-u/(1-u)$ with
$u=z/z_j$, each of real part $1/2-(1-|u|^2)/(2|1-u|^2)\le1/2$.
Let $P$ be the first $K$ terms of $G$ and $L=-zP'/n$. On $|z|\le1$,

$$
|P|\le E_n=96CK(2/3)^K,\qquad
|L|\le e_n=96CK(K+1)(2/3)^K/n .
$$

The tail $H=T-L$ vanishes to order at least $m$. Apply the quotient
bound with $M=1/2+e_n$. At $r=e^{-1/n}<R$ eventually,
$\sigma=(r/R)^m\to e^{-1/(24C)}<1$ since $n|\log R|\le nb_n/(1-b_n)\to0$.
Already for $|z|\le r$ this gives

$$
|H(z)|\le (1+2e_n)\frac{\sigma}{1-\sigma}(|z|/r)^m,
$$

slightly stronger than the paper's $B_n$ bound. Integrating
$z(G-P)'=-nH$ along $tz$ costs only $n\int_0^1 t^{m-1}\,dt=n/m\le24C$.
The origin follows directly by vanishing. Thus for all $a>1$ at once,
$|z|=e^{-a/n}$ gives (4.3), since $m/n>1/(24C)$ and $E_n,e_n\to0$.
Both the threshold and the constant $D$ can depend on $C$ alone.

### 2. Reflection and the physical disk (§5)

For any sequence of degrees tending to infinity under this fixed bound,
the phases $\xi_n=z_{1,n}/|z_{1,n}|$, $\omega_n=|p_n(0)|/p_n(0)$
are defined eventually. Write $Q_n(w)=\omega_n p_n(\xi_n e^{w/n})$.
For $w=-a+iy$ with $a\ge2$, $Q_n=|p_n(0)|e^{-G(\xi_n e^{w/n})}$.
The prefactor tends to 1 by (3.6), and the modulus is at most $e^{1+D}$
eventually, independently of $y$.

The critical issue is that the roots might all be strictly inside the
circle. Write $z_{j,n}/\xi_n=r_j e^{it_j/n}$ and $s_j=n\log r_j$,
so $-\eta_n\le s_j\le0$, $\eta_n=nb_n/(1-b_n)\to0$. Dividing a squared
factor by $e^{x/n}$ gives
$2r_j[\cosh((x-s_j)/n)-\cos((y-t_j)/n)]$ for $w=x+iy$. Multiplication
gives $|S_n|^2$ with $S_n=e^{-w/2}Q_n$. Each factor grows weakly with
$|x-s_j|$, even if initially zero. For $|x|\le a$ that distance is at
most $a+\eta_n\le|-a-2\eta_n-s_j|$. For $x\ge0$ also
$|-x-s_j|\le|x-s_j|$. Thus (5.3) and (5.4) follow without multiplying
$n$ relative errors or dividing by a possibly tiny factor.

For $|x|\le R$ choose $a=\max(R,2)$. Comparing to $-a-2\eta_n$ gives
$|Q_n|\le e^{R/2+(a+2)/2+1+D}$ once $\eta_n\le1$. This supplies local
boundedness and Montel gives an entire subsequential limit $F$. The
bound persists on full strips by evaluation at each point. The moving
zero $s_1\to0$ gives $F(0)=0$. At fixed $x\ge0,y$, both left-hand
comparison points in (5.4) converge to $-x+iy$ inside a fixed compact
set. Squeezing the moduli gives $|F(x+iy)|=e^x|F(-x+iy)|$, also for
negative $x$ by reversal. For $a\ge2$ use $|e^u-1|\le|u|e^{|u|}$ and
(4.3) at each fixed $-a+iy$ to obtain
$|F(-a+iy)-1|\le D e^{D+1/(24C)}e^{-a/(24C)}$ for every $y$.
This does not need uniform convergence along an unbounded line.

An exponential coordinate can distort a disk. For a fixed closed disk
$K$ in $\{|F|<1\}$ use $\psi_n(w)=n\log(1+w/n)$ instead. For
$2|w|<n$, summing the log series from order two bounds the remainder by
$|w|^2/(2n(1-|w|/n))\le|w|^2/n$. A fixed larger compact set therefore
contains $\psi_n(K)$ eventually. Uniform convergence there and uniform
continuity of $F$ give $Q_n\circ\psi_n\to F$ uniformly on $K$. Since
$\max_K|F|<1$, the identity
$Q_n(\psi_n(w))=\omega_n p_n(\xi_n(1+w/n))$ transfers a disk of radius
$r$ to one of exactly $r/n$ for all sufficiently large subsequence
indices. For $r=0$ the lower bound is automatic.

### 3. The slope, tangent and strict sign (§6)

Work now with any entire $F\not\equiv1$ bounded on full vertical strips,
having the uniform left estimate $|F(x+iy)-1|\le K_0 e^{\delta x}$ for
sufficiently negative $x$, $\delta>0$, and the reflection of (5.11).
For $h=F-1$ let $M(x)=\sup_y|h(x+iy)|$. It is finite by strip boundedness
and positive by the identity theorem, since vanishing on a vertical line
would force $F\equiv1$. Three-lines applies on every closed vertical strip
by entire continuity and boundedness there. Hence $\phi=\log M$ is finite
convex, with $\phi(x)\le\delta x+O(1)$ at the left and
$\phi(x)\le x+O(1)$ at the right. For the latter, reflection bounds
$|h(x+iy)|\le1+e^x(1+K_0e^{-\delta x})$ for large $x$.

Independently, for every finite interval $[u,v]$, its secant slope lies
in $[\delta,1]$. Compare by convexity to a preceding interval $[t,u]$
as $t\to-\infty$ and a following interval $[v,t]$ as $t\to+\infty$,
using the two upper bounds with their respective signs. Let $\lambda$
be the infimum of all secant slopes. For fixed length $d>0$, the slope
over $[x,x+d]$ is at least $\lambda$ and, once far enough left, at most
the slope of any one chosen interval within $\epsilon$ of the infimum.
This gives (6.1) also for negative increments by reversing the interval.
It agrees with the paper's anchor argument, whose lower comparison slope
over $[2x-x_0,x]$ is indeed $2a(2x-x_0)-a(x)$. The bound $\delta>0$
prevents a constant tangent.

For $x_j=-(j+1)$, $m_j=M(x_j)>0$, choose $y_j$ realizing at least
$1-1/(j+2)$ of this supremum in modulus. Then $m_j\to0$, and
$H_j(w)=h(x_j+iy_j+w)/m_j$ obeys

$$
|H_j(w)|\le\exp(\phi(x_j+\Re w)-\phi(x_j)).
$$

On $|\Re w|\le R$ convexity bounds the exponent by the larger endpoint
value, and these converge to $\pm\lambda R$. Thus Montel supplies a
locally uniform subsequential limit $H$, with $|H(0)|=1$ and pointwise
$|H(w)|\le e^{\lambda\Re w}$. The entire function $e^{-\lambda w}H(w)$
is constant by Cauchy's first coefficient estimate on arbitrarily large
disks about every point. Therefore $H=c e^{\lambda w}$, $|c|=1$.

Choose real $\tau$ with $c e^{i\lambda\tau}=-1$. For $0\le r<\pi/2$,
$\Re H(i\tau+z)\le-\eta$ on $|z|\le r$, where
$\eta=e^{-\lambda r}\cos(\lambda r)>0$ since $0<\lambda\le1$.
Local uniform convergence gives $\Re H_j\le-\eta/2$ and $|H_j|\le B$
there after translation, for example $B=1+e^{\lambda r}$.
For $0<m_j<\eta/B^2$ the squared modulus of
$F(x_j+i(y_j+\tau)+z)$ is bounded by
$1-\eta m_j+B^2m_j^2<1$. This proves the closed-disk assertion (6.2)
at the original strict level.

## Strongest attack

I tested whether vertical maximizers might escape to infinity, destroying
the nonzero tangent or the transfer. This is a real obstruction to a proof
requiring attainment. Put $a=1/(1+\sqrt2)$, $b=1-a$ and
$F(w)=(1-e^{aw})(1-e^{bw})$. This function satisfies all three hypotheses
of Theorem 6.2. Each factor has the reflection with exponent $a$ or $b$,
their sum is 1, and the left bound holds with $K_0=3$, $\delta=a$.
At each fixed $x$ the triangle bound on $|F-1|$ is $e^{ax}+e^{bx}+e^x$.
For equality the three terms $-e^{aw},-e^{bw},e^w$ must align, requiring
both $ay$ and $by$ to be odd multiples of $\pi$, impossible for
$b/a=\sqrt2$. Yet the bound is the supremum. Write
$(1+\sqrt2)^{2k+1}=p_k+q_k\sqrt2$. Both integers are odd by multiplication
by $3+2\sqrt2$ starting at $(1,1)$, and $p_k-\sqrt2 q_k\to0$ by conjugation.
At $y=\pi q_k/a$ both phases approach $-1$, so the three terms approach
alignment.

The attack fails because relative approximation suffices. The full-strip
bounds are independent of all vertical translations. Compactness is needed
only in the translated variable. A second danger is loss of the strict
margin as $m_j\downarrow0$. The original polynomials need not approximate
$F$ on those drifting disks simultaneously. For each $r$ one first fixes
one sufficiently large but finite $j$ within the limit function. The disk
and its positive gap are now fixed before applying Lemma 5.4. At the
endpoint the margin really can vanish. For $F=1-e^w$, $|F|<1$ requires
$e^x<2\cos y$, so a closed disk of radius $\pi/2$ cannot fit. The proof
takes radii strictly below that endpoint throughout.

## Composition, optimality and application (§7 and conclusion)

Failure of the uniform lower statement at any one positive $\varepsilon$
would give arbitrarily large degrees and polynomials with
$n\rho<\pi/2-\varepsilon$. A nonpositive right side is impossible.
Otherwise take $C=\pi/2$ and a subsequence with $n\rho\to L\le\pi/2-\varepsilon$
by boundedness. A further subsequence has the first limit above and retains
$L$. In applying Theorem 6.2, strip boundedness uses (5.6) from the cited
Proposition 5.2, omitted from the short list of equation numbers on p. 15.
The other inputs are (5.5), (5.7) and (5.11). Any one $r$ between $L$ and
$\pi/2$ now contradicts Lemma 5.4. Thus the eventual bound holds for
every configuration and gives $\liminf nR_n\ge\pi/2$.

For $z^n-1$, the origin is excluded, and expanding at $z=s e^{i\theta}$,
$s>0$, gives $s^n<2\cos(n\theta)$. A disk cannot cross lobes through
the origin. More precisely $z^n$ stays in the open right half-plane,
so the continuous principal root divided by $z$ takes values in the
finite set of $n$th roots of unity. It is constant on the connected disk.
That rotation puts the whole disk in $|\theta|<\pi/(2n)$.

Independently maximizing the boundary height to power $n$ reduces to
$2\cos(n\theta)\sin^n\theta$ on $[0,\pi/(2n)]$ by symmetry. Its derivative
is $2n\sin^{n-1}\theta\cos((n+1)\theta)$, changing sign at
$\alpha_n=\pi/(2(n+1))$. The maximum is $2\sin^{n+1}\alpha_n$.
The paper's inequality gives the same value by concavity of sine and
arithmetic–geometric mean on the sines of $\pi/2-n\theta$ and $n$ copies
of $\theta$, with equality at $\alpha_n$. Hence all interior heights have
modulus below $H_n=(2\sin\alpha_n)^{1/n}\sin\alpha_n$, including angle
zero. A disk's vertical projection has length twice its radius, whatever
its center, so $R_n\le\rho(z^n-1)\le H_n$. As
$n\sin\alpha_n\to\pi/2$ and $\log(2\sin\alpha_n)=-\log n+O(1)$,
$nH_n\to\pi/2$. This gives the matching limsup, squeezes the example
itself, and excludes any larger universal asymptotic coefficient. It does
not show exact minimization by the example in finite degree. The independent
finite product bound above handles every degree of the inverse-degree question.

## Premises and reading depth

**Local dependencies.** I found no native claim used as a premise, including
in the consequences. The two extracted wiki passages define the question
and target. Their quantities are well-defined as checked above. There is
no standing row to check at filing, no pending promotion, no batch order
and no unresolved mathematical antecedent. The small-inradius condition
is a temporary hypothesis in the contradiction.

**Source proof.** Proof verified in the supplied Geng–Qiu v1 for the
mathematical deductions reviewed here. In detail, §2, Lemmas 2.1–2.2,
Proposition 2.3 and Corollary 2.4 supply the restricted and all-degree
bounds. Under (3.1), with (3.5) where required, §3 Lemmas 3.1–3.2 and
Propositions 3.3–3.4 supply (3.6), (3.7), (3.9). §4 Lemmas 4.1–4.2 and
Proposition 4.3 give (4.3). §5 Lemma 5.1, Propositions 5.2–5.3 and
Lemma 5.4 give strip bounds, the left estimate, reflection and transfer.
§6 Lemma 6.1 and Theorem 6.2 give (6.2). §7 proves Theorem 1.1 of §1.
The arguments, hypotheses and interfaces for each are above. I did not
take the source's own theorem as a premise for its proof.

**Classical facts.** Claims checked at statement depth against the six
supplied statements in the final paragraph of the frozen “Written proof
and premises” section, in order. I took those statements as granted and
did not inspect separate literature proofs.

1. For nonnegative harmonic $U$ in a disk of radius $d$, at distance
   $s<d$ the value lies between $(d-s)/(d+s)$ and $(d+s)/(d-s)$ times
   its central value. The upper comparison in Lemma 3.2 uses
   $U=h+M(b)$ and $s<q+\eta<d$.
2. Holomorphic modulus bounded by $M$ on a radius $R$ disk gives Taylor
   coefficient bound $M/R^k$ at its center. Proposition 3.4 uses
   $M=6E$, $R=3/8$. The same estimate justifies the leading coefficient
   check and the bounded entire function argument above.
3. Under that disk bound a zero of order at least $m$ at the center gives
   $M(s/R)^m$ at distance $s<R$. Lemma 4.1 uses the quotient with bound
   1. Proposition 4.3 also applies the estimate to $H$ on the smaller
   disk with bound $B_n$, extending to the edge by continuity.
4. Local boundedness of holomorphic families gives subsequences converging
   uniformly on compact sets to holomorphic limits. In Proposition 5.2
   and Theorem 6.2 the domain is the entire plane and the strip estimates
   provide the required bounds.
5. Interior accumulation of zeros on a connected domain forces a
   holomorphic function to vanish identically. Theorem 6.2 applies it to
   $F-1$ on the plane at any putative line of zeros.
6. For bounded holomorphic functions on vertical strips continuous up to
   the edges, the line supremum is bounded by the edge suprema raised
   to the linear interpolation weights. For $F-1$ on $[x_1,x_2]$ in
   Theorem 6.2 these are $(x_2-x)/(x_2-x_1)$ and $(x-x_1)/(x_2-x_1)$.
   Both suprema are positive, allowing logarithms.

For the maximum modulus steps, an interior maximum of a nonconstant
holomorphic function is impossible. At a nonzero value take a direction
aligning the first nonconstant Taylor term with that value, increasing the
modulus for sufficiently small displacement. If all higher terms vanish,
use the identity theorem. A maximum of zero is immediate. The disk
applications have continuity on the closed disk. The other elementary
inputs are ordinary real and complex calculus, compactness, power series,
Cauchy–Schwarz and arithmetic–geometric mean. The latter two follow from
positivity of squared norms and concavity of log for positive inputs
respectively, with zero factors handled directly.

**Source limits.** The historical attribution in the frozen Claim agrees
with v1 p. 1 and reference [1] on p. 17, which identifies Problem 3,
p. 134 of the 1958 paper. The original and all other referenced works
[1]–[8] were unread beyond the bibliographic entries and the supplied
paper's discussion. I cannot independently certify the primary historical
attribution, priority, public posts or formal results. No such claim is
needed for the mathematics. In particular §2 proves its product inequality
without appealing to the cited posts or code.

## Checklist verdicts

1. **Quantifiers and scope — clear.** No “almost all” upgrade. The finite
   guarantee holds for each polynomial. The asymptotic uses one threshold
   per loss and all larger degrees. Repetitions, $n=1$, strict levels and
   $r=0$ are accounted for. Dropped density exceptions are inapplicable
   because no density statement occurs.
2. **Circularity — clear.** No equivalent conclusion is assumed. Induction
   presupposing termination is absent. The contractions have explicit
   finite step counts and the compactness argument uses only the assumed
   countersequence.
3. **Model and convention changes — clear.** No relaxed or averaged limit
   stands in for the polynomials. The variance and logarithmic derivative
   inequalities are exact. The affine transfer and lobe rotation preserve
   the claimed geometry. Model-class classification or novelty by syntactic
   resemblance is inapplicable. The entailment for the actual disks was
   checked directly.
4. **Finite and statistical overreach — clear.** No finite verification,
   probabilistic argument or heuristic averaging is used for a universal
   result. Correlated sampling is inapplicable. Figures are illustrative.
5. **Uniformity — clear.** Infinite-family bounds come from estimates in
   $C,n$ independent of the zeros, with strip size specified separately.
   Full-line bounds precede the suprema. Transfer needs only one fixed
   compact disk for each fixed $r$. No degree threshold uniform in $r$ is
   inferred.
6. **Extremal conclusions — clear.** Computed in actual radii and $n$ times
   radii. The zero-centered obstruction is exact, both unrestricted limits
   follow by squeezing, and the proof needs neither a minimizing polynomial
   nor attainment of a line supremum.
7. **Consequences and composition — clear.** Each implication, including
   optimality, the little-oh form and the all-degree answer, was checked.
   The hypotheses on the polynomial family, zero-free disks, compact sets,
   line bounds and realizable example are present. No unproved component
   or missing inventory property is needed.
8. **Computation — inapplicable.** There is no numerical routine, certified
   bracket, periodic window, iteration cap, harness input or failure exit
   on which the proof relies. Derivations are exact.
9. **Reproduction — inapplicable.** No rerun claim, computational coverage,
   cached gate or reconstruction from stored success occurs in the
   mathematical subject. No distinct computational batch leg applies.
10. **Source and verdict fidelity — clear for the supplied mathematics.**
    Source limits, in particular secondary historical support, are above.
    Verifier quotations are inapplicable in this extraction. No prior
    ruling was supplied or inferred. The verdict below is spelled in full.

## Verdict and grading

**refutation-failed** for the complete written argument, including the
exact universal radius at a zero, the sharp asymptotic lower and matching
upper bounds, and the all-degree inverse-degree conclusion of Problem 1039.
I found no unresolved essential mathematical step. The boundary choice in
(2.4) and the use of (5.6) in the application are clarified above.
This verdict covers the supplied mathematical text only, with the stated
source limits. Independent grading of the report and its isolation remains
for a distinct grader.
