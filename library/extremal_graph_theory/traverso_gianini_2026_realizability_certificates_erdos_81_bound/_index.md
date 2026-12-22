---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound
title: From realizability certificates to the Erdős 81 bound
desc: |
  Traverso Gianini proves the linear-error bound for chordal graphs and
  the exact eventual maximum in Paper IV. Note I reorganizes the proof
  of the upper bounds using packing certificates.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T03:39:11Z
---

# From realizability certificates to the Erdős 81 bound

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|corollary_4_2]]: Traverso Gianini proves that $\lfloor n(n+1)/6\rfloor+b$ cliques of
order at most four suffice for every chordal graph on $n$ vertices,
with $b$ absolute.

[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 81.

[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|theorem_4_1]]: For all sufficiently large $n$, $\lfloor n(n+1)/6\rfloor$ cliques
of order at most four suffice for every chordal graph on $n$ vertices.
Some graphs need that many even without the order restriction.

***

**Source.** Juan Pablo Traverso Gianini, *From realizability certificates
to the Erdős 81 bound*, Note I, preprint 1.0, 18 October 2026, in
[version 5 of the series](https://doi.org/10.5281/zenodo.23458871).
The
[Lean project](https://github.com/jtraverso/erdos81-series-notes/tree/01be11e33fc4f416d5ef5df4d71aec936bc48023)
covers both notes.
[Palomar](https://palomar-registry.org/entry?id=PALOMAR-2026-11-01-000022&version=1)
registered it on 1 November 2026.

**Paper IV.** The bounds come from the same author's *Clique partitions
with rooted simplicial defect: quantitative stability and sharp eventual
bounds*, v1.24.1, in
[version 9 of the series](https://doi.org/10.5281/zenodo.23479507)
of 19 October 2026. Its
[Lean formalization](https://github.com/jtraverso/erdos81-chordal-quantitative-stability/tree/39104cffdbc26ee96eeb9091d9f75bfecf6d540e)
is registered as
[PALOMAR-2026-11-01-000021, version 2](https://palomar-registry.org/entry?id=PALOMAR-2026-11-01-000021&version=2)
of 3 November 2026.

**Held source.** The
[archive](evidence/assets/erdos_81_formalization.tar.gz) holds the complete
tree of `jtraverso/erdos81-chordal-quantitative-stability` at
`39104cffdbc26ee96eeb9091d9f75bfecf6d540e`. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proofs offline.

**License.** The archive's `LICENSE` and `formalization.yaml` give
Apache-2.0 (read 2026-12-22). The Zenodo records for the series list
CC BY-NC 4.0 (read 2026-12-22). `ErdosNotesSolution.lean` states Apache
2.0 (read 2026-12-20). No manuscript or separate notes package is held.

**Results.** The author describes Note I as a reorganization of the
argument in Paper IV. Each triangle or four-clique in an edge-disjoint
packing saves two or five parts respectively when all remaining edges
are taken singly. The paper uses a certificate from Paper V to express
the required saving.

- [[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/theorem_4_1|Theorem 4.1]]
  gives the eventual bound from two packing inputs. Paper IV, Theorem B,
  proves the bound unconditionally and shows it is sharp.
- [[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2|Corollary 4.2]]
  extends the bound to all orders with an absolute additive constant.
  This is the bound of Paper IV, Theorem A.

**Read status.** Proof verified for Theorems A and B of Paper IV by the
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/statement_fidelity/grade|graded statement review]]
of 2026-12-22. For Note I the claims were checked on 2026-12-20. The
reading covered the statements and argument on pp. 4--5, the definitions
and the final Lean declarations. The checks of Paper IV do not certify
Note I's two inputs or its separate formalization.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0081/_index|Problem 81]].
  Theorem A gives the requested bound even with cliques of order at most
  four. Theorem B gives the exact maximum for all sufficiently large orders.
