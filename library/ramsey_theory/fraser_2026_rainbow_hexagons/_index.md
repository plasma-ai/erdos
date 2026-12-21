---
name: ramsey_theory/fraser_2026_rainbow_hexagons
desc: |
  Fraser claims a rainbow hexagon in every sufficiently large balanced
  six-coloring and an exact minimum color degree threshold. His Lean
  repository also addresses pentagons, clique exclusions and families
  formed by attaching trees.
license: CC-BY-4.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# ramsey_theory/fraser_2026_rainbow_hexagons

[[ramsey_theory/_index|..]]

[[ramsey_theory/fraser_2026_rainbow_hexagons/answer_set_not_subgraph_closed|answer_set_not_subgraph_closed]]: Fraser states that adding ten leaves at one vertex of a four-clique
puts the resulting graph in the answer set.

[[ramsey_theory/fraser_2026_rainbow_hexagons/corollary_1_2|corollary_1_2]]: For sufficiently large even $d$ Fraser claims that the exact forcing
threshold in six colors on $6d+1$ vertices is $d$.

[[ramsey_theory/fraser_2026_rainbow_hexagons/has_rainbow_c5|has_rainbow_c5]]: Fraser's Lean file states that degree at least 5000 in each of five
colors forces a rainbow pentagon at order $5d+1$.

[[ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_is_acyclic|in_answer_set_of_is_acyclic]]: Fraser states the rainbow property in Lean for every forest with
at least one edge.

[[ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_peels_to_of_choose_two_lt|in_answer_set_of_peels_to_of_choose_two_lt]]: Fraser states that a graph reduced to $H$ by leaf deletions has the
rainbow property if its edge count exceeds $\binom{e(H)}2$.

[[ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_peels_to_triangle_graph|in_answer_set_of_peels_to_triangle_graph]]: Fraser states the rainbow property for a triangle with attached trees,
separate forest components and isolated vertices.

[[ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k5|not_in_answer_set_k5]]: Fraser claims balanced ten-colorings with no rainbow five-clique
on powers of 21 vertices.

[[ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k6|not_in_answer_set_k6]]: Fraser claims a negative answer for the six-clique using the
Axenovich and Clemen coloring of the complete graph on 16 vertices.

[[ramsey_theory/fraser_2026_rainbow_hexagons/theorem_1_1|theorem_1_1]]: Fraser claims a rainbow six-cycle in every balanced six-coloring of
$K_{6d+1}$ for all sufficiently large $d$.

***

Samson Fraser, *Every balanced 6-colouring of a large complete graph
contains a rainbow hexagon*, [Zenodo](https://doi.org/10.5281/zenodo.24987537),
8 December 2026, `rainbow-hexagons.pdf`. The
[companion repository](https://github.com/samsonmaximus/c6-proof)
contains the Lean development. Fraser credits Claude Fable 5.2 and
Claude Opus 5.5 with work on the proofs, programs, certificates, Lean
formalization and drafts.

For [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]],
[[ramsey_theory/fraser_2026_rainbow_hexagons/theorem_1_1|Theorem 1.1]]
claims that $C_6$ is forced. It uses stability near a partition into two
sets with three colors inside and three across.
[[ramsey_theory/fraser_2026_rainbow_hexagons/corollary_1_2|Corollary 1.2]]
gives the threshold for large even color degree.

The
[additional Lean files](https://github.com/samsonmaximus/c6-proof/tree/b5665b6102434d8deb57fce51865753026abad4d/lean/Erdos811/General)
state positive results for
[[ramsey_theory/fraser_2026_rainbow_hexagons/has_rainbow_c5|pentagons]],
[[ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_is_acyclic|forests]],
[[ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_peels_to_triangle_graph|triangle cores]]
and
[[ramsey_theory/fraser_2026_rainbow_hexagons/in_answer_set_of_peels_to_of_choose_two_lt|graphs with many pendant edges]].
The repository's
[[ramsey_theory/fraser_2026_rainbow_hexagons/answer_set_not_subgraph_closed|example containing a four-clique]]
illustrates why the property need not pass to subgraphs. Two other
files claim exclusions of
[[ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k5|the five-clique]]
and
[[ramsey_theory/fraser_2026_rainbow_hexagons/not_in_answer_set_k6|the six-clique]].

**License.** The Zenodo record and repository README give CC BY 4.0 for
the paper. The README gives MIT for code (read 2026-12-20). No file of
this source is held.

**Read status.** Claims checked on 2026-12-20 against the paper and
selected Lean definitions and declarations. The proofs and certificates
have not been independently checked or replayed here.
