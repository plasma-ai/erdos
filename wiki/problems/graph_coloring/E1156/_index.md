---
name: problems/graph_coloring/E1156
title: Problem 1156
desc: |
  Asks whether the chromatic number of a random graph on $n$ vertices, each edge
  present independently with probability $1/2$, is almost surely concentrated on
  boundedly many values, and whether it is within a slowly growing $\omega(n)$
  of any given $f(n)$ with probability below $1/2$.
tags:
- Graph theory
- Chromatic number
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:39:15Z
---

# Problem 1156

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E1156/claims/_index|claims/]]: The 3 claim pages of Problem 1156, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $G$ be a random graph on $n$ vertices, in which every edge is
included independently with probability $1/2$.

Is there some constant $C$ such that that chromatic number $\chi(G)$ is, almost
surely, concentrated on at most $C$ values?

Is it true that, if $\omega(n)\to \infty$ sufficiently slowly, then for every
function $f(n)$

$$
\mathbb{P}(\lvert\chi(G)-f(n)\rvert<\omega(n))<1/2
$$

if $n$ is sufficiently large?

**Formulation.** The first question allows any $C$ values, including widely
separated ones. The formulation in the 1992 appendix to Alon and Spencer's
*The Probabilistic Method*, as quoted by Heckel [He21], concerns intervals
of bounded length. The second question requires the strict probability
bound at every sufficiently large $n$.

**Status.** Heckel and then Heckel and Riordan ruled out concentration on
boundedly many consecutive values. Howe, Huffman, Kohlmeyer and Kruer claim
that even a bounded number of arbitrary values captures vanishing mass and
that the second question has a positive answer.

**Source.** [erdosproblems.com/1156](https://www.erdosproblems.com/1156),
accessed 2026-09-04. Cite as: T. F. Bloom, Erdős Problem #1156,
https://www.erdosproblems.com/1156.

**References.**

- [AlSp16] Alon, Noga and Spencer, Joel H., The probabilistic method. (2016),
  xiv+375.
- [Bo88] Bollobás, B., The chromatic number of random graphs. Combinatorica
  (1988), 49-55.
- [He21] Heckel, Annika, Non-concentration of the chromatic number of a random
  graph. J. Amer. Math. Soc. (2021), 245-260.
- [HeRi23] Heckel, Annika and Riordan, Oliver, How does the chromatic number of
  a random graph vary?. J. Lond. Math. Soc. (2) (2023), 1769-1815.
- [Sc17] A. Scott, On the concentration of the chromatic number of random
  graphs. arXiv:0806.0178 (2017).
- [ShSp87] Shamir, E. and Spencer, J., Sharp concentration of the chromatic
  number on random graphs $G_{n,p}$. Combinatorica (1987), 121-129.

**Formalization.** None recorded.

## Current assessment

Bollobás [Bo88] proved that $\chi(G)\sim n/(2\log_2 n)$ with
high probability. Shamir and Spencer [ShSp87] proved that $\chi(G)$ lies with
high probability in an interval of length $\omega(n)\sqrt n$ about some $f(n)$,
for any $\omega(n)\to\infty$. Alon improved the length to
$\omega(n)\sqrt n/\log n$, posed as Exercise 3 of Section 7.9 of Alon and
Spencer [AlSp16]; Scott [Sc17] gives a proof
([[../library/graph_coloring/scott_2008_concentration_chromatic_number_random_graphs/_index|Scott 2008]]).

Two refereed results bound the concentration from below and answer the
consecutive-values version of the first question, Erdős's question of 1992,
with no. Heckel [He21] proved that for no constant $c<1/4$ does a sequence of
intervals of length $n^c$ contain $\chi(G)$ with high probability; this is
the accepted partial claim on
[[problems/graph_coloring/E1156/claims/2019_06_27_heckel|its claim page]].
Heckel and Riordan [HeRi23] raised the exponent to every $c<1/2$, for every
fixed edge probability $p\in(0,1)$, the accepted partial claim on
[[problems/graph_coloring/E1156/claims/2021_03_25_heckel_riordan|its claim page]].
In particular $\chi(G)$ is not concentrated on one value. These results
allow separated values and give long intervals only for infinitely many $n$.

[[problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim that for any fixed $0<d<1/4$ even the most probable interval of radius
$n^d$ has probability tending to zero along the full sequence of orders.
A set of $C$ values lies in the union of $C$ such intervals, and the second
question's intervals fit inside one for $\omega(n)\le n^d$.

Search scope: the erdosproblems.com problem page (last edited 27 January 2026),
its discussion thread, the community database (no formalized statement),
formal-conjectures (no file for Problem 1156) and arXiv, accessed 2026-10-07,
and the erdosproblems.com proof-claims tab (no proof claim). The reading of
20 December 2026 covered the Hexagon theorem and its application to the
two questions, without a review of the proof.

## Scoped deduction

The [[research/methods/chromatic_threshold_interfaces|two-atom countermodel]]
separates interval-width nonconcentration from the exact questions. An
abstract law can put probability one on two widely separated values while
no short interval carries more than one half, attaining rather than beating
that threshold. It is a logical counterexample to an implication, not a
claimed law for the random graph.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/graph_coloring/heckel_2021_non_concentration_chromatic_number_random_graph/_index|heckel_2021_non_concentration_chromatic_number_random_graph]]
- [[../library/graph_coloring/heckel_2021_non_concentration_chromatic_number_random_graph/conjecture_p12|heckel_2021_non_concentration_chromatic_number_random_graph / conjecture_p12]]
- [[../library/graph_coloring/heckel_2021_non_concentration_chromatic_number_random_graph/corollary_p12|heckel_2021_non_concentration_chromatic_number_random_graph / corollary_p12]]
- [[../library/graph_coloring/heckel_2021_non_concentration_chromatic_number_random_graph/theorem_3|heckel_2021_non_concentration_chromatic_number_random_graph / theorem_3]]
- [[../library/graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/_index|heckel_2023_how_does_chromatic_number_random_graph]]
- [[../library/graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/conjecture_10|heckel_2023_how_does_chromatic_number_random_graph / conjecture_10]]
- [[../library/graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/corollary_39|heckel_2023_how_does_chromatic_number_random_graph / corollary_39]]
- [[../library/graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/theorem_5|heckel_2023_how_does_chromatic_number_random_graph / theorem_5]]
- [[../library/graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/theorem_6|heckel_2023_how_does_chromatic_number_random_graph / theorem_6]]
- [[../library/graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/theorem_8|heckel_2023_how_does_chromatic_number_random_graph / theorem_8]]
- [[../library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/_index|howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph]]
- [[../library/graph_coloring/scott_2008_concentration_chromatic_number_random_graphs/_index|scott_2008_concentration_chromatic_number_random_graphs]]
- [[../library/graph_coloring/scott_2008_concentration_chromatic_number_random_graphs/lemma_2|scott_2008_concentration_chromatic_number_random_graphs / lemma_2]]
- [[../library/graph_coloring/scott_2008_concentration_chromatic_number_random_graphs/theorem_1|scott_2008_concentration_chromatic_number_random_graphs / theorem_1]]

<!-- END problem library links -->
