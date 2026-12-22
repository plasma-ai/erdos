# Mathematical subject for Problem 956

Frozen 2026-12-22 00:54:37 UTC.

## Problem 956, statement

**Statement.** If $C,D\subseteq \mathbb{R}^2$ then the distance between $C$ and
$D$ is defined by

$$
\delta(C,D)=\inf_{\substack{c\in C\\ d\in D}}\| c-d\|.
$$

Let $h(n)$ be the maximal number of unit distances between disjoint convex
translates. That is, the maximal $m$ such that there is a compact convex set
$C\subset \mathbb{R}^2$ and a set $X$ of size $n$ such that all $(C+x)_{x\in X}$
are disjoint and there are $m$ pairs $x_1,x_2\in X$ such that

$$
\delta(C+x_1,C+x_2)=1.
$$

Determine $h(n)$ - in particular, prove that there exists a constant $c>0$ such
that $h(n)>n^{1+c}$ for all large $n$.

## Claim and scope

For unordered pairs, the claim is $h(n)=\Theta(n^{4/3})$ and hence
$h(n)>n^{1+c}$ eventually for each fixed $0<c<1/3$. The body may vary
with $n$. No exact maximum, leading constant or small-$n$ threshold
is claimed.

The lower bound follows the construction in *Unit distances between
disjoint convex translates*, posted by Chojecki on 27 April 2026,
Theorem 1 and Corollary 1. Remark 1 credits the grid to Valtr.

## Upper bound taken as a premise

Among $n$ pairwise disjoint translates of one compact convex set in the
plane, at most $O(n^{4/3})$ pairs are at distance exactly $1$. Source:
P. Erdős and J. Pach, Variations on the theme of repeated distances,
Combinatorica 10 (1990), no. 3, 261–269; Valtr's Oberwolfach abstract of 2005
and Chojecki's note of 2026 both state the bound as their Theorem 1 and
Theorem 2 respectively, citing this paper.

## Reconstructed proof

Take integer $m\ge2$, $W=m^{-2}$, $a=W/m$, $b=a^2/2$, $H=1+W^4$.
For $0\le t\le W$ put
$$
\gamma(t)=(t,H-t^2/2),\qquad
\nu(t)=(t,1)/\sqrt{1+t^2},\qquad d(t)=\gamma(t)-\nu(t).
$$
Let $D$ be the convex hull of all $\pm d(t)$ and $C=D/2$. Then
$C-C=D$. The derivative $d'(s)=(1-(1+s^2)^{-3/2})(1,-s)$ gives
$0\le d_x\le W^3/2<a$ and $0<W^4-3W^4/8\le d_y\le W^4<b$,
using $0\le1-(1+s^2)^{-3/2}\le3s^2/2$. Thus $D$ lies strictly inside
$(-a,a)\times(-b,b)$. For fixed $t$, the derivative of
$d(s)\cdot\nu(t)$ has the sign of $t-s$ for $s>0$. The maximum
occurs at $s=t$ and negative copies give nonpositive dot products.
Hence $\nu(t)$ supports $D$ at $d(t)$, so the distance of
$\gamma(t)=d(t)+\nu(t)$ from $D$ is exactly one.

Take both grids $(ia,jb)$ and $(ia,H+jb)$ with
$0\le i<2m$, $0\le j<2m^2$. Within layers nonzero differences miss
$D$ by the rectangle bound. Across layers the vertical separation is
at least $H-(2m^2-1)b>b$. Thus all translates are disjoint. For each
lower point with $0\le i<m$ and $m^2\le j<2m^2$, and each
$1\le l\le m$, take upper indices $(i+l,j-l^2)$. They are valid,
and the difference is $\gamma(la)$. The distance of the translates
equals the distance of the difference from $C-C$. This gives $m^4$
distinct pairs among $8m^3$ translates. For arbitrary large $n$ take
$m=\lfloor(n/8)^{1/3}\rfloor$ and add faraway translates.
Explicitly, for $n\ge64$ put $x=(n/8)^{1/3}$. Then $m\ge x/2$,
so $m^4\ge n^{4/3}/256$. Extra centers may be spaced by more than
$2+\operatorname{diam}(C)$ from one another and all earlier centers.
The ratio of this lower bound to $n^{1+c}$ tends to infinity for
$c<1/3$. Combining the two bounds gives the stated order.
