# From variable order to exact order

## Scope and provenance

For an asymptotic basis $A$ of natural numbers, allow repetitions.
Variable order at most $r$ means every sufficiently large integer is a
sum of at most $r$ members. Exact order is the **least** fixed length
that represents all sufficiently large integers, when such a length
exists. We show that for $r\ge2$ the largest finite exact order $h(r)$
among these bases exists and
$$
\lim_{r\to\infty} h(r)/r^2=1/3.
$$
We do not impose that the least variable order be $r$.

[Colin Snyder's report](https://www.starfleetmath.com/solutions/f1d1ef78-ae72-45c9-9990-17012d60f244)
for his 15 July 2026 claim credits GPT 5.6 in the associated
[submission](https://www.erdosproblems.com/forum/thread/336/proof-claims#proof-claim-32).
The report outlines a transfer, a small-doubling inverse argument and
a two-generator area bound. The
[associated archive](https://www.starfleetmath.com/downloads/verify/erdos-336/erdos-336-solution.zip)
(F-160, 12 July 2026) also suggests using a piecewise Bohr set and
identifies the periodic construction below as Plagne's. Grekos's
lower coefficient is prior work. The following is a separate written
argument for the same mathematical conclusion. In particular we use
a large sumset at scale proportional to $r^2$ to find a narrow character,
then work in a compact quotient of its lift. This bypasses the report's
endpoint classification. We assume no result from that report or code.

Write $jD$ for a sum of $j$ copies of a set, with $0D=\{0\}$.
All compact groups below are metrizable and abelian. Write
$\mathbb T=\mathbb R/\mathbb Z$.

## A growth estimate

Let $B$ be a compact subset of a compact group $K$ with normalized
Haar measure $b>0$. Suppose $0\in B$ and $B$ generates a dense
subgroup. For nonempty compact $A$, if $A+B\ne K$ then
$$
|A+B|\ge |A|+b/2,                                             \tag{1}
$$
where bars denote Haar measure.

Here is a proof. Suppose the inequality fails and put $C=A+B$.
Starting with $A_0=A,B_0=B$, we may replace a pair $U,V$ by
$$
U'=U\cup(V+t),\qquad V'=V\cap(U-t)
$$
whenever $|V'|>0$. Both are compact, the sum of measures stays fixed
and $U'+V'\subset U+V$. In particular $|U'|\le|C|$ by translating
$U'$ by any member of $V'$, so $|V'|>b/2$. At each step take a gain
$|U'|-|U|$ at least half the supremum of allowed gains if positive.
If there is no positive gain keep the pair unchanged. These gains
tend to zero by bounded monotonicity.

Set $U=\bigcup A_i$, $V=\bigcap B_i$, $v=|V|\ge |A|+b-|C|>b/2$.
Then $|U|=|A|+b-v$ and $U+V\subset C$. For each $t$,
$|(V+t)\cap U|$ equals either zero or $v$. Indeed the corresponding
intersection measures for the successive pairs converge to this
one by convergence in measure. A value strictly between zero and $v$
would permit gains bounded away from zero at every late step.
Consequently for almost every pair $y,z\in V$ the indicators of
$U-y$ and $U-z$ agree almost everywhere, by integrating first in $V$
for fixed $t$, then applying Fubini.

The group $H$ of translations preserving $U$ modulo null sets is
closed by continuity of translation in $L^1$. Fixing one such typical
$y$ shows $V$ lies almost everywhere in $y+H$. Thus $|H|\ge v$,
so $H$ has finite index and is open. On each $H$-coset, $U$ is
null or conull by averaging its indicator over $H$. Write $P$ for
the union of the conull cosets. The closed set $C$ contains $P+y$
since it contains $U+y$. As $C$ is proper and $P$ is nonempty
($|U|>0$ if $|A|>0$, while $|A|=0$ already gives $|C|\ge b$),
there exists $z\in B$ such that $P+z$ is not contained in $P+y$.
Otherwise every $z-y$ stabilizes $P$ by equal measure, and these
differences generate densely since $0\in B$. On a coset of $P+z$
outside $P+y$, the set $A+z\subset C$ has measure at least
$|H|-(b-v)$ because $A\subset U$. Hence
$|C|\ge |U|+|H|-(b-v)\ge |A|+v$, a contradiction.
In particular at most $\lceil 2/b\rceil+1$ copies of $B$ sum to $K$,
by applying (1) successively.

## A triangle bound

Suppose a full lattice in the plane has translates of the closed
triangle $x,y\ge0,\ x+y\le H$ covering the plane. Its covolume is
at most $H^2/3$. In each coset choose the point in the nonnegative
quadrant minimizing first $x+y$, then $x$. This exists by the covering
and discreteness. A point is rejected exactly when one can subtract
a lattice vector positive in that lexicographic order and remain
in the quadrant. The chosen region therefore lies in the triangle
and is downward closed. It is measurable by this countable exclusion
rule, and has area the covolume by partitioning into lattice translates
of pieces in a fundamental parallelogram.

Vectors $(a,-u)$ with $u\ge0$ positive in that order cut off the
region at $x=a$. There is a least such $a>0$ because points far out
on the horizontal axis are rejected and $0\le u\le a$. Likewise the
vertical cutoff is $b>0$. In $[0,a)\times[0,b)$ the only other
exclusions come from lattice vectors with both entries positive.
There are finitely many there, totally ordered coordinatewise:
two incomparable ones would have a difference of mixed signs, one
orientation positive in our order, giving a smaller axis cutoff.
Thus the region is a rectangle or a rectangle with one upper right
corner removed. In the rectangle case $a+b\le H$ suffices. In the
other case let $(p,q)$ be the least interior vector. Then
$a+q,b+p\le H$ by approaching the two exposed corners. The area is
$$
aq+bp-pq\le H(p+q)-p^2-q^2-pq\le H^2/3,
$$
by $p^2+q^2+pq\ge3(p+q)^2/4$.

Here is the version we need. Let a nontrivial closed subgroup of
$\mathbb T$ be covered by the arcs
$$
k\alpha+[0,kw]\pmod1,\qquad 0\le k\le r,
$$
where $\alpha,w\bmod1$ belong to the subgroup and $0<w<1$.
Then
$$
1/w\le (r+2)^2/3.                                            \tag{2}
$$
Indeed extending each arc on the right by $w$ covers the whole
circle, since a finite subgroup has spacing at most $w$ and an
infinite closed subgroup is the circle. Consider the lattice given
in coordinates $(x,y)$ by $t=x+y\in\mathbb Z$ and
$\alpha t+wy\in\mathbb Z$, of covolume $1/w$ (use a real lift
of $\alpha$). For any point write $t\bmod1=f\in[0,1)$ and
$z=\alpha t+wy\bmod1$. Cover $z-\alpha(f+1)$ by an extended arc,
giving $z=\alpha(f+1+k)+wy'$ modulo one with $0\le y'\le k+1$.
The point with sum $f+1+k$ and second coordinate $y'$ is in the
same lattice coset and in the triangle of size $r+2$. This proves (2).

## The compact group estimate

Let $K$ be a closed subgroup of a finite torus.
Let $D\subset K$ be compact, contain zero and generate densely, and
suppose for some $a\in K$
$$
K=\bigcup_{k=0}^r (ka+kD).
$$
We prove that $mD=K$ for some
$m\le (r+2)^2/3+O(r)$, with an absolute implied constant. We have
$|rD|\ge1/(r+1)$ by nesting, so (1) gives a uniform finite bound
for each $r$. It suffices to treat large $r$.

Put $n=\lfloor r^2/20\rfloor$. If $(4n)D=K$ we are done.
Otherwise $|(2n)D|\le1/2$, since a set of measure above half
intersects every translate of its negative. Choose
$\lfloor n/2\rfloor\le j\le n$ with $|(j+1)D|-|jD|\le 2/n$
by telescoping. Put $S=jD$. By (1) with $B=rD$ we have
$\sigma=|S|\ge\lfloor j/r\rfloor/(2(r+1))$, bounded below by
an absolute positive constant, and $|S+S|\le1/2$ by nesting.

There is a continuous nontrivial character $\chi:K\to\mathbb T$
with $|\widehat{1_S}(\chi)|\ge\sigma^{3/2}$. Indeed $1_S*1_S$
has integral $\sigma^2$ and support inside $S+S$, so its squared
$L^2$ norm is at least $2\sigma^4$ by Cauchy–Schwarz. By Parseval
this is the sum of fourth powers of the Fourier magnitudes. The
trivial term contributes $\sigma^4$ and the sum of squares is
$\sigma$. Restrictions of torus characters,
duplicates dropped, are orthonormal by translation and complete by
Stone–Weierstrass.

For each $d\in D$, $S$ and $S+d$ both lie in $(j+1)D$, so
$$
|1-\exp(2\pi i\chi(d))|\,|\widehat{1_S}(\chi)|
\le |S\mathbin{\triangle}(S+d)|\le 4/n.
$$
Hence $\chi(D)$ lifts to a real interval of length $W=O(r^{-2})$
by taking representatives around zero. Use the extreme occupied
values as endpoints. Translate $D$ by minus a member attaining the
left endpoint, compensating in $a$. This preserves full coverage by
any given exact power and dense generation since the old differences
still generate. Now the lifts range from 0 to $W$, both attained,
and $W>0$ by nontriviality.

## Lifting and filling the fibres

In $\mathbb R\times K$ form the closed group
$$
E=\{(t,x):t\bmod1=\chi(x)\}.
$$
Write $T$ for the compact lift of $D$ into $[0,W]\times K$,
and $L$ for the closed subgroup generated by $T$. The projection
to $K$ is a local homeomorphism and open, since one can take a
continuous branch of the real coordinate near any point. It is
injective on $rT$ since $rW<1$ for large $r$. The latter set projects
to $rD$ of positive measure. In particular $L$ is open: for all $x$
near zero, $rD$ meets $x+rD$ by $L^1$ translation continuity, and
the corresponding difference in $rT-rT$ lies over $x$ with real
coordinate in $[-rW,rW]$. For $rW<1/2$ this is the local branch
at zero. Thus the projection of $L$ is an open subgroup, hence all
of $K$ by dense generation.

The kernel on $L$ is $\ell\mathbb Z\times\{0\}$ for some positive
integer $\ell$. A trivial kernel would make $L$ homeomorphic to
compact $K$ by openness, impossible since $L$ contains a point
$e=(W,d_*)$ with $W>0$. Therefore
$$
\psi(x)=t/\ell\bmod1\quad ((t,x)\in L)
$$
defines a continuous character by local lifting. It is nontrivial
since $\ell\psi=\chi$. Its values on $D$ lie between 0 and
$w=W/\ell$, with both endpoints attained. Applying $\psi$ to the
variable-length cover gives (2) with $\alpha=\psi(a)$.

Pass to $J=L/\mathbb Ze$, compact since representatives can be taken
in $0\le t\le W$. Let $B$ be the image of $rT$ in $J$. We claim
$$
|B|_J\ge \frac{\ell |rD|_K}{(r+1)W}\ge\frac{1}{(r+1)^2 W}.    \tag{3}
$$
For detail, give $L$ translation-invariant measure by integrating
the number of points in a set over each $x\in K$ against Haar
probability on $K$. This is a locally finite measure by the sheets
of the projection, and $rT$ has measure $|rD|$. A strip
$0\le t<\ell$ has measure one because each fibre there has one point.
The pushforward to the real coordinate is locally finite and invariant
under translations by $W$ and $\ell$. Thus $0\le t<W$ has measure
$W/\ell$, by counting whole strips of width $W$ in $[0,N\ell)$
and letting $N$ grow. This half-open strip is a fundamental domain
for $\mathbb Ze$. Its measure pushed to $J$ and normalized is Haar
probability: translating and cutting back along multiples of $e$
preserves measure. Each class meets $rT$ at most $r+1$ times by
its width, giving (3) by partition into translates of the domain.

Since $W=O(r^{-2})$, (3) gives a positive absolute lower bound.
Moreover $B$ contains zero and generates densely since $T\subset rT$.
By (1) some absolutely bounded number $c$ of copies of $B$ fill $J$.
Put $s=cr$. Given any $x\in K$, choose its lift in $L$ with
$sW\le t<sW+\ell$. Its class in $J$ has a representative in $sT$
whose real coordinate lies between 0 and $sW$. Thus our lift is
that representative plus $i e$ for an integer
$0\le i<s+\ell/W$. Padding with zeros and projecting back, we get
$$
(2s+\lceil 1/w\rceil)D=K.
$$
Together with (2) this proves the compact estimate.

## A patch in a double sumset

We prove the transfer input. Let $S\subseteq\mathbb Z$ have positive
upper density along $[1,N]$. There exist a compact subgroup $K$ of
a finite torus, a dense homomorphism $\phi:\mathbb Z\to K$, a
nonempty relatively open $U\subset K$, and a set $P\subset\mathbb Z$
such that
$$
\phi^{-1}(U)\subset S+P
$$
and every finite subset of $P$ has a translate contained in $S$.

Take the orbit closure $X$ of $1_S$ under the shift
$(Tx)(j)=x(j+1)$ on $\{0,1\}^{\mathbb Z}$. A subsequential weak
limit of the uniform measures on $T^n1_S$, $1\le n\le N$, along
positive limiting density $\delta$ is a shift-invariant probability
$\mu$ with $\int f\,d\mu=\delta$ for $f(x)=x(0)$. Invariance follows
by telescoping on continuous functions. Let $Vg=g\circ T$ on
complex $L^2(\mu)$ and consider
$$
g_N=N^{-1}\sum_{s=1}^N1_S(s)V^{-s}f .
$$
These are nonnegative with integrals tending to $\delta^2$ along
the subsequence.

For clarity we give the spectral details. For each eigenvalue
$\lambda$ of the unitary $V$, let $f_\lambda$ be the orthogonal
projection onto its eigenspace. Only countably many are nonzero.
Refine the subsequence by diagonal extraction so that
$c_{\lambda,N}=N^{-1}\sum_{s=1}^N1_S(s)\lambda^{-s}$ converges
to $c_\lambda$ for each of those. For every finite choice of
distinct eigenvalues the vectors $(\lambda^s)_{1\le s\le N}$
are asymptotically orthonormal in the normalized inner product
by geometric summation. Expanding the average squared error of
approximating $1_S(s)$ by $\sum c_\lambda\lambda^s$ over that
finite choice gives $\sum |c_\lambda|^2\le\delta$ in the limit.
This holds for the whole series.

The component $u=f-\sum f_\lambda$ contributes a weak limit zero.
Indeed for any $v$ the scalar spectral measure for
$\langle V^{-s}u,v\rangle$ is atomless by the unitary spectral
theorem, since projections onto singletons are eigenprojections.
The Cesàro mean of the squared moduli tends to zero: integrate the
geometric averages of $(z'/z)^s$ against the measure and its
conjugate on the two circles. The diagonal has product total
variation zero and off it the averages tend to zero boundedly.
Cauchy–Schwarz handles the bounded weights $1_S(s)$. On the
eigencomponents the averages converge in norm by orthogonality
and $|c_{\lambda,N}|\le1$. Consequently
$$
g_N\rightharpoonup g=\sum c_\lambda f_\lambda .
$$
This limit is nonnegative with integral $\delta^2$, and the series
converges absolutely almost everywhere since
$\sum |c_\lambda|\|f_\lambda\|_1\le\sqrt\delta\|f\|_2$.

For every integer $n$, $g_N(T^nx)$ vanishes on the event that
$x(n-s)=0$ for all $s\in S$. By weak convergence the same is true
almost everywhere there for $g(T^nx)$, testing against indicators.
Choose a single $x$ with $g(x)>0$ outside all the countably many
exceptional sets, so also for all $n$,
$$
g(T^nx)=\sum c_\lambda f_\lambda(x)\lambda^n .
$$
The series is uniformly absolutely convergent in $n$ at this $x$.
Take a finite truncation with tail below $g(x)/4$. Whenever the
retained phases $\lambda^n$ are sufficiently close to one, the
truncation differs from its value at zero by less than $g(x)/4$,
so $g(T^nx)>0$. Let $\phi(n)$ be that finite tuple of phases,
$K$ the closure of its range, $U$ the indicated neighborhood of the
identity, and $P=\{j:x(j)=1\}$. This gives the inclusion. The orbit
closure property of $x$ supplies the finite translates as claimed.

## Return to the integers

Take a basis $A$ of variable order at most $r$ and finite exact order.
Put $a=\min A$, $D=A-a$ and $S=rD$. Since some exact power of $A$
is cofinite among positive integers, differences of elements of $D$
generate $\mathbb Z$ (subtract representations of consecutive large
integers). We have $0\in D$ and every sufficiently large integer
belongs to some $ka+kD$, $0\le k\le r$. Thus $S$ meets every
sufficiently far interval of $ra+1$ consecutive integers, which
gives positive lower density.

Apply the patch result to $S$. Write $D'=\overline{\phi(D)}$.
This contains zero and generates densely. The variable cover
descends to $K$ with $D'$ and $\phi(a)$ since the finite union of
the compact images $k\phi(a)+kD'$ is closed and contains a dense
tail of the orbit. Indeed arbitrarily large positive multiples of
$\phi(1)$ approach zero by compactness, taking differences in a
converging subsequence. Thus $mD'=K$ for the uniform bound above.
Since $\phi(mD)$ is dense in $mD'$, finitely many translates
$\phi(d)+U$, $d\in F\subset mD$, cover $K$ by compactness.

For any finite integer interval $I$, each $n\in I$ therefore has
$n=d+s+p$ with $d\in F,s\in S,p\in P$. Shift all the finitely
many chosen $p$ together into $S$. This places a translate of $I$
in $(m+2r)D$. Fix one such translate of length $ra+1$. Subtract
it from any sufficiently large integer and the resulting interval
meets $S$, proving that $(m+3r)D$ contains every sufficiently large
integer. Translating back gives the same eventual exact length for
$A$. This proves the required uniform upper bound for every finite
exact order. For each fixed $r$ the finite bound from (1) also
suffices for existence of a maximum since all positive integers
as a basis have exact order one.

## Periodic lower bound

For $u\ge1$ set $g=(u+1)(3u+1)$ and $x=3u+3$. Take all positive
integers congruent to $1$ or $x$ modulo $g$. Every residue has a
positive-length representation with at most $3u$ terms. Indeed
$g=ux+(u+1)$ gives the zero residue. For $0<n<g$ write
$n=qx+t$ with $0\le t<x$. We have $q\le u$, and $q=u$ forces
$t\le u$. Use $q$ copies of $x$ and $t$ ones if $q+t\le3u$.
Otherwise $q\le u-1$, $t\ge2u+2$, and
$$
n+g=(q+u+1)x+(t-2u-2).
$$
Here the first coefficient is at most $2u$ and the remainder
at most $u$, so this also works. Such representations lift to
every sufficiently large integer of the given residue by adding
a nonnegative multiple of $g$ to one term.

With exactly $k$ terms the residues are $k+j(x-1)$ for
$0\le j\le k$. Since $x-1=3u+2$ is coprime to both $u+1$
and $3u+1$, these cover precisely when $k\ge g-1$. The same
lifting proves exact order $g-1=3u^2+4u$. Taking
$u=\lfloor r/3\rfloor$ for $r\ge3$ gives a lower bound with
leading coefficient $1/3$. The uniform upper bound and this
construction prove the asserted limit.
