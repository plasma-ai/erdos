# Auxiliary arguments for the written claim

These are proposed mathematical substitutions for specific source
dependencies. Test each statement at its actual use. They do not
supply the remaining steps in Zhang or Dahlke.

## Length and existence

A polynomial inverse at a point of local degree $k$ is locally an
analytic coordinate in the $k$th root of the target displacement.
Consequently inverse images of compact analytic arcs, split at
critical values, have finitely many rectifiable branches. Their
endpoint speeds have at worst integrable order $1/k-1$. On regular
pieces integrate the absolute derivative of the normal projection.
At fixed angle this counts preimages integrated over height by
one-dimensional change of variables on monotone intervals. Constant
pieces affect only a null set of heights. At fixed point integration
over angles of length $\pi$ gives twice the speed. Counting distinct
intersections therefore yields the factor $1/2$ in the length
formula (2.9), since shared endpoints affect a null set of lines.
Apply first to compact truncations for unbounded branches.

A real line meets a monic degree-$n$ lemniscate in at most $2n$
points by substitution. On bounded coefficient sets all curves are
in one disk by dominance of the leading term. For coefficients tending
to a limit the number on a fixed transverse line avoiding singular
points stabilizes by simple-root persistence and compactness.
Exceptional lines have measure zero, by the projection argument
(critical heights have measure zero) and finiteness of singular points.
Dominated convergence gives continuity. For $n>1$ and root diameter
$D>0$, at a curve point at least one root is at distance $\ge D/2$,
so some other distance is $\le(2/D)^{1/(n-1)}$. The union of $n$
disks with that radius and the line-count bound give length at most
$2\pi n^2(2/D)^{1/(n-1)}$. Thus after centering, a maximizing sequence
has bounded roots, hence a convergent subsequence. This uses diameter,
which is invariant under translation. Degree one has length $2\pi$.

For equality one needs the critical-value condition on **every**
maximizer. In the §16 variation at an off-level critical point,
check that the remainder divided by $p'$ has an actual pole there and
no pole along the curve. For a holomorphic motion with initial
velocity $V$ on a neighborhood of the curve, differentiating the
arclength element in the two Wirtinger variables gives mixed
derivative $|V'|^2 ds/4$ at zero. This follows by expanding the
modulus of the spatial derivative $1+tV'+O(t^2)$, uniformly on the
compact curve. A rational velocity with a pole cannot have derivative
vanishing on an arc. Check that the variation indeed gives the entire
level set, including singular fibres. If all critical values coincide
at $v$, the distinct roots of $p-v$ with multiplicities $m_i$ account
for $\sum_i(m_i-1)=n-1$ zeros of $p'$, so there is one distinct root.
Unit $v$ gives exactly the proposed translation and rotation family.

## Exterior identities and capacity

For a univalent exterior map $f(w)=w+b_0+\sum_{j\ge1}b_jw^{-j}$,
the positively oriented image of $|w|=r>1$ surrounds nonnegative
area. Integrating $\bar f\,df/(2i)$ gives
$\pi(r^2-\sum j|b_j|^2r^{-2j})$. Decrease $r$ to one for Lemma 2.7.

If the critical values are in the closed unit disk, solve
$p(f(w))=w^n$ by the branch asymptotic to $w$. Properness and
absence of exterior critical values give continuation. One turn
in the target permutes the sheets cyclically by the large-circle
expansion, so $n$ turns give trivial monodromy. Two points of equal
image differ by an $n$th-root rotation and the distinct rotations
give distinct branches by local uniqueness and their germs at
infinity. The derivative has a normalized holomorphic square root
on the exterior including infinity. On $|w|=r$ the integral over
angle of the squared modulus of this root is the length for the
scaled polynomial $r^{-n}p(rz)$. The parametrization sees each
regular sheet once. Continuity just proved and Parseval as $r$
decreases to one give square-summable Laurent coefficients and
the boundary identity (2.3). Radial convergence is then in $L^2$.
For a polynomial weight $B$, the multiplier $w^{-\deg B}B(f(w))$
is bounded near the circle and extends across all regular angles.
The product converges in $L^2$ by splitting off the difference of
the square roots and applying dominated convergence against the
limiting square modulus to the multiplier difference. This justifies
the weighted identity by change of variables on regular sheets.

