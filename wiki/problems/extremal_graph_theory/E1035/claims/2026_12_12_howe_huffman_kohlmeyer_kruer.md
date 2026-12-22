---
name: problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer
title: A uniform explicit missing fraction for spanning hypercubes
desc: |
  Howe, Huffman, Kohlmeyer and Kruer prove that $c=1/(2\cdot10^{250})$
  forces a spanning cube in every dimension for simple graphs.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: accepted
claim: proved
scope: full
evidence:
- reviewed
published: 2026-12-12
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.pdf
  kind: preprint
  date: 2026-12-12
- url: https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.tex
  kind: preprint
  date: 2026-12-12
- url: https://github.com/Ghuffy1/erdos-1035
  kind: formalization
  date: 2026-12-12
- url: https://github.com/TheJustinSunPrize/awards/pull/5757
  kind: record
  date: 2026-12-12
created: 2026-12-20T02:39:15Z
updated: 2026-12-22T04:46:47Z
---

***

**Claim.** Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer
prove that for $c=1/(2\cdot10^{250})$ and every integer $r\ge0$,
every simple undirected graph on $2^r$ vertices with
$\delta(G)>(1-c)2^r$ contains a spanning copy of $Q_r$. Extra host
edges are allowed. This answers
[[problems/extremal_graph_theory/E1035/_index|Problem 1035]] affirmatively.
For $r\ge10^{130}+1$ one can prescribe any two equal parts of the
host as the respective images of the even and odd cube vertices.

**Depends on.**
[[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1|Theorem 1]]
combines a direct swap in small dimensions with
[[../library/extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|Theorem 2]]
on two copies of the shorter binary words. The two matchings use
[[../library/set_systems/hall_1935_representatives_subsets/theorem_1|Hall's Theorem 1]].
The review checked the statement on pp. 26–27 of Hall's 1935 paper
and both applications. It gives an independent induction for the
finite case. Hall's original proof was outside the reading.

**Acceptance.** Plasma AI accepted the written proof on 22 December
2026 UTC. An independent mathematical reviewer (GPT-6) reported
**refutation-failed** in the
[[problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/report|whole-claim review]].
A distinct mathematical grader (GPT-6) upheld that verdict and
[[problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/grade|graded the report]] **PASS**.
Both worked in fresh contexts that day. The
[[problems/extremal_graph_theory/E1035/claims/evidence/verify/whole_claim/_index|review inputs]]
identify the [12 December 2026 source](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/paper/Spanning_Hypercubes.tex).
The verdict covers the full proof of Theorem 2, all parameter
estimates, its application in Theorem 1 and the remaining dimensions.
It makes no finding on optimality, priority or the separate Davis argument.

**Formalization.** In
[Erdos1035.lean](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/Erdos1035.lean#L6021-L6025)
the theorem `Erdos1035.erdos_1035` chooses $c$ before the dimension
and graph. It uses $10^{-250}/2$ and ordinary subgraph containment.
The authors' [report](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/verification/REPORT.md)
of 12 December 2026 describes an AI-assisted self-check with Lean
4.34.1. They report a successful build, five target checks with only
standard axioms and two module replays. Only the Lean statement was
checked here. The acceptance rests solely on the written proof.

**Authorship.** The [authors' record](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/AUTHORS.md)
gives the four authors equal credit for the mathematics and formalization.
They credit OpenAI systems with substantial assistance in research,
proof, formalization and exposition.

**Dating.** The repository record gives 16:54 UTC on 12 December 2026 for
creation. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5757)
followed at 16:55 UTC. The
[[problems/extremal_graph_theory/E1035/claims/2026_12_12_davis|Davis manuscript]]
was announced earlier that day.
