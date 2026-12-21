---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound
title: From realizability certificates to the Erdős 81 bound
desc: |
  Traverso Gianini reformulates the packing estimates of Paper IV as
  certificates for his transfer theorem, obtaining the same proposed
  bounds for chordal graphs.
license: CC-BY-NC-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# From realizability certificates to the Erdős 81 bound

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|corollary_4_2]]: Traverso Gianini claims a bound of $\lfloor n(n+1)/6\rfloor+b$ on the
number of pieces of order at most four for every chordal graph.

[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|theorem_4_1]]: Traverso Gianini claims the eventual bound $\lfloor n(n+1)/6\rfloor$
with cliques of order at most four from two packing inputs.

***

**Source.** Juan Pablo Traverso Gianini, *From realizability certificates
to the Erdős 81 bound*, Note I, preprint 1.0, 18 October 2026, in
[version 5 of the series](https://doi.org/10.5281/zenodo.23458871).
The
[Lean project](https://github.com/jtraverso/erdos81-series-notes/tree/01be11e33fc4f416d5ef5df4d71aec936bc48023)
covers both notes.
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-11-01-000022&version=1)
registered it on 1 November 2026.

**License.** The Zenodo record for the series lists CC BY-NC 4.0.
`ErdosNotesSolution.lean` states Apache 2.0. Both read on 2026-12-20.
No file of this source is held.

**Results.** The author describes Note I as a reorganization of the
argument in Paper IV. Each triangle or four-clique in an edge-disjoint
packing saves two or five parts respectively when all remaining edges
are taken singly. The paper uses a certificate from Paper V to express
the required saving.

- [[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|Theorem 4.1]]
  gives the eventual bound from two packing inputs.
- [[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|Corollary 4.2]]
  extends the bound to all orders with an absolute additive constant.

**Read status.** Claims checked on 2026-12-20. Read the statements and
argument on pp. 4--5, the definitions and the final Lean declarations.
The packing inputs and their formal proofs were not verified here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]]. The same
  author claims these bounds in Paper IV.