For $0<\alpha<\pi$ put $s=\sin(\alpha/2)$. The rational function
$w(sw+1)/(w+s)$ has unit-circle trace $(1+sw)/(1+s/w)$, precisely
the arc of angles $[-\alpha,\alpha]$ by the tangent from zero to
the circle of center one and radius $s$. The other preimage of the
same value is $-(sw+1)/(w+s)$, inside the disk for $|w|>1$ since
$|w+s|^2-|sw+1|^2=(1-s^2)(|w|^2-1)$. Both preimages of a boundary
value lie on the boundary. The exterior image is open and relatively
closed in the connected spherical arc complement by compactness and
the boundary description, hence is that complement. Its leading
coefficient $s$ is the capacity by Saff's exterior-map formula.
The point and full-circle cases follow directly. Apply similarities
by scaling the leading coefficient.

## Boundary constant and coefficient inequality

For (3.17) only the constant after the leading singularity is needed.
Let $x=1/n$ with $n>1$, $a=(1+x)/2$, $b=1-a$ and
$\epsilon=(1-r)/(2\sqrt r)$. Integrate the squared modulus of
$(1-re^{i\theta})^{-a}$ using the binomial series on one hand
and $t=\sin(\theta/2)$ on the other. This gives
$$
2\pi\,{}_2F_1(a,a;1;r^2)=
4(4r)^{-a}\int_0^1(t^2+\epsilon^2)^{-a}(1-t^2)^{-1/2}\,dt.
$$
Subtract the same prefactor times the integral of the first factor
alone from zero to infinity. The removed quantity equals
$r^{-1/2}(1-r)^{-x}B(1/2,x/2)$. Directly parametrizing
$z^n=1+e^{it}$ gives length $2^xB(1/2,x/2)$, so the removed
quantity differs from this length times $(1-r^2)^{-x}$ by
$O((1-r)^{1-x})$. In the residual the bracket at zero is
$O(t^2)$, the singularity at one is integrable and the tail is
dominated by $t^{-1-x}$. Dominated convergence and $u=t^2$ give
$$
2^{-x}\left(\int_0^1 u^{-1-x/2}((1-u)^{-1/2}-1)\,du-2/x\right)
=2^{-x}B(-x/2,1/2)=2\pi\Gamma(-x)/\Gamma(b)^2.
$$
The first identity continues the beta integral by integrating its
constant term separately. The second is gamma duplication. This
argument uses no convention for hypergeometric connection symbols.

For Lemma 9.4 let $P$ be monic of positive degree with constant
term of modulus one. Replace each factor $z-\lambda$ with
$|\lambda|>1$ by $1-\bar\lambda z$. Boundary moduli are unchanged
and the leading and constant coefficient moduli become $J,J^{-1}$,
where $J$ is the product of exterior moduli. Parseval gives squared
coefficient norm at least $J^2+J^{-2}$. Multiplicities and roots
on the unit circle cause no change.

## Cubic strictness

In the two-distinct-value case of Dahlke normalize to
$z^3-3c^2z+b$ with $b\le0$ real. The two unit-modulus equations imply
$b\Re(2c^3)=0$ and $b^2+4|c|^6=1$. For $b=0$ rotate, otherwise
choose the sign of $c$, to write $2c^3=i\sin\phi,b=-\cos\phi$,
$0<\phi\le\pi/2$. The opposite choices of square-root ray in the
Joukowski substitution give the same images under $u\mapsto1/u$.
The substitution $s=2t/(1+t^2)$ has
$dt/(1+t^2)=|ds|/(2\sqrt{1-s^2})$ on each half of the ray.
Use the estimates only at $\cos(\phi/2),\sin(\phi/2)<1$.
For $\lambda=\tan(\phi/4)>0$ the tail in the half-angle integral
from $1/\lambda$ to infinity is bounded below by
$3\lambda^{1/3}-(2/7)\lambda^{7/3}$ by integrating
$u^{-4/3}(1-2u^{-2}/3)$. Combining with
$\arctan\lambda<\lambda$ in the last estimate leaves a residual
bracket below $(6\lambda^4-50\lambda^2)/7<0$ after the model term
scaled by $(1-\lambda^4)^{1/3}$. Reconstruct the inequalities in
Dahlke through this step, since a weak cubic maximum alone does not
give the equality characterization.
