# Mathematical subject for Problem 654

Frozen Tue Dec 22 02:59:12 UTC 2026.

Source wiki/problems/distance_problems/E0654/_index.md lines 28-43

**Statement.** Let $f(n)$ be such that, given any $x_1,\ldots,x_n\in
\mathbb{R}^2$ with no four points on a circle, there exists some $x_i$ with at
least $f(n)$ many distinct distances to other $x_j$. Estimate $f(n)$ - in
particular, is it true that

$$
f(n)>(1-o(1))n?
$$

Or at least

$$
f(n) > (1/3+c)n
$$

for some $c>0$, for all large $n$?

## The one-third question and the mean bound

Source wiki/problems/distance_problems/E0654/claims/2026_11_27_codex.md lines 38-47

**Claim.** The second question of
Problem 654 has a positive
answer. For absolute constants $c>0$ and $N$, every planar set $P$ of
$n\ge N$ points with no four on a circle satisfies

$$
\sum_{x\in P}\left|\{|x-y|:y\in P\setminus\{x\}\}\right|>(1/3+c)n^2.
$$

Thus some point sees more than $(1/3+c)n$ distances.

Source wiki/problems/distance_problems/E0654/claims/2026_11_27_codex.md lines 51-52

**Covers.** The bound allows any number of collinear points. It gives no
numerical value for $c$ and leaves the optimal coefficient undetermined.

Source library/additive_combinatorics/davis_2026_solved_conjectures/erdos_654_one_third.md lines 26-38

**Statement.** For some absolute $c>0$ and $N$, let $P$ be any set of
$n\ge N$ points in the Euclidean plane with at most three points on each
circle, whatever its center. Write $d(x)$ for the number of distinct values
of $|x-y|$ as $y$ ranges over $P\setminus\{x\}$. The claimed bounds are

$$
\sum_{x\in P} d(x)>(1/3+c)n^2,\qquad
\max_{x\in P}d(x)>(1/3+c)n.
$$

There is no restriction on collinearities. The second inequality answers
the one-third question of
Problem 654.

## Written argument

Solved Conjectures at 3456562bf6997ea7fb9ecf439e1670c872ece665. Source results/erdos-general-position-pinned-distances/ARBITRARY-COLLINEARITIES.md, lines 9-417, including Appendices A, B and C. The theorem is stated above. Relative links to companion code and the publication history are omitted. The source license is in LICENSE.

Suppose the theorem fails. The trivial lower bound is $`n(n-1)/3`$, so there is a sequence tending to infinity in size with sum $`(1/3+o(1))n^2`$. Write $`A_j`$ for the number of pin–radius classes of size $`j`$, for $`1\le j\le3`$. If $`D`$ is the sum of the pinned counts, $`3D-n(n-1)=2A_1+A_2=o(n^2)`$. Thus all but $`o(n^2)`$ ordered pin–site pairs belong to classes of size three. Call such pairs good. A uniform ordered good quadruple $`(X,Y_1,Y_2,Y_3)`$ lists a pin and all three bases on one circle, in random order. Each pin–base law differs from the product of the uniform site laws by $`o(1)`$ in total variation, and the bases are exchangeable. A prescribed base pair whose perpendicular bisector contains at most $`K`$ pins has at most $`K`$ completions for fixed base positions. Its restricted law is bounded by $`O(K)`$ times the independent site-pair law.

We use two earlier incidence results, with proofs reproduced in the appendices. First, the maximum number $`s_n`$ of collinear sites is $`o(n)`$ on such a sequence (Appendix A). Second, suppose source and target sites are each distributed in assigned sets on distinct lines within each family. If both line counts tend to infinity, their sizes lie between $`T`$ and $`CT`$ with $`T\to\infty`$ and fixed $`C`$, and no orientation contains a positive proportion of the source lines, then a vanishing fraction of all source–target site pairs admit a distinct reflected partner on the same assigned target line. A reflected partner of $`y`$ at a pin $`x`$ is a site $`z\ne y`$ at the same distance from $`x`$. The two line families may overlap (Appendix B).

## A local bound for three bases

In the good and exceptional counts the pin and base are distinct. An exceptional pair is one whose radius class has one or two bases, so there are $`A_1+2A_2`$ exceptional ordered pairs. The independent site-pair law also contains the $`n`$ diagonal pairs.

For subsets $`Y,S\subset P`$ of $`p`$ pins and $`s`$ bases, write $`T(p,s)`$ for the number of centered triangles with pin in $`Y`$ and **all three** bases in $`S`$. We count the bases in order, so each three-site radius class contributes six when all three sites belong to $`S`$. Uniformly in these subsets,

```math
T(p,s)\le 10^{15}\bigl(p^{2/3}s^{4/3}+s^2+n^{17/9}\bigr).
```

**Point–line incidences.** For $`v`$ points and $`l`$ distinct lines the number of incidences is at most $`40(v^{2/3}l^{2/3}+v+l)`$. Here is the argument used for this estimate. Separate the vertical lines, which together contain each point at most once. On each remaining line draw the segments joining consecutive points in order of their first coordinate. If there are $`e`$ segments, the nonvertical incidences number at most $`e+l`$. A segment contains no vertex in its interior. Two vertices determine at most one segment. Segments sharing an endpoint cannot cross in their interiors, and each ordered pair of distinct lines supplies at most one ordered pair of crossing segments. The ordered crossing count is therefore at most $`l^2`$.

The crossing lemma used here gives $`e\le 8v/q+q^2l^2`$ for $`0<q\le1/4`$. To see the sampling step, retain vertices independently with probability $`q`$ and retain a segment when both endpoints survive. A crossing survives with probability $`q^4`$. Deleting one segment at a time from crossing pairs leaves a simple crossing-free drawing with at most four times as many edges as vertices. The expected edge count is thus at most $`4qv+q^4l^2/2`$, which gives the displayed weaker inequality. The formal crossing-free estimate orders the right-going edges at each vertex vertically. Every topmost edge is determined by its left endpoint. For each other edge, take its immediate upper neighbor and the leftmost vertex closing the region between the two edges. To the left of this closing vertex the two edges stay adjacent, since entry into the region would require a crossing or an earlier vertex. The closing vertex and one bit recording whether it is the upper edge's right endpoint distinguish these edges. The adapted Lean proof, including the crossing-free bound and the sampling argument, is credited to the Apache-2.0-licensed formalization in `hongjin-he/erdos-lean`. [Upstream crossing lemma at the source revision](https://github.com/hongjin-he/erdos-lean/blob/efede9693a3192e324bc092e5510f16a2aff1804/ErdosLean/Erdos956Upper/Parts/CrossingLemma.lean) · [Upstream crossing-free bound](https://github.com/hongjin-he/erdos-lean/blob/efede9693a3192e324bc092e5510f16a2aff1804/ErdosLean/Erdos956Upper/Parts/PlanarBound.lean).

