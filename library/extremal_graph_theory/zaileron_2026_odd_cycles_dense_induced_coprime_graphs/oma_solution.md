---
name: extremal_graph_theory/zaileron_2026_odd_cycles_dense_induced_coprime_graphs/oma_solution
title: OMA.solution, odd cycles above the triangle threshold
desc: |
  The submission claims a Lean proof that all odd lengths from 3 through
  $\lfloor n/3\rfloor+1$ occur above the threshold, with no restriction
  to large $n$.
created: 2026-12-20T02:39:18Z
updated: 2026-12-20T02:39:18Z
---

***

**Source.**
[[extremal_graph_theory/zaileron_2026_odd_cycles_dense_induced_coprime_graphs/_index|The zaileron submission]],
[final declaration, lines 8158–8161](https://github.com/lefttosolve2/open-math-agents/blob/eac436cb24f476a70e428362944c681ba11d9eb7/proofs/Erdos883.erdos_883.parts.i.lean#L8158-L8161).
The file imports the Formal Conjectures module for Problem 883 and declares
`OMA.solution : type_of% @Erdos883.erdos_883.parts.i`.

**Statement.** The submission claims that for every natural number $n$
and every finite set $A\subseteq\{1,\ldots,n\}$ with
$|A|>\lfloor n/2\rfloor+\lfloor n/3\rfloor-\lfloor n/6\rfloor$,
the induced coprime graph on $A$ has a simple cycle of every odd length
$L$ with $3\le L\le\lfloor n/3\rfloor+1$.

**Proof pointer.** The file's `ordered_sdr` uses Hall's theorem for
distinct representatives. The closing argument applies `allFromMass`
using `signatureEnvelope` at both $\lfloor n/2\rfloor$ and $n$ for
$n\ge8000$.

**Read status.** Claims checked against the
[displayed Lean statement](https://lefttosolve.com/p/Erdos883.erdos_883.parts.i)
and the final declaration. The imported file was not checked directly.
Selected reductions were read, without checking the estimates or replaying
the development.

**Bears on.** The all-$n$ first question of
[[../wiki/problems/extremal_graph_theory/E0883/_index|Problem 883]].
