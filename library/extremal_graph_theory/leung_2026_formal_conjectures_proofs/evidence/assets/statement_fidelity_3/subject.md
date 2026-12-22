# Mathematical subject for Problem 620

Frozen 2026-12-22 01:01 UTC.

# wiki/problems/extremal_graph_theory/E0620/_index.md

**Statement.** If $G$ is a graph on $n$ vertices without a $K_4$ then how large
a triangle-free induced subgraph must $G$ contain?

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (the page
shows no last-edited date). Write $f(n)$ for the largest $m$ such that every
$K_4$-free graph on $n$ vertices has $m$ vertices spanning no triangle; the
question asks for the order of $f(n)$. This is the Erdős--Rogers function
$f_{3,4}(n)$ of Krivelevich's paper, defined there (p. 1) as

$$
f_{r,s}(n)=\min_{G^n\not\supseteq K^s}\max\{|V_0|:V_0\subseteq V(G),\ K^r\not\subseteq G[V_0]\}
$$

with $r=3$, $s=4$ (the same function is defined in [BoHi91], pp. 119--120,
as $f_{r,s}(n)=\min\{h_r(G):\mathrm{cl}(G)\le s-1,\ |G|=n\}$ with
$h_r(G)=\max\{|W|:W\subset V(G),\ \mathrm{cl}(G[W])\le r-1\}$, again in terms
of vertex induced subgraphs), and the $f_3(n)$ of Mubayi and Verstraete,
defined (p. 1) as "the maximum integer $m$ such that every $n$-vertex
$K_{s+1}$-free graph has a $K_s$-free subgraph with $m$ vertices". The
erdosproblems.com wording, like Krivelevich's and Bollobás and Hind's, is about
induced subgraphs; Mubayi and Verstraete's
definition says "subgraph", but their construction is stated for induced
subgraphs ("we require for $s\ge3$ an $n$-vertex $K_{s+1}$-free graph $H$
such that every induced subgraph of $H$ with subtantially [sic] more than
about $\sqrt n\log n$ vertices contains a copy of $K_s$", Section 4, p. 4), so
their upper bound applies to erdosproblems.com's function; with "subgraph" read
literally the function would be trivial, since every vertex set spans an
edgeless subgraph. erdosproblems.com's account uses the same $f(n)$ and the same
induced reading. It is the wording of Problem 3 of Erdős, Gallai and Tuza
(1992), quoted below, and of Erdős and Rogers's 1962 Theorem in the case
$k=4$.

# library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_620.md

**Statement.** For a simple graph $G$, let $t(G)$ be the maximum cardinality
of a vertex set inducing no triangle. Put $f(n)=\min_G t(G)$ over the
$K_4$-free simple graphs on $n$ vertices (`Erdos620/Defs.lean`). The theorem
states that there are constants $c,C>0$ such that for all sufficiently large
$n$,

$$
c\sqrt{n\log n}\le f(n)\le C\sqrt{n\log n}.
$$

## Comparison target

The corpus statement file `Challenge.lean` declares `Erdos620.erdos_620`. Its SHA-256 digest is `26a28838168321c406fe2a5a28c9a728a7429ff2c4655ad25467945aed72d580`.
