# Written mathematical subject for Problem 638

Frozen 2026-12-22T03:23:53Z.

## Problem and conventions

Source `wiki/problems/ramsey_theory/E0638/_index.md`, lines 26–41

**Statement.** Let $S$ be a family of finite graphs such that for every $n$
there is some $G_n\in S$ such that if the edges of $G_n$ are coloured with $n$
colours then there is a monochromatic triangle.

Is it true that for every infinite cardinal $\aleph$ there is a graph $G$ of
which every finite subgraph is in $S$ and if the edges of $G$ are coloured with
$\aleph$ many colours then there is a monochromatic triangle.

**Statement (modified).** Let $S$ be a family of finite graphs, closed under
taking subgraphs, such that for every $n$ there is some $G_n\in S$ such that if
the edges of $G_n$ are coloured with $n$ colours then there is a monochromatic
triangle.

Is it true that for every infinite cardinal $\aleph$ there is a graph $G$ of
which every finite subgraph is in $S$ and if the edges of $G$ are coloured with
$\aleph$ many colours then there is a monochromatic triangle.

Source `wiki/problems/ramsey_theory/E0638/_index.md`, lines 71–88

**Formulation.** The erdosproblems.com wording (page last edited 10 April 2026).
"Every finite subgraph is in $S$" is read with subgraphs not necessarily
induced, as the wording says. erdosproblems.com cites [Er97d] and quotes Erdős's
own sentence from its item 9, "if the answer is affirmative many extensions and
generalisations will be possible". Erdős's original wording is item 9 of [Er97d]
(pp. 83--84), which the statement above follows nearly word for word. Its
"$G(n)$" and "$G(m)$" are indexed by the number of colors, not by order (the
paper's $G(n)$ elsewhere is a graph of order $n$, but under that reading both
the hypothesis and the conclusion of item 9 would be unsatisfiable: coloring the
edge $uv$ of a graph on $n$ vertices by the highest binary digit in which $u$
and $v$ differ uses at most $n$ colors with every color class bipartite, and a
graph on an infinite number $m$ of vertices has at most $m$ edges, which an
injective $m$-coloring leaves without a monochromatic triangle), so
erdosproblems.com's "a graph $G$" matches Erdős; and the item says nothing about
closure of $S$ under subgraphs. An analog with induced subgraphs in place of
subgraphs, with $S$ closed under induced subgraphs, is a variant; the note
[Sa26] claims the same negative answer for it (Main Theorem 1, p. 2; Proposition
18, p. 10).

## Claim and scope

Source `wiki/problems/ramsey_theory/E0638/claims/2026_04_26_saturnino.md`, lines 31–38 (excerpt)

**Claim.** There is a class $S_{\mathrm{ord}}$ of finite graphs, closed
under isomorphism and under taking finite subgraphs, such that for every
positive integer $n$ some member forces a monochromatic triangle under every
coloring of its edges with $n$ colors, while for no infinite cardinal
$\kappa$ is there a graph $G$, all of whose finite subgraphs lie in
$S_{\mathrm{ord}}$, that forces a monochromatic triangle under every
coloring with $\kappa$ colors; and there is a class $S_{\mathrm{ind}}$ with
the same two properties for induced subgraphs.

Source `wiki/problems/ramsey_theory/E0638/claims/2026_04_26_saturnino.md`, lines 60–64 (excerpt)

**Scope.** Full: the class $S_{\mathrm{ord}}$ is closed under taking
subgraphs and meets the hypothesis, so a correct proof answers no to the
modified Statement of
[[problems/ramsey_theory/E0638/_index|Problem 638]], which asks the question
for such families.

The induced-subgraph statement is a separate part of the same theorem.
The written subject includes both parts.

## Mathematical statements from the source record

Source `library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1.md`, lines 21–50

Conventions (pp. 1--2). Graphs are simple, and a copy or subgraph is an
ordinary (not necessarily induced) one unless stated otherwise. For a cardinal
$\kappa$, $G\to(K_3)^2_\kappa$ means that every coloring of $E(G)$ with
$\kappa$ colors has a monochromatic ordinary triangle. $\mathrm{Age}(G)$ is
the class of finite ordinary subgraphs of $G$ up to isomorphism, and
$\mathrm{Age}_{\mathrm{ind}}(G)$ the class of its finite induced subgraphs up
to isomorphism.

**Main Theorem 1** (p. 2), in two parts.

*Ordinary subgraphs.* There is a class $\mathcal S_{\mathrm{ord}}$ of finite
graphs, closed under isomorphism and under ordinary finite subgraphs, such
that

1. for every positive integer $n$, some graph $G$ in
   $\mathcal S_{\mathrm{ord}}$ satisfies $G\to(K_3)^2_n$; and
2. for no infinite cardinal $\kappa$ is there a graph $G$ with
   $\mathrm{Age}(G)\subseteq\mathcal S_{\mathrm{ord}}$ and
   $G\to(K_3)^2_\kappa$.

*Induced subgraphs.* There is a class $\mathcal S_{\mathrm{ind}}$ of finite
graphs, closed under isomorphism and under finite induced subgraphs, with
property 1 for $\mathcal S_{\mathrm{ind}}$ and with property 2 for
$\mathcal S_{\mathrm{ind}}$ and $\mathrm{Age}_{\mathrm{ind}}(G)$ in place of
$\mathcal S_{\mathrm{ord}}$ and $\mathrm{Age}(G)$.

