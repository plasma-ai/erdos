# Mathematical subject for Problem 662

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-10-17-000002-v1, AItoBit/erdos-662-proof at 91f70364bf88c9ae8181aa82a703a7ba2d369901, archive member Challenge.lean.
Target Erdos662.not_globalThresholdConjecture.

# wiki/problems/distance_problems/E0662/_index.md

**Statement.** Consider the triangular lattice with minimal distance between two
points $1$. Denote by $f(t)$ the number of distances from any points $\leq t$.
For example $f(1)=6$, $f(\sqrt{3})=12$, and $f(3)=18$.

Let $x_1,\ldots,x_n\in \mathbb{R}^2$ be such that $d(x_i,x_j)\geq 1$ for all
$i\neq j$. Is it true that, provided $n$ is sufficiently large depending on $t$,
the number of distances $d(x_i,x_j)\leq t$ is less than or equal to $f(t)$ with
equality perhaps only for the triangular lattice?

In particular, is it true that the number of distances $\leq \sqrt{3}-\epsilon$
is less than $1$?

# wiki/problems/distance_problems/E0662/claims/2026_07_15_snyder.md

**Claim.** The claim answers the main question of
[[problems/distance_problems/E0662/_index|Problem 662]] in the negative
under each of the threshold readings it fixes: whether pairs at distance at
most $t$ or at distance below $t$ are counted, and whether the count of a
finite one-separated set is compared with the lattice neighbor count through
the average degree or through the total number of pairs.

# library/distance_problems/snyder_2026_erdos_662_corrected_global_threshold_conjecture/not_global_threshold_conjecture.md

**Statement.** Write $f(t)$ for the number of nonzero integer pairs
$(a,b)$ with $a^2+ab+b^2\le t^2$. The theorem claims there exists a real
$t\ge1$ such that for every $N$ some $n\ge N$ points at mutual distances
at least one in the Euclidean plane determine more than $nf(t)$ ordered
pairs of distinct points at distance at most $t$. Thus the average number
of such neighbors exceeds $f(t)$ in
[[../wiki/problems/distance_problems/E0662/_index|Problem 662]].
