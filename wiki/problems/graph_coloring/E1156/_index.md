---
name: problems/graph_coloring/E1156
title: Problem 1156
desc: |
  For the chromatic number of $G(n,1/2)$, any fixed number of values
  carries vanishing probability. So does any interval of radius $n^d$
  for fixed $0<d<1/4$, uniformly over its center.
tags:
- Graph theory
- Chromatic number
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T08:53:35Z
---

# Problem 1156

[[problems/graph_coloring/_index|..]]

[[problems/graph_coloring/E1156/claims/_index|claims/]]: The 4 claim pages of Problem 1156, one per claimant's result; the problem's standing derives from them.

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

**Status.** No to the first question and yes to the second.
The lower bound in Chan's revision of the paper by
[[problems/graph_coloring/E1156/claims/2026_12_15_chatgpt_chan|ChatGPT and Chan]]
implies that any fixed number of values carries vanishing probability,
however widely separated. For fixed $0<d<1/4$, even the most probable
interval of radius $n^d$ has probability tending to zero.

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

**Formalization.** [Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1156.lean)
states both questions with proof placeholders. Separately,
[QRS](https://github.com/ChanTinPing/QRS/blob/9c3b4b25c7747c0ae102302ed40efbe4feb8f6d3/lean/lean-4.34.1/proofs/zigzag/ZigzagConjecture10.lean)
gives a Lean proof claim for the Zigzag Conjecture. The
[[problems/graph_coloring/E1156/claims/2026_12_15_chatgpt_chan|claim page]]
identifies the lower bound used here. Both answers rest on the written
proof alone.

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

Chan's [[../library/graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|Theorem 1 (B)]]
establishes the lower bound on concentration width in the
[[../library/graph_coloring/heckel_2023_how_does_chromatic_number_random_graph/conjecture_10|Zigzag Conjecture]].
For any fixed $\varepsilon>0$, the largest mass of an interval of
length $n^{\lambda(n)-\varepsilon}$ tends to zero. Since
$\lambda(n)\ge 1/4$, taking $0<\varepsilon<1/4-d$ allows the length
$2n^d$ at all large orders. A union of $C$ such intervals covers any
$C$ values. For any $\omega(n)\to\infty$ eventually at most $n^d$,
one such interval covers the open interval about $f(n)$ in the second
question. Its probability is eventually strictly below $1/2$.

[[problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
proposed the bound for intervals of radius $n^d$ in November. The
[[problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/report|review]]
and [[problems/graph_coloring/E1156/claims/evidence/verify/whole_claim/grade|independent confirmation]]
show that on p. 9 their conditional mean omits the cost of excluding
new independent sets formed by extending a color class. This makes the
normalization of the second moment too large at the $1/3$ transition.

Chan uses their weighted matching sum and supplies the comparisons
with the chromatic number in Parts V–XI, accounting for extensions
in Part V. The two answers above use the December proof.

The search covered the erdosproblems.com page, discussion and proof-claims
tab on 7 October 2026. The December readings included the two Hexagon
papers, the QRS paper and supplement, the community database, Formal
Conjectures, arXiv, Palomar and the erdosproblems.ai discussion through
22 December 2026.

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

- [[../library/graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/_index|chan_2026_zigzag_conjecture_chromatic_number]]
- [[../library/graph_coloring/chan_2026_zigzag_conjecture_chromatic_number/theorem_1|chan_2026_zigzag_conjecture_chromatic_number / theorem_1]]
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
- [[../library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1|howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph / theorem_1_1]]
- [[../library/graph_coloring/scott_2008_concentration_chromatic_number_random_graphs/_index|scott_2008_concentration_chromatic_number_random_graphs]]
- [[../library/graph_coloring/scott_2008_concentration_chromatic_number_random_graphs/lemma_2|scott_2008_concentration_chromatic_number_random_graphs / lemma_2]]
- [[../library/graph_coloring/scott_2008_concentration_chromatic_number_random_graphs/theorem_1|scott_2008_concentration_chromatic_number_random_graphs / theorem_1]]

<!-- END problem library links -->
