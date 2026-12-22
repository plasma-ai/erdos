# Problem 1040

Frozen 2026-12-22 02:32:20 UTC.

## wiki/problems/analysis/E1040/_index.md

**Statement.** Let $F\subseteq \mathbb{C}$ be a closed infinite set, and let
$\mu(F)$ be the infimum of

$$
\lvert \{ z: \lvert f(z)\rvert < 1\}\rvert,
$$

as $f$ ranges over all polynomials of the shape $\prod (z-z_i)$ with $z_i\in F$.

Is $\mu(F)$ determined by the transfinite diameter of $F$? In particular, is
$\mu(F)=0$ whenever the transfinite diameter of $F$ is $\geq 1$?

Area means planar Lebesgue measure. Products have positive degree and allow repeated roots. For unbounded sets the transfinite diameter is infinite.

## First question · wiki/problems/analysis/E1040/claims/2026_04_03_ghosh_ramachandran.md

Ghosh and Ramachandran, *A note on the Erdős minimal area problem*, arXiv:2604.03036v3, Example 2.1. Here $\vartheta=\mu$ and logarithmic capacity equals transfinite diameter on compact sets.

Example 2.1 answers the first question negatively at every capacity $t\in(0,1)$:
two short symmetric intervals $[j,j+\varepsilon]\cup[-j-\varepsilon,-j]$ of
capacity $t$ have $\vartheta$ below any prescribed bound once $j$ is large,
while the disc of radius $t$ has $\vartheta\ge\pi r(t)^2$ by the theorem of
Erdős and Netanyahu.

Taking the prescribed bound below the positive disk bound gives two closed infinite sets of equal transfinite diameter with unequal infima.

## Second question · wiki/problems/analysis/E1040/claims/2026_09_06_gessel.md

Declan Gessel, *Vanishing minimal lemniscate area at critical transfinite
diameter*, a manuscript dated 6 September 2026 and published as a gist, with the
byline "Research prepared with GPT-6 Astra in Codex, directed by Declan Gessel",
claims the second question. The statement, as the manuscript and the formal
statement give it, is that for every closed infinite $F\subseteq\mathbb C$ of
transfinite diameter at least $1$, the infimum of the areas of $\{z:|p(z)|<1\}$
over monic polynomials $p$ of positive degree with all roots in $F$, repeated
roots allowed, is $0$; the critical case of transfinite diameter exactly $1$
needs no smoothness or connectedness.

## Written deduction for the second question

For unbounded $F$ take two roots distance $D$ apart. Their monic
quadratic has sublevel set inside two disks of radius $2/D$ because
at least one distance is $\ge D/2$. Otherwise $F$ is compact.
Take a closed disk $B$ containing $F$ and its closed unit neighborhood
in its interior. All sublevel sets in question are in $B$.

Let $V_n$ be the maximum Vandermonde product of pairwise distances of
$n$ points of $F$. The normalized diameters $V_n^{2/(n(n-1))}$ decrease
to the transfinite diameter by multiplying the $n$ bounds obtained
on deleting one point, hence $V_n\ge1$. Infinitely often
$V_n/V_{n-1}\ge e^{-1}$ or $V_n$ would tend to zero. For such $n$ let
$p_n$ have the maximizing points $t_i$ as roots. Each
$|p_n'(t_i)|\ge V_n/V_{n-1}$. Lagrange interpolation of the constant
one gives $1\le e n^2|p_n(z)|$ off the disks $|z-t_i|<1/n$, whose
total area is at most $\pi/n$.

Along a subsequence the empirical measures tend weakly to a probability
$\sigma$ on $F$. On $B$ the map $t\mapsto\log|\cdot-t|$ is continuous
from $F$ into real $L^2(B)$ by translation continuity of the logarithm
cut off on a sufficiently large disk. Thus potentials converge in
$L^2(B)$ under weak convergence of probabilities (uniformly approximate
this continuous map by finite sums using a partition of unity).
Consequently $U(z)=\int\log|z-t|\,d\sigma(t)\ge0$ a.e. by the bound
on $n^{-1}\log|p_n|$. Let $K$ be the filled hull of $\operatorname{supp}
\sigma$, meaning the complement of its unbounded complementary component.
On $\mathbb C\setminus K$, $U$ is harmonic, nonnegative by continuity
and the direct bound outside $B$, and positive by the minimum principle
and growth at infinity.

In real $L^2(K,dA)$ let $W$ be the closed span of
$Tg(z)=\int\log|z-t|g(t)\,d\sigma(t)$ for bounded real densities $g$.
For $v\perp W$ the function
$A_v(t)=\int_K v(z)\log|t-z|\,dA(z)$ is continuous by the same
translation argument. Fubini and orthogonality give $A_v=0$ on
$\operatorname{supp}\sigma$, hence on $\partial K$. If $\int_Kv=0$,
$A_v$ decays to zero at infinity, so it vanishes on the exterior by
the maximum principle. Expansion of $\log|t-z|$ at infinity then
gives $\int_K z^jv(z)\,dA(z)=0$ for every $j\ge1$ by Fourier uniqueness.
Hence $v$ annihilates every real harmonic polynomial.

If all $v\perp W$ have mean zero, use $h=1\in W$. Otherwise choose
$v_0\perp W$ of integral one and let $\Lambda(h)=\int_K h v_0\,dA$.
Every harmonic polynomial with $\Lambda(h)=0$ belongs to $W$, by
subtracting $(\int_K v)v_0$ from each $v\perp W$.

For any prescribed small area $\tau>0$, some open horizontal strip
$S$ with $|B\cap S|<\tau$ admits a real harmonic polynomial $h$ with
$\Lambda(h)=0$ and $h\ge1$ on $K\setminus S$. To see this, cover
the plane by horizontal strips narrow enough for the area bound.
If no strip works, $\Lambda$ is positive on every harmonic polynomial
nonnegative on $K\setminus S$ for each strip. Indeed a negative
functional value could be subtracted as a constant and the result
scaled to give the required $h$. Since $\Lambda(1)=1$, it descends
to a norm-one functional on the restrictions there. Hahn–Banach and
Riesz give a representing probability on $K\setminus S$ (a norm-one
extension taking one to one is positive). All these probabilities
have the same complex moments by applying $\Lambda$ to the real and
imaginary parts of $z^j$. Their Cauchy transforms $\int(w-z)^{-1}d\nu(z)$
therefore agree near infinity. Each is holomorphic on its strip, and
they agree on overlaps by the identity theorem since strip intersections
are connected and extend to infinity. They glue to an entire function
equal to $1/w+O(1/w^2)$ near infinity, contradicting Liouville.

Approximate this $h$ in $L^2(K)$ by $Tg$ so closely that $Tg>1/2$
outside area $2\tau$ in $K$. For small $s>0$ the density $1+sg$ is
positive, and $U+sTg$ is positive on that good part of $K$ up to null
sets. On $B\setminus K$ it is positive except on area below $\tau$
for sufficiently small $s$ by dominated convergence of the failure
indicators, since $U>0$ there. Normalize the measure to mass one and
approximate it weakly by equal-weight finite measures on $F$ using
finite partitions and rational weights. Their potentials converge
in $L^2(B)$, hence almost everywhere along a subsequence. On the set
of strict positivity the negative-set indicators tend to zero, so
some empirical potential is negative on area at most $4\tau$.
This is exactly the sublevel area of the monic product with those
roots. Let $\tau$ decrease to zero.
