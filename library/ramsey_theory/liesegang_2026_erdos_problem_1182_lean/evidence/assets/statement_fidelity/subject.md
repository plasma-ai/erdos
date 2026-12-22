# Mathematical subject for Problem 1182

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-11-28-000021-v1, Liesegang/erdos-1182-lean at 92fa79dc1e872d725aa07c13b507c7f217a1b64a, archive member Challenge.lean.

## Registered targets

- `Erdos1182.erdos_1182.parts.i`
- `Erdos1182.erdos_1182.parts.ii`
- `Erdos1182.erdos_1182.parts.iii`
- `Erdos1182.erdos_1182.variants.ramsey_ge`
- `Erdos1182.erdos_1182.variants.chvatal`
- `Erdos1182.erdos_1182.variants.F_ge_pred`
- `Erdos1182.erdos_1182.variants.f_lower`
- `Erdos1182.erdos_1182.variants.f_upper`

**Statement.** Let $f(n)$ be maximal such that there is a connected graph $G$
with $n$ vertices and $f(n)$ edges such that

$$
R(K_3,G)= 2n-1.
$$

Let $F(n)$ be maximal such that every connected graph $G$ with $n$ vertices and
$\leq F(n)$ edges has

$$
R(K_3,G)= 2n-1.
$$

Estimate $f(n)$ and $F(n)$. In particular, is it true that $F(n)/n\to \infty$?

**Formulation.** The erdosproblems.com wording (page last edited 11 April 2026).
$R(K_3,G)$ is the least $N$ such that every two-coloring of the edges of $K_N$
contains a red triangle or a blue copy of $G$; for connected $G$ on $n$ vertices
$R(K_3,G)\ge2n-1$ always, so the equation asks for equality, which the sources
call $G$ being $3$-good (or $K_3$-good). The letters follow Erdős's 1978 problem
paper, $f$ for the threshold reached by some graph and $F$ for the threshold
every graph meets.

**Claim.** $f(n)=\Theta(n^{3/2}\sqrt{\log n})$ and $F(n)=\Theta(n)$. The latter
rules out $F(n)/n\to\infty$.

## Part i

**Statement.** Let $f(n)$ be the maximum number of edges in a
connected simple $n$-vertex graph $G$ satisfying $R(K_3,G)=2n-1$.
The claimed order of $f(n)$ is $n^{3/2}\sqrt{\log n}$, up to positive
constant factors for all sufficiently large $n$.

## Part ii

**Statement.** Let $F(n)$ be the largest $q\le\binom n2$ for which
every connected simple graph on $n$ vertices with at most $q$ edges has
Ramsey number $2n-1$ against the triangle. The claimed order is linear,
with positive lower and upper constants for all sufficiently large $n$.

## Part iii

**Statement.** For the maximum edge threshold $F(n)$ guaranteeing
$R(K_3,G)=2n-1$ for every connected $n$-vertex graph $G$ up to that
threshold, the ratio $F(n)/n$ does not tend to $+\infty$.
