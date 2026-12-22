---
name: ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus
desc: |
  Li's Ramsey bound for large trees against fixed multipartite graphs
  follows with a separate embedding in place of his v1 Lemma 3.1.
license: reserved
created: 2026-09-04T09:21:15Z
updated: 2026-12-22T15:45:14Z
---

# ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus

[[ramsey_theory/_index|..]]

[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/lemma_3_1|lemma_3_1]]: The conditional degree tests in Li v1 leave the number of cuts
uncontrolled relative to cluster size, even for a star.

[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1|theorem_1_1]]: For every sufficiently large tree, Li's Ramsey bound in terms of the
two smallest parts holds with a separate proof of the embedding step.

[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_3_2|theorem_3_2]]: With the forbidden multipartite graph absent from the complement,
a fixed positive density surplus at Li's host order forces the tree.

[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_5_2|theorem_5_2]]: Approximate intersection bounds allow deletion of at most a−1
vertices and a partition avoiding each color's forbidden hyperedges.

***

Eric Li, *A resolution of Erdős Problem 550 on tree versus complete
multipartite Ramsey numbers*. Preprint, arXiv:2606.23659.

- [Version 1](https://arxiv.org/abs/2606.23659v1), 22 June 2026,
  dated 23 June in the text, 20 pages. All locators here refer to v1.
  It contains §§1–9, acknowledgments and references.
- [Version 2](https://arxiv.org/abs/2606.23659v2), 2 August 2026,
  26 pages. Its §3 allocates whole matching edges and numbers the
  embedding theorem 3.6. Neither that proof nor the Lean verification
  reported for v2 was assessed here.

**Read status.** Proof partially verified for v1. The
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim/report|review of v1 alone]]
found a counterexample to
[[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/lemma_3_1|Lemma 3.1]].
This leaves the argument on p. 8 incomplete. The
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/report|review of the combined proof]]
and its
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/grade|independent grade]]
verify Theorem 1.1 with a restricted embedding supplied by Plasma AI
in place of that step. The external inputs were checked at statement
and application depth.

## Contents

- **Question and bound, pp. 1–2.** Li identifies the question as
  [[ramsey_theory/erdos_1989_multipartite_graph_tree_ramsey_numbers/question_p153|question (2) of Erdős, Faudree, Rousseau and Schelp]].
  [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1|Theorem 1.1]]
  bounds the excess over Burr's lower coloring in terms of the
  corresponding bipartite Ramsey number. The coloring in (1) works
  for tree order at least the smallest part size.
- **Density, pp. 3–8.** The uniform asymptotic in Proposition 2.1
  and regularity lead to adjacent clusters with high degree into a
  matching. The
  [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_3_2|embedding theorem]]
  implies Corollary 3.3. In a counterexample the red graph must
  have nearly as many edges as the Turán graph.
- **Exceptional vertices, pp. 9–16.** Section 4 uses the sizes of
  branches at a tree centroid to bound blue degrees into large
  parts. Theorems 5.1 and
  [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_5_2|5.2]]
  turn conditions on event intersections into a partition avoiding
  prescribed hyperedges, with a bounded deletion set.
- **Ramsey argument, pp. 16–19.** Stability yields large parts
  without a red copy of the complete bipartite graph on the two
  smallest classes. Sections 6–8 apply the profile and partition
  results to enlarge those parts beyond their total Ramsey capacity.
- **Concluding remarks and provenance, p. 20.** Li credits OpenAI's
  ChatGPT with help including proof exploration, programming and
  writing. He takes responsibility for the paper.

## Compiled scope

The
[[../wiki/problems/ramsey_theory/E0550/claims/2026_06_22_li|accepted result]]
covers [[../wiki/problems/ramsey_theory/E0550/_index|Problem 550]]
with the positive part sizes fixed. It uses Li's proof outside the
defective embedding step. The replacement is a separate argument by
the reviewer of v1, distinct from Li's later revision.

Some citations within v1 use “Theorem” for another kind of result.
On p. 5 the reference to 2.1 means Proposition 2.1. On p. 8 the
reference to 3.1 means Lemma 3.1. On p. 16 the references to 5.3–5.6
mean the lemmas of those numbers, and 3.3 is a corollary.

No file of this source is held. The arXiv record lists the
non-exclusive distribution license and no permission for redistribution.
