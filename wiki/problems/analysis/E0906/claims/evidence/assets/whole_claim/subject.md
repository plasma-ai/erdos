# Mathematical subject for Problem 906

Frozen 2026-12-22 00:54:37 UTC.

## Problem 906, statement

**Statement (modified).** Is there an entire transcendental function
$f:\mathbb{C}\to \mathbb{C}$ such that, for any infinite sequence
$n_1<n_2<\cdots$, the set

$$
\{ z: f^{(n_k)}(z)=0 \textrm{ for some }k\geq 1\}
$$

is everywhere dense?

## Claim and scope

For each fixed $1/2<\beta<1$, almost every sample in the construction
below is transcendental entire of order $1/(1-\beta)$. Simultaneously
for every nonempty open set in the plane, all sufficiently high
derivatives have a zero in that set. The threshold may depend on the
sample and the set.

See *A Gaussian Construction for an Erdős Problem on Zeros of Successive
Derivatives*, posted by Chojecki on 25 April 2026, Theorem 1.1 and §7.
Almeida posted an earlier construction with $\beta=1/2$ on 25 April.
That endpoint, real coefficients and any zero-count asymptotic are
outside scope. The proof uses complex Gaussians of density
$\pi^{-1}e^{-|z|^2}$ and the entire-function coefficient formula
$\limsup j\log j/\log(1/|[z^j]f|)$ for the order.

## Reconstructed proof

Fix $1/2<\beta<1$. Take independent standard complex Gaussian $\xi_j$
and $f(z)=\sum\xi_j z^j/(j!)^{1-\beta}$. Almost surely the coefficients
are all nonzero and $j^{-1}\log|\xi_j|\to0$ by Gaussian tails and
Borel–Cantelli. Thus $f$ is transcendental entire of order
$1/(1-\beta)>2$ by the coefficient formula. Write
$g_n=f^{(n)}/(n!)^\beta$, $N=n^\beta$. At $|z|=r$ its Gaussian
standard deviation is
$$
\sigma_n(r)=\left(\sum_{j\ge0} b_j^2\right)^{1/2},\qquad
b_j=\left(\prod_{l=1}^j(n+l)\right)^\beta r^j/j!.
$$
Uniformly for $0\le r\le R$, $\log\sigma_n(r)/N\to r$.
Indeed, for $J=\lceil A N\rceil$, $A>4(R+1)$, the ratios
$r(n+j+1)^\beta/(j+1)$ decrease and are at most $1/2$ past $J$
for large $n$. The first $J+1$ terms have sum at most
$\exp(r(n+J)^\beta)$ and at least $e^{rN}/2$ by comparison with
the exponential series (the latter series' remaining tail is at most
its $J$th term). Thus the norm lies between
$e^{rN}/(2\sqrt{J+1})$ and $2\exp(r(n+J)^\beta)$.

For every fixed disk $B$ with center $u$, the random function
$L_n(z)=\log|g_n(z)|-\log\sigma_n(|z|)$ has the same finite pointwise
second moment as $\log|\xi_0|$ (integrate against $2re^{-r^2}dr$).
By Fubini and Cauchy–Schwarz its area average on $B$ has uniformly
bounded second moment too. Chebyshev and $\sum N^{-2}<\infty$ give
almost surely $L_n(u)/N\to0$ and $\operatorname{avg}_B L_n/N\to0$.
No independence in $n$ is needed. If $g_n$ were zero-free on $B$ for
infinitely many $n$, the mean-value identity for the harmonic logarithm
on that subsequence would imply $|u|=\operatorname{avg}_B|z|$, impossible
by strict inequality in the triangle inequality for a disk of positive
area. One can use a concentric half-radius disk to avoid boundary
issues. Intersect these events over countably many rational disks.
Each open set now meets the zeros of every sufficiently high derivative,
which handles all sequences simultaneously.