When $`v,l>0`$ take $`q=\min(1/4,v^{1/3}/l^{2/3})`$. Then $`8v/q\le32v+8v^{2/3}l^{2/3}`$ and $`q^2l^2\le v^{2/3}l^{2/3}`$. Adding back vertical incidences and the term $`l`$ proves the asserted incidence bound. Empty families contribute zero. Solymosi and Tóth record this point–line estimate and its rich-line consequence in their treatment of distinct distances. [Solymosi–Tóth, *Distinct Distances in the Plane*, Theorem 6](https://doi.org/10.1007/s00454-001-0009-z).

Suppose each line contains at least $`k\ge80`$ of $`s`$ points, and write $`I`$ for the incidence count. Then $`kl\le I`$. If $`I>160s`$, the two linear terms in the incidence bound absorb at most $`3I/4`$. Hence $`I\le160s^{2/3}l^{2/3}`$, and cubing and substituting $`l\le I/k`$ gives $`I\le160^3s^2/k^2`$. Including the case $`I\le160s`$ gives

```math
l\le160^3(s^2/k^3+s/k).
```

**Count by carriers.** Call the line joining an endpoint pair its carrier. Distinct unordered pairs reflected across the same axis are disjoint, since reflection determines the other endpoint. In coordinates with vertical reflecting line, write the pairs as $`(\pm u,a)`$ and $`(\pm v,b)`$. If $`a\ne b`$, the equation $`u^2+(a-h)^2=v^2+(b-h)^2`$ has a solution $`h`$, giving four cocircular sites. Thus all pairs reflected by any one axis lie on the same carrier. Even counting both orders, their number is at most the number of base sites on that carrier, since the first endpoint determines its partner.

For ordered sides from a chosen family, give each axis weight $`w`$ equal to the number of sides it bisects. Write $`W=\sum w`$, and suppose $`w\le t`$. Apply the point–line bound to the sets $`V_j=\{L:w(L)>j\}`$ for $`0\le j<t`$. A line of weight $`w`$ occurs in exactly $`w`$ such sets. Hölder gives $`\sum_j|V_j|^{2/3}\le t^{1/3}W^{2/3}`$, so the weighted pin–axis incidences number at most

```math
40\bigl(p^{2/3}W^{2/3}t^{1/3}+pt+W\bigr).
```

Every completed ordered side at its pin contributes one such incidence. Once the pin and two distinct bases are specified, there is at most one third base on the same circle.

For carriers with fewer than $`512`$ sites, apply this bound with $`t=512`$ and $`W\le s^2`$. For the remaining carriers take half-open occupancy bands $`[u^3,8u^3)`$ with $`u=8\cdot2^j`$. There are at most $`160^3(s^2/u^9+s/u^3)`$ carriers in the band, each giving at most $`(8u^3)^2`$ ordered sides. Thus $`W\le640^3(s^2/u^3+su^3)`$ and $`t=8u^3`$ suffices. Put

```math
A=p^{2/3}s^{4/3}+s^2,\qquad B=p^{2/3}s^{2/3}+p+s.
```

Using $`(a+b)^{2/3}\le a^{2/3}+b^{2/3}`$, the weighted bound for one band is at most $`2\cdot10^{10}(A/u+Bu^3)`$. Since $`u`$ doubles between bands, summing the decreasing and increasing terms separately, including the carriers below $`512`$, bounds the completed sides on carriers of occupancy less than $`t_0=(8\cdot2^J)^3`$ by $`8\cdot10^{10}(A+Bt_0)`$.

For $`n\ge1`$ choose $`J`$ so that $`n^{5/9}\le t_0\le512n^{5/9}`$, by taking $`2^J\le n^{5/27}<2^{J+1}`$. There are at most $`h=160^3(s^2/t_0^3+s/t_0)\le8192000n^{4/9}`$ carriers of occupancy at least $`t_0`$. In an ordered triangle $`(a,b,c)`$, charge the side $`(a,b)`$ or $`(a,c)`$ if its carrier has occupancy less than $`t_0`$. Summing the two choices costs at most twice the completed-side bound. Otherwise $`a`$ belongs to two distinct large carriers. They are distinct because a circle cannot contain three distinct collinear bases. There are at most $`h^2`$ such intersection sites, and for each pin and first base at most two orderings of the other bases. This adds at most $`2ph^2`$. Finally $`Bt_0\le1536n^{17/9}`$ and $`p\le n`$. The two contributions give the stated absolute constant. If $`n=0`$ the count is zero.

## Farthest-site sampling forces many convex-hull vertices

Write $`n=|P|`$ and let $`h(S)`$ count the vertices of the convex hull of $`S`$. There is an absolute $`\delta>0`$ such that, for each fixed $`m\ge14`$ and all sufficiently large $`n`$ in a near-extremal sequence, a uniform $`m`$-element subset $`R\subset P`$ satisfies $`\mathbb E h(R)\ge\delta m`$. We first sample without replacement. Call a subset regular if no three of its sites are collinear. For fixed $`k`$, a uniform $`k`$-subset is irregular with probability $`o_n(1)`$. Indeed, there are at most $`n^2s_n`$ collinear triples, where $`s_n=o(n)`$ is the largest number of sites on a line, and a specified triple is included with probability $`\binom{k}{3}/\binom{n}{3}`$.

Choose orthonormal coordinates in which both coordinates distinguish the sites of $`P`$, and choose $`K`$ with $`P\subset\{|y|\le K\}`$. For a nonempty sample $`S\subset P`$ and $`u\in S`$, its farthest cell is the intersection of the closed half-planes $`|x-z|\le |x-u|`$ for $`z\in S`$. Whenever this cell is nonempty, $`u`$ is an extreme point of the hull. Indeed, a closed disk containing the sample, centered at a point of the cell, has $`u`$ on its boundary, and a strict convex combination of two distinct points of the disk lies in its interior.

After clipping to the horizontal strip, the vertical fiber of this cell is bounded by the maximum of finitely many affine lower bounds and the minimum of finitely many affine upper bounds. Include the strip boundaries in the two lists. Choose a lower bound $`L`$ and an upper bound $`U`$. Take the ambient pins whose abscissas make these two bounds active and whose ordinates lie between them. When this set is nonempty, the pair consisting of the owner $`u`$ and the pin set is a piece $`\Delta`$. Keep all active choices at ties, identify pieces with the same owner and pin set, and set the family to be empty for irregular samples. The regular-sample pieces cover all ambient pins. Their conflict sets are

```math
B_\Delta=\{z\in P:\ |x-z|>|x-u|\text{ for some pin }x\text{ of the piece with owner }u\},
\qquad b_\Delta=|B_\Delta|/n.
```

All sample sites avoid $`B_\Delta`$. Each piece has a determining subset of at most five sites. It persists under every deletion that retains these sites. Retain $`u`$ and the competitors defining $`L,U`$ whenever these come from bisectors. The comparisons making $`L`$ and $`U`$ active are affine inequalities in the abscissa. Their common feasible set contains the abscissa of a pin. Among the inequalities it suffices to retain the strongest lower bound on the abscissa and the strongest upper bound whenever either exists. Retaining their competitors preserves all these comparisons, hence the full pin set of the piece.

We give the linear bound on the number of pieces, including ties. Call two distinct sites co-farthest if they share a farthest cell point. In a regular sample of size at least three, each such pair $`u,v`$ is co-farthest with a third site at some center. Move on the perpendicular bisector from the given center toward the circumcenter of $`u,v`$ and any third sample site. The maximum distance to the remaining sites begins at most the distance to $`u`$ and ends at least that distance. Equality holds somewhere on the segment.

There are at most $`2h(S)`$ such triple centers. Order three sites of contact $`a,b,c`$ by abscissa, and charge the center $`x`$ to $`b`$ and the sign of

```math
D=(c_1-b_1)(a_2-b_2)+(b_1-a_1)(c_2-b_2).
```

Here subscripts $`1,2`$ are the horizontal and vertical coordinates. Regularity gives $`D\ne0`$. If $`y`$ belongs to the farthest cell of $`b`$, subtraction of the squared-distance inequalities at $`y`$ and the equalities at $`x`$ gives $`(y-x)\cdot(a-b)\ge0`$ and $`(y-x)\cdot(c-b)\ge0`$. Multiplying by $`c_1-b_1`$ and $`b_1-a_1`$ respectively and adding gives $`(y_2-x_2)D\ge0`$. Two centers charged to the same vertex and sign therefore have equal ordinates. The first two inequalities then force their abscissas to agree. At any center there are at most three sites of contact, so there are at most $`18h(S)`$ ordered co-farthest pairs.

For an owner $`u`$, restrict the abscissas to those of ambient pins belonging to its cell. Each particular lower or upper bound is active on an interval of this finite ordered set. Each active non-strip bound comes from a co-farthest neighbor of $`u`$, as seen by evaluating the vertical fiber at that bound. At any given abscissa at most four bounds of either type can be active, by the circle cap and the one strip boundary of that type. Two intersecting intervals can be charged to the later of their left endpoints, with any fixed rule for ties. If the respective families contain $`l`$ and $`r`$ intervals, there are consequently at most $`4(l+r)`$ intersecting pairs. Writing $`d(u)`$ for the number of co-farthest neighbors, we have $`l,r\le d(u)+1`$. Summing over owners bounds the number of pieces by $`8\sum_u(d(u)+1)\le152h(S)`$.

Choose a uniform $`2m`$-subset $`F`$, followed by a uniform $`m`$-subset $`R\subset F`$. Given $`F`$, each specified piece of $`F`$ survives in $`R`$ with probability at least $`4^{-7}`$. Indeed, its defining sites number at most five, and the first seven factors in the probability of retaining specified sites are at least $`1/4`$ when $`m\ge14`$. A subset of a regular sample is regular. Conversely, given $`R`$, the other $`m`$ sites are sampled uniformly from $`P\setminus R`$. For a piece of $`R`$ to occur in $`F`$, all those sites must avoid $`B_\Delta`$. Its conditional probability is at most $`(1-b_\Delta)^m`$. Thus for $`k=2,4`$,

```math
\mathbb E\sum_{\Delta\text{ of }F} b_\Delta^k
\le 4^7\mathbb E\sum_{\Delta\text{ of }R} b_\Delta^k(1-b_\Delta)^m
\le \frac{152\cdot4^7 k!}{(m+1)^k}\,\mathbb E h(R).
```

The last inequality follows from $`\binom{m+k}{k}b^k(1-b)^m\le1`$ and $`\binom{m+k}{k}\ge(m+1)^k/k!`$.

For a regular full sample, assign each ambient pin to a piece containing it, and let $`a_\Delta`$ be the fraction assigned to that piece. If a good pin–base pair has radius larger than the pin's farthest sampled radius, all three bases lie in $`B_\Delta`$. The local triangle estimate bounds the fraction of all such pairs by

```math
O\!\left(\sum_\Delta a_\Delta^{2/3}b_\Delta^{4/3}+\sum_\Delta b_\Delta^2+m n^{-1/9}\right)
\ll \left(\sum_\Delta b_\Delta^4\right)^{1/3}+\sum_\Delta b_\Delta^2+m n^{-1/9},
```

where Hölder's inequality uses $`\sum_\Delta a_\Delta=1`$. Exceptional pin–base pairs and irregular samples contribute $`o_n(1)`$ for fixed $`m`$.

For a lower bound, fix a pin and set $`k=2m`$, $`l=\lfloor n/(2k)\rfloor`$. A uniform $`k`$-subset misses the $`l`$ farthest sites with probability at least $`1-kl/n\ge1/2`$. At least $`l-3`$ of those sites are strictly farther than every site outside the selected $`l`$, since a radius occurs at most three times. For $`n\ge16k`$ we have $`l-3\ge n/(4k)`$. Averaging over pins gives a lower bound $`1/(8k)=1/(16m)`$ on the expected fraction of pin–base pairs beyond the farthest sampled radius. Combining these estimates and applying concavity of the cube root gives

```math
\frac1{16m}-o_n(1)
\ll m^{-4/3}(\mathbb E h(R))^{1/3}+m^{-2}\mathbb E h(R)+m n^{-1/9}.
```

Fix $`m\ge14`$, multiply by $`m`$ and let $`n\to\infty`$. The resulting inequality bounds $`\mathbb E h(R)/m`$ below by an absolute positive constant. For independent uniform samples with replacement, conditioning on distinctness gives the same uniform subset law. The probability of distinctness tends to one for each fixed $`m`$, so the same positive lower bound holds for the limiting expected hull fraction with replacement.

Fix any orthonormal frame. Take the eight adjacent pairs of normals among the signed coordinate and diagonal directions, in circular order. For an adjacent pair $`v,w`$ use the product order on $`(v\cdot x,-w\cdot x)`$. Each hull vertex is strictly exposed on the finite sample by a linear functional, since the vertex lies outside the compact convex hull of the remaining sites. Its functional has normal $`av+bw`$ for some adjacent pair and $`a,b\ge0`$. The vertices exposed by normals from the same sector form a chain. Indeed, if their two order coordinates were incomparable, one vertex would have strictly greater first coordinate and strictly smaller second coordinate. Every functional from this sector is then at least as large at that vertex as at the other, contradicting strict exposure of the other vertex. Thus the sum of the eight longest chain sizes in a sample is at least its hull size. Averaging and twice applying the finite pigeonhole principle gives a single sector attaining a positive fraction of the sample size for arbitrarily large $`m`$ and arbitrarily large configuration indices at each such $`m`$.

<a id="rescaling-at-atoms"></a>

## Rescaling a positive-density set of sites

Write $`B(P)`$ for the number of exceptional ordered pin–base pairs. We will also apply the argument to subsets of the original sets. At each stage the number of sites tends to infinity, $`B(P)/n^2`$ tends to zero, and the sites retain two ranks assigned in the original configuration.

Put $`t=10^{-16}`$ and $`b=1-t^3`$. Choose a smallest disk containing at least $`n-\lfloor n t^3\rfloor`$ sites. For $`n\ge2`$ the required site count is at least two and its radius is positive. Translate and dilate to make it the unit disk. Every disk of radius one half contains fewer than $`n-\lfloor n t^3\rfloor`$ sites, so its fraction of the sites is at most $`b`$.

The normalized sites form a tight sequence. Let $`a_j`$ be the fraction outside radius $`1+2j`$, so $`a_j\le a_0\le t^3`$. If a pin in the unit disk has its first base outside radius $`1+2(j+1)`$, then, whenever the pin–base pair is good, all three sites in its radius class lie outside radius $`1+2j`$. Count these choices using the local three-base estimate. The two ordered completions of a good pair and the deficit of at most $`2(n+B(P))`$ from the full pair count give

```math
a_{j+1}\le \frac{a_j}{2}
  +10^{15}n^{-1/9}+\frac{2(n+B(P))}{n^2}.
```

Indeed at least half the sites are in the disk, and $`a^{4/3}+a^2\le2ta`$ for $`0\le a\le t^3`$. Iteration bounds $`a_j`$ by $`2^{-j}`$ plus twice the displayed error. Taking $`j`$ large and then $`n`$ large proves tightness. This also gives joint compactness when the sites carry labels in a compact space. Every atom in the limiting spatial measure has mass at most $`b`$ by the open-ball Portmanteau inequality.

At a spatial atom $`z`$ of mass $`m>0`$, pass to a subsequence and take as child the sites in a disk about $`z`$ of radius $`r_n\to0`$. We can arrange that both this disk and its threefold enlargement have limiting mass $`m`$. To see this, take successively smaller open neighborhoods of $`z`$ with limit mass arbitrarily close to $`m`$, place the enlarged closed disk inside each neighborhood, and apply Portmanteau to its closure and to the inner open disk. A diagonal subsequence gives both bounds. A pin and first base in the child have all their equidistant mates in its threefold enlargement. Each intervening annulus site affects at most three bases per child pin. Thus the exceptional-pair count in the child is at most the parent's count plus three times the product of child size and annulus size. The child has positive relative size and annulus mass tending to zero, so the exceptional-pair density still tends to zero there.

The child also inherits the correct conditional law of its original ranks. Its empirical submeasure, normalized by the parent size, is dominated by the parent measure. Every weak subsequential limit lies on the fiber with spatial coordinate $`z`$. Its mass equals $`m`$, the entire parent mass of that fiber. It therefore equals the parent's restriction to that fiber. Projecting to the original rank coordinates and dividing by $`m`$ gives the claimed conditional probability.

<a id="a-chain-of-positive-mass"></a>

## A closed chain of positive mass

For the original sets, pass to a weak limit of the direction of an independent ordered pair, recording a zero vector for coincident sites. Choose one common orthonormal frame avoiding all finite pair-direction ties and all atoms on the boundaries of the eight rank sectors. Each nonzero direction excludes only finitely many frame angles, so the exceptional set is countable. Each of the two linear forms defining a rank order for a sector now distinguishes every site of every finite configuration. Replace each of its values by its normalized rank. Each scalar rank is uniform on a grid, and its limit is uniform on the unit interval. Ranks preserve all comparisons in the two orders.

First pass to a single subsequence on which the joint rank laws of each of the eight sectors converge, using compactness of the rank square and the finiteness of the list. Apply the hull bound and the eight-order decomposition on this subsequence. They give a fixed sector with expected maximum chain size at least a positive proportion of the sample size for arbitrarily large sample sizes. For each fixed size, a sample contains a chain of size at least $`k`$ precisely on a finite union of closed sets of rank tuples. The weak product law and the closed-set Portmanteau bound pass the lower bound on expected size to an independent sample from the limiting rank law $`\rho`$. Summing the probabilities for the integer levels $`k`$ recovers its expectation.

There is a realization for which the whole empirical sample converges to $`\rho`$ and the fraction in a longest chain is bounded below by a positive constant along a subsequence. Weak empirical convergence follows from the strong law on a countable dense set of continuous test functions on the compact rank square. For the second assertion, if almost every such realization eventually had fraction below half the expectation bound, dominated convergence applied to the positive excess above that half would contradict the expectation bound. Normalize the selected chains and their complements by their respective sizes, and pass to weak subsequential limits with their weights. Their mixture is $`\rho`$. The selected limit has positive weight and its product with itself is supported on the closed relation of coordinatewise comparability. Its support is therefore a closed chain $`C`$ of positive $`\rho`$-mass.

<a id="terminal-paths-and-infinite-paths"></a>

## Descent inside rank intervals

Appendix C gives two consequences for any sequence with vanishing exceptional-pair density. First, let $`H`$ be a compact set that lies on the graph of a function of Lipschitz constant at most one in some isometric frame. If $`H`$ contains no atom of a spatial limit under positive similarities, it has zero mass in that limit. Second, if the two inherited scalar ranks are atomless and finite rank comparability forces the geometric double-sector comparison, then the complement of any closed rank chain has mass greater than $`1/10000`$.

Fix the root chain $`C`$. By outer regularity choose an open neighborhood $`U`$ of $`C`$ so that
```math
20000\,\rho(U\setminus C)<\rho(C).
```
By compactness some $`r>0`$ neighborhood of $`C`$ is contained in $`U`$. We keep $`C,U,r`$ fixed. In each node we retain the strict inequality with its own rank law in place of $`\rho`$. The node is a subset of positive limiting density $`p`$ in the original sets. Each of its two scalar ranks is uniform on an interval of length $`p`$. At the root $`p=1`$.

Normalize the node and extract its joint spatial and rank law as above. Call a limiting site marked if its rank lies in $`C`$. Two independent marked sites have comparable ranks, and ties in either rank have probability zero. Strict finite comparisons and convergence therefore put their spatial difference in the closed double sector. Since the double sector is closed, every pair in the support of the marked spatial measure satisfies this comparison. In coordinates centered on its axis the sector has half-angle $`\pi/8`$. Its slope is at most $`\tan(\pi/8)<1/2`$, so the support is contained in the graph of a Lipschitz function on its horizontal projection. If that measure put positive mass outside the spatial atoms, inner regularity would supply a compact positive-mass subset of the graph containing no spatial atom. This contradicts the first consequence of Appendix C.

All marked mass is consequently carried by the countable spatial atoms. At least one such atom preserves the strict inequality. Otherwise the marked mass at each atom would be at most 20000 times its mass of ranks in $`U\setminus C`$; summing would contradict the node inequality. Select that atom and take its child. Conditioning divides both sides by the same positive atom mass $`m`$. The child has density $`pm`$ in the original sets and retains the strict inequality.

For each of the two axes, the spatial projection fiber at this atom agrees almost surely with the atom itself. Indeed the direction law of independent sites in the node, multiplied by the square of the node's original density, is dominated by the original pair-direction law. Normalization preserves directions. For distinct spatial limits the displacement still equals its length times the limiting direction, by continuity. A pair with one site at the atom and another distinct site at the same projected coordinate would give positive mass to a forbidden nonzero boundary direction. This proves the fiber assertion for each axis.

Suppose the parent's scalar rank is uniform on $`[a,a+p]`$. Let $`t`$ be the projected coordinate of the selected atom, and $`q`$ the parent probability of a projection strictly below $`t`$. Comparisons of independent pairs place the ranks below the fiber first, those above the fiber last. Atomlessness of the rank makes the breakpoint unique up to null sets. The conditional ranks on the middle fiber are therefore uniform on $`[a+pq,a+p(q+m)]`$: its full rank marginal has constant density on the parent interval, and the lower and upper parts exhaust the intervals on either side. Applying this to both axes gives the child a rank box of width $`pm`$ in each coordinate.

Each descent shrinks the width by a factor at most $`b<1`$. Choose a finite depth $`j`$ with $`b^j<r`$ and repeat the selection that many times. The final rank box has diameter less than $`r`$ in the maximum metric. It meets $`C`$ in positive mass, so its entire support is in $`U`$. The retained inequality now says that 20000 times the complement mass is smaller than the chain mass. The complement has mass at most $`1/10000`$, contradicting Appendix C's second consequence. This rules out the near-extremal sequence. The constants in the mean bound are absolute; averaging gives the single-pin conclusion with the same constants.

## Appendix A. Collinear sites

Fix a line $`L`$ and $`n`$ sites. Write $`I_L`$ for the number of ordered triples with pin and first base on $`L`$, second base off $`L`$, and equal pin–base distances. For every integer $`b\ge1`$ with $`b^{19}\le n`$ we prove

```math
bI_L^2\le1060n^4.
```

The following proof uses an eight-root polynomial obstruction and a direct count on a Cartesian grid.

Taking $`b=\lfloor n^{1/19}\rfloor`$ for $`n\ge1`$ gives $`I_L=O(n^{2-1/38})`$, uniformly in $`L`$.

### The rational functions

Make $`L`$ the horizontal axis and let $`A`$ denote the coordinates of its sites. For an off-axis site $`(u,v)`$ put $`h=v^2>0`$. The equation $`(x-t)^2=(x-u)^2+h`$ for a pin $`x\in A`$ and first base $`t\in A`$ becomes

```math
x=f_{u,h}(t),\qquad f_{u,h}(t)=\frac{t+u}{2}-\frac{h}{2(t-u)}.
```

At $`t=u`$ the original equation would give $`h=0`$. Each parameter pair $`(u,h)`$ comes from at most two sites. Let $`F`$ be the set of distinct parameter pairs and $`s_t`$ the number of their functions with $`t\ne u`$ and $`f_{u,h}(t)\in A`$. Then $`I_L\le2\sum_{t\in A}s_t`$. Each function is strictly increasing on either side of its pole, since for $`r<t`$ on one side the difference is $`f_{u,h}(t)-f_{u,h}(r)=\tfrac{t-r}{2}(1+h/((r-u)(t-u)))>0`$.

<a id="distinctness-of-the-curves"></a>

### An eight-point intersection bound

For an ordered pair of distinct functions $`f_{u,h},f_{v,j}`$, take the real parametrized curve $`(f_{u,h}(t),f_{v,j}(t))`$ with both poles omitted. We show that two different ordered pairs have at most eight common image points. In fact at most eight parameters on the first curve can map into the second curve.

First consider the polynomial

```math
\Delta_{d,h,k}(X)=(X^2+2dX-h)^2+4kX^2,\qquad h,k>0.
```

If this is a square in $`\mathbb R(X)`$, its square root is a polynomial, since $`\mathbb R[X]`$ is integrally closed. Equivalently, a rational square root in lowest terms cannot have a nonconstant denominator. The polynomial is monic of degree four, so choose the sign of the square root to write it as $`X^2+bX+c`$. Comparing the cubic, constant and quadratic coefficients gives $`b=2d`$, $`c^2=h^2`$ and $`c=-h+2k`$. Since $`k>0`$, these equations give $`c=h`$ and $`k=h`$. The linear coefficient now gives $`4dh=-4dh`$, whence $`d=0`$.

Write the second ordered pair as $`f_{p,k},f_{q,\ell}`$. Suppose first that $`(u,h)\ne(p,k)`$ and put $`X=t-u`$. Define

```math
\begin{aligned}
S&=X^2+2uX-h,                       &D&=2X(X+u-v),
\\ A_0&=S(X+u-v),                       &B_0&=\bigl((X+u+v)(X+u-v)-j\bigr)X,
\\ L_0&=2(A_0-B_0),                     &M&=2pA_0-2qB_0+(q^2+\ell-p^2-k)D.
\end{aligned}
```

At a common point $`(x,y)`$ reached with parameters $`t`$ and $`r`$, these polynomials satisfy $`S=2Xx`$, $`A_0=Dx`$ and $`B_0=Dy`$. The two equations for $`r`$ are $`(r-x)^2=(x-p)^2+k`$ and $`(r-y)^2=(y-q)^2+\ell`$. Subtraction gives $`2(x-y)r=2px-2qy+q^2+\ell-p^2-k`$, hence $`M=L_0r`$. Multiplying the first squared equation by $`4X^2 L_0^2`$ gives the polynomial obstruction

```math
(2XM-SL_0)^2-L_0^2\Delta_{u-p,h,k}(X)=0.
```

This derivation also covers $`x=y`$. The polynomial $`L_0`$ equals $`2((u-v)X^2+((u-v)^2+j-h)X-h(u-v))`$. Its vanishing identically would force $`u=v`$ and then $`h=j`$, contrary to the distinct functions in the first pair. If the obstruction vanished identically, division by $`L_0^2`$ in $`\mathbb R(X)`$ would make $`\Delta_{u-p,h,k}`$ a square. The coefficient calculation would give $`p=u`$ and $`k=h`$. Thus the obstruction is nonzero. Its degree is at most eight, because $`\deg M\le3`$ and $`\deg S,\deg L_0\le2`$. Each admissible $`t`$ supplies a distinct root $`t-u`$. If the first members of the ordered pairs agree, the second members differ, so interchanging the two coordinate positions proves the same bound. Each distinct common point has a distinct choice of parameter on the first curve.

<a id="the-incidence-bound"></a>

### The Cartesian grid count

Let $`\mathcal F`$ be the curves indexed by the ordered pairs of distinct members of $`F`$. Sort $`A`$ and group its coordinates into consecutive blocks of at most $`b`$, using $`Q=\lfloor |A|/b\rfloor+1`$ block indices, with a possible empty last block. Each of the $`Q^2`$ product cells contains at most $`b^2`$ points of $`A^2`$.

In a cell containing $`N`$ grid points, each curve through at least nine of them can be assigned a nine-point subset. By the intersection bound no two curves can receive the same subset. There are at most $`N^9`$ such curves, contributing at most $`N^{10}`$ incidences. Curves containing between one and eight points of the cell contribute at most eight each.

For any one curve, separate its parameters by their sides of its two poles, giving at most four classes. In each class both coordinates increase, so the indices of the cells visited by its grid points are coordinatewise nondecreasing. Two distinct visited cells in that class have different sums of their two block indices. There are fewer than $`2Q`$ possible sums. Hence each curve visits at most $`8Q`$ cells and the total number $`J`$ of curve–grid-point incidences satisfies

```math
J\le64|\mathcal F|Q+Q^2b^{20}\le64|F|^2Q+Q^2b^{20}.
```

The sum $`\sum_{t\in A}s_t(s_t-1)`$ counts parameters with their ordered pair of active functions. A given curve–point incidence has at most two such parameters, since its first coordinate is strictly increasing on each side of its first pole. Consequently $`\sum s_t^2\le |A||F|+2J`$. Cauchy–Schwarz now gives

```math
\begin{aligned}
 b\Big(\sum_{t\in A}s_t\Big)^2
 &\le b|A|^2|F|+128(Qb)|A||F|^2+2|A|(Qb)^2b^{19}
 \\ &\le (1+256+8)n^4 .
\end{aligned}
```

Here $`|A|,|F|\le n`$, $`b^{19}\le n`$ and $`Qb\le |A|+b\le2n`$. The factor of two between $`I_L`$ and $`\sum s_t`$ gives $`bI_L^2\le1060n^4`$.

### Application to pinned distances

Now suppose $`P`$ has no four cocircular sites, and write $`m=|P\cap L|`$. If an ordered pair of distinct sites $`x,t\in P\cap L`$ belongs to a multiplicity-three radius class at $`x`$, at least one other member lies off $`L`$, since a positive-radius circle meets a line in at most two points. Thus at least $`m(m-1)-I_L`$ ordered pin–base pairs belong to single or double classes. In the notation of the opening count,

```math
3D-n(n-1)=2A_1+A_2
\ge \tfrac12(A_1+2A_2)
\ge \tfrac12\bigl(m(m-1)-I_L\bigr).
```

A line containing at least $`\alpha n`$ sites therefore gives $`D/n^2\ge1/3+\alpha^2/6-o(1)`$. In particular, if $`D\le(1/3+o(1))n^2`$, the maximum number of collinear sites is $`o(n)`$.

## Appendix B. Reflected partners on two line families

In this appendix the source and target sets are denoted by $`A_i\subset M_i`$ and $`B_j\subset N_j`$, on $`p`$ and $`q`$ distinct lines respectively. All target sites belong to the given set with no four cocircular. Their sizes are between $`t`$ and $`Kt`$, where $`K`$ is fixed, $`p,q,t\to\infty`$ and at most $`o(p)`$ sources have any one orientation. We prove the claimed $`o(pqt^2)`$ bound on ordered source–target site pairs with a reflected partner in the target set.

### Popular midpoints

Use a scalar coordinate along each target line and write $`\pi_j(x)`$ for the orthogonal projection in that coordinate. We use the same notation $`B_j`$ for the scalar set of its sites. For a fixed $`x`$, the possible $`z`$ for $`y`$ is uniquely specified by $`y+z=2\pi_j(x)`$. For any fixed orientation among the target lines, at most one of those lines can supply a distinct reflected pair for $`x`$. Otherwise four endpoints are reflected across the same perpendicular through $`x`$ on two distinct parallel lines and are concyclic by the reflection argument in the local triangle bound. In particular, tuples with $`M_i\perp N_j`$ contribute only $`O(pt^2)`$. For all the other line pairs $`\pi_j`$ is an injective affine map on $`M_i`$.

Suppose along a subsequence there are at least $`\eta pqt^2`$ tuples for a fixed $`\eta>0`$. Choose a fixed sufficiently small $`\delta>0`$ depending on $`\eta,K`$. For each target let $`S_j`$ consist of the scalar midpoints at which there are at least $`\delta t`$ ordered representations by two distinct points of $`B_j`$. Then $`|S_j|\le K^2t/\delta`$. The pin–target incidences not hitting $`S_j`$ contribute at most $`K\delta pqt^2`$ tuples. By averaging, for positive constants $`\alpha,\beta`$ there are at least $`\alpha pq`$ nonperpendicular pairs $`(i,j)`$ for which $`|\pi_j(A_i)\cap S_j|\ge\beta t`$.

### Extracting source sets of small doubling

The following reflected-partner form of the Balog–Szemerédi–Gowers step gives the required piece. For nonempty finite sets $`D,B\subset\mathbb R`$, join $`x\in D`$ to $`b\in B`$ when $`2x-b\in B`$. Suppose the number of edges is at least $`|D||B|/k`$, where $`k\ge1`$. Then some $`W\subset D`$ satisfies

```math
|W|\ge \frac{|D|}{4k},
\qquad |D|\,|W-W|\le 4k(64k^2)^2|B|^2 .
```

To prove this, put $`K_0=64k^2`$. Call an ordered pair of vertices of $`D`$ bad if its common neighborhood in $`B`$ has fewer than $`|B|/K_0`$ vertices. For $`b\in B`$ let $`N_b`$ be its neighborhood and let $`d_b`$ be the number of ordered bad pairs in $`N_b^2`$. Double counting gives $`K_0\sum_b d_b\le |B||D|^2`$. The edge hypothesis gives $`\sum_b |N_b|\ge |B||D|/k`$. Hence some $`b`$ satisfies

```math
|D|^2+K_0d_b\le 2k|D||N_b|.
```

With $`S=N_b`$, this gives $`|S|\ge |D|/(2k)`$ and $`d_b\le |S|^2/16`$. For the latter inequality use $`2k|D||S|\le |D|^2+ k^2|S|^2`$ and $`K_0=64k^2`$. Delete from $`S`$ every vertex in more than $`|S|/4`$ bad pairs of the form $`(x,z)`$, and call the remainder $`W`$. At least half of $`S`$ remains. For any $`x,y\in W`$ there are at least $`|S|/2`$ choices of $`z\in S`$ such that both $`(x,z)`$ and $`(y,z)`$ have at least $`|B|/K_0`$ common neighbors. Choose common neighbors $`a`$ and $`b'`$ for these two pairs. The resulting four elements of $`B`$ are

```math
(2x-a,\ 2z-a,\ 2z-b',\ 2y-b').
```

For fixed $`x,y`$ this map of $`(z,a,b')`$ is injective. The first entry recovers $`a`$, the second recovers $`z`$, and the third recovers $`b'`$. The alternating sum of the four entries is $`2(x-y)`$. For each difference in $`W-W`$ fix one representation $`x-y`$. The resulting sets of quadruples are disjoint over the differences, and each has at least $`|S||B|^2/(2K_0^2)`$ members. Comparison with $`|B|^4`$ proves the two stated bounds. The Ruzsa sum–difference inequality $`|W+W||W|\le |W-W|^2`$ now gives $`|W+W|\ll_{k,\ell}|W|`$ whenever $`|B|\le\ell |D|`$. This gives the small-doubling conclusion used here. The general additive-energy theorem is given by [Reiher and Schoen, *Note on the Theorem of Balog, Szemerédi, and Gowers*](https://arxiv.org/abs/2308.10245).

For a fixed source line let $`E_{ij}\subset A_i`$ be the source sites projecting to popular midpoints on the nonperpendicular target $`j`$, and take the empty set for perpendicular targets. For $`R\subset A_i`$ write $`F_i(R)=\sum_j |R\cap E_{ij}|`$. The preceding count gives $`\sum_i F_i(A_i)\gg pqt`$. Choose a fixed $`\theta>0`$ small enough that $`p q\theta t`$ is at most half this lower bound. Whenever $`F_i(R)>q\theta t`$, some target has $`|R\cap E_{ij}|>\theta t`$. Project these points to the target, set $`D=\pi_j(R\cap E_{ij})`$, and apply the reflected-partner bound. Each point in $`D`$ has at least $`\delta t`$ neighbors in $`B_j`$, while $`|B_j|\le Kt`$. The resulting piece has size $`\gg t`$ and sumset of size $`O(t)`$. Its preimage has the same size and sumset cardinality, since projection between the two scalar coordinates is invertible affine. The constants depend only on the original density and $`K`$.

Remove the piece and repeat until the residual score is at most $`q\theta t`$. There are boundedly many removals on each source. The score is additive over these disjoint pieces. Choosing a removed piece $`A'_i`$ of largest score on each participating source, and the empty set if none was removed, therefore gives $`\sum_i F_i(A'_i)\gg pqt`$. Each $`A'_i`$ has sumset of size $`O(t)`$.

### Projections onto common coordinates

Write $`X_{ij}=\pi_j(A_i'\cap E_{ij})`$ for the popular coordinates supplied by the chosen piece. For each $`j`$, Cauchy–Schwarz gives

```math
\sum_{i,k}|X_{ij}\cap X_{kj}|
\ge\frac{(\sum_i|X_{ij}|)^2}{|S_j|}
```

when $`S_j`$ is nonempty. Summing and applying Cauchy–Schwarz over $`j`$ gives a lower bound of order $`p^2qt`$ since $`\sum_{i,j}|X_{ij}|\gg pqt`$ and $`\sum_j|S_j|=O(qt)`$. Pairs of equal or parallel source lines contribute $`o(p^2qt)`$ by the orientation hypothesis and the bound $`|X_{ij}|\le Kt`$. Consequently two nonparallel sources $`M_i,M_k`$ have intersections $`|X_{ij}\cap X_{kj}|\ge\gamma' t`$ for at least $`\gamma' q`$ targets, for some fixed $`\gamma'>0`$.

For each orientation, the sets of $`x\in A_i'`$ whose projection lies in $`S_j`$ for targets $`N_j`$ of that orientation are pairwise disjoint by the reflected-pair observation above. Hence at most $`K/\gamma'`$ of these targets have any one orientation. The number of distinct orientations among them tends to infinity.

### Rich rays in a Cartesian product

Measure the scalar coordinates on $`M_i,M_k`$ from their common point and let $`a_i,a_k`$ be unit vectors along them. Write $`U_i,U_k`$ for the coordinates of $`A_i',A_k'`$. For a unit direction $`d_j`$ of a retained target, two source sites with coordinates $`s,u`$ have the same projection if and only if

```math
s(a_i\cdot d_j)=u(a_k\cdot d_j).
```

Both dot products are nonzero. The two source directions are independent, so different target orientations yield different ratios $`(a_i\cdot d_j)/(a_k\cdot d_j)`$. The Cartesian product $`U_i\times U_k`$ thus has a line through the origin in each of a growing number of distinct directions, each containing at least $`\gamma' t`$ points.

Discard the origin from each of these lines. If a line contains at least $`2h+1`$ points, then at least $`h`$ of its points have positive first coordinate, or at least $`h`$ have negative first coordinate. Order the slopes of each group. In the negative group reflect both coordinates before proceeding. On two adjacent positive-first-coordinate rays, the sum of a point on each ray has slope strictly between their slopes, and every sum has a unique decomposition on this pair of rays. Different consecutive pairs use disjoint open sectors. All sums lie in $`(U_i+U_i)\times(U_k+U_k)`$ or its reflection. Thus the number $`D_h`$ of distinct lines meeting the richness threshold satisfies

```math
D_h h^2\le 2h^2+2|U_i+U_i|\,|U_k+U_k|.
```

Taking $`h`$ a fixed positive fraction of $`t`$ gives a bound independent of $`p,q,t`$. This contradicts the growing number of orientations found above. The proof uses the adjacent-ray argument of [Solymosi, *An upper bound on the multiplicative energy*](https://arxiv.org/abs/0806.1040).

The argument also gives a uniform finite version needed below. With a common upper bound $`N`$ for all populations, let the ordered reflected-partner count be at least $`N^2pq/k`$. There are constants $`B(k),D(k),F(k)`$ such that $`q\le F(k)`$ whenever $`q\ge 2k`$, $`N\ge B(k)`$, and the number of ordered parallel source-line pairs, including equal pairs, is at most $`p^2/D(k)`$. Indeed the perpendicular contribution is at most $`pN^2`$, leaving nonperpendicular density at least $`1/(2k)`$. In the small-doubling and common-projection arguments each threshold is a fixed positive fraction of $`N`$ depending only on $`k`$. Choose $`D(k)`$ large enough to lose at most a quarter of the overlap lower bound on parallel pairs. Choose $`B(k)`$ large enough to round the resulting ray richness down to a positive integer comparable to $`N`$. The ray estimate bounds the number of rich slopes in terms of $`k`$, and disjointness of the popular preimages bounds the number of targets per such slope in terms of $`k`$. This proves the finite version for all such families.

## Appendix C. The marked-carrier obstruction

### A weight symmetric in the three base labels

Choose a uniform ordered multiplicity-three circle $`(X,Y_1,Y_2,Y_3)`$, with pin $`X`$. The three bases are exchangeable. Write $`e_n=B(P_n)`$ for the number of exceptional ordered pin–base pairs. Then the number of ordered good quadruples is $`Q_n=2(n(n-1)-e_n)`$. On a near-extremal sequence $`e_n=o(n^2)`$ and $`Q_n/(2n^2)\to1`$. Each good pin–base pair occurs with multiplicity two in a specified label position. The normalized pin–base law thus approaches the independent uniform site law in total variation. This remains true after applying any site-coordinate map, including the attachment of inherited ranks. A fixed ordered pair of base labels has at most one completion per pin. When its perpendicular bisector contains at most $`K`$ pins, its unnormalized mass is therefore at most $`K`$ times the counting mass of that pair.

Pass to weak limits in the one-point compactification, preserving the normalized finite coordinates used in the statement. The good-quadruple laws have a weakly convergent subsequence. Each limiting pin–base marginal is the product of the limiting site law with itself, by the finite multiplicity bound and continuity of products under weak convergence. Write $`\mu`$ for the restriction of the site law to the finite plane. On the closure of the common-radius relation, a finite pin and one finite base force both other bases to be finite and at the same radius. Indeed a convergent finite pin–base pair bounds the radii and hence the other bases, after which equality of distances passes to the limit. Consequently on the all-finite part of the quadruple law each pin–base rectangle has mass $`\mu(S)\mu(T)`$. This also applies if the spatial site limit has some mass at infinity.

Let $`H`$ be a compact subset of positive mass on the graph which contains no atom of $`\mu`$. At almost every $`a\in H`$ the relative mass of $`H`$ in closed balls about $`a`$ tends to one. We can also choose $`a`$ with $`\mu(B(a,r))\ge c_a r^2`$ for all sufficiently small $`r>0`$. Besicovitch differentiation of planar Lebesgue measure with respect to $`\mu`$ gives a finite limit of $`\pi r^2/\mu(B(a,r))`$ at almost every site. On the dyadic sequence $`r=2^{-j}`$ the scores $`\mu(B(a,r))/r^3`$ therefore grow without bound. Here and below, $`B(a,r)`$ denotes the closed ball of radius $`r`$. Choose successive record indices whose scores exceed all previous scores and exceed $`\mu(\mathbb R^2)`$. For dyadic radii at least one the latter number bounds the score. Thus there are arbitrarily small $`R`$ such that

```math
\mu(B(a,2^jR))\le 2^{3j}\mu(B(a,R))\qquad(j=0,1,2,\ldots).
```

Fix $`\tau=1/100`$ and a continuous function $`\psi:[0,\infty)\to[0,1]`$ equal to one on $`[0,1/2]`$ and zero on $`[1,\infty)`$. Weight each quadruple by

```math
w(x,y)=e^{-\lVert x-a\rVert/R}
\psi\!\left(\frac{\lVert x-y\rVert}{\tau R}\right).
```

This has the same value for each base of a given circle. It extends continuously by zero if either argument escapes to infinity. For all finite $`x,y`$, one has $`w(x,y)\le e^\tau w(y,x)`$. Put $`Z=\iint w(x,y)\,d\mu(x)d\mu(y)`$. For the cutoff one may take $`\psi(t)=\min(1,\max(0,2-2t))`$. On each supported pair, $`\lVert x-y\rVert<\tau R`$ and the pin and base exponential factors differ by at most $`e^\tau\le51/50`$. The exponential envelopes in both coordinates give the asserted continuous extension even when both coordinates escape. A scaled finite cover of $`B(a,R)`$ by sets of diameter at most $`\tau R/2`$ supplies one cell of mass at least a fixed multiple of $`\mu(B(a,R))`$. Two independent sites in that cell have weight at least $`e^{-1}`$. Hence $`Z\ge c_0\mu(B(a,R))^2>0`$ with an absolute constant $`c_0`$. At fixed $`R`$, the finite weighted normalizing masses tend to $`Z`$.

For every $`\varepsilon>0`$ a sufficiently small record radius gives weighted probability at least $`1-\varepsilon`$ that the four limiting coordinates all lie in $`H`$. On the annulus $`2^jR\le\lVert x-a\rVert\le 2^{j+1}R`$ the exponential is at most $`e^{-2^j}`$. A base of a positive-weight pair then lies in $`B(a,2^{j+2}R)`$. By independence and the cubic dyadic bound, the weighted mass of this annulus is $`O(e^{-2^j}2^{6j})\,\mu(B(a,R))^2`$. Summing over $`j\ge k`$ gives $`O(2^{-k})\,\mu(B(a,R))^2`$. For pins within $`2^kR`$ all bases with positive weight lie in $`B=B(a,2^{k+1}R)`$. Testing the independent pin–base rectangle for each of the three possible bases gives the bound $`4\mu(B)\mu(B\setminus H)`$ for the central mass missing $`H`$ in at least one coordinate. First choose $`k`$ using the tail bound and $`c_0`$. Then choose a sufficiently small record radius using density of $`H`$ at the fixed dilation $`2^{k+1}`$. This makes the total exceptional mass at most $`\varepsilon Z`$.

If all four points lie on $`H`$, two base labels have coincident coordinates. In the isometric frame for a graph of Lipschitz constant at most one, points at strictly increasing horizontal displacements on one side of the pin have strictly increasing squared distances. For horizontal increments $`u>0`$ followed by $`v>0`$, the cross term in the squared distance is $`2(uv+ab)\ge0`$, where the corresponding signed transverse increments satisfy $`|a|\le u`$ and $`|b|\le v`$. The final increment has strictly positive squared length. This proves the assertion on each side, including the case of repeated coordinates.

<a id="carriers-of-coincident-labels"></a>

### Large carriers and closed base-pair events

Write $`s_n`$ for the maximum number of collinear sites. Appendix A gives $`s_n=o(n)`$. Fix $`\delta>0`$, measured in units of $`n^2`$ unnormalized ordered quadruples, and a fixed orientation cutoff $`e>0`$. For axes of richness greater than $`K`$ and carriers of size less than $`cn^{2/3}`$, the small- and intermediate-carrier estimates give

```math
O\!\left(n^2(B/K^2+B^{-1/3}+c)+nB\right)
```

pin–pair incidences. For carriers below $`B`$ sites, each axis represents at most $`B`$ ordered pairs. The total incidences of sites on $`K`$-rich axes are $`O(n^2/K^2+n)`$ by the rich-line and point–line bounds. For intermediate carriers, sum the dyadic carrier estimate with both site populations equal to $`n`$ from $`B`$ to $`cn^{2/3}`$. First choose $`B`$ large, then $`K`$ large, then $`c`$ small. Each incidence has at most one completion. The error can be made at most $`\delta n^2/3`$ for sufficiently large $`n`$.

There are $`O_c(n^{1/3})`$ carriers with at least $`cn^{2/3}`$ sites. Only $`O_c(n^{2/3})`$ sites lie on two or more of them. Each site in any of the four label positions occurs in at most $`2n`$ ordered quadruples, by the pin–base multiplicities. All quadruples meeting a shared site therefore number $`o(n^2)`$. On each large carrier assign the sites which belong exclusively to it. Distinct assigned sets are disjoint. A given carrier loses at most one site per other carrier, so its assigned population is at least $`cn^{2/3}-O_c(n^{1/3})`$.

Remove each orientation whose assigned carriers contain more than $`en`$ sites in total. There are at most $`1/e`$ such orientations. The reflection argument of Appendix B shows that a fixed pin has at most one active carrier of each orientation, contributing at most $`s_n`$ ordered pairs. Thus removal costs at most $`ns_n/e=o(n^2)`$ at any fixed $`e>0`$.

Call a base label matched if it is an endpoint of a side whose two endpoints lie in the same retained assigned set. A good circle is wholly unmarked if no base is matched. If its specified side has a bisector richer than $`K`$, then the carrier is small, one of the endpoints is shared, or the orientation was removed. These three bounds show that at most $`\delta n^2`$ wholly unmarked quadruples have a rich specified side. The same bound applies in each of the three base-pair positions. Writing $`\mathcal U_n`$ for the wholly unmarked quadruples, for any test $`0\le f\le1`$ of the attached coordinates $`g_n`$ we obtain

```math
\sum_{q\in\mathcal U_n}\sum_{1\le i\lt j\le3}
 f(g_n(Y_i),g_n(Y_j))
 \le 3\!\left(K\sum_{a,b\in P_n} f(g_n(a),g_n(b))+\delta n^2\right).
```

For a low-richness side this follows by summing its at most $`K`$ possible completions over pins. For a rich side use $`f\le1`$ and the exceptional count. Permuting the three bases of a good circle preserves the unmarked event.

Let $`E`$ be a closed set of coordinate pairs of independent-product measure zero. Suppose $`W\in[0,1]`$ is a continuous weight on attached quadruples, with limiting integral $`Z>0`$, and the weighted mass of quadruples missing $`E`$ in all three base pairs is less than $`Z/1000`$. For the spatial application take $`E=\{(x,x):x\in H\}`$ in the compactified plane. Its independent mass is zero because $`H`$ contains no atoms, while the graph and the four-coordinate localization establish the weighted bound. For the rank application take $`W=1`$ and let $`E`$ consist of pairs equal in at least one rank. Atomless scalar marginals give zero independent mass. If the coordinatewise chain misses at most $`10^{-4}`$ of the site law, its four-coordinate exception has mass at most $`4\cdot10^{-4}`$. Pin–base independence rules out a pin–base rank tie. Almost surely on the event that all four ranks are on the chain, a base–base rank tie occurs. Indeed strict comparability of all six pairs is open, and it never occurs in a finite good quadruple, because it would place three distinct equidistant bases and their pin on one Lipschitz graph. The open-set Portmanteau inequality transfers this exclusion to the limit.

To pass the collision statement back to finite samples, put $`\delta=Z/10000`$ and take the richness cutoff $`K`$ just obtained. Continuous functions $`f_h=\max(0,1-\mathop{\mathrm{dist}}(\cdot,E)/h)`$ equal one on $`E`$, lie between zero and one, and their integrals against the independent product tend to zero by dominated convergence. Use the zero function when $`E`$ is empty. Fix $`h`$ so that the integral is less than $`\delta/(K+1)`$. Weak convergence of the independent empirical products implies that, eventually, $`K\sum_{a,b}f_h(g_n(a),g_n(b))\le\delta n^2`$. On quadruples define the continuous residual

```math
T=\max\!\left(0,W-\sum_{i\lt j} f_h(Y_i,Y_j)\right),
```

where the sum is over the three base pairs. A hit of $`E`$ forces $`T=0`$, and $`0\le T\le W`$. Hence $`\int T< Z/1000`$, and eventually $`\sum_{q\text{ good}}T(q)<(Z/1000)Q_n`$. The finite weighted mass of wholly unmarked quadruples is at most this residual sum plus $`6\delta n^2`$. The full finite weighted mass is eventually at least $`(Z/2)Q_n`$. Since $`n^2\le Q_n\le2n^2`$ eventually, wholly unmarked good circles account for less than one percent of the good weight. These bounds apply at fixed $`W,e,K,c,h`$ before $`n`$ tends to infinity.

### Comparing the sizes of the source and target carriers

Let $`J`$ be the union of the retained assigned sets, and let $`\eta=1/100`$ be the bound just obtained for the weighted fraction of wholly unmarked quadruples. Write $`p=\Pr_w(X\in J)`$ under the normalized finite weighted law. Up to $`o(1)`$ every pin–base event can be computed by weighting the independent site law, since $`Z>0`$ is fixed. The weight comparison under a swap and the matched-label probability give

```math
p\ge e^{-\tau}\Pr_w(Y_1\in J)-o(1)
\ge e^{-\tau}\tfrac23(1-\eta)-o(1).
```

Moreover, even after requiring $`X\in J`$, exchangeability gives $`\Pr_w(X\in J,\ Y_1\text{ matched})\ge\tfrac23(p-\eta)`$. On this event let $`s`$ be the size of the pin's assigned set and $`t`$ the size of the matched label's assigned set. For any $`A>1`$, swapping independent pin and site gives

```math
\Pr_w(X,Y_1\in J,\ t>As)
\le\frac{e^\tau}{1+e^\tau}\Pr_w(X,Y_1\in J)+o(1)
\le\frac{e^\tau}{1+e^\tau}p+o(1).
```

Indeed the reversed event is disjoint, and its weighted independent-pair mass is at least $`e^{-\tau}`$ times that of the displayed event. These inequalities leave a fixed positive weighted probability for $`X\in J`$, $`Y_1`$ matched and $`t\le As`$. The bound is uniform in $`A>1`$.

The regime $`s>At`$ contributes $`O(n^2/A+ns_n)`$ unweighted incidences over all source and target sets. For nonperpendicular source and target lines, a target pair's midpoint is the projection of at most one pin on the source line, so each source–target choice contributes at most $`t^2\le st/A`$. The sets on each side are disjoint and their sizes sum to at most $`n`$. For perpendicular source and target lines, each pin has a prescribed target orientation and at most one active target of that orientation, giving the $`ns_n`$ term.

For the finite choice of constants, let $`G_n`$ be good weighted mass in ordered pin–base pairs, so $`2G_n`$ is the good weighted quadruple mass. Eventually $`G_n\ge zn^2`$ for $`z=Z/4`$ and $`100(n+e_n)\le G_n`$. If $`p`$ is the good weighted mass with its pin in $`J`$, normalized by $`G_n`$, the loss in restoring all ordered pin–base pairs is at most $`(n+e_n)/G_n\le1/100`$. Row by row, each circle containing a marked base contains at least two. Applying this with the pin unrestricted and then with the pin in $`J`$, and using the disjoint large-size event and its reverse as above, gives at least $`G_n/20`$ good marked pin–base mass with $`X\in J`$ and $`t\le As`$. Explicitly, with $`C_0=51/50`$ and $`b=1/100`$, one has $`p\ge 2(1-b)/(3C_0)-b`$. The contribution of $`t>As`$ to pin-in-$`J`$ mass is at most $`C_0(p+b)/(1+C_0)`$. Subtraction from $`2(p-b)/3`$ gives more than $`1/20`$. The assigned representative of a matched endpoint has a reflected partner on its own target carrier. Counting these pairs unweighted therefore gives at least the same lower bound. Choose an integer $`A\ge1`$ with $`80\le zA`$. For sufficiently large $`n`$, $`80s_n\le zn`$. After the imbalance losses $`n^2/A+ns_n`$, at least $`zn^2/40`$ reflected partners remain on comparable carriers.

Group retained carriers by dyadic assigned-set size. Let $`a_j`$ be the fraction of all sites in group $`j`$, so $`\sum_j a_j\le1`$. Choose an integer $`d`$ with $`A\le2^d`$. Comparable source and target groups differ by at most $`d`$ indices. For $`u>0`$ the products $`a_i a_j`$ of neighboring groups with either mass below $`u`$ sum to at most $`2(2d+1)u`$. Each block's reflected-partner count is at most the product of its assigned populations. Fix $`u>0`$ with $`8(2d+1)u\le z/40`$. At most $`1/u`$ groups remain above cutoff. Two neighboring groups, each of mass at least $`u`$, consequently account for at least $`(z/40)u^2n^2/2`$ reflected partners.

Let $`T`$ be the upper endpoint of the larger chosen size band. Every population is at most $`T`$ and at least $`T/2^{d+1}`$. For the $`p`$ source and $`q`$ target lines in the chosen groups we have $`Tp,Tq\le 2^{d+1}n`$. Fix $`k\ge1`$ large enough that $`2^{2(d+1)}\le k(z/40)u^2/2`$. The block has reflected-partner density at least $`1/k`$ relative to $`T^2pq`$. In its source band the populations differ by at most a factor of two. Any orientation accounts for at most $`en`$ assigned sites, while all sources together hold at least $`un`$. Thus at most $`(2e/u)p`$ sources have any one orientation. Choose the previously reserved constant $`e>0`$ small enough that $`2e/u\le1/D(k)`$, with $`D(k)`$ from Appendix B. This permits at most $`p^2/D(k)`$ parallel ordered source pairs. The constants $`z,A,d,u,k,e`$ depend only on $`Z`$, so this choice precedes all finite carrier deletions. The small- and intermediate-carrier cutoffs are then fixed as above.

The minimum assigned population tends to infinity, since each large carrier loses at most $`O_c(n^{1/3})`$ sites. In particular $`T\ge B(k)`$ eventually. Each chosen group contains at least $`un/s_n`$ lines, so $`q`$ eventually exceeds both $`2k`$ and $`F(k)`$. The finite bound of Appendix B gives $`q\le F(k)`$, a contradiction. This proves both terminal obstructions.

## From the mean to a single pin

If every pin saw at most $(1/3+c)n$ distances, their sum would be at most $(1/3+c)n^2$. The strict mean inequality therefore implies the asserted strict inequality at some pin.
