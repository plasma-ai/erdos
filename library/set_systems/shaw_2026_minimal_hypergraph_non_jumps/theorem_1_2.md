---
name: set_systems/shaw_2026_minimal_hypergraph_non_jumps/theorem_1_2
title: "Theorem 1.2: 2 r!/r^r is a non-jump for r-graphs when r >= 4"
desc: |
  Shaw's theorem that twice Erdős's endpoint density, 2r!/r^r, is not a jump
  for r-uniform hypergraphs for any r at least 4.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

**Theorem 1.2** (p. 2; restated and proved as Theorem 4.2, p. 12). For every
$r\ge4$, the density $2\cdot r!/r^r$ is a non-jump for $r$-graphs: for every
$\delta>0$ there are $\varepsilon>0$ and an order $t$ such that arbitrarily
large $r$-graphs of density at least $2\cdot r!/r^r+\varepsilon$ have no
$t$-vertex subgraph of density at least $2\cdot r!/r^r+\delta$.

Density is $|E(G)|/\binom{|V(G)|}r$, and a jump is defined as on the
[[set_systems/shaw_2026_minimal_hypergraph_non_jumps/_index|source card]].

**Source.** B. R. Shaw, *Minimal hypergraph non-jumps*, arXiv:2506.09620v1
(the copy read), Theorem 1.2 on p. 2 and Theorem 4.2 on p. 12; published in
European J. Combin. 137 (2026), 104400.

**Read status.** Claims checked: the statement was read clause by clause in
the arXiv v1 text; the proof was read for structure only.

## Proof pointer

By Peng's lifting theorem (the paper's Theorem 1.1) it suffices to treat
$r=4$, where $2\cdot4!/4^4=3/16$. The paper takes the $4$-pattern on three
vertices with the single edge $1233$, whose Lagrangian is $1/128$, and shows
that its Frankl--Rödl pattern at vertex $3$ has the same Lagrangian, so that
the method of Section 3 applies (p. 12).

## Dependencies

Theorem 3.1 (the pattern form of the Frankl--Rödl method) and Theorem 1.1
(Peng, 2009), both in the paper; at statement level.

## Bears on

- [[../wiki/problems/set_systems/E1075/_index|Problem 1075]]: the smallest
  refereed non-jump for $r\ge4$, at twice the endpoint $r!/r^r$ that the
  problem asks about.
