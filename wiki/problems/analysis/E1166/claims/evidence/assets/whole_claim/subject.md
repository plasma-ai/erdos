# Mathematical subject for Problem 1166

Frozen 2026-12-22 00:30 UTC.

# wiki/problems/analysis/E1166/_index.md

**Statement.** Given a random walk $s_0,s_1,\ldots$ in $\mathbb{Z}^2$, starting
at the origin, let $f_k(x)$ count the number of $0\leq l\leq k$ such that
$s_l=x$.

Let

$$
F(k)=\{ x: f_k(x) = \max_y f_k(y)\}
$$

be the set of 'favourite values'. Is it true that

$$
\left\lvert \bigcup_{k\leq n}F(k)\right\rvert \leq (\log n)^{O(1)}
$$

almost surely, for all but finitely many $n$?

**Formulation.** The random walk is discrete-time symmetric nearest-neighbor
simple random walk, with independent increments uniform on
$(\pm1,0),(0,\pm1)$, as in every result below. The poser's statement, *Some
of Paul's favorite problems* (1999), Problem 6.78, printed p. 12, takes the
walk from the setup on printed p. 11, which says only "a random walk on
$\mathbb{Z}^2$".

# wiki/problems/analysis/E1166/claims/2026_01_23_bloom.md

**Claim.** For the walk law of [[problems/analysis/E1166/_index|Problem
1166]], discrete-time symmetric nearest-neighbor simple random walk on
$\mathbb Z^2$ started at the origin, almost surely

$$
\left|\bigcup_{k\le n}F(k)\right|=O((\log n)^2),
$$

so the question has a positive answer with exponent $2$. Two refereed
theorems combine to give it. Theorem 1.1 of Chenxu Hao, Xinyi Li, Izumi Okada
and Yushu Zheng, *Favorite sites for simple random walk in two and more
dimensions*, recorded as
[[../library/analysis/hao_2024_favorite_sites_simple_random_walk_two/theorem_1_1|Theorem 1.1]],
proves that $\limsup_n|F(n)|=3$ almost surely, so $|F(n)|\le3$ for all
large $n$; this is the content of
[[problems/analysis/E1165/_index|Problem 1165]]. The planar estimate of Erdős
and Taylor, recorded as the
[[../library/analysis/erdos_1960_problems_concerning_structure_random_walk_paths/planar_maximum_multiplicity|maximum-local-time upper bound]],
gives $\limsup_nT_n/(\log n)^2\le1/\pi$ almost surely, where
$T_n=\max_xf_n(x)$. While the maximum local time stays at one level the
favorite sets only grow, so once their size is at most three each level
contributes at most three sites to the union; there are at most $T_n$ levels
by time $n$, whence

$$
\left|\bigcup_{k\le n}F(k)\right|\le C_\omega+3T_n
$$

for a finite random constant $C_\omega$, and the limit superior of the
left side over $(\log n)^2$ is at most $3/\pi$. That constant is an upper
bound only; no sharp asymptotic for the union is asserted.

## Premise boundary

# wiki/problems/analysis/E1165/claims/2024_09_02_hao_li_okada_zheng.md

**Claim.** For discrete-time symmetric nearest-neighbor simple random walk on
$\mathbb Z^2$ from the origin, with the time-zero visit counted, let $F(n)$
be the set of sites whose number of visits by time $n$ is maximal. Theorem
1.1 of C. Hao, X. Li, I. Okada and Y. Zheng, *Favorite sites for simple
random walk in two and more dimensions*, Probability Theory and Related
Fields 195 (2026), 1765–1822, recorded on its
[[../library/analysis/hao_2024_favorite_sites_simple_random_walk_two/_index|library card]]
with the
[[../library/analysis/hao_2024_favorite_sites_simple_random_walk_two/theorem_1_1|theorem's page]],
states that $\limsup_{n\to\infty}|F(n)|=3$ with probability one.

# library/analysis/erdos_1960_problems_concerning_structure_random_walk_paths/planar_maximum_multiplicity.md

**Source.** Erdős and Taylor (1960), printed p. 162, the unnumbered planar
consequence following Theorem 13; its union-bound and Borel–Cantelli method
is on pp. 161–162. See the
canonical PDF.
The proof below makes the planar upper-bound argument explicit, using the
same paper's no-return estimate directly. It does not reproduce the separate
lower bound $1/(4\pi)$ recorded in that paragraph.

**Statement.** For symmetric nearest-neighbor simple random walk on
$\mathbb Z^2$ starting at zero, let

$$
L_n(x)=\#\{0\le j\le n:S_j=x\},\qquad
T_n=\max_{x\in\mathbb Z^2}L_n(x).
$$

Almost surely,

$$
\limsup_{n\to\infty}\frac{T_n}{(\log n)^2}\le\frac1\pi.
$$

Counting or omitting time zero changes $T_n$ by at most one and therefore
does not change this conclusion.
