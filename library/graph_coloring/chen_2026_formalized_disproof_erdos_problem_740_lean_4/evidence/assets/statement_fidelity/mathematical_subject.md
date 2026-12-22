# Mathematical subject

Frozen 2026-12-21 UTC.

# wiki/problems/graph_coloring/E0740/_index.md

**Statement.** Let $\mathfrak{m}$ be an infinite cardinal and $G$ be a graph
with chromatic number $\mathfrak{m}$. Let $r\geq 1$. Must $G$ contain a subgraph
of chromatic number $\mathfrak{m}$ which does not contain any odd cycle of
length $\leq r$?

# wiki/problems/graph_coloring/E0740/claims/2026_09_06_land.md

**Claim.** Johan Land claims a negative answer in ZFC alone. He gives a
graph $G$ with $\chi(G)=\aleph_1$ such that every triangle-free subgraph,
induced or not, would have a proper coloring with countably many colors.
For $\mathfrak{m}=\aleph_1$ and $r=3$ this would rule out a subgraph of
chromatic number $\mathfrak{m}$ avoiding all odd cycles of length at most
$r$. The graph has $2^{\aleph_0}$ vertices, so the claim addresses
the formulation with no bound on the vertex set.

# library/graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/erdos_740.md

**Statement.** The final declaration denies that every simple graph of
infinite chromatic number has, for every natural $r$, a subgraph with
the same chromatic number and no odd cycle of length at most $r$. The
witness at $r=3$ has chromatic number $\aleph_1$ and every triangle-free
subgraph has chromatic number at most $\aleph_0$.
