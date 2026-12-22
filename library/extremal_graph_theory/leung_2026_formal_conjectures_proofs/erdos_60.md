---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_60
title: "Erdos60.erdos_60: a disproof of four-cycle supersaturation"
desc: |
  Leung's Lean development disproves the uniform square-root lower bound
  for four-cycle counts above the extremal number.
created: 2026-12-20T02:39:18Z
updated: 2026-12-21T22:27:08Z
---

***

**Source.** Mira Leung,
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/_index|Formal Conjectures proofs]],
[`erdos-60`](https://github.com/miraleung/formal-conjectures-proofs/tree/1c0bc1e398939d7f6bb512efbb0c844a60a33041/erdos-60),
`Solution.lean`, `Erdos60.erdos_60`. This is the version registered on
9 December 2026 in
[Palomar, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-09-000059&version=1).
The header and `formalization.yaml` give Apache-2.0 (read 20 December 2026).
The latter credits Gemini with assistance.

**Statement.** The theorem denies the existence of a real $c>0$ such that
for every sufficiently large integer $n$, every simple graph on $n$
vertices with more than $\mathrm{ex}(n;C_4)$ edges has at least $c\sqrt n$
subgraphs isomorphic to $C_4$. There are no hypotheses.

**Proof pointer.** Leung formalizes the argument of
[[extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/theorem_1_1|Howe, Huffman, Kohlmeyer and Kruer]].
In `Solution.lean` the reduction `not_erdos_60_of_no_assumed_seq` calls
`no_assumed_seq_of_completion`. The proof supplies its matrix by passing
to subsequences, using degree estimates from He–Ma–Yang stability and
then `exists_bounded_structure` and `exists_matrix_completion`.

**Read status.** Proof verified for `Erdos60.erdos_60` by
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt|kernel replay]]
and an independently
[[extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_60/grade|graded statement review]]
on 2026-12-21. The assembly in `Solution.lean` was also read. The
reviewed theorem prescribes no sequence of orders.

## Bears on

- [[../wiki/problems/extremal_graph_theory/E0060/_index|Problem 60]] asks
  for exactly the uniform lower bound negated here.
