---
name: extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/evidence/verify/statement_fidelity/grade
title: "Problem 742 · Grade of the diameter-two statement review"
desc: |
  Grade for Problem 742. The statements cover the bound for every order, with
  equality and sharpness results.
created: 2026-12-22T03:00:28Z
updated: 2026-12-22T03:00:28Z
---

# Problem 742 · Grade of the diameter-two statement review

***

**PASS** for [the report](report.md) and its **refutation-failed** verdict
on all five registered statements. The inequality alone answers the full
question. The four further statements match the additional claims about
equality, attainment and matchings.

## Subject and independence

I graded the report on 2026-12-22 at 02:58 UTC as an independent mathematical
grader (GPT-6). I worked in a fresh context separate from the authors and
the statement reviewer, with no part in writing the subjects or report.
The reviewer (GPT-6) records independent work in a fresh context, confined
to the frozen extracts, challenges and review rules. The report discloses
no excluded communication or search exposure. I accept that independence
record.

My allowed and actual reading consisted of `verification.md`, `subject.md`,
`Challenge.lean` and `report.md` for each of Problems 689, 742 and 943.
I received no excluded material. Only the Problem 742 packet bears on
this judgment. Its subject was frozen 2026-12-22 at 02:51:16 UTC.

- Registration `PALOMAR-2026-11-01-000011-v1`, archive member
  `Challenge.lean`, namespace `MurtySimonConjecture`, definitions at
  lines 49–58 and the declarations below.
- `wiki/problems/extremal_graph_theory/E0742/_index.md`, lines 25–40.
- `wiki/problems/extremal_graph_theory/E0742/claims/2026_10_28_das_fox.md`,
  lines 34–39 and 48–59.
- `library/extremal_graph_theory/das_fox_2026_proof_murty_simon_conjecture_diameter_2_critical_graphs/theorem_1_1.md`,
  lines 18–22.
- `library/extremal_graph_theory/traverso_gianini_2026_murty_simon_conjecture_lean/murty_simon.md`,
  lines 18–25.

## Independent checks

Every finite simple graph admits the required vertex enumeration and
decisions for equality and adjacency. Extended diameter two requires all
distances at most two and a pair attaining two. After each single edge
deletion the pair witnessing a larger distance can vary, and disconnection
counts. For $n\ge3$ the alternative source hypothesis of all distances at
most two with the same deletion test forces exact diameter two. Otherwise
the graph is complete, and the ends of any deleted edge still have a
common neighbor. At smaller orders exact diameter two is impossible.
The report correctly keeps the order restriction when comparing these
two formulations. A single edge on two vertices would pass the distance
and deletion tests alone.

- **`murty_simon` (62–63).** The finite edge count uses unordered pairs,
  each once. Natural division gives $q=\lfloor n^2/4\rfloor$. Since the
  count is integral, this is the requested bound at every order.
- **`murty_simon_equality` (68–72).** Under the same criticality and
  exactly $q$ edges, the conclusion is existence of a graph isomorphism
  to the complete bipartite graph with parts of sizes $\lceil n/2\rceil$
  and $\lfloor n/2\rfloor$. This is the claimed necessity up to relabeling.
- **`murty_simon_sharp` (77–80).** For every $n\ge3$ the parts are
  disjoint and nonempty, with at least two vertices on one side. Distances
  reach two within that side. The endpoints of a deleted edge have no
  common neighbor and can even become disconnected at $n=3$. The finite
  edge set has size $k^2$ for $n=2k$ and $k(k+1)$ for $n=2k+1$, exactly
  $q$ in both cases. This verifies the units and attainment independently
  of the equality implication.
- **`lemma_1_2` (85–87).** The matching consists of graph edges, excluding
  diagonals, and has disjoint endpoints. Any strict matching extension
  would allow a single insertion. Thus the hypothesis covers every
  inclusion-maximal matching. Only its edges are removed from the count.
  The complement counts precisely the missing unordered pairs of distinct
  vertices.
- **`lemma_1_3` (92–95).** Equality for every such matching is one
  hypothesis of the implication to triangle-freeness. A single matching
  with equality does not supply this hypothesis. A largest matching exists
  by finiteness, so the family tested is nonempty. A clique of size three
  is exactly a triangle here.

## Judgment and limits

The report's test of maximality works inside the stated graph class.
For the two-subsets of a five-element set, disjoint pairs have no common
neighbor and intersecting distinct pairs have one. The three complementary
pairs on four elements leave only vertices containing the fifth element.
Those vertices are independent, so this matching is maximal. The five
listed edges use all ten vertices once and join disjoint subsets. The
two matchings therefore leave different edge counts, 12 and 10. This
checks the domain of both lemmas without claiming that either matching
satisfies the equality premise.

The report covers the hypotheses, quantifiers and consequences at their
stated strength. No result from another problem or computational check
is needed. I used the ordinary meanings of the imported graph operations
and examined no proof, library source, build or replay. The grade concerns
statement fidelity alone and confers no tier.
