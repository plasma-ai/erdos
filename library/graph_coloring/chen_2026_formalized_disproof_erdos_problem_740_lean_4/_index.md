---
name: graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4
title: Formalized Disproof of Erdős Problem 740 in Lean 4
desc: |
  Ying Chen formalizes the negative answer to Problem 740 by Johan Land's
  method of ordering injective sequences by extension.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-21T22:27:08Z
---

# Formalized Disproof of Erdős Problem 740 in Lean 4

[[graph_coloring/_index|..]]

[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/erdos_740|erdos_740]]: For some graph of infinite chromatic number, every subgraph of the same
chromatic number has an odd cycle of length at most a fixed $r$.

[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 740.

***

**Source.** Ying Chen,
[Formalized Disproof of Erdős Problem 740 in Lean 4](https://github.com/yingchen066/erdos-740-lean/tree/843503a0d9eb86bb1b83af284923c784a47f56bf),
registered on 7 December 2026 as
[PALOMAR-2026-12-07-000014 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-07-000014&version=1).
The repository's `LICENSE` and `formalization.yaml` give Apache-2.0
(read 21 December 2026).

**Held source.** The
[archive](evidence/assets/erdos_740_formalization.tar.gz) contains the
entire tree at the registered commit, with no omissions. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proof offline.

**Digest.** Chen credits
[[../wiki/problems/graph_coloring/E0740/claims/2026_09_06_land|Land's sequence-tree argument]]
and works with graph vertices in an arbitrary Lean universe. The
[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/erdos_740|registered theorem]]
disproves [[../wiki/problems/graph_coloring/E0740/_index|Problem 740]]
without specifying the chromatic number or the cutoff. Chen reports
assistance from `gemini-3.1-pro` with Antigravity and author review.

**Read status.** Claims checked. The statement, definitions and closing
argument were read on 20 December 2026. The
[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/verify/replay_receipt|kernel replay]]
and
[[graph_coloring/chen_2026_formalized_disproof_erdos_problem_740_lean_4/evidence/verify/statement_fidelity/grade|graded statement review]]
of 21 December 2026 establish the negative answer. The particular graph
at $\aleph_1$ and $r=3$ has no separate statement review.
