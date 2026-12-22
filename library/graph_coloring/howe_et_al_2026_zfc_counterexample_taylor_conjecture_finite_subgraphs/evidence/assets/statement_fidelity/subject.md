# Mathematical subject for Problem 736

Frozen 2026-12-22T03:43:02Z. The verification guide is
`docs/verification.md`.

Source repository Ghuffy1/erdos736-jsp at
`c2a7fb2c83618b55492e158ed31ffb3bbcd25c59`.
The selected statements in `Erdos736.lean` are

- `Erdos736.erdos_736` (lines 1899–1902)
- `Erdos736.full_solution` (lines 1884–1886)

The comparison files for the source card are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`.
The challenge imports Mathlib modules and uses placeholders for the proofs.

Source wiki/problems/graph_coloring/E0736/_index.md lines 26–28

**Statement.** Let $G$ be a graph with chromatic number $\aleph_1$. Is there,
for every cardinal number $m$, some graph $G_m$ of chromatic number $m$ such
that every finite subgraph of $G_m$ is a subgraph of $G$?

Source wiki/problems/graph_coloring/E0736/claims/2026_11_11_howe_huffman_kohlmeyer_kruer.md lines 39–43

**Claim.** Howe, Huffman, Kohlmeyer and Kruer claim that in ZFC some
graph $G$ of chromatic number $\aleph_1$ has the following property.
If every finite subgraph of $H$ occurs as an ordinary subgraph of $G$,
then $\chi(H)\le2^{\aleph_0}$. Thus $m=(2^{\aleph_0})^+$ refutes
[[problems/graph_coloring/E0736/_index|Problem 736]].

Source library/graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1.md lines 17–21

**Statement.** In ZFC the authors claim a simple undirected graph $G$ with
$\chi(G)=\aleph_1$ such that every graph $H$ satisfies
$\chi(H)\le2^{\aleph_0}$ if every finite subgraph of $H$ embeds into $G$.
An embedding is injective and preserves edges. It need not preserve
nonedges.
