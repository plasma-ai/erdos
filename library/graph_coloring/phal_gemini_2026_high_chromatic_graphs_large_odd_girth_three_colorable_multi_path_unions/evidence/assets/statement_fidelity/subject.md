# Mathematical subject for Problem 640

Frozen 2026-12-22T02:58:24Z.

Repository shubhamphal/erdos-640 at cb98b4011e3d76cce6ede393d3b137763625fe15. Archive member Challenge.lean.

Selected targets only — Erdos640.not_erdos_640, Erdos640.erdos_640_iff_eq_three.

Source wiki/problems/graph_coloring/E0640/_index.md lines 25–27

**Statement.** Let $k\geq 3$. Does there exist some $f(k)$ such that if a graph
$G$ has chromatic number $\geq f(k)$ then $G$ must contain some odd cycle whose
vertices span a graph of chromatic number $\geq k$?

Source wiki/problems/graph_coloring/E0640/_index.md lines 38–41

**Formalization.**
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/640.lean)
states the finite problem. Phal and Gemini's `Erdos640.not_erdos_640`
negates it, and `Erdos640.erdos_640_iff_eq_three` treats each $k\ge3$.

Source wiki/problems/graph_coloring/E0640/claims/2026_12_04_phal_gemini.md lines 37–41

**Claim.** Phal and Gemini claim a negative answer to
[[problems/graph_coloring/E0640/_index|Problem 640]] for every $k\ge4$.
For each $N\ge3$ they give a finite connected graph of chromatic number
$N$ in which the vertices of every simple cycle induce a $3$-colorable
graph, including all chords. At $k=3$ the least threshold is three.

Source library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/corollary_1_2.md lines 17–20

**Statement.** For an integer $k\ge3$, consider a threshold $M$ such
that each finite simple graph $G$ with $\chi(G)\ge M$ has an odd simple
cycle $C$ satisfying $\chi(G[V(C)])\ge k$. The corollary states that
such an $M$ exists exactly for $k=3$, with least value three.

Source library/graph_coloring/phal_gemini_2026_high_chromatic_graphs_large_odd_girth_three_colorable_multi_path_unions/theorem_1_1.md lines 18–23

**Statement.** For integers $N\ge3$, $t\ge1$ and $g\ge3$, the authors
claim an explicit finite connected simple graph $G$ with $\chi(G)=N$ and
no odd closed walk of length at most $g$. Its clique number is two.
For any $0\le m\le t$ and simple paths $P_1,\ldots,P_m$, possibly
overlapping, $G[\bigcup_i V(P_i)]$ is $3$-colorable. Each simple cycle
also spans a $3$-colorable graph, with equality on some odd cycle.
