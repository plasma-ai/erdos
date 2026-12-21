---
name: ramsey_theory/6l5uar_2026_erdos_811/has_rainbow_c7_m11
title: "hasRainbow_C7_m11. Seven-cycles in eleven colors"
desc: |
  The supplement claims that a balanced eleven-coloring of color degree
  at least 77 forces a rainbow seven-cycle.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** The
[[ramsey_theory/6l5uar_2026_erdos_811/_index|12 December supplement]],
Section 1, row on $C_7$ and longer cycles, claims that for $t\ge77$
every balanced eleven-coloring of $K_{11t+1}$ contains a rainbow $C_7$.

**Proof pointer.** In `CkUniform.lean`, `hasRainbow_C7_m11` counts
rainbow paths according to endpoints and color sets. The extension to
graphs with this core is in `Erdos811.lean`,
`hasBalancedRainbowProperty_of_core_C7_m11`.

**Read status.** Claims checked on 2026-12-20 against the 12 December
table and the Lean statements in the 13 December revision, with selected
proof steps. No build or replay here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|#811]]. Covers eleven-edge
  graphs with 2-core $C_7$ by
  [[ramsey_theory/6l5uar_2026_erdos_811/lemma_2_2|greedy extension]].
