# Mathematical subject for Problem 782

Frozen 2026-12-22T02:51:25Z.

Registry PALOMAR-2026-12-09-000017-v2. Repository max-otc/crx-erdos-782 at 79c61ae5e8ebd8569e16489f0112ef675d856b59. Archive member Challenge.lean.

Targets Erdos782.not_erdos_782_ii.

Source wiki/problems/diophantine_problems/E0782/_index.md lines 29–56

**Statement.** Do the squares contain arbitrarily long quasi-progressions? That
is, does there exist some constant $C>0$ such that, for any $k$, the squares
contain a sequence $x_1,\ldots,x_k$ where, for some $d$ and all $1\leq i<k$,

$$
x_i+d\leq x_{i+1}\leq x_i+d+C.
$$

Do the squares contain arbitrarily large cubes

$$
a+\left\{ \sum_i \epsilon_ib_i : \epsilon_i\in \{0,1\}\right\}?
$$

**Statement (modified).** Do the squares contain arbitrarily long
quasi-progressions? That is, does there exist some constant $C>0$ such that, for
any $k$, the squares contain a sequence $x_1,\ldots,x_k$ where, for some
$d\geq1$ and all $1\leq i<k$,

$$
x_i+d\leq x_{i+1}\leq x_i+d+C.
$$

Do the squares contain arbitrarily large cubes

$$
a+\left\{ \sum_i \epsilon_ib_i : \epsilon_i\in \{0,1\}\right\}?
$$

Source wiki/problems/diophantine_problems/E0782/claims/2026_12_13_guillabert.md lines 38–40

**Claim.** Max Guillabert claims that Hilbert cubes of integer squares
with nonzero integer generators have bounded dimension. This bounds their
cardinality too, since $d$ generators yield at most $2^d$ vertices.

Source library/diophantine_problems/guillabert_2026_erdos_problem_782_ii/not_erdos_782_ii.md lines 19–22

states, without a hypothesis, that there is a natural $d$ for which no
integers $a,b_1,\ldots,b_d$ with all $b_i\ne0$ have
$a+\sum_{i\in I}b_i$ a square for every subset $I$ of the indices.
Signs and repetitions are unrestricted.
