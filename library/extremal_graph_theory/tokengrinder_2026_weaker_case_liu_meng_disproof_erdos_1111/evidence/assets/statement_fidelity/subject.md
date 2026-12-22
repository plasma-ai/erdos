# Mathematical subject for Problem 1111

Frozen 2026-12-22 00:48 UTC.

Registry PALOMAR-2026-12-19-000086-v1, tokengr1nder/Erdos1111 at 326ab9ea0594146bf470437eff01ef0959742175, archive member Challenge.lean.
Target Erdos1111.erdos_1111.

# wiki/problems/extremal_graph_theory/E1111/_index.md

**Statement.** If $G$ is a finite graph and $A,B$ are disjoint sets of vertices
then we call $A,B$ anticomplete if there are no edges between $A$ and $B$.

If $t,c\geq 1$ then there exists $d\geq 1$ such that if $\chi(G)\geq d$ and
$\omega(G)<t$ then there are anticomplete sets $A,B$ with $\chi(A)\geq
\chi(B)\geq c$.

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (page last
edited 7 December 2025). $\chi(A)$ is the chromatic number of the induced
subgraph on $A$; $\omega(G)<t$ says $G$ has no complete subgraph on $t$
vertices.

# wiki/problems/extremal_graph_theory/E1111/claims/2026_11_18_liu_meng.md

**Claim.** For all integers $d\ge1$ and $g\ge4$ there is a finite graph $G$ with
$\chi(G)\ge d$ and girth at least $g$ in which every anticomplete pair $A,B$
satisfies $\min(\chi(A),\chi(B))\le6$. This is Theorem 1 of Chenghua Liu and
Boning Meng, *A disproof of the El-Zahar–Erdős conjecture*, arXiv:2611.24735v1
(18 November 2026).

# library/extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111.md

**Statement.** The theorem negates the following assertion. For every
pair of positive integers $t,c$ some integer $d\ge1$ works for all
finite simple graphs $G$ with $\chi(G)\ge d$ and no $t$-clique. Such
a graph must have disjoint sets $A,B$ with no edge between them and
with $\chi(G[A]),\chi(G[B])\ge c$. Interchanging the two sets if needed
gives the order of the inequalities in
[[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]].
