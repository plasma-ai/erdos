# Mathematical subject for Problem 593

Corpus excerpts frozen Tue Dec 22 02:38:58 UTC 2026.
Comparison files frozen Tue Dec 22 02:42:50 UTC 2026.

Registry PALOMAR-2026-11-16-000018-v1, SamPetkov/Erdos593-formalization at
ea81bf26158876b457845f7998277fe47aa0fd02.

The comparison file Challenge.lean uses the archived Challenge.lean with an
attribution notice and the definition of isolatedReduction from the same
archive's Erdos593/TripleSystem/Isolated.lean, lines 45–69, in place of
lines 104–105. The configuration comparator.json is the archive member.

Targets Erdos593.TripleSystem.isolatedReduction_inc, Erdos593.TripleSystem.isObligatory_iff_isolatedReduction_intrinsic.

Source wiki/problems/set_theory/E0593/_index.md lines 26–27

**Statement.** Characterize those finite 3-uniform hypergraphs which appear in
every 3-uniform hypergraph of chromatic number $>\aleph_0$.

## Selected claim

Source wiki/problems/set_theory/E0593/claims/2026_07_15_petkov.md lines 39–42

A finite $3$-uniform hypergraph occurs in every $3$-uniform
hypergraph of chromatic number $>\aleph_0$ exactly when, after its isolated
vertices are deleted, it is linear, every edge-node of its Levi graph meets a
bridge, and every Berge cycle has even length.

Source library/set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic.md lines 18–32

**Statement.** Let $F$ have finite point and edge types in one universe,
each edge a distinct three-element set. For every host $H$ of this kind
with the finiteness restrictions dropped, point equality decidable and both
types in that universe, consider proper point colorings, those constant on
no edge. Petkov claims that $F$ embeds in every such $H$ whose least color
cardinal exceeds $\aleph_0$ if and only if the following hold after deletion
of isolated points in $F$.

- Any two distinct edges share at most one point.
- Every edge has a bridge to a point in the incidence graph.
- Every simple cycle of that graph has length divisible by four.

An embedding injects points and takes each edge onto a host edge. This is
the non-induced reading of
Problem 593.
