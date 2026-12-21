---
name: problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: A uniform explicit missing fraction for spanning hypercubes
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim that $c=1/(2\cdot10^{250})$
  works in every dimension and supply a Lean development.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.pdf
  kind: preprint
  date: 2026-12-12
- url: https://github.com/Ghuffy1/erdos-1035
  kind: formalization
  date: 2026-12-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5757
  kind: record
  date: 2026-12-12
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer claim
that for $c=1/(2\cdot10^{250})$ and every integer $r\ge0$, every simple
graph on $2^r$ vertices with $\delta(G)>(1-c)2^r$ contains $Q_r$ as a
spanning subgraph. This answers
[[problems/extremal_graph_theory/E1035/_index|Problem 1035]] affirmatively.
The authors credit OpenAI systems with substantial assistance.

**Depends on.**
[[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|Theorem 1]]
and its large-dimension step
[[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|Theorem 2]],
both read at claims checked.

**Formalization.** In
[Erdos1035.lean](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/Erdos1035.lean#L6021-L6025)
the theorem `Erdos1035.erdos_1035` chooses $c$ before the dimension and
the graph. It uses the witness $10^{-250}/2$. The conclusion is ordinary
containment, so equality of the orders gives a spanning copy.

**Dating.** The repository record gives 16:54 UTC on 12 December 2026 for
creation. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5757)
followed at 16:55 UTC. The
[[problems/extremal_graph_theory/E1035/claims/2026_12_12_davis|Davis manuscript]]
was announced earlier that day.

**Standing.** Claimed. The authors'
[report](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/verification/REPORT.md)
of 12 December 2026 describes an AI-assisted self-check. They report a
successful build, five target checks with only standard axioms, and two
module replays. No independent review, build or replay is recorded here.
