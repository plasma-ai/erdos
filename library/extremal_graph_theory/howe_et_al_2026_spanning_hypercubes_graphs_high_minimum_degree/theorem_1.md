---
name: extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_1
title: Theorem 1, a spanning cube in every dimension
desc: |
  The authors claim the spanning cube for every dimension with a fixed
  missing fraction of $1/(2\cdot10^{250})$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/_index|Howe et al.]],
Theorem 1, p. 1.

**Statement.** Put $c=1/(2\cdot10^{250})$. The authors claim that for
each integer $r\ge0$, every simple graph of order $2^r$ and minimum degree
strictly above $(1-c)2^r$ has a spanning subgraph isomorphic to $Q_r$.

**Proof pointer.** Section 2, p. 2. For $r>10^{130}$, partition the host into
two equal sets. Across this partition each vertex misses at most a fraction
$2c$ of the opposite part. Deleting one bit identifies each parity class
with the words of length $r-1$. Cube edges then correspond to pairs at
distance at most one across the classes, exactly the pairs in
[[extremal_graph_theory/howe_et_al_2026_spanning_hypercubes_graphs_high_minimum_degree/theorem_2|Theorem 2]].
For smaller dimensions the authors minimize the number of missed cube
edges over bijections and use a swap to rule out any missed edge.

**Read status.** Claims checked on pp. 1–2 and in
[Erdos1035.lean](https://github.com/Ghuffy1/erdos-1035/blob/a02763479f438d594f013702d746c251490cf29b/Erdos1035.lean#L6021-L6025).
The existential theorem uses the stated witness via `uniform_cube`.
No proof check or Lean replay was made here.

**Bears on.** This is the affirmative answer claimed for
[[../wiki/problems/extremal_graph_theory/E1035/_index|Problem 1035]].
