---
name: extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111
desc: |
  Tokengrinder's Lean adaptation of Liu and Meng's construction disproves
  the El-Zahar–Erdős conjecture without imposing a girth condition.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:30:42Z
---

# extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111|erdos_1111]]: For some fixed positive integers $t,c$, no threshold $d$ forces
the required anticomplete pair in graphs with clique number below $t$.

[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1111.

***

Tokengrinder (account `tokengr1nder`), *Lean formalization of a weaker
case of Liu and Meng’s disproof of Erdős 1111*,
[GitHub](https://github.com/tokengr1nder/Erdos1111/tree/326ab9ea0594146bf470437eff01ef0959742175),
the revision dated 16 December 2026 registered in
[Palomar](https://data.palomar-registry.org/entries/PALOMAR-2026-12-19-000086-v1.json)
on 19 December 2026.

**Digest.** The README credits the mathematics to
[[../wiki/problems/extremal_graph_theory/E1111/claims/2026_11_18_liu_meng|Liu and Meng]].
It describes a direct count of four-cliques that avoids deleting vertices
on short cycles. The proof uses $t=4$ and $c=7$. The registered theorem
[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111|Erdos1111.erdos_1111]]
answers [[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]]
negatively without specifying either parameter. The metadata credit
OpenAI Codex with the Lean adaptation and mention Gemini for exploratory
work.

**Held source.** The
[archive](evidence/assets/erdos_1111_formalization.tar.gz) contains the
entire tree at the registered commit, with no omissions. The repository's
`LICENSE` and `formalization.yaml` give Apache-2.0 (read 22 December 2026).
The header in `Submission/Official.lean` gives the same license for the
Formal Conjectures material. The [replay script](evidence/util/replay.sh)
fetches the pinned dependencies and checks the proof offline.

**Read status.** The
[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the negative answer. The fixed pair in
the proof has no separate statement review. Liu and Meng's large-girth
claim is outside the registered theorem.
