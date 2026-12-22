---
name: ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem
desc: |
  Saturnino disproves the hereditary triangle Ramsey principle for
  ordinary and induced subgraphs. Each class has unbounded finite
  coloring requirements, yet each graph with the corresponding age
  in the class admits a finite coloring avoiding monochromatic triangles.
license: unstated
created: 2026-09-04T09:21:15Z
updated: 2026-12-22T15:45:14Z
---

# ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem

[[ramsey_theory/_index|..]]

[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/lemma_4|lemma_4]]: For every graph G and every cardinal kappa, every kappa-coloring of the
edges of G has a monochromatic triangle if and only if the triangle
hypergraph of G has chromatic number greater than kappa.

[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1|main_theorem_1]]: For each of the two subgraph relations there is a hereditary class
containing triangle-Ramsey graphs for every positive finite number of
colors. Every graph whose corresponding age lies in the class admits
an edge coloring with finitely many colors and no monochromatic triangle.

[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9|proposition_9]]: For every finite family of ordinary minimal 2-Ramsey cores and every
integer n at least 2, some finite graph forces a monochromatic triangle
under n colors and contains no member of the family as a subgraph.

[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/theorem_2|theorem_2]]: For all integers r at least 2 and l at least 3 some finite graph forces a
monochromatic triangle under every r-coloring of its edges while its
triangle-copy hypergraph has Berge-girth greater than l.

***

Brian Saturnino, A counterexample to a hereditary triangle Ramsey compactness
problem. An eleven-page note dated April 26, 2026 (p. 1), hosted on the
file-sharing site pdfhost.io; no arXiv identifier, DOI or journal.

The [revision](https://www.erdosproblems.com/forum/thread/638#post-5918)
posted to the erdosproblems.com discussion at 20:08 on 26 April 2026
states the hereditary scope in the abstract (p. 1) and defines Berge
cycles for lengths $m\ge2$ (p. 3). The September 2026 survey copy has
these features, eleven A4 pages and 265,185 bytes. The original download
was not logged. The note prints no license notice, and the host's terms
were not checked. An arXiv author query on 2 October 2026 found no record.
The license is unstated.

**Read status.** Proof verified for both parts of Main Theorem 1. The
[[../wiki/problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/report|independent review]]
and
[[../wiki/problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/grade|grade]]
of 22 December 2026 cover the written argument on pp. 1–11. The readers
checked the statements and applications of Girão and Hancock's Theorem 1.7
and Tychonov's theorem. They did not verify the proofs of these external
results.

A graph $G$ forces a monochromatic triangle in every $\kappa$-coloring
of its edges precisely when its triangle hypergraph $T(G)$ satisfies
$\chi(T(G))>\kappa$ (Lemma 4). Each minimal two-color obstruction has a
Berge cycle in its triangle hypergraph (Lemma 8). Saturnino uses the
triangle case of Nešetřil and Rödl's sparse Ramsey theorem to construct
finite graphs $W_2,W_3,\ldots$ such that $W_n\to(K_3)^2_n$ and $W_n$
contains none of the minimal obstructions in the earlier graphs.

Suppose each finite subgraph of $G$ embeds in some $W_n$. If $G$
contains a minimal two-color obstruction, all finite subgraphs
containing it embed in the same $W_n$. This bounds the order of $G$.
Otherwise, two colors suffice to avoid monochromatic triangles by
compactness (Lemmas 12–13). The same reasoning works for induced
subgraphs in §8.

**Bears on.** [[../wiki/problems/ramsey_theory/E0638/_index|Problem 638]].
[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1|Main Theorem 1]]
disproves the modified Statement for ordinary subgraphs and separately
its induced-subgraph variant. The
[[../wiki/problems/ramsey_theory/E0638/claims/2026_04_26_saturnino|claim page]]
identifies the first posting, the revision, the author's use of Aristotle
AI and the limitations of the accompanying Lean project.

**Results.**

- [[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1|Main Theorem 1]]
  (p. 2) constructs two classes closed under isomorphism, one under
  ordinary subgraphs and one under induced subgraphs. Each contains
  triangle-Ramsey graphs for every positive finite number of colors.
  Every graph whose finite subgraphs of the corresponding kind belong
  to the class admits a finite edge coloring avoiding monochromatic
  triangles (Propositions 14 and 18, pp. 8–10).
- [[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/theorem_2|Theorem 2]]
  (p. 3) gives, for all integers $r\ge2$ and $\ell\ge3$, a finite simple
  graph $G$ with $G\to(K_3)^2_r$ and triangle hypergraph of Berge girth
  greater than $\ell$. The note cites this result without proof.
- [[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/lemma_4|Lemma 4]]
  (p. 4) gives the coloring equivalence above for every cardinal.
- [[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9|Proposition 9]]
  (p. 6) shows that for a finite family $\mathcal F$ of ordinary minimal
  2-Ramsey cores and $n\ge2$, some finite simple graph $W$ has
  $W\to(K_3)^2_n$ and contains no member of $\mathcal F$ as an ordinary
  subgraph.

No file of this source is held: no license on record permits its redistribution,
and the card cites the edition it names above.
