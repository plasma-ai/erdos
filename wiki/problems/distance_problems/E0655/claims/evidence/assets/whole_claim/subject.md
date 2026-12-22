# Mathematical subject for Problem 655

Frozen 2026-12-22 00:53 UTC.

## wiki/problems/distance_problems/E0655/_index.md

**Statement.** Let $x_1,\ldots,x_n\in \mathbb{R}^2$ be such that no circle whose
centre is one of the $x_i$ contains three other points. Are there at least

$$
(1+c)\frac{n}{2}
$$

distinct distances determined between the $x_i$, for some constant $c>0$ and all
$n$ sufficiently large?

## wiki/problems/distance_problems/E0655/claims/2025_04_24_hunter.md

**Claim excerpt.** The statement of
[[problems/distance_problems/E0655/_index|Problem 655]] as erdosproblems.com
prints it is false. Let $X$ be the vertices of a regular $n$-gon. From a vertex,
the other vertices lie at the distances $2\sin(\pi m/n)$ with $1\le m\le n-1$,
and two of these coincide only for $m$ and $n-m$. So every circle centered at
a vertex passes through at most two other vertices, and $X$ satisfies the
hypothesis, while its distances are the $\lfloor n/2\rfloor$ values with
$1\le m\le\lfloor n/2\rfloor$. Since $\lfloor n/2\rfloor<(1+c)n/2$ for every
$c>0$ and every $n$, no constant $c>0$ works. The erdosproblems.com curator
credits the observation to Zach Hunter in the problem's commentary and adds that
some general-position hypothesis was presumably intended.
