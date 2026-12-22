---
name: extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1
title: Theorem 1, a spanning cube in every dimension
desc: |
  A fixed missing fraction of $1/(2\cdot10^{250})$ suffices for a
  spanning cube in every dimension.
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:48:32Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/_index|Howe, Huffman, Kohlmeyer and Kruer]],
12 December 2026, Theorem 1, p. 1. The reduction and the proof in
small dimensions are in §2, p. 2.

**Statement.** Fix $c=1/(2\cdot10^{250})$. For every integer $r\ge0$,
every simple undirected graph $G$ on $N=2^r$ vertices satisfying
$\delta(G)>(1-c)N$ has a spanning subgraph isomorphic to $Q_r$.
Equivalently, there is a bijection from $\{0,1\}^r$ to the host
vertices taking pairs at Hamming distance one to edges. Other
pairs may also be adjacent in $G$.

**Read depth.** Proof verified in the
[[../wiki/problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 UTC. The review includes the large-dimension
input, the prescribed split there and every smaller dimension.
The [Lean declaration](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/Erdos1035.lean#L6021-L6025)
uses the stated constant via `uniform_cube`. Only its statement
was checked here.

## Proof

For $r\ge10^{130}+1$ put $n=r-1$, $m=2^n$. Take any prescribed
equal partition of the host and index each part by $\{0,1\}^n$.
Every vertex has fewer than $cN=2cm=10^{-250}m$ nonneighbors
counting itself. Thus the relation of cross edges has the requisite
bounds on both rows and columns for
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|Theorem 2]].

Deleting the first bit is a bijection on each parity class onto
the shorter words. For opposite parities the first bits differ
when the suffixes agree and coincide when the suffixes differ
in one bit. These are exactly the cube edges. The two permutations
from Theorem 2 therefore put all cube edges in the host, with
the even and odd vertices in their respective prescribed parts.

For $0\le r\le10^{130}$ minimize the number of cube edges sent to
nonedges over all bijections $F$. Let $A_z$ be the closed radius-one
ball about $z$ and $M(z)$ the words whose images are nonadjacent
to $F(z)$. Then $z\in M(z)$ and $|M(z)|<cN$. If a cube edge at $u$
is lost, choose $w$ outside

$$
\bigcup_{z\in A_u}M(z)\ \cup\ \bigcup_{z\in M(u)} A_z.
$$

This union has size at most $2(r+1)cN<N$. The first part contains
$A_u$, so $w$ is distinct from $u$ and nonadjacent to it in the cube.
By the first exclusion $F(w)$ is adjacent to the images of all
neighbors of $u$. By the second, $F(u)$ is adjacent to the images
of all neighbors of $w$. Swapping the labels thus repairs every
lost edge at either vertex and leaves all other edges unchanged,
contradicting minimality. When $cN\le1$, including $r=0$, the
degree hypothesis is impossible.

**Bears on.** [[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]].
The constant is fixed before choosing either the dimension or the graph.
