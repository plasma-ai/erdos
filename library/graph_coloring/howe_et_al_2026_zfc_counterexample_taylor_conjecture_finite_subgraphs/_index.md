---
name: graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs
title: A ZFC Counterexample to Taylor's Conjecture on Finite Subgraphs
desc: |
  Howe, Huffman, Kohlmeyer and Kruer construct a graph of chromatic number
  $\aleph_1$ such that every graph whose finite subgraphs occur in it
  has chromatic number at most the continuum.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:15:29Z
---

# A ZFC Counterexample to Taylor's Conjecture on Finite Subgraphs

[[graph_coloring/_index|..]]

[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 736.

[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|proposition_2_1]]: Finite colorings excluding short monochromatic odd walks would bound the
chromatic number of every graph with the prescribed finite subgraphs by
the continuum.

[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|theorem_1_1]]: Some graph of chromatic number $\aleph_1$ omits at least one finite
subgraph of each graph of chromatic number above $2^{\aleph_0}$.

***

**Source.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
*A ZFC Counterexample to Taylor's Conjecture on Finite Subgraphs*,
[Hexagon 2611.00746v1](https://hexagonmath.org/abs/2611.00746v1),
20 November 2026. The manuscript is dated 10 November. The authors
linked their
[paper](https://github.com/Ghuffy1/erdos736-jsp/blob/9a07b93bc7466a489650c3951e0642689c5d8bc5/paper/erdos736.pdf)
and
[Lean development](https://github.com/Ghuffy1/erdos736-jsp/blob/9a07b93bc7466a489650c3951e0642689c5d8bc5/Erdos736.lean)
in [a prize submission](https://github.com/TheJustinSunPrize/awards/pull/5561)
on 11 November. The theorem and proposition have the same labels and
page numbers in the [Hexagon edition](https://hexagonmath.org/pdf/2611.00746v1)
and the repository edition.

**Credit.** The four authors share equal credit for the mathematics and
the Lean development. Grant Huffman led the submission. The team credits
ChatGPT and Codex with assistance. Its
[attribution record](https://github.com/Ghuffy1/erdos736-jsp/blob/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59/ATTRIBUTION.md)
credits Chris Lambie-Hanson for the graph construction and its layer
properties, citing his
[[graph_coloring/lambiehanson_2020_growth_rate_chromatic_numbers_finite_subgraphs/_index|paper]]
and the construction from hereditarily countable sets in his
[seminar slides](https://speakerdeck.com/clambiehanson/finite-subgraphs-of-uncountable-graphs).

**Files and license.** The
[archive](evidence/assets/erdos_736_formalization.tar.gz) holds all 41
files of
[Ghuffy1/erdos736-jsp](https://github.com/Ghuffy1/erdos736-jsp/tree/c2a7fb2c83618b55492e158ed31ffb3bbcd25c59)
at `c2a7fb2c83618b55492e158ed31ffb3bbcd25c59`. The paper and proof
match the 11 November submission. The archive also includes the authors'
verification records. The held PDF is the repository edition. It differs
in typesetting from Hexagon v1. Both have Theorem 1.1 on p. 1 and the
final deduction on p. 6.

The archive preserves `paper/erdos736.pdf` and `paper/erdos736.tex`
unchanged, including the acknowledgment and references. Both
`LICENSE-PAPER` and the Hexagon record give
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) for the paper.
The authors' `LICENSE` gives [MIT](evidence/assets/comparator/LICENSE)
for their formalization, scripts and repository documentation. Third-party
materials retain their own terms. The Hexagon notice and both repository
licenses were read on 22 December 2026.

**Digest.** The authors combine the graph construction with a
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/proposition_2_1|compactness argument]]
that transfers finite colorings to every graph whose finite subgraphs
occur in the constructed graph. Their
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/theorem_1_1|Theorem 1.1]]
refutes [[../wiki/problems/graph_coloring/E0736/_index|Problem 736]] at
the successor of the continuum.

**Read status.** Proof verified for both conclusions of Theorem 1.1 in
Lean by
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/replay_receipt|kernel replay]]
and
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/verify/statement_fidelity/grade|graded statement review]]
on 22 December 2026. The
[[graph_coloring/howe_et_al_2026_zfc_counterexample_taylor_conjecture_finite_subgraphs/evidence/_index|evidence]]
includes the [comparison statements](evidence/assets/comparator/Challenge.lean)
and [replay script](evidence/util/replay.sh).

**Written proof.** Claims checked. The statements, the compactness
argument and the final deduction were read. Proposition 2.1 was not a
separate comparison target.
