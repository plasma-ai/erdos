---
name: set_systems/baber_talbot_2011_hypergraphs_do_jump/theorem_1_1
title: "Theorem 1.1: every density in [0.2299, 0.2316) is a jump for 3-graphs"
desc: |
  Baber and Talbot's theorem, proved with flag algebras, that every density in
  the interval [0.2299, 0.2316) is a jump for 3-uniform hypergraphs.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

## Statement

**Theorem 1.1** (p. 2). If $\alpha\in[0.2299,0.2316)$, then $\alpha$ is a jump
for $r=3$: some $c>0$ makes every $3$-graph on $n\ge n_0(\alpha,\epsilon,t)$
vertices with at least $(\alpha+\epsilon)\binom n3$ edges contain a
$t$-vertex subgraph with at least $(\alpha+c)\binom t3$ edges, for every
$\epsilon>0$ and every $t\ge1$.

**Source.** R. Baber and J. Talbot, *Hypergraphs do jump*, arXiv:1004.3733v2
(the copy read), Theorem 1.1 on p. 2; published in Combin. Probab. Comput. 20
(2011), 161--171. The card is
[[set_systems/baber_talbot_2011_hypergraphs_do_jump/_index|Baber and Talbot 2011]].

**Read status.** Claims checked: the statement was read clause by clause in
the arXiv v2 text, with the deduction from Lemma 1.3 and the Frankl--Rödl
criterion (p. 3); the flag-algebra proof of Lemma 1.3 was not checked.

## Proof pointer

The five $3$-graphs $F_1,\dots,F_5$ of pp. 2--3 each have Lagrangian at least
$0.2316$ (in the paper's normalization with the factor $r!$); Lemma 1.3 bounds
the Turán density of the family by $0.2299$ by a flag-algebra computation
(Section 2), and the Frankl--Rödl criterion (Theorem 1.2) turns the pair of
bounds into the interval of jumps.

## Dependencies

Frankl and Rödl, *Hypergraphs do not jump*, Combinatorica 4 (1984), the
criterion stated as Theorem 1.2; Razborov's flag algebras. External, at
statement level.

## Bears on

- [[../wiki/problems/set_systems/E1075/_index|Problem 1075]]: jumps just
  above $2/9=3!/3^3$, the density the problem asks about for $r=3$; the
  theorem does not reach $2/9$ itself.
