---
name: additive_combinatorics/davis_2026_solved_conjectures/erdos_1033
title: Problem 1033, the sharp triangle degree sum above the Mantel threshold
desc: |
  Davis's project claims the optimal leading constant for triangle degree
  sums, with an additive error bounded by 300 for all large orders.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Cinna Davis's
[[additive_combinatorics/davis_2026_solved_conjectures/_index|collection]],
[The sharp triangle degree sum above the Mantel threshold](https://github.com/1337isnot1337/solved-conjectures/blob/c9f447dff4917b018e1f9896022dec2c262e1362/results/erdos-1033-triangle-degree-sums/PROOF.md),
opening Theorem, 12 December 2026. The proof has no byline. The README
credits OpenAI Codex with developing it in Davis's project. The repository
LICENSE, read 20 December 2026, gives the MIT license.

**Statement.** For $n\ge3$ minimize, over simple $n$-vertex graphs with
more than $n^2/4$ edges, the maximum sum of the three degrees in the graph
at a triangle. Call this minimum $h(n)$. Let $y$ be the unique root in
$(1.46387722696,1.46387722697)$ of

$$
384Y^7+1744Y^6-832Y^5-86712Y^4+379016Y^3-697963Y^2+617212Y-215708.
$$

The claim is $h(n)>yn$ for every $n\ge3$ and $h(n)\le yn+300$ for every
sufficiently large $n$. Thus $h(n)=yn+O(1)$.

**Proof pointer.** The lower bound argument optimizes density over weighted
symmetric matrices subject to degree constraints on occupied triples. It
chooses an edge maximizing the sum of two labels and separates the cases
of equal and unequal endpoint labels. The exclusions use an integer
certificate and interval computations. The upper bound section rounds the
optimized butterfly construction credited to
[[../wiki/problems/extremal_graph_theory/E1033/claims/2026_07_27_wouter_cvb|Wouter CvB]].

**Read status.** Claims checked in the main proof document. The reductions
and rounding argument were read for structure. The linked lemma proofs
and finite computations have not been checked here.

**Bears on.** This gives the proposed value of the asymptotic constant in
[[../wiki/problems/extremal_graph_theory/E1033/_index|Problem 1033]].
