---
name: ramsey_theory/6l5uar_2026_erdos_811/ck_uniform
title: Cycle cores with at least 2k minus 6 colors
desc: |
  The supplement claims rainbow cycles of length $k\ge7$ in sufficiently
  large balanced colorings with at least $2k-6$ colors.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In the
[[ramsey_theory/6l5uar_2026_erdos_811/_index|13 December supplement]],
Section 1, the row on cycle lengths $k\ge7$ claims that for each
$m\ge2k-6$ and sufficiently large $t$, every balanced $m$-coloring of
$K_{mt+1}$ has a rainbow $C_k$. Additional pairs $(k,m)$ include
$(8,9)$, $(9,11)$, $(16,25)$ and $(30,45)$, with respective sufficient
degrees $1103$, $623$, $155039$ and $266308$.

**Proof pointer.** The table points to spectral estimates, semidefinite
certificates and an induction for large $k$. The Lean declarations in
`Erdos811.lean` with prefix `hasBalancedRainbowProperty_of_core_Ck` cover
subranges, including $m\ge2k-3$ for $k\ge7$, $m\ge2k-4$ for $k\ge11$
and $m\ge2k-5$ for $k\ge25$.

**Read status.** Claims checked against the table and the indicated Lean
declarations on 2026-12-20. Neither the proofs nor the certificates were
verified here.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. With
  [[ramsey_theory/6l5uar_2026_erdos_811/lemma_2_2|Lemma 2.2]] the cycle
  claim applies to $m$-edge graphs with 2-core $C_k$.
