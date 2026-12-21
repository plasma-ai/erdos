---
name: ramsey_theory/6l5uar_2026_erdos_811/lemma_2_2
title: "Lemma 2.2. Greedy forest extension"
desc: |
  A rainbow subgraph extends through leaves and isolated edges once the
  color degree is at least one less than the final vertex count.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Statement.** In [[ramsey_theory/6l5uar_2026_erdos_811/_index|version 1.0.0]],
Lemma 2.2 (p. 7) takes $G$ with $v$ vertices and $m$ edges obtained from
$C$ by adding leaves or disjoint edges successively. If $t\ge v-1$ and
a balanced $m$-coloring of $K_{mt+1}$ has a rainbow $C$, the paper claims
it has a rainbow $G$.

**Proof pointer.** At each step choose an unused color and a new neighbor
in that color, first choosing a fresh starting vertex for a disjoint edge.

**Read status.** Claims checked on 2026-12-20 against Lemma 2.2 and its
induction. No independent proof check.

## Bears on

- [[../wiki/problems/ramsey_theory/E0811/_index|Problem 811]]. Transfers results
  on a core in $m$ colors to graphs with that core and $m$ edges.
