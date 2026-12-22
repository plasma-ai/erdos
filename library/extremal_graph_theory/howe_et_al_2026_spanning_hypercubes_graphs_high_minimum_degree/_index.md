---
name: extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove that minimum degree greater
  than $(1-1/(2\cdot10^{250}))2^r$ forces a spanning cube in a simple
  graph on $2^r$ vertices.
license: reserved
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T04:48:32Z
---

# extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|theorem_1]]: A fixed missing fraction of $1/(2\cdot10^{250})$ suffices for a
spanning cube in every dimension.

[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|theorem_2]]: Two permutations embed every pair of binary words at Hamming
distance at most one in a relation with sufficiently few missing
entries per row and column.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[Spanning hypercubes in graphs of high minimum degree](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.pdf),
12 December 2026. The authors credit OpenAI systems with assistance in
the research, proof, formalization and writing.

For [[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]],
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|Theorem 1]]
gives a constant independent of dimension.
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|Theorem 2]]
handles large dimensions. The authors encode each parity class by
shorter words, place one class by a permutation and use Hall's
theorem to place the other.

The authors credit the
[[ramsey_theory/openai_2026_hypercube_ramsey_number_has_linear_order/_index|OpenAI hypercube Ramsey manuscript]]
for shared samples, heights and a hidden sequence. They cite a
[research note of 11 December](https://github.com/1337isnot1337/solved-conjectures/issues/1151#issuecomment-7634614474)
for the suggestion of a permutation and a final matching across
several scales. They also cite Coulson and Perarnau for switching.
The required bounds are proved directly in this paper. Neither
the Ramsey bound nor the separate Davis argument is a premise.

**License.** The repository's
[notice](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/NOTICE.md),
read 20 December 2026, reserves the authors' rights in the original material.
Apache-2.0 applies to the adapted Formal Conjectures material. No file of
this source is held.

**Read depth.** Proof verified for Theorems 1 and 2 and the application
to simple graphs. The
[[../wiki/problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/_index|review inputs]]
identify the [source](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.tex)
examined on 22 December 2026 UTC. Hall's criterion was checked
at statement depth. The reading did not assess historical claims
or the other cited works. The final Lean declaration was read at
statement depth. No Lean build or replay was made here.
