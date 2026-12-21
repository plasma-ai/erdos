---
name: extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/disproof
title: "JSP79.disproof: no uniform square-root lower bound"
desc: |
  The authors' Lean theorem denies that every graph with more than the
  four-cycle extremal number of edges has at least $c\sqrt n$ four-cycles
  for some fixed $c>0$ and all sufficiently large orders.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_four_cycles_one_edge_above_extremal_threshold/_index|Howe, Huffman, Kohlmeyer and Kruer]],
`JSP79.lean`, `JSP79.disproof`, with `squareRootSupersaturation` in
`OriginalStatement.lean`, 14 November 2026.

**Statement.** For each real $c>0$ and each natural number $N$, there is
an $n\ge N$ and a simple graph on $n$ vertices with more than
$\mathrm{ex}(n;C_4)$ edges but fewer than $c\sqrt n$ subgraphs isomorphic
to $C_4$. The statement counts subgraphs, allowing chords.

**Proof pointer.** `formalizations_agree` identifies the proposed bound
with `Bounty.Erdos60Private.ClaimedBound`. Its negation is
`not_claimedBound` in `Erdos60Proof.lean`, lines 15956–16007. It chooses
$q=2^{2(k+1)}$ large enough for the assumed bound to contradict an upper
bound of three on the extremal excess. The authors credit Robert Huynh
for the polarity and finite-field definitions and results they adapt.

**Read status.** Claims checked on 20 December 2026. The definitions and
final reductions were read without checking the intermediate arguments
or replaying the proof.

## Bears on

- The theorem negates the full assertion of
  [[../wiki/problems/extremal_graph_theory/E0060/_index|Problem 60]].
