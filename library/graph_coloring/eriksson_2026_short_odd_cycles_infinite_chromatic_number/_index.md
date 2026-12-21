---
name: graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number
title: Short odd cycles and infinite chromatic number
desc: |
  Eriksson claims a graph on relations that is uncountably chromatic
  although each of its triangle-free subgraphs is countably colorable.
license: MIT
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

# Short odd cycles and infinite chromatic number

[[graph_coloring/_index|..]]

[[graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/obstruction|obstruction]]: Eriksson states that some graph of chromatic number above $\aleph_0$
has no triangle-free subgraph of chromatic number above $\aleph_0$.

***

**Source.** Lluis Eriksson,
[Short odd cycles and infinite chromatic number](https://github.com/lluiseriksson/jsp-000608-lean/tree/69bf8413208a37bd0c9a890da0258aec2c144476),
`JSP000608.lean`, revision submitted in
[Justin Sun Prize pull request 5813](https://github.com/TheJustinSunPrize/awards/pull/5813)
on 14 December 2026. The file header, `LICENSE` and `NOTICE` give MIT
for the proof and exposition. The two definitions and final theorem
statement from formal-conjectures are under Apache-2.0. The problem
description from the prize catalog is under CC BY 4.0 (read 20 December
2026). No file of this source is held.

**Digest.** Eriksson uses Zorn's lemma on partial functions and credits
Land for the idea of coloring by a predecessor. The
[[graph_coloring/eriksson_2026_short_odd_cycles_infinite_chromatic_number/obstruction|resulting graph]]
would refute [[../wiki/problems/graph_coloring/E0740/_index|Problem 740]] at
$r=3$.

**Read status.** Claims checked. The Lean file was read on 20 December
2026. The proof was not independently verified or built.
