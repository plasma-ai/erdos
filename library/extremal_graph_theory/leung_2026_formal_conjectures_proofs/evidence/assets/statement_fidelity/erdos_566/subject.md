# Mathematical subject for Problem 566

Frozen 2026-12-22 00:32 UTC.

Registry PALOMAR-2026-12-08-000004-v1, member `erdos-566/Challenge.lean`.
Targets `Erdos566.erdos_566`.

# wiki/problems/ramsey_theory/E0566/_index.md

**Statement.** Let $G$ be such that any subgraph on $k$ vertices has at most
$2k-3$ edges. Is it true that, if $H$ has $m$ edges and no isolated vertices,
then

$$
R(G,H)\ll m?
$$

**Statement (modified).** Let $G$ be such that any subgraph on $k\geq 2$
vertices has at most $2k-3$ edges. Is it true that, if $H$ has $m$ edges and
no isolated vertices, then

$$
R(G,H)\ll m?
$$

**Notes.** The erdosproblems.com wording fails at the smallest subgraph sizes.
Its hypothesis quantifies over every subgraph on $k$ vertices, including $k=1$,
and a single vertex has $0>2\cdot1-3=-1$ edges, so no graph with a vertex
satisfies it (the vertexless graph, if admitted, fails at $k=0$, where $0>-3$);
the question then concerns an empty class of graphs and holds only for want of
an instance. The failure is this page's own elementary check. The defect is
already in the posers' text: [EFRS93] Question 1 (p. 398) asks "If every
subgraph $S$ of $G$ satisfies $q(S)\le2p(S)-3$, is $G$ necessarily Ramsey size
linear?", and its prose form on p. 395 ("each subgraph $H$ of order $m$ has size
at most $2m-3$") is unrestricted as well. The change inserts "$\geq 2$" after
"any subgraph on $k$", which excludes exactly the sizes $k\le1$ at which no
graph can meet the hypothesis; it is the corpus's own correction and an
exclusion of size-degenerate values, the formal-conjectures file states the same
restriction to vertex sets of at least two elements (it follows
erdosproblems.com and is not a further source), and no source of higher rank
supplies a range. Above the excluded sizes no failure remains: for $k=2$ and
$k=3$ the bound ($1$ and $3$ edges) holds in every graph, at $k=4$ it excludes
exactly $K_4$, which is not Ramsey size linear by [EFRS93] Corollary 1 ($p=4$,
$q=6=2p-2$), and the corrected class is not empty, since it contains the graphs
$K_1+T_{p-1}$ of [EFRS93] Corollary 2. The results the page counts, in [EFRS93]
and [BGS24], all concern graphs of this class. No result about the
erdosproblems.com wording exists beyond the vacuity check recorded here, which
settles no instance of the modified Statement.

**Formulation.** The erdosproblems.com wording as accessed 2026-09-17T15:40Z
(page last edited 18 January 2026). $R(G,H)$ is the least $N$ such that every
red-blue coloring of the edges of $K_N$ has a red $G$ or a blue $H$, and
"$R(G,H)\ll m$" means $R(G,H)\le C_G\,m$ with $C_G$ depending only on $G$: in
the words of [EFRS93] (Definition 1, p. 390), $G$ is Ramsey size linear. The
statement is Question 1 of that paper (p. 398), quoted under Notes. On subgraphs
with at least two vertices the density condition is automatic for $k\le3$ (a
triangle has $3=2\cdot3-3$ edges) and first bites at $k=4$, where it excludes
$K_4$. The threshold is the largest possible: by [EFRS93] Corollary 1, a graph
with $p\ge3$ vertices and $q\ge2p-2$ edges is not Ramsey size linear. The
erdosproblems.com commentary credits [EFRS93] with Ramsey size linearity for
every graph on $n$ vertices having at most $n+1$ edges; [EFRS93] Theorem 4
states this for connected $G$, and connectedness is needed ($K_4\cup2K_2$ has
$8$ vertices and $8$ edges and contains $K_4$, which is not Ramsey size linear).

# wiki/problems/ramsey_theory/E0566/claims/2026_11_11_howe_et_al.md

**Claim.** There is a fixed finite bipartite, $2$-degenerate graph $G$
in which each set of $k\ge2$ vertices spans at most $2k-3$ edges, yet
$R(G,K_{2^{570m}})>2^{1144m-1}$ for all sufficiently large positive
integers $m$. These cliques have no isolated vertices and fewer than
$2^{1140m-1}$ edges. The ratio exceeds $2^{4m}$, contradicting the
modified Statement.

# library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_566.md

**Statement.** There is a finite simple graph $G$ in which every set
of $k\ge2$ vertices spans at most $2k-3$ edges, yet no real $c>0$ bounds
$R(G,H)$ by $c\,e(H)$ for every finite simple graph $H$ without isolated
vertices.
