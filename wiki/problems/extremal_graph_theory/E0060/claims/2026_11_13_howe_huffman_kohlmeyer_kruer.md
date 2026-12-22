---
name: problems/extremal_graph_theory/E0060/claims/2026_11_13_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's claimed disproof
desc: |
  For an increasing sequence of powers of four $q$, Howe, Huffman, Kohlmeyer
  and Kruer claim graphs on $n=q^2+q+2$ vertices with
  $\mathrm{ex}(n;C_4)+1$ edges and $o(\sqrt n)$ four-cycles.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: disproved
scope: full
published: 2026-11-13
submitted: null
links:
- url: https://conjectures.io/results/9458e82c-f115-4a15-8e59-bc4f902869e8
  kind: record
  date: 2026-11-13
- url: https://github.com/Ghuffy1/erdos60-jsp-submission/blob/62aa60b23089cbd4729f1fc4cc850620228c9038/paper/erdos-60-proof.pdf
  kind: preprint
  date: 2026-11-14
- url: https://github.com/Ghuffy1/erdos60-jsp-submission/tree/62aa60b23089cbd4729f1fc4cc850620228c9038
  kind: formalization
  date: 2026-11-14
- url: https://github.com/TheJustinSunPrize/awards/pull/5587
  kind: discussion
  date: 2026-11-14
- url: https://hexagonmath.org/2611.00751v1
  kind: preprint
  date: 2026-11-21
created: 2026-12-20T02:39:15Z
updated: 2026-12-21T22:39:15Z
---

***

**Claim.** There are strictly increasing powers of four $q_j$ and graphs
on $n_j=q_j^2+q_j+2$ vertices with $\mathrm{ex}(n_j;C_4)+1$ edges and
$o(q_j)$ four-cycles, counting ordinary subgraphs. Since
$q_j\sim\sqrt{n_j}$, this would contradict the lower bound in
[[problems/extremal_graph_theory/E0060/_index|Problem 60]] for every
positive constant.

**Depends on.**
[[../library/extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/theorem_1_1|Theorem 1.1]]
uses the stability theorem of He, Ma and Yang for the minimum degree of
an extremal graph.
[[../library/extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/disproof|The authors' Lean theorem]]
negates the uniform lower bound without hypotheses. The authors credit
Robert Huynh for the Lean polarity constructions and OpenAI's AI systems
for assistance.

**Dating.** The manuscript prints 12 November 2026. The date used here is
13 November, the verification day shown on the public Conjectures.io record
under JenW1N. The record gives no separate publication day. The authors'
`AUTHORS.md` lists JENW1N as Jensen Kohlmeyer's GitHub account, and
`Erdos60Proof.lean` identifies its cycle count with the Conjectures.io
target. The record alone does not establish that the proof files coincide.
The first public posting of the group's manuscript and Lean development
identified here is the Justin Sun Prize submission of 14 November.
Hexagon v1 is dated 21 November UTC.

**Priority.** The authors cite
[[../library/extremal_graph_theory/ning_zhai_2021_counting_substructures_eigenvalues_ii_quadrilaterals/announcement_p2|Ning and Zhai's report]]
of a stronger 2021 announcement by He, Ma and Yang. Their `PRIOR_WORK.md`
says they found no written proof of that announcement.

**Standing.** Claimed. Conjectures.io reports one Lean kernel accepting
the negative answer on 13 November 2026. Its record showed no toolchain
version or review on 20 December 2026. The preprint is unrefereed.
Plasma AI has not checked the manuscript's proof or replayed the authors'
Lean development. The acceptance of
[[problems/extremal_graph_theory/E0060/claims/2026_12_04_leung|Mira Leung's formalization]]
covers the negative answer alone. The restriction to $q_j^2+q_j+2$
vertices for powers of four $q_j$ remains pending.
