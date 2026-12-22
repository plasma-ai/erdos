# Mathematical subject for Problem 742

Frozen 2026-12-22T02:51:16Z.

Registry PALOMAR-2026-11-01-000011-v1. Repository jtraverso/murty-simon-conjecture at adadd2fbd0ba9e9c71faadd105f357f7b12a814f. Archive member Challenge.lean copied as Challenge.lean. Guide docs/verification.md copied as verification.md.

Targets MurtySimonConjecture.murty_simon, MurtySimonConjecture.murty_simon_equality, MurtySimonConjecture.murty_simon_sharp, MurtySimonConjecture.lemma_1_2, MurtySimonConjecture.lemma_1_3.

Source wiki/problems/extremal_graph_theory/E0742/_index.md lines 25–40

**Statement.** Let $G$ be a graph on $n$ vertices with diameter $2$, such that
deleting any edge increases the diameter of $G$. Is it true that $G$ has at most
$n^2/4$ edges?

**Formulation.** The erdosproblems.com wording, accessed 2026-09-19 (the page
showed no last-edited date). Such a graph is a minimal graph of diameter $2$
(Füredi's term) or a diameter-$2$-critical graph; since the number of edges is
an integer, "at most $n^2/4$" is "at most $\lfloor n^2/4\rfloor$", the bound
Erdős prints as $[n^2/4]$ and Füredi as $\lfloor n^2/4\rfloor$. The complete
bipartite graph
$K_{\lfloor n/2\rfloor,\lceil n/2\rceil}$ for $n\ge3$ has diameter $2$,
loses it when any edge is deleted, and has exactly $\lfloor n^2/4\rfloor$
edges. Thus the bound would be best possible. Füredi's Conjecture 1.1
adds the equality clause that this is the only extremal graph, which
the erdosproblems.com wording does not ask. The statement is for every
$n$.

Source wiki/problems/extremal_graph_theory/E0742/claims/2026_10_28_das_fox.md lines 34–39

**Claim.** Sanjana Das and Jacob Fox claim that a diameter-$2$-critical
graph on $n\ge3$ vertices has at most $\lfloor n^2/4\rfloor$ edges, with
equality only for $K_{\lceil n/2\rceil,\lfloor n/2\rfloor}$. The inequality
alone answers
[[problems/extremal_graph_theory/E0742/_index|Problem 742]]
affirmatively. A graph of diameter two must have at least three vertices.

Source wiki/problems/extremal_graph_theory/E0742/claims/2026_10_28_das_fox.md lines 48–59

> diameter-2-critical if its diameter is 2 and deleting any edge increases
> the diameter. Theorem 1.1: every diameter-2-critical graph on n vertices
> has at most ⌊n²/4⌋ edges (murty_simon), and a diameter-2-critical graph
> with ⌊n²/4⌋ edges is isomorphic to K_{⌈n/2⌉,⌊n/2⌋}
> (murty_simon_equality). Also: for n ≥ 3, K_{⌈n/2⌉,⌊n/2⌋} is
> diameter-2-critical with ⌊n²/4⌋ edges, so the bound is attained
> (murty_simon_sharp); Lemma 1.2,
> |E(G) \ M| ≤ |non-edges of G| for every maximal matching M of a
> diameter-2-critical graph G (lemma_1_2); and Lemma 1.3, a
> diameter-2-critical graph with equality in Lemma 1.2 for every maximal
> matching is triangle-free (lemma_1_3). Five statements; the bound holds
> for every n, with no lower bound on n.

Source library/extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1.md lines 18–22

**Statement.** Suppose $n\ge3$ and $G$ is a simple graph on $n$ vertices.
Any two vertices have distance at most two, and after deleting any edge
some pair loses this property. The theorem states that
$|E(G)|\le\lfloor n^2/4\rfloor$, with equality only if
$G\cong K_{\lceil n/2\rceil,\lfloor n/2\rfloor}$.

Source library/extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon.md lines 18–25

**Statement.** Let $G$ be a simple graph on a finite type $V$ with
decidable equality and decidable adjacency. The hypothesis
`IsDiameterTwoCritical G` says that $G$ has extended diameter two and
deleting any one edge gives extended diameter strictly greater than two.
The conclusion bounds the number of edges by $\lfloor |V|^2/4\rfloor$.
There is no restriction on $|V|$. Disconnection on deletion gives
infinite diameter, as required in
[[../wiki/problems/extremal_graph_theory/E0742/_index|Problem 742]].
