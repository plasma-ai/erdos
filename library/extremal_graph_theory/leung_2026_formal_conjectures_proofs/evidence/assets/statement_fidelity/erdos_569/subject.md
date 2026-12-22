# Mathematical subject for Problem 569

Frozen 2026-12-22 00:32 UTC.

Registry PALOMAR-2026-12-08-000002-v1, member `erdos-569/Challenge.lean`.
Targets `Erdos569.erdos_569`.

# wiki/problems/ramsey_theory/E0569/_index.md

**Statement.** Let $k\geq 1$. What is the best possible $c_k$ such that

$$
R(C_{2k+1},H)\leq c_k m
$$

for any graph $H$ on $m$ edges without isolated vertices?

# wiki/problems/ramsey_theory/E0569/claims/2026_06_09_cambie_freschi.md

**Claim.** Theorem 3 of the preprint states that for every integer
$\ell\geq3$ and every graph $H$ with $m\geq1$ edges and no isolated
vertices,

$$
R(C_\ell,H)\leq(\ell-1)m+1\leq\ell m,
$$

with no restriction relating $\ell$ and $m$. In the notation of
[[problems/ramsey_theory/E0569/_index|Problem 569]], where the cycle is
$C_{2k+1}$, the theorem gives $c_k\leq2k+1$ for every $k\geq1$. The
one-edge graph $K_2$ is eligible and $R(C_{2k+1},K_2)=2k+1$, so
$c_k\geq2k+1$; hence the claim determines

$$
c_k=2k+1
$$

for every $k\geq1$, the case $k=1$ recovering the classical value
$c_1=3$. The authors' summary on the erdosproblems.com proof-claim tab outlines
the argument: an induction on the number of edges of $H$, lemmas under which a
red path long enough inside a vertex's first or second red neighborhood
forces a red $C_{2k+1}$, the selection of one vertex, a case analysis, and
a final step that builds $H$ in blue when no red cycle has appeared.
The preprint is carded at
[[../library/ramsey_theory/cambie_2026_general_bound_r_c_k_h/_index|cambie_2026_general_bound_r_c_k_h]],
with the statement paged at
[[../library/ramsey_theory/cambie_2026_general_bound_r_c_k_h/theorem_3|Theorem 3]];
the text recorded there is arXiv v1 of 9 June 2026, seven pages.

# library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_569.md

**Statement.** For each integer $k\ge1$, take the positive reals $c$
such that for every natural $m$ and every finite simple graph $H$ with
$m$ edges and all degrees positive one has $R(C_{2k+1},H)\le cm$. The
claimed infimum is $2k+1$, the answer sought in
[[../wiki/problems/ramsey_theory/E0569/_index|Problem 569]].
