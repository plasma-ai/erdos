# Mathematical subject

Frozen 2026-12-21 UTC.

# wiki/problems/discrete_geometry/E0588/_index.md

**Statement.** Let $f_k(n)$ be minimal such that if $n$ points in $\mathbb{R}^2$
have no $k+1$ points on a line then there must be at most $f_k(n)$ many lines
containing at least $k$ points. Is it true that

$$
f_k(n)=o(n^2)
$$

for $k\geq 4$?

# wiki/problems/discrete_geometry/E0588/claims/2026_12_15_tokengrinder.md

**Claim.** Tokengrinder claims that, for each fixed $k\ge4$, the maximum
number of lines containing exactly $k$ of $n$ planar points, with no
$k+1$ collinear, is $o(n^2)$. Since the cap makes every line through at
least $k$ points contain exactly $k$, this is
[[problems/discrete_geometry/E0588/_index|Problem 588]].

# library/discrete_geometry/tokengrinder_2026_erdos_588/erdos_588.md

**Statement.** For each integer $k\ge4$, consider all finite sets $S$ of
$n$ points of the Euclidean plane with no $k+1$ collinear. The theorem
claims that the maximum number of distinct lines meeting $S$ in exactly
$k$ points is $o(n^2)$ as $n\to\infty$. The
[definitions](https://github.com/tokengr1nder/Erdos588/blob/aebd8ab627eee5789942ed4939baf9f8d441126b/Submission/E101/OfficialDefs.lean)
count lines spanned by two distinct members of $S$. Every line meeting
$S$ in at least $k$ points is such a line and has exactly $k$ points.
This gives [[../wiki/problems/discrete_geometry/E0588/_index|Problem 588]] and
at $k=4$ gives [[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].
