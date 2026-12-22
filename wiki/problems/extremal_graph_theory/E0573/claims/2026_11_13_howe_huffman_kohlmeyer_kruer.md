---
name: problems/extremal_graph_theory/E0573/claims/2026_11_13_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's claimed excess on a subsequence
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a family of graphs without
  triangles or four-cycles for which the ratio of the edge count to
  $(n/2)^{3/2}$ tends to $1.0000452143\ldots$.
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
- url: https://github.com/TheJustinSunPrize/awards/pull/5575
  kind: discussion
  date: 2026-11-13
- url: https://github.com/Ghuffy1/erdos-573/blob/75b87c642d5800f5ce45564236ecf065820c9eb1/manuscript/erdos573.md
  kind: preprint
  date: 2026-11-13
- url: https://github.com/Ghuffy1/erdos-573/tree/75b87c642d5800f5ce45564236ecf065820c9eb1
  kind: formalization
  date: 2026-11-13
- url: https://hexagonmath.org/2611.00749v1
  kind: preprint
  date: 2026-11-20
- url: https://www.erdosproblemaday.com/day/573-no-triangle-no-four-cycle-construction-beats-n-over-2-to-three-halves-checked
  kind: discussion
  date: 2026-12-09
created: 2026-12-20T02:39:15Z
updated: 2026-12-21T22:39:15Z
---

***

**Claim.** For $q=659^h$ with $h$ a positive integer, the authors claim
graphs on $n_q=1307q^2/659-q$ vertices with no triangle or four-cycle
whose edge counts divided by $(n_q/2)^{3/2}$ tend to $1.0000452143\ldots$
as $h\to\infty$. Thus the ratio in
[[problems/extremal_graph_theory/E0573/_index|Problem 573]] would have
upper limit greater than one, which rules out convergence to one. The
construction leaves the lower limit undetermined.

**Depends on.**
[[../library/extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/theorem_1_1|Theorem 1.1]]
gives the counts. The authors adapt affine equations of Lv, Lu and Fang
and credit OpenAI Codex with assistance.
[[../library/extremal_graph_theory/howe_et_al_2026_counterexample_erdos_triangle_four_cycle_asymptotic/erdos_573_disproved|The authors' Lean theorem]]
states the negation of the proposed asymptotic without hypotheses.

**Dating.** The first change in Justin Sun Prize submission 5575 names
the four authors and links the Lean disproof. The submission opened on
13 November 2026 at 00:58 UTC. Hexagon v1 is dated 20 November.

**Standing.** Claimed. On 9 December 2026 Erdős Problem a Day reported
checking the graph at $q=659$, rebuilding the authors' proof with Lean
`v4.34.0` and replaying it with `leanchecker`, including its `--fresh` mode. The
manuscript is unrefereed. Plasma AI has not verified the manuscript or
replayed the authors' proof. The acceptance of
[[problems/extremal_graph_theory/E0573/claims/2026_12_01_leung|Mira Leung's formalization]]
covers the negative answer alone. It leaves the specified orders and the
numerical limit above pending.
