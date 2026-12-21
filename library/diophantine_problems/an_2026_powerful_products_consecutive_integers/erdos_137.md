---
name: diophantine_problems/an_2026_powerful_products_consecutive_integers/erdos_137
title: An's Lean theorem on powerful blocks
desc: |
  The Lean statement excludes a powerful product on every interval
  $(n,n+k]$ of natural numbers with $k\ge3$, including $n=0$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/an_2026_powerful_products_consecutive_integers/_index|An's development]],
`Lean/src/UpFinalSolution.lean`, `Erdos137.erdos_137` rules out natural
numbers $k\ge3$ and $n$ for which every prime divisor of
$\prod_{n<x\le n+k}x$ has its square dividing that product. This is the
definition in `Lean/src/Erdos137/Basic.lean`. Taking $a=n+1$ gives the
positive-start witness formulation of the companion's Theorem 1 and
`Erdos137.erdos_137_prime`.

**Proof pointer.** The entry file combines the finite certificates through
`grid_of_assembly` and `negative_of_gridBridge`. The companion's Sections
2 and 3 explain the triple argument through length $12$ and the comparison
for longer blocks. At length $13$ the latter uses a grid of square and cube
parameters.

**Read status.** Claims checked. The entry statements and definitions were
read on 2026-12-20 against the companion's TeX source. The imported modules
were not audited and the proof was not replayed here.
