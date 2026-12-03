---
name: research/erdos_1068/lean_counterexample_reconstruction
title: "A graph of chromatic number aleph_1 with no infinitely connected subgraph"
desc: |
  A written account of the 2026 Lean counterexample to Problem 1068: a graph on
  the vertices (t, b), t in the full tree of countable sequences of labels and
  b a sequence of letters from a set of size continuum, whose chromatic number
  is aleph_1 and none of whose induced subgraphs is infinitely connected.
created: 2026-11-17T17:02:52Z
updated: 2026-11-29T05:11:12Z
---

[[research/erdos_1068/_index|..]]

***

**Source.** The Lean file of the Conjectures.io record
`d5e35e41-6e20-43fa-8e9a-acead5e2bd48`, by Will Howe, Grant Huffman, Jensen
Kohlmeyer and Liam Kruer, submitted under the handle JenW1N and recorded on
[[problems/set_theory/E1068/claims/2026_11_15_howe_huffman_kohlmeyer_kruer|the claim page]],
with the replay receipt
[[../library/number_theory/conjectures_io_2026_lean_solutions_erdos_problems/evidence/verify/receipt_e1068_d5e35e41|receipt_e1068_d5e35e41]].
The file is 716 lines in the namespace `Erdos1068Counterexample`. The authors'
manuscript, *A counterexample to Erdős problem 1068*, was not used for this
account.

**Standing.** Author-recorded exposition of the Lean proof, read declaration by
declaration; not an independent review. It changes no status and assigns no
tier: the claim's acceptance rests on the kernel replay of the file and a graded
review of its statement, not on this page. The arrangement and notation are this
page's; the mathematics is the file's, and the last section maps each step to
the declaration that proves it.

## Statement

A graph is *infinitely connected* if it has at least two vertices and any two
of its vertices are joined by infinitely many internally disjoint paths.
$\chi(G)$ is the least cardinality of a set of colors admitting a proper
coloring of $G$.

**Theorem.** There is a graph $G$ on $\mathfrak c$ vertices with
$\chi(G)=\aleph_1$ such that $G[W]$ is not infinitely connected for any
$W\subseteq V(G)$.

Every subgraph of $G$ with vertex set $W$ is a spanning subgraph of $G[W]$, and
removing edges preserves the failure of infinite connectivity, so $G$ has no
infinitely connected subgraph at all. In particular the answer to
[[problems/set_theory/E1068/_index|Problem 1068]] is no.

## Construction

Fix a set $A$ with $|A|=\mathfrak c$. Let $\mathcal L=A^{<\omega}$, the set of
finite sequences of elements of $A$, and let $T=\mathcal L^{<\omega_1}$, the set
of sequences of elements of $\mathcal L$ of countable length, ordered by
end-extension $\subseteq$. Write $\operatorname{ht}(t)$ for the length of $t$.
$T$ is a tree of height $\omega_1$, and every countable chain in $T$ has an
upper bound: its union has countable length. For $t\in T$ and $s\in\mathcal L$
let

$$
T_{t,s}=\{u\in T: t^\frown s\subseteq u\},
$$

the cone above the immediate successor $t^\frown s$. The cones $T_{t,s}$
($s\in\mathcal L$) partition $\{u: t\subsetneq u\}$, and each is closed upward
and also downward to above $t$: if $u\in T_{t,s}$ and $t\subsetneq v\subseteq u$
then $v\in T_{t,s}$.

Let $V=T\times A^\omega$, write $y=(t_y,b_y)$ for $y\in V$ and
$\operatorname{ht}(y)=\operatorname{ht}(t_y)$, and let $V_{t,s}=T_{t,s}\times
A^\omega$. Since $|T|\le\aleph_1\cdot\mathfrak c^{\aleph_0}=
\mathfrak c$, we have $|V|=\mathfrak c$, so we may fix for each pair $(t,s)$ a
surjection

$$
\varphi_{t,s}\colon A\to V_{t,s}.
$$

For $x=(t,b)\in V$ and $n<\omega$ put $b{\restriction}n=(b(0),\ldots,b(n-1))
\in\mathcal L$ and

$$
x_n=\varphi_{t,\,b\restriction n}\bigl(b(n)\bigr)\in V_{t,\,b\restriction n}.
$$

Let $G$ be the graph on $V$ in which $x$ and $y$ are adjacent when $y=x_n$ or
$x=y_n$ for some $n$.

**(E)** If $y=x_n$ then $t_x\subsetneq t_y$. So adjacent vertices have
comparable nodes of different heights, the neighbors of $x$ of greater height
are exactly the $x_n$, and they lie in the pairwise distinct cones
$V_{t_x,\,b_x\restriction n}$, since $b_x{\restriction}n$ has length $n$. In
particular $x$ has at most one neighbor of greater height in each cone
$V_{t_x,s}$.

## The chromatic number

**Lemma 1.** $\chi(G)=\aleph_1$.

