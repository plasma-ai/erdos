---
name: extremal_graph_theory/hong_2026_erdos_611_lean
title: "Erdős Problem 611 in Lean (JSP-000496)"
desc: |
  The Lean development maintained by Hong Haomiao proves Cinna Davis's
  linear lower bounds for clique transversals and the linear order of the
  clique threshold for each fixed $0<c<1$.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-22T02:47:05Z
---

# Erdős Problem 611 in Lean (JSP-000496)

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets|erdos_611_all_targets]]: For each fixed $0<c<1$ the Lean theorem gives linear counterexamples to
the sublinear bound and a linear threshold for saving a fraction $c$.

[[extremal_graph_theory/hong_2026_erdos_611_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 611.

***

**Source.** [erdos-611-lean](https://github.com/dumbjack/erdos-611-lean/tree/563c80cd4ec330899ac49ba37cbb9074377b61e9),
revision of 17 December 2026 on Lean `v4.36.0`, registered on 19 December
as [PALOMAR-2026-12-19-000234 v1](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000234&version=1).
The registry and `formalization.yaml` list Hong Haomiao as author and
maintainer of the formalization and credit Cinna Davis with the
mathematical solution. The README on the
[main branch on 18 December](https://github.com/dumbjack/erdos-611-lean/tree/dcdcd9f919c369fbb105a85b023fa39a9199f9d3)
credits 洪浩淼 (Hong Haomiao, account `dumbjack`) with maintaining the
project and helping design the automation. It attributes the new reasoning and
Lean proofs to AI agents and disclaims personal authorship for the
maintainer.

**License.** The registered revision's `LICENSE` and `formalization.yaml`
give Apache-2.0 (read 22 December 2026). The
[archive](evidence/assets/erdos_611_formalization.tar.gz) holds the whole
registered tree, including the reused Formal Conjectures and OpenAI files.
Their licenses are in `upstream_ref/`. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proofs offline.

**Result.**
[[extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets|JSP496.erdos_611_all_targets]]
combines linear counterexamples with the threshold estimate. The proofs
follow Davis's arguments. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5843)
of 16 December describes the graph probability code from `openai/math`.
The author's audit logs in the archive cover a Lean `v4.34.1` build.

**Read status.** Proof verified for the three component theorems and
their conjunction. The
[[extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/replay_receipt|kernel replay]]
and
[[extremal_graph_theory/hong_2026_erdos_611_lean/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the negative answer and the order of
growth for each fixed $0<c<1$. They give no sharp leading constant.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0611/_index|Problem 611]].
  The examples disprove sublinearity. The threshold is determined up to
  factors depending on $c$ for $0<c<1$.
