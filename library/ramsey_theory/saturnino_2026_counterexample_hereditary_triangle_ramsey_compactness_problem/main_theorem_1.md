---
name: ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/main_theorem_1
title: "Main Theorem 1: ordinary and induced hereditary counterexamples"
desc: |
  For each of the two subgraph relations there is a hereditary class
  containing triangle-Ramsey graphs for every positive finite number of
  colors. Every graph whose corresponding age lies in the class admits
  an edge coloring with finitely many colors and no monochromatic triangle.
created: 2026-10-08T15:32:56Z
updated: 2026-12-22T03:39:11Z
---

***

## Statement

Conventions (pp. 1--2). Graphs are simple, and a copy or subgraph is an
ordinary (not necessarily induced) one unless stated otherwise. For a cardinal
$\kappa$, $G\to(K_3)^2_\kappa$ means that every coloring of $E(G)$ with
$\kappa$ colors has a monochromatic ordinary triangle. $\mathrm{Age}(G)$ is
the class of finite ordinary subgraphs of $G$ up to isomorphism, and
$\mathrm{Age}_{\mathrm{ind}}(G)$ the class of its finite induced subgraphs up
to isomorphism.

**Main Theorem 1** (p. 2), in two parts.

*Ordinary subgraphs.* There is a class $\mathcal S_{\mathrm{ord}}$ of finite
graphs, closed under isomorphism and under ordinary finite subgraphs, such
that

1. for every positive integer $n$, some graph $G$ in
   $\mathcal S_{\mathrm{ord}}$ satisfies $G\to(K_3)^2_n$; and
2. for no infinite cardinal $\kappa$ is there a graph $G$ with
   $\mathrm{Age}(G)\subseteq\mathcal S_{\mathrm{ord}}$ and
   $G\to(K_3)^2_\kappa$.

*Induced subgraphs.* There is a class $\mathcal S_{\mathrm{ind}}$ of finite
graphs, closed under isomorphism and under finite induced subgraphs, with
property 1 for $\mathcal S_{\mathrm{ind}}$ and with property 2 for
$\mathcal S_{\mathrm{ind}}$ and $\mathrm{Age}_{\mathrm{ind}}(G)$ in place of
$\mathcal S_{\mathrm{ord}}$ and $\mathrm{Age}(G)$.

The paper restates the two parts as Proposition 14 (p. 8), "The
ordinary-subgraph hereditary version is false", and Proposition 18 (p. 10),
"The induced-subgraph hereditary version is false", and derives Main
Theorem 1 from them (p. 10).

**Source.** B. Saturnino, *A counterexample to a hereditary triangle Ramsey
compactness problem*, an eleven-page note dated April 26, 2026, hosted on a
file-sharing site, with no arXiv identifier, DOI or journal; Main Theorem 1
on p. 2, Propositions 14 (p. 8) and 18 (p. 10). The version read, the revised
note, is identified on the
[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/_index|source card]].

**Read depth.** Proof verified. The
[[../wiki/problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/report|review]]
and
[[../wiki/problems/ramsey_theory/E0638/claims/evidence/verify/whole_claim/grade|grade]]
cover both classes and the application to Problem 638. The readers checked
the statements and applications of the sparse Ramsey theorem and product
compactness without checking the proofs of those external results.

## Proof pointer

Sections 7 and 8 (pp. 6--10). Blocks $W_2,W_3,\dots$ are chosen recursively:
$W_n\to(K_3)^2_n$ and $W_n$ contains no ordinary minimal 2-Ramsey core
(Definition 6, p. 5: a finite graph $M$ with $M\to(K_3)^2_2$ none of whose
proper ordinary subgraphs has this property) that occurs in an earlier block,
by the finite avoidance principle
([[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9|Proposition 9]]).
$\mathcal S_{\mathrm{ord}}$ is the union over $n\ge2$ of the classes of
finite ordinary subgraphs of $W_n$, closed under isomorphism (p. 7), and
$\mathcal S_{\mathrm{ind}}$ the same with induced subgraphs (p. 9); the
graph $W_2$ covers $n=1$ (Lemmas 11 and 16). The key step is Lemma 13
(pp. 7--8) and its induced analogue Lemma 17 (pp. 9--10): if the age of $G$
lies in the class, then the triangle hypergraph $T(G)$ has finite chromatic
number. If $G$ contains no minimal core, every finite subhypergraph of
$T(G)$ is 2-colorable and the de Bruijn--Erdős compactness lemma (Lemma 12,
p. 7) gives $\chi(T(G))\le2$. If $G$ contains a core $M$, the
construction places $M$ in exactly one block, which bounds every finite
vertex set of $G$ containing $V(M)$, so $G$ is finite. Since
$\kappa$ is infinite, $\chi(T(G))\le\kappa$, and
[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/lemma_4|Lemma 4]] gives $G\not\to(K_3)^2_\kappa$.

## Dependencies

[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/theorem_2|Theorem 2]]
(the sparse Ramsey input, through Proposition 5),
[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/lemma_4|Lemma 4]],
[[ramsey_theory/saturnino_2026_counterexample_hereditary_triangle_ramsey_compactness_problem/proposition_9|Proposition 9]], and Lemmas 10--13 and 15--17 of the
same paper. Lemma 12 uses
[Tychonov's theorem](https://stacks.math.columbia.edu/tag/08ZU)
for the product of copies of a finite discrete palette indexed by the
vertices of the hypergraph. Each hyperedge is finite, so the condition
that it use more than one color is closed.

## Bears on

- [[../wiki/problems/ramsey_theory/E0638/_index|Problem 638]]. The ordinary
  class disproves the modified Statement. The induced class answers the
  separate variant in the problem's Formulation.
