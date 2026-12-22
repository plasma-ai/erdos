# Mathematical subject for Problem 101

Frozen 2026-12-22 00:32 UTC.

Registry PALOMAR-2026-12-18-000143-v1, member `./Challenge.lean`.
Targets `Erdos588.erdos_588`.

# wiki/problems/discrete_geometry/E0101/_index.md

**Statement.** Given $n$ points in $\mathbb{R}^2$, no five of which are on a
line, the number of lines containing four points is $o(n^2)$.

# wiki/problems/discrete_geometry/E0101/claims/2026_12_15_tokengrinder.md

**Claim.** Tokengrinder claims that, for each fixed $k\ge4$, among
$n$ points in the real plane with no $k+1$ collinear the maximum number
of lines containing exactly $k$ points is $o(n^2)$. The case $k=4$
answers [[problems/discrete_geometry/E0101/_index|Problem 101]].

# library/discrete_geometry/tokengrinder_2026_erdos_588/erdos_588.md

**Statement.** For each integer $k\ge4$, consider all finite sets $S$ of
$n$ points of the Euclidean plane with no $k+1$ collinear. The theorem
states that the maximum number of distinct lines meeting $S$ in exactly
$k$ points is $o(n^2)$ as $n\to\infty$. The
[definitions](https://github.com/tokengr1nder/Erdos588/blob/aebd8ab627eee5789942ed4939baf9f8d441126b/Submission/E101/OfficialDefs.lean)
count lines spanned by two distinct members of $S$. Every line meeting
$S$ in at least $k$ points is such a line and has exactly $k$ points.
This gives [[../wiki/problems/discrete_geometry/E0588/_index|Problem 588]] and
at $k=4$ gives [[../wiki/problems/discrete_geometry/E0101/_index|Problem 101]].
