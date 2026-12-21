---
name: extremal_graph_theory/hong_2026_erdos_611_lean
title: "Erdős Problem 611 in Lean (JSP-000496)"
desc: |
  The Lean development maintained by Hong Haomiao claims to formalize
  Davis's linear lower bounds for clique transversals and the order of the
  clique threshold.
license: Apache-2.0
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Erdős Problem 611 in Lean (JSP-000496)

[[extremal_graph_theory/_index|..]]

[[extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets|erdos_611_all_targets]]: The bundled Lean theorem claims the negation of the sublinear bound,
counterexamples at every fixed density strictly between zero and one and
a linear threshold for every fixed saving fraction in that range.

***

**Source.** [erdos-611-lean](https://github.com/dumbjack/erdos-611-lean),
[main version read](https://github.com/dumbjack/erdos-611-lean/tree/dcdcd9f919c369fbb105a85b023fa39a9199f9d3),
18 December 2026, Lean 4.34.1. The README credits 洪浩淼 (Hong Haomiao,
account `dumbjack`) with maintaining the project and helping design the
automation. It attributes the new reasoning and Lean proofs to AI agents
and disclaims personal authorship for the maintainer.

**License.** Apache-2.0 in `LICENSE`, read 2026-12-20. No file of this
source is held.

**Result.**
[[extremal_graph_theory/hong_2026_erdos_611_lean/erdos_611_all_targets|JSP496.erdos_611_all_targets]]
combines linear counterexamples with the threshold estimate. The proof
follows Cinna Davis's arguments. The
[prize submission](https://github.com/TheJustinSunPrize/awards/pull/5843)
of 16 December describes the incorporated graph probability code from
`openai/math`. The
[Palomar registration](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000234&version=1)
of 19 December concerns a separate revision.

**Read status.** Claims checked. Read the target definitions, clique
conventions, final declarations and axiom log on 2026-12-20. No build or
replay here.

**Bears on.**

- [[../wiki/problems/extremal_graph_theory/E0611/_index|Problem 611]].
  Both questions
  are represented, with the second estimated up to constant factors.