*Proof.* By (E), coloring each vertex by its height is proper, so
$\chi(G)\le\aleph_1$. Suppose $c\colon V\to\omega$ is proper. For $t\in T$ let
$C(t)=\{c(y): t\subseteq t_y\}$, which is non-increasing along $T$. Let
$t_0=\emptyset$, let $t_{k+1}\supseteq t_k$ with $k\notin C(t_{k+1})$ if there is
such a node and $t_{k+1}=t_k$ otherwise, and let $t$ be an upper bound of the
chain. If $u\supseteq t$ and $k\in C(t)\setminus C(u)$, then $u\supseteq t_k$,
so $k\notin C(t_{k+1})\supseteq C(t)$, a contradiction. Hence $C(u)=C(t)$ for
every $u\supseteq t$.

Let $s\in\mathcal L$ and $k\in C(t)$. Since $k\in C(t^\frown s)$, some $y$ with
$t^\frown s\subseteq t_y$ has color $k$; then $y\in V_{t,s}$, so
$y=\varphi_{t,s}(a)$ for some $a$. We may therefore choose
$\sigma\colon\mathcal L\to A$ with

$$
c\bigl(\varphi_{t,s}(\sigma(s))\bigr)=|s|\qquad\text{whenever } |s|\in C(t).
$$

Define $b\in A^\omega$ by $b(n)=\sigma(b{\restriction}n)$, and
let $x=(t,b)$ and $k=c(x)$. Then $k\in C(t)$ and $|b{\restriction}k|=k$, so

$$
c(x_k)=c\bigl(\varphi_{t,\,b\restriction k}(\sigma(b{\restriction}k))\bigr)
=k=c(x),
$$

although $x$ and $x_k$ are adjacent. So no coloring by $\omega$ is proper, and
$\chi(G)=\aleph_1$. ∎

## Connectivity

If $H$ is infinitely connected then:

- **(a)** for distinct vertices $y,z$ and a finite set $S\not\ni y,z$, there is
  a $y$–$z$ path in $H-S$, since each vertex of $S$ is interior to at most one
  of the internally disjoint $y$–$z$ paths;
- **(b)** $H$ is connected;
- **(c)** every vertex of $H$ has infinite degree. $H$ is infinite, since a
  finite graph has finitely many paths; if $N(y)$ were finite, (a) with
  $S=N(y)$ and any $z\notin N(y)\cup\{y\}$ would give a $y$–$z$ path avoiding
  $N(y)$.

**Lemma 2.** For no $W\subseteq V$ is $G[W]$ infinitely connected.

*Proof.* Suppose $G[W]$ is infinitely connected, and let $x=(t,b)\in W$ have
minimal height.

(i) *$t\subseteq t_y$ for every $y\in W$.* Let $y,z\in W$ be adjacent with
$t\subseteq t_y$. By (E) $t_y$ and $t_z$ are comparable. If
$t_y\subseteq t_z$ then $t\subseteq t_z$. Otherwise $t_z$ and $t$ lie below
$t_y$, so they are comparable, and $\operatorname{ht}(z)\ge\operatorname{ht}(t)$
gives $t\subseteq t_z$. Now apply (b).

