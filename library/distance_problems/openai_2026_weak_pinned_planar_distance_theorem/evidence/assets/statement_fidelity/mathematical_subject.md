# Mathematical subject

Frozen 2026-12-04T05:14:07Z.

## wiki/problems/distance_problems/E0604/_index.md

**Statement.** Given $n$ distinct points $A\subset\mathbb{R}^2$ must there be a
point $x\in A$ such that

$$
\#\{ d(x,y) : y \in A\} \gg n^{1-o(1)}?
$$

Or even $\gg n/\sqrt{\log n}$?

## wiki/problems/distance_problems/E0604/claims/2026_09_23_openai.md

**Claim.** The first question of
[[problems/distance_problems/E0604/_index|Problem 604]] is answered yes. For a
finite set $P\subset\mathbb R^2$ and a point $x\in P$ write
$D_x(P)=\{\lVert y-x\rVert:y\in P\setminus\{x\}\}$ for the set of distances
from $x$, and for distinct $x,y\in P$ let $k_P(x,y)$ be the number of points
$z\in P\setminus\{x\}$ with $\lVert z-x\rVert=\lVert y-x\rVert$, the size of
the distance fiber at $x$ through $y$. The manuscript *The weak pinned planar
distance theorem* of the OpenAI mathematics release, dated 23 September 2026
and authored by OpenAI, carded in the library at
[[../library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/_index|openai_2026_weak_pinned_planar_distance_theorem]]
with result pages
[[../library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/theorem_1_1|Theorem 1.1]]
and
[[../library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/corollary_1_2|Corollary 1.2]],
proves as Theorem 1.1 that for every fixed $s>0$ the largest possible
proportion of ordered pairs of distinct points $(x,y)$ of an $n$-point set
with $k_P(x,y)\ge n^{s}$ tends to $0$ as $n\to\infty$, uniformly over all
configurations and with no hypothesis of separation or general position, and
deduces as Corollary 1.2 that for every fixed $\varepsilon>0$

$$
\sup_{|P|=n}\frac{\#\{x\in P:|D_x(P)|<n^{1-\varepsilon}\}}{n}\longrightarrow0 ,
$$

so that every sufficiently large $n$-point planar set has a point $x$ with
$|D_x(P)|\ge n^{1-\varepsilon}$. Letting $\varepsilon$ decrease with $n$ gives
a point with $n^{1-o(1)}$ distinct distances, which is the bound the problem's
first question asks for. The manuscript notes that the question appears in
Erdős's 1957 problem list, that an exceptional set of points is necessary (the
center of a set of concyclic points sees one distance), and that the theorem
supplies no rate of decay. Its introduction outlines the proof as a
contradiction along a sequence of configurations with nearly maximal density
of pairs in large fibers: a directed graph of such pairs is extracted, each
finite configuration is moved into a number field by transfer for real closed
fields, squared distances are factored through the coordinate maps $u\pm iv$
so that on a fiber one coordinate is a fractional linear function of the
other, the product formula for the number field is turned into an additive
overlap identity for randomly shifted nested grid partitions at every absolute
value, and a variance estimate for off-diagonal sampling leads to a
contradiction in both the bounded and the unbounded overlap-scale regimes. The

**Covers.** Q1 only, answered yes. For every $\varepsilon>0$ and all large $n$,
every set of $n$ distinct points in the Euclidean plane has a point $x$ with
at least $n^{1-\varepsilon}$ distinct nonzero distances to the other points.
This is $\#\{d(x,y)\}\gg n^{1-o(1)}$, uniform over sets. Q2 (whether
$\gg n/\sqrt{\log n}$ holds) is not settled.

## library/distance_problems/openai_2026_weak_pinned_planar_distance_theorem/corollary_1_2.md

## Statement

For a finite $P\subset\mathbb R^2$ and $x\in P$, write
$D_x(P)=\{|y-x|:y\in P\setminus\{x\}\}$ for the set of nonzero distances from
$x$ to the other points of $P$.

**Corollary 1.2.** For every fixed $\varepsilon>0$,

$$
\sup_{\substack{P\subset\mathbb R^2\\ |P|=n}}
\frac{\bigl|\{x\in P:|D_x(P)|<n^{1-\varepsilon}\}\bigr|}{n}\longrightarrow0
\qquad(n\to\infty).
$$

The corollary continues (p. 2): "In particular, every sufficiently large
$n$-point planar set has a pin determining at least $n^{1-\varepsilon}$
distinct nonzero distances."

The manuscript calls the second sentence the weak pinned Erdős
distinct-distance conjecture, attributed to Erdős 1957 (Problem 16), with the
modern name appearing, for example, in Dewar, Frankl, Mansfield, Nixon,
Passant and Warren 2025 (Conjecture 4.7), and says the corollary "resolves" it
(p. 3). It notes that the exceptional set cannot be removed: for points on a
circle together with its center, the center sees one nonzero distance. The
bound on the exceptional fraction is uniform in $P$ but comes with no rate,
since Theorem 1.1 has none.
