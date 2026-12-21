---
name: set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic
title: Petkov's intrinsic criterion for obligatory triple systems in Lean
desc: |
  For finite simple triple systems the proposed test checks linearity,
  bridges and cycle lengths after deletion of isolated vertices.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/petkov_2026_classification_obligatory_triple_systems/_index|Petkov's registered version]],
`Challenge.lean` and `Erdos593/TripleSystem/ObligatoryClassification.lean`,
`Erdos593.TripleSystem.isObligatory_iff_isolatedReduction_intrinsic`.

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
[[../wiki/problems/set_theory/E0593/_index|Problem 593]].

**Proof pointer.** The proof file combines separate obstructions for
nonlinearity, a missing bridge and an odd Berge cycle. In the other
direction it applies `intrinsic_isolatedReduction_isObligatory`.
`Challenge.lean` presents the statement with a placeholder.

**Read status.** Claims checked on 2026-12-20 against the definitions and
the concluding proof in the registered files. The imported lemmas were
not checked and the development was not built here.