(ii) *$x$ is the only vertex of $W$ over $t$.* Let $w=(t,b')\in W$ with
$b'(n)\ne b(n)$, and let $F=\{x_0,\ldots,x_n\}$. Let $I$ be the set of $y$ with
$t\subseteq t_y$ such that either

- $t_y=t$ and $b_y{\restriction}(n+1)=b{\restriction}(n+1)$, or
- $y\in V_{t,s}$ for some $s$ of length greater than $n$ with
  $s{\restriction}(n+1)=b{\restriction}(n+1)$.

We claim that if $y\in I$ and $z$ is adjacent to $y$ with $t\subseteq t_z$, then
$z\in I\cup F$. Suppose $z=y_j$. If $y$ is of the first kind, then $z=x_j\in F$
for $j\le n$, and $z\in V_{t,\,b_y\restriction j}$ is of the second kind for
$j>n$. If $y$ is of the second kind, $y\in V_{t,s}$, then $z\in V_{t,s}$ by
upward closure. Suppose instead $y=z_j$. Then $y$ is not of the first kind,
since $t\subseteq t_z\subsetneq t_y$. So $y\in V_{t,s}$. If $t_z=t$ then
$t_y\in T_{t,\,b_z\restriction j}\cap T_{t,s}$, so $b_z{\restriction}j=s$,
whence $j>n$ and $z$ is of the first kind. If $t\subsetneq t_z$ then
$z\in V_{t,s}$ by downward closure.

Now $x\in I$, $w\notin I$ and $x,w\notin F$. By (a) there is an $x$–$w$ path in
$G[W]-F$; by (i) and the claim it stays in $I$, a contradiction.

(iii) *$x$ is a cut vertex of $G[W]$.* By (c), $x$ has two distinct neighbors
$u,v\in W$. By the minimality of $\operatorname{ht}(x)$ and (E), $u=x_n$ and
$v=x_m$ with $n\ne m$, so $u\in V_{t,\,b\restriction n}$ and
$v\in V_{t,\,b\restriction m}$, two disjoint cones. Every $y\in W\setminus\{x\}$
has $t\subsetneq t_y$ by (i) and (ii). If moreover $y\in V_{t,s}$ and
$z\in W\setminus\{x\}$ is adjacent to $y$, then $z\in V_{t,s}$: by upward closure
if $t_y\subsetneq t_z$, and by downward closure if $t\subsetneq t_z\subsetneq
t_y$. So every path from $u$ in $G[W]-x$ stays in $V_{t,\,b\restriction n}$ and
never reaches $v$, contradicting (a) with $S=\{x\}$. ∎

Lemmas 1 and 2 prove the Theorem.

## Remarks

The surjections $\varphi_{t,s}$ are the one device of the construction: the
$n$-th coordinate of a history can reach any vertex of the cone named by its
first $n$ coordinates. Lemma 1 uses that reach, and it is the only use of
$|A|=\mathfrak c$: each cone contains a copy of $A^\omega$, so the surjections
need $|A|\ge|A|^{\aleph_0}\ge\mathfrak c$, and any $A$ with
$|A|^{\aleph_0}=|A|$ would serve, giving a graph on $|A|$ vertices. The Lean
file takes $A=\mathcal P(\omega)$. Lemma 2 uses only that each vertex sends one
edge into each cone above it. Lemma 2 makes no use of the countability of $W$,
so $G$ also has no uncountable infinitely connected subgraph, the property that
the earlier constructions of Soukup and of Bowler and Pitz were built to have.
The axiom of choice enters through the $\varphi_{t,s}$ and $\sigma$.

$G$ has $\mathfrak c$ vertices, so under CH it has $\aleph_1$. Granted the
consistency of PFA, ZFC does not decide whether a counterexample on $\aleph_1$
vertices exists. Under PFA, every graph with $\aleph_1$ vertices and chromatic
number $\aleph_1$ has an uncountably chromatic subgraph $H$ in which no finite
set separates two vertices, a theorem of Komjáth (P. Komjáth, Consistency
results on infinite graphs, Israel J. Math. 61 (1988), 285–294), stated here as
[[../library/set_theory/soukup_2015_trees_ladders_graphs/_index|Soukup's paper]]
reports it. Such an $H$ has a countable infinitely connected subgraph. For
distinct vertices $y,z$ of $H$ and a finite set $S$ of other vertices, $H-S$ has
a $y$–$z$ path of length at least two: $H$ is infinite, and for a vertex $w$
outside $S\cup\{y,z\}$, a $y$–$w$ path in $H-S-z$ followed by a $w$–$z$ path in
$H-S-y$ is a walk that never uses the edge $yz$, so it contains one. Let $W_0$
be two vertices of $H$, and let $W_{k+1}$ add to $W_k$, for all $y,z\in W_k$ and
finite $S\subseteq W_k\setminus\{y,z\}$, the vertices of one $y$–$z$ path of
length at least two in $H-S$. Then $W=\bigcup_k W_k$ is countable, and for all
$y,z\in W$ and finite $S\subseteq W\setminus\{y,z\}$ the graph $H[W]-S$ has a
$y$–$z$ path of length at least two; choosing such paths one at a time, each
avoiding the interiors of the earlier ones, gives infinitely many internally
disjoint paths. So under PFA every counterexample has more than $\aleph_1$
vertices, and since PFA gives $\mathfrak c=\aleph_2$, $G$ is then as small as
possible.

## Map to the Lean file

| Step | Declarations in `Erdos1068Counterexample` |
| --- | --- |
| $\mathcal L$, $T$, $V$ | `Letter`, `Label`, `History`, `Node`, `Vertex`, `Level` |
| The order on $T$ | `Prefix`, `prefix_trans`, `prefixes_comparable`, `prefix_eq_of_height_eq` |
| The cones $T_{t,s}$ and their closure properties | `Child`, `child_unique`, `child_upwards`, `child_downwards`, `extendNode` |
| Upper bounds of countable chains | `level_bound`, `chainUpper`, `prefix_chainUpper` |
| $\lvert V\rvert=\mathfrak c$ | `vertex_cardinality`, `mk_vertex_le`, `vertexCode` |
| The surjections $\varphi_{t,s}$ | `target`, `target_child`, `target_hits` |
| $G$ and (E) | `Forward`, `graph`, `forward_height`, `adjacent_comparable`, `forward_same_child_unique` |
| Lemma 1: the node $t$ | `trimColor`, `paletteChain`, `StablePalette`, `exists_stablePalette`, `stablePalette_child_color` |
| Lemma 1: the history $b$ | `paletteSchedule`, `diagonalHistory`, `every_nat_coloring_conflict`, `chromaticCardinal_eq` |
| (a), (b), (c) | `infinite_connected_avoids`, `infinite_connected_connected`, `infinite_connected_infinite`, `infinite_connected_neighbors` |
| Lemma 2 (i) | `adjacent_preserves_cone`, `walk_preserves_on` |
| Lemma 2 (ii) | `Inside`, `Frontier`, `inside_boundary` |
| Lemma 2 (iii) | `adjacent_preserves_child` |
| The Theorem | `no_infinitelyConnected_induce`, then `target` |
