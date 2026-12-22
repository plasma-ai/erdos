# Problem 662

Frozen 2026-12-22 00:56 UTC.

## wiki/problems/distance_problems/E0662/_index.md

**Statement.** Consider the triangular lattice with minimal distance between two
points $1$. Denote by $f(t)$ the number of distances from any points $\leq t$.
For example $f(1)=6$, $f(\sqrt{3})=12$, and $f(3)=18$.

Let $x_1,\ldots,x_n\in \mathbb{R}^2$ be such that $d(x_i,x_j)\geq 1$ for all
$i\neq j$. Is it true that, provided $n$ is sufficiently large depending on $t$,
the number of distances $d(x_i,x_j)\leq t$ is less than or equal to $f(t)$ with
equality perhaps only for the triangular lattice?

In particular, is it true that the number of distances $\leq \sqrt{3}-\epsilon$
is less than $1$?

## wiki/problems/distance_problems/E0662/claims/2026_04_23_chojecki.md

**Claim.** The note *Reconstructing a corrupted Erdős problem on small
distances*, dated April 2026 and posted to the erdosproblems.com discussion
thread on 2026-04-23 by Przemek Chojecki, who writes that the note was obtained
with GPT-5.4 Pro, shows that the printed question of
[[problems/distance_problems/E0662/_index|Problem 662]] fails under each
counting reading. Here $f(t)$ counts the points of the triangular lattice
within distance $t$ of a lattice point, so $f(t)=6$ for $1\le t<\sqrt3$.
Counted over pairs, the rhombus of $m^2$ triangular-lattice points has
$3m^2-4m+1$ pairs at distance $1$ (display (1), p. 2), so for every $t\ge1$
the pair count exceeds $f(t)$ once $m$ is large. Counted per point,
Proposition 1 (p. 2): for every $t>1/(2\sin(\pi/7))\approx1.152$, a regular
heptagon of side $1$ together with its center, padded with far-away points, is
an arbitrarily large one-separated set in which one point has seven neighbors
within distance $t$, which refutes the per-point reading for
$1/(2\sin(\pi/7))<t<\sqrt3$, where $f(t)=6$. On average, for a finite set
$X\subset\mathbb R^2$ whose points are pairwise at distance at least $1$, let
$E_t(X)$ count the unordered pairs at distance at most $t$, and let

$$
M(t)=\limsup_{n\to\infty}\sup_{\substack{|X|=n\\
\min_{x\ne y\in X}|x-y|\geq1}}\frac{2E_t(X)}{n}
$$

be the largest asymptotic average number of neighbors within distance $t$.
Theorem 2(c) (p. 3): $M(t)\ge8>f(t)=6$ for $\sqrt2\le t<\sqrt3$, from
$m\times m$ patches of the square lattice, which are one-separated and have
$4m^2-6m+2$ pairs at distance at most $\sqrt2$. A failure of the average is a
failure of the other two readings, since some point then has more than $f(t)$
neighbors. So the main question has the answer no, whichever count is meant.

## Counting conventions and the last question

Take the number of distances to mean the total number of unordered
pairs, the number of neighbors of a point, or the average number of
neighbors. Count nonzero vectors for the lattice comparison. Check
the numerical examples in the printed question against this definition.

For the final question take $t=3/2$ and $\epsilon=\sqrt{3}-3/2$.
Every point of a square grid of side at least two has at least two
neighbors at unit distance. The total number of pairs, the number of
neighbors at a point and the average number of neighbors all exceed
one. This also supplies counterexamples with arbitrarily many points
if the threshold is taken strictly.

The claim for review is the disproof of the printed bounds alone.
Proposed repairs to the wording are outside its scope.
