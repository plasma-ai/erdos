---
name: set_theory/petkov_2026_obligatory_triple_systems_atoms_spectra_decompositions/theorem_a
title: Theorem A on obligatory triple systems
desc: |
  Petkov states Li's classification by an incidence test and by closure
  under disjoint unions and one-point amalgamations.
created: 2026-12-20T02:33:19Z
updated: 2026-12-20T02:33:19Z
---

***

**Source.**
[[set_theory/petkov_2026_obligatory_triple_systems_atoms_spectra_decompositions/_index|Petkov]],
Theorem A, p. 2, with the definitions on pp. 1–2.

**Statement.** For any finite simple triple system $F$, the paper claims
the following three conditions are equivalent.

- $F$ embeds, without requiring induced copies, in every triple system of
  uncountable chromatic number.
- $F$ can be formed by finite disjoint unions and identifications of one
  point of one system with one of another, starting with finite edgeless
  systems and expansions of finite bipartite graphs. An expansion adds to
  each graph edge a third point used only for that edge.
- After removing isolated points, distinct triples meet in at most one
  point, every triple is incident with a bridge in the point-triple
  incidence graph, and every cycle in that graph uses an even number of
  triples.

**Proof pointer.** Section 2 relates the construction to the incidence
test. Appendix A forces the expansions, handles the two closure operations
and constructs hosts avoiding $F$ for each failure of the test. In the
odd-cycle case the lift projects any such cycle to one of the same length
in a graph chosen to have sufficiently large odd girth. Section A.8
assembles the implications answering
[[../wiki/problems/set_theory/E0593/_index|Problem 593]].

**Read status.** Claims checked on 2026-12-20 against Theorem A. The end of
Appendix A and the account of the Lean endpoints in Appendix B were read.
The proof was not verified.