The paper restates the two parts as Proposition 14 (p. 8), "The
ordinary-subgraph hereditary version is false", and Proposition 18 (p. 10),
"The induced-subgraph hereditary version is false", and derives Main
Theorem 1 from them (p. 10).

Source `library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/theorem_2.md`, lines 18–35

Definitions (p. 3). For a graph $G$, $\mathcal K_3(G)$ is the hypergraph
whose vertex set is $E(G)$ and whose hyperedges are the edge sets of
ordinary triangles in $G$; the note identifies it with the triangle
hypergraph $T(G)$ of Definition 3 (p. 3) in the proof of Proposition 5
(p. 4) and in Section 9 (p. 11). For an integer $m\ge2$, a Berge cycle of length $m$
in a hypergraph $H$ is a sequence
$v_0,F_0,v_1,F_1,\dots,v_{m-1},F_{m-1},v_0$ of distinct vertices $v_i$ and
distinct hyperedges $F_i$ of $H$ with $v_i,v_{i+1}\in F_i$ for all
$i$, indices taken modulo $m$. The Berge-girth $\mathrm{bgirth}(H)$ is
the least length of a Berge cycle in $H$, or $+\infty$ if there is none.

**Theorem 2** (p. 3; the note's "Nešetřil–Rödl sparse triangle-copy Ramsey
theorem"). For all integers $r\ge2$ and $\ell\ge3$ there is a finite
simple graph $G$ such that

1. every coloring of $E(G)$ with $r$ colors has a monochromatic ordinary
   triangle, that is, $G\to(K_3)^2_r$; and
2. $\mathrm{bgirth}(\mathcal K_3(G))>\ell$.

Source `library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/lemma_4.md`, lines 16–23

Definition 3 (p. 3). The triangle hypergraph $T(G)$ of a graph $G$ has
vertex set $E(G)$, and $\{e_1,e_2,e_3\}$ is a hyperedge exactly when
$e_1,e_2,e_3$ are the three edges of an ordinary triangle of $G$. For a
cardinal $\kappa$, $G\to(K_3)^2_\kappa$ means that every coloring of
$E(G)$ with $\kappa$ colors has a monochromatic ordinary triangle (p. 1).

**Lemma 4** (p. 4). For every graph $G$ and every cardinal $\kappa$,
$G\to(K_3)^2_\kappa$ if and only if $\chi(T(G))>\kappa$.

Source `library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9.md`, lines 16–23

Definition 6 (p. 5). An ordinary minimal 2-Ramsey core is a finite graph
$M$ with $M\to(K_3)^2_2$ such that no proper ordinary subgraph of $M$
has this property.

**Proposition 9** (p. 6; the note's "Finite avoidance principle"). Let
$\mathcal F$ be a finite family of ordinary minimal 2-Ramsey cores, and let
$n\ge2$. Then some finite simple graph $W$ satisfies $W\to(K_3)^2_n$ and
contains no member of $\mathcal F$ as an ordinary subgraph.

## Full proof

The supplied `proof.pdf` was Brian Saturnino, *A counterexample to a hereditary
triangle Ramsey compactness problem*, revised edition, 26 April 2026 at 20:08,
[erdosproblems.com post 5918](https://www.erdosproblems.com/forum/thread/638#post-5918).
The edition is identified by
`library/ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/_index.md`.
The proof comprises pp. 1–11, §§1–9 and references. The printed pages govern.
There is no computational input or native claim premise.

## External statements

António Girão and Robert Hancock,
[Two Ramsey problems in blowups of graphs](https://doi.org/10.1016/j.ejc.2024.103984),
*European Journal of Combinatorics* **120** (2024), 103984.
The three supplied images came from the
[published PDF](https://ora.ox.ac.uk/objects/uuid%3A63e5710f-e97a-4b44-8885-4d3fa4f43dc3/files/rr494vm435),
accessed 2026-12-22, © 2024 Elsevier Ltd.,
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

- Page 1, §1 (`premises/girao_hancock_1.png`). The relation
  $G\xrightarrow{r}H$ requires a monochromatic copy of $H$ in every
  $r$-coloring of the edges of $G$.
- Page 2, between Theorems 1.4 and 1.5 (`premises/girao_hancock_2.png`).
  A graph is 3-chromatically connected if it has at least three vertices
  and deleting any set inducing a bipartite graph leaves a connected graph.
- Page 3, §1.1 through Theorem 1.7 (`premises/girao_hancock_3.png`).
  The vertices of $H(G)$ are the edges of $G$. Its hyperedges are the
  edge sets of all copies of $H$ in $G$. A cycle uses distinct hyperedges
  in cyclic order with a distinct vertex witnessing each consecutive
  intersection, including the last with the first. Two shared vertices
  suffice for length two. Girth counts hyperedges in a shortest cycle.
  Given $r,s\in\mathbb N$ and a 3-chromatically connected $H$, some $G$
  satisfies both $G\xrightarrow{r}H$ and $g(H(G))>s$. The authors cite
  J. Nešetřil and V. Rödl, *Sparse Ramsey graphs*, Combinatorica **4**
  (1984), 71–78, Theorem 4.2, their reference [3].

The Stacks Project,
[Theorem 5.14.4, tag 08ZU](https://stacks.math.columbia.edu/tag/08ZU),
read 2026-12-22. Quasi-compactness is preserved by arbitrary products
(Tychonov's theorem).
