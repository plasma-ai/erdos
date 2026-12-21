---
name: extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111
desc: |
  Tokengrinder's Lean development of Liu and Meng's construction states
  the negation of the El-Zahar–Erdős conjecture using graphs with no
  four-clique and no anticomplete pair requiring seven colors on each side.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111|erdos_1111]]: A Lean statement negating Problem 1111 by taking $t=4$ and $c=7$.
The counterexamples need not be triangle-free.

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
on short cycles. The resulting clique bound in
[[extremal_graph_theory/tokengrinder_2026_weaker_case_liu_meng_disproof_erdos_1111/erdos_1111|Erdos1111.erdos_1111]]
suffices for a negative answer to
[[../wiki/problems/extremal_graph_theory/E1111/_index|Problem 1111]].
The construction places no lower bound on girth.

**License.** The registry entry, read on 2026-12-20, reports Apache 2.0
for `LICENSE`. The header in `Submission/Official.lean` gives the same
license for the Formal Conjectures material. No file of this source is
held.

**Read status.** Claims checked in `Submission/Official.lean` and
`Submission/Disproof.lean`. No build, replay or proof review was made
here.
