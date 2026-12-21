---
name: ramsey_theory/6l5uar_2026_erdos_811/c6_m8_plus
title: Six-cycles in at least eight colors
desc: |
  The supplement claims a rainbow hexagon at color degree 6722 or more
  for eight colors and at 42 or more for nine colors.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In the
[[ramsey_theory/6l5uar_2026_erdos_811/_index|7 December supplement]],
Section 1, the row on $C_6$ claims a rainbow $C_6$ in every balanced
$m$-coloring of $K_{mt+1}$ for $m=8$ and $t\ge6722$, or $m=9$ and
$t\ge42$. For $m\ge10$ the paper's
[[ramsey_theory/6l5uar_2026_erdos_811/proposition_2_6|Proposition 2.6]]
already states this for $t\ge3$.

**Proof pointer.** For eight colors `verify_c6_m8_exact.py` describes
dual inequalities for intersecting families of triples and a separate
calculation for the Fano plane. For nine colors the table points to
`phase7_c6_m8_m9_breakthrough.py`. The later Lean development includes
`hasBalancedRainbowProperty_of_core_C6_ge9` in `Erdos811.lean`.

**Read status.** Claims checked on 2026-12-20 against the table, with
the description of the eight-color verifier and the Lean declaration
read. No certificates were checked or builds made here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. With
  [[ramsey_theory/6l5uar_2026_erdos_811/lemma_2_2|Lemma 2.2]] this treats
  six-cycle cores with at least eight edges in the full graph.
