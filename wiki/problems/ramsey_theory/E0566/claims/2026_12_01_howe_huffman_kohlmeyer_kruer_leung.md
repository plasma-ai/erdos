---
name: problems/ramsey_theory/E0566/claims/2026_12_01_howe_huffman_kohlmeyer_kruer_leung
title: Leung's port of the disproof of Ramsey size linearity
desc: |
  Howe, Huffman, Kohlmeyer and Kruer's Lean disproof, ported by Mira
  Leung, gives a fixed graph satisfying the local sparsity condition
  for which the ratio $R(G,H)/e(H)$ is unbounded.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
- Mira Leung
status: accepted
claim: disproved
scope: full
evidence:
- formalized
published: 2026-12-01
submitted: 2026-12-08
links:
- url: https://github.com/google-deepmind/formal-conjectures/pull/8878
  kind: discussion
- url: https://github.com/miraleung/formal-conjectures-proofs/tree/8408bf583121c0af9081233c56d573ab5d8e6ca0/erdos-566
  kind: formalization
  date: 2026-12-03
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-08-000004&version=1
  kind: record
  date: 2026-12-08
created: 2026-12-22T00:42:58Z
updated: 2026-12-22T00:42:58Z
---

***

**Claim.** There is a finite simple graph $G$ in which every set of
$k\ge2$ vertices spans at most $2k-3$ edges, yet for every real $c>0$
some finite simple graph $H$ without isolated vertices satisfies
$R(G,H)>c\,e(H)$. This disproves the modified Statement of
[[problems/ramsey_theory/E0566/_index|Problem 566]].

**Submission note.** Palomar registered the port by Howe, Huffman,
Kohlmeyer, Kruer and Mira Leung on 8 December 2026
(PALOMAR-2026-12-08-000004 v1). The registry gives this abstract.

> Formal Lean 4 disproof of Erdős Problem 566 (`Erdos566.erdos_566` in
> google-deepmind/formal-conjectures). Shows that there exists a locally sparse
> graph G (every induced subgraph on k >= 2 vertices has at most 2k - 3 edges)
> which is not Ramsey size linear, with R(G, K_{2^{570m}}) > 2^{1144m - 1} for
> all sufficiently large m. This package is a modular Lean v4.35.0-rc2 port and
> Palomar Comparator packaging of the Apache-2.0 Lean 4.34.0 formalization
> (`Ghuffy1/erdos-566`, commit ac0b12b5cb264a092ef1cdf6304760dcdc4b6328) by Will
> Howe, Grant Huffman, Jensen Kohlmeyer, and Liam Kruer, accompanying their
> preprint `hexagon:2611.00786v1` and adapting layered-graph and
> entropy-counting helpers from OpenAI's `ten-proofs`
> (`CompactnessAndDegeneracy.lean`).

**Depends on.** The
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_566|registered Lean proof]]
applies `Erdos566.original_statement_false`. Howe, Huffman, Kohlmeyer
and Kruer wrote the original disproof. Leung ported their development
to Lean `v4.35.0-rc2`. The project credits ChatGPT with assistance on
the original work and Gemini with assistance on the port.

**Dating.** The original disproof was public on 11 November 2026.
The first revision of Leung's repository containing the port is dated
1 December 2026 and links Formal Conjectures pull request #8878. Git
does not establish when the repository became public. Palomar registered
the revision of 3 December on 8 December.

**Acceptance.** Plasma AI accepts the negative answer to the modified
question. On 2026-12-22 Plasma AI rebuilt the port with Lean `v4.35.0-rc2`.
Comparator accepted `Erdos566.erdos_566` against `Challenge.lean`. The
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/replay_receipt_2|kernel replay]]
checked all 39,951 constants in its dependency closure from an empty
environment with only `propext`, `Classical.choice` and `Quot.sound`.
The
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_566/report|statement review]]
and its
[[../library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_566/grade|independent grade]]
confirm that one $G$ defeats every positive constant. Acceptance does
not extend to the extra assertions of
[[problems/ramsey_theory/E0566/claims/2026_11_11_howe_et_al|the authors' quantitative claim]],
including bipartiteness, $2$-degeneracy and the clique bound in the
abstract.
