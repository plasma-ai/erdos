# Mathematical subject for Problem 129

Frozen 2026-12-22 00:53 UTC.

## wiki/problems/ramsey_theory/E0129/_index.md

**Statement.** Let $R(n;k,r)$ be the smallest $N$ such that if the edges of
$K_N$ are $r$-coloured then there is a set of $n$ vertices which does not
contain a copy of $K_k$ in at least one of the $r$ colours. Prove that there is
a constant $C=C(r)>1$ such that

$$
R(n;3,r) < C^{\sqrt{n}}.
$$

## wiki/problems/ramsey_theory/E0129/claims/2025_10_20_girao.md

**Claim excerpt.** [[problems/ramsey_theory/E0129/_index|Problem 129]] asks, with
$R(n;k,r)$ the least $N$ such that every $r$-coloring of the edges of $K_N$
has a set of $n$ vertices missing $K_k$ in some color, for a constant
$C=C(r)>1$ with $R(n;3,r)<C^{\sqrt n}$. Girão's observation, written into
the erdosproblems.com commentary by its curator, is that this is false as
written, because $R(n;3,2)\ge C^n$ for an absolute constant $C>1$: color the
edges of $K_N$ red or blue independently and uniformly at random. Any $n$
vertices span $\gg n^2$ pairwise edge-disjoint triangles, each red with
probability $1/8$ independently of the others, so the probability that the
set has no red triangle is at most $(7/8)^{cn^2}$, and the same for blue; a
union bound over the $\binom Nn\le(eN/n)^n$ sets and the two colors leaves
a coloring in which every $n$-set contains a triangle of each color once
$N\le C^n$. Hence $R(n;3,2)\ge C^n$, and no $C(2)^{\sqrt n}$ exceeds an
exponential in $n$ for large $n$, which already refutes the statement.
erdosproblems.com credits Girão with this case $r=2$ and no more. The extension
to every $r$, the same argument with probability $r^{-3}$ for each color and a
union bound over the $r$ colors, is not Girão's: the thread's comment of 28
February 2026 runs it for every $r$ through Steiner triple systems, in a
construction its poster attributes to GPT-5.2.
