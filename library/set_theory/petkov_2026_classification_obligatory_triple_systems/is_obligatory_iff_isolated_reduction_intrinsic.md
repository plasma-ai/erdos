---
name: set_theory/petkov_2026_classification_obligatory_triple_systems/is_obligatory_iff_isolated_reduction_intrinsic
title: Petkov's intrinsic criterion for obligatory triple systems in Lean
desc: |
  Petkov characterizes obligatory finite simple triple systems by
  linearity, bridges and cycle lengths after deletion of isolated vertices.
created: 2026-12-20T02:33:19Z
updated: 2026-12-22T03:05:59Z
---

***

**Source.**
[[set_theory/petkov_2026_classification_obligatory_triple_systems/_index|Petkov's registered version]],
`Solution.lean`. The two theorems in `Erdos593.TripleSystem` are
`isolatedReduction_inc` in `Erdos593/TripleSystem/Isolated.lean` and
`isObligatory_iff_isolatedReduction_intrinsic` in
`Erdos593/TripleSystem/ObligatoryClassification.lean`.

**Statement.** Let $F$ have finite point and edge types in one universe,
each edge a distinct three-element set. For every host $H$ of this kind
with the finiteness restrictions dropped, point equality decidable and both
types in that universe, consider proper point colorings, those constant on
no edge. Petkov proves that $F$ embeds in every such $H$ whose least color
cardinal exceeds $\aleph_0$ if and only if the following hold after deletion
of isolated points in $F$.

- Any two distinct edges share at most one point.
- Every edge has a bridge to a point in the incidence graph.
- Every simple cycle of that graph has length divisible by four.

An embedding injects points and takes each edge onto a host edge.
Additional host edges on the image are allowed. A simple incidence
cycle of length $2m$ corresponds to a Berge cycle of length $m$.

**Incidence lemma.** For any triple system, even with infinite point and
edge types in different universes, the reduction keeps all edge indices
and precisely the points that belong to an edge. A retained point is
incident with an edge exactly when the original point was.

**Proof pointer.** The incidence lemma follows by definition.
`ObligatoryClassification.lean` combines separate obstructions for
nonlinearity, a missing bridge and an odd Berge cycle. In the last case
the Lean proof uses a shift graph to supply a host graph of large odd
girth. For sufficiency `intrinsic_isolatedReduction_isObligatory` in
`ConstructiblePositiveObligatory.lean` applies the decomposition along
bridges, proves occurrence for the resulting constructible system and
restores the isolated points.

**Read status.** Proof verified for both targets on 22 December 2026 UTC.
The registered `Challenge.lean` leaves `isolatedReduction` as `sorry`.
The first comparison matched the incidence lemma's type but failed on
the value of that definition. The
[comparison statement](evidence/assets/comparator/Challenge.lean)
supplies the definition from `Isolated.lean`, lines 45–69. Comparator
accepted the unchanged solution. The
[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/verify/replay_receipt|kernel replay]]
checked 6,466 proof constants for the lemma and 17,866 for the
classification. All 766 and 1,303 statement constants matched,
respectively. The independent
[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/verify/statement_fidelity/report|statement review]]
and its
[[set_theory/petkov_2026_classification_obligatory_triple_systems/evidence/verify/statement_fidelity/grade|grade]]
cover the explicit reduction and the full equivalence.

## Bears on

- [[../wiki/problems/set_theory/E0593/_index|Problem 593]] asks for the
  non-induced classification. Any host and the finite source can be
  relabeled in a common universe, and classical logic supplies decidable
  equality on the host points. Thus the theorem covers all hosts. The
  separate equivalence with constructibility was not a comparison target.
