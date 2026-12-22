---
name: extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs
title: Counterexamples to two conjectures on the diameter of clique-free graphs
desc: |
  Chen and Chen refute the second Erdős–Pach–Pollack–Tuza bound for
  every $r\ge4$ and sufficiently large admissible minimum degree.
  Their constructions also refute both amended bounds for $k\ge7$.
license: CC-BY-NC-ND-4.0
created: 2026-12-22T05:31:33Z
updated: 2026-12-22T05:43:51Z
---

# Counterexamples to two conjectures on the diameter of clique-free graphs

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_2_7|theorem_2_7]]: For $r\ge4$ and large fixed $\delta$, connected $2r$-colorable
graphs of minimum degree $\delta$ have unbounded excess over
$(3r-1)n/(r\delta)$.

[[extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_3_5|theorem_3_5]]: For odd $k\ge7$ and $\delta\ge5k^4$, connected $k$-colorable
graphs of minimum degree $\delta$ have unbounded excess over
$(3-2/k)n/\delta$.

***

Hangdi Chen and Yaojun Chen, *Counterexamples to two conjectures on
the diameter of clique-free graphs*,
[arXiv:2609.03346v1](https://arxiv.org/abs/2609.03346v1),
3 September 2026, 11 pages.

**Source.** The [v1 PDF](https://arxiv.org/pdf/2609.03346v1) identifies
the edition in its first-page stamp and metadata. Its `dc:rights`
field, read on 22 December 2026, gives
[CC BY-NC-ND 4.0](http://creativecommons.org/licenses/by-nc-nd/4.0/).
No file of this source is held. The license restricts commercial use
and the distribution of adaptations.

## Contents

Both constructions start from successive layers of cliques, joining
each layer completely to the next. A positive integer weight replaces
a vertex by an independent set of that size. The authors choose the
weights to keep degrees high with few vertices per repeated group
of layers. Edges between consecutive layers give a
path across all the layers. No edge can skip a layer.

- [[extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_2_7|Theorem 2.7]],
  §2, pp. 3–7. For even $k=2r\ge8$, each period adds $6r-5$ to the
  diameter. At fixed sufficiently large minimum degree $\delta$, the
  diameter exceeds $(3-2/k)n/\delta$ by an unbounded amount. Imposing
  $3r-1\mid\delta$ gives the disproof of part (ii) of
  [[../wiki/problems/extremal_graph_theory/E0612/_index|Problem 612]].
- [[extremal_graph_theory/chen_chen_2026_counterexamples_two_conjectures_diameter_clique_free_graphs/theorem_3_5|Theorem 3.5]],
  §3, pp. 7–10. For odd $k\ge7$ the authors use a different period
  and add a single vertex near the middle to attain minimum degree
  exactly $\delta$ without changing the diameter.

Together these results refute the
[[extremal_graph_theory/czabarka_2021_counterexamples_conjecture_erdos_pach_pollack_tuza/conjecture_2|amended conjecture]]
even for $k$-colorable graphs. On p. 2 Chen and Chen state the
original and amended targets as Conjectures 1.2 and 1.3.

**Read status.** Proof verified for Lemmas 2.1–2.6 and Theorem 2.7
and for Lemmas 3.1–3.4 and Theorem 3.5. The
[[../wiki/problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/review|independent review]]
and [[../wiki/problems/extremal_graph_theory/E0612/claims/evidence/verify/whole_claim/grade|grade]]
cover both constructions and their applications. The remarks on
pp. 7 and 10 suggest lower degree thresholds without details.
Those thresholds are outside the proof coverage. The abstract on
p. 1 was checked separately for the
[[../wiki/problems/extremal_graph_theory/E0612/claims/2026_09_03_chen_chen|attribution]].
