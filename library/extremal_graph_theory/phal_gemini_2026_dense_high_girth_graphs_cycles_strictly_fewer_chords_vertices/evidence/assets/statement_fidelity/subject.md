# Mathematical subject for Problem 642

Frozen 2026-12-22T02:58:24Z.

Repository shubhamphal/erdos-642 at c5de51e822b34a7128a7620ee8d7655c32449dd3. Archive member Challenge.lean.

Selected targets only — Erdos642.not_erdos_642, Erdos642.tendsto_maxEdges_div_atTop.

Source wiki/problems/extremal_graph_theory/E0642/_index.md lines 26–28

**Statement.** Let $f(n)$ be the maximal number of edges in a graph on $n$
vertices such that all cycles have more vertices than chords. Is it true that
$f(n)\ll n$?

Source wiki/problems/extremal_graph_theory/E0642/_index.md lines 55–59

**Formalization.** The
[formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/642.lean)
defines `maxEdges` on simple graphs on `Fin n`. Phal and Gemini's
`Erdos642.not_erdos_642` negates the proposed linear bound for that
function.

Source wiki/problems/extremal_graph_theory/E0642/claims/2026_12_05_phal_gemini.md lines 35–38

**Claim.** Shubham Milind Phal and Gemini (Google DeepMind) claim that
$f(n)/n\to+\infty$. In particular $f(n)\ll n$ fails, answering
[[problems/extremal_graph_theory/E0642/_index|Problem 642]]
in the negative.

Source wiki/problems/extremal_graph_theory/E0642/claims/2026_12_05_phal_gemini.md lines 45–46

The authors count as chords the graph edges joining nonconsecutive
vertices of a cycle.

Source wiki/problems/extremal_graph_theory/E0642/claims/2026_12_05_phal_gemini.md lines 48–49

**Formalization.** `Erdos642.not_erdos_642` negates the linear bound at
infinity with no hypotheses.

Source library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_1.md lines 18–23

**Statement.** Let $f(n)$ be the maximum edge count of a simple graph on
$n$ vertices in which every simple cycle has fewer chords than vertices.
A chord belongs to the graph, has both ends on the cycle and is not a
cycle edge. The authors claim $f(n)/n\to+\infty$ as $n\to\infty$. Thus
no constant $C$ bounds $f(n)$ by $Cn$ for all $n\ge0$, or even for all
sufficiently large $n$.

Source library/extremal_graph_theory/phal_gemini_2026_dense_high_girth_graphs_cycles_strictly_fewer_chords_vertices/theorem_1_2.md lines 18–23

**Statement.** Fix integers $r\ge3$, $R\ge2$, $g_0\ge0$ and $M_{\min}\ge0$.
The authors claim a finite simple bipartite graph with parts $A,B$ such
that $|A|\ge1$, $|B|\ge M_{\min}$ and $R|A|\le|B|$. Every vertex of $B$
has degree $r$, and no two vertices of $B$ have the same neighborhood.
Every cycle has length greater than $g_0$ and has fewer chords than
vertices.
