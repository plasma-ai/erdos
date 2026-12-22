# Mathematical subject for Problem 181

Frozen 2026-12-22T03:12:54Z.
The accompanying `verification.md` is `docs/verification.md` as read at that time.

The file `erdos_181_formalization.tar.gz` contains the tree of
`cadamcat/hypercube-ramsey-lean4` at
`ad206e1bf8240c28b538dfe72f10364cbc1591da`.
The supplied files `Challenge.lean`, `Challenge.json`, `LICENSE` and
`NOTICE` are the corresponding archive members. The toolchain is
`leanprover/lean4:v4.34.1`.
The target in `HypercubeRamsey/Main.lean` and `Challenge.lean` is
`Erdos181.erdos_181`.

## `wiki/problems/ramsey_theory/E0181/_index.md`

Excerpt from lines 25-37

**Statement.** Let $Q_n$ be the $n$-dimensional hypercube graph (so that $Q_n$
has $2^n$ vertices and $n2^{n-1}$ edges). Prove that

$$
R(Q_n) \ll 2^n.
$$

**Formulation.** The erdosproblems.com wording as accessed 2026-09-18 (the page
shows no last-edited date). $R(Q_n)$ is the least $N$ such that every red-blue
coloring of the edges of $K_N$ contains a monochromatic copy of $Q_n$, and
"$R(Q_n)\ll2^n$" means
$R(Q_n)\le C\,2^n$ for an absolute constant $C$; in the words of the 1975
source, whether the set of cubes is an $L$-set.

## `wiki/problems/ramsey_theory/E0181/claims/2026_10_06_openai.md`

Excerpt from lines 40-49

Theorem 1.1 that there is an absolute constant $C>0$ with

$$
R(Q_n)\le C\,2^n\qquad\text{for every integer }n\ge0,
$$

where $Q_n$ is the graph on $\{0,1\}^n$ whose edges join vectors differing
in one coordinate and $R(H)$ is the least $M$ such that every red-blue
coloring of the edges of $K_M$ contains a monochromatic copy of $H$, not
necessarily induced.

## `wiki/problems/ramsey_theory/E0181/claims/2026_10_06_openai.md`

Excerpt from lines 56-59

With the two-block lower bound $R(Q_n)\ge3\cdot2^{n-1}-1$
that the introduction records, the theorem determines the order of
$R(Q_n)$; the manuscript says it gives no numerical value of $C$ and does
not decide whether $R(Q_n)/2^n$ converges.

## `library/ramsey_theory/openai_2026_hypercube_ramsey_number_has_linear_order/theorem_1_1.md`

Excerpt from lines 17-39

$Q_n$ is the graph on the binary words of length $n$, two words being
adjacent when they differ in one coordinate; it has $2^n$ vertices and is
bipartite for $n\ge1$ with classes of size $2^{n-1}$. For a finite graph
$H$, $R(H)$ is the smallest $M$ for which no red-blue coloring of the edges
of $K_M$ avoids a monochromatic copy of $H$; the manuscript adds that "The
copy is not required to be induced" (p. 1).

**Theorem 1.1.** There is an absolute constant $C>0$ such that

$$
R(Q_n)\le C\,2^n\qquad\text{for every integer }n\ge0.
$$

The manuscript states that the theorem "gives no numerical value for $C$ and
does not determine whether $R(Q_n)/2^n$ converges or what its limiting value
would be" (p. 2), and records beside it the two-block lower bound
$R(Q_n)\ge3\cdot2^{n-1}-1$ for $n\ge1$, so that, the manuscript concludes,
the claimed theorem would determine the order of growth
$R(Q_n)=\Theta(2^n)$. Two consequences are drawn in Section 1.1: for a
subgraph $H$ of $Q_d$ with $2^d\le A|V(H)|$ for a fixed $A\ge1$,
monotonicity gives $R(H)\le CA|V(H)|$; and for integers $d\ge0$, $k\ge1$
and a spanning subgraph $F$ of $Q_d$, the Cartesian power satisfies
$R(F^{\square k})\le C|V(F)|^k$ with the same $C$.
