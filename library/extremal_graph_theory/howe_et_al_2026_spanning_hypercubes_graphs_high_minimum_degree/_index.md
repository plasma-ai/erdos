---
name: extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim that minimum degree greater
  than $(1-1/(2\cdot10^{250}))2^r$ forces a spanning cube in a graph on
  $2^r$ vertices. They give a manuscript and a Lean development.
license: reserved
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|theorem_1]]: The authors claim the spanning cube for every dimension with a fixed
missing fraction of $1/(2\cdot10^{250})$.

[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|theorem_2]]: The authors claim that a dense relation on binary words admits two
permutations covering all pairs at Hamming distance at most one.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer,
[Spanning hypercubes in graphs of high minimum degree](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.pdf),
12 December 2026. The authors credit OpenAI systems with assistance in
the research, proof, formalization and writing.

For [[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]],
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|Theorem 1]]
claims a constant independent of dimension.
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|Theorem 2]]
is the large-dimension step. It encodes the two parity classes by shorter
words, assigns one class by a permutation and seeks a matching for the
other. The authors credit the
[[ramsey_theory/openai_2026_hypercube_ramsey_number_has_linear_order/_index|OpenAI hypercube Ramsey manuscript]]
for shared samples and related ideas. They do not assume its Ramsey bound.

**License.** The repository's
[notice](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/NOTICE.md),
read 20 December 2026, reserves the authors' rights in the original material.
Apache-2.0 applies to the adapted Formal Conjectures material. No file of
this source is held.

**Read status.** Claims checked. The statements on pp. 1–2, the reduction on
p. 2 and the final Lean declaration were read. The proof was not verified
and the Lean development was not built or replayed here.
