---
name: distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_1033
title: Erdős 1033, the butterfly counterexample in Lean
desc: |
  The development claims a family on $668t$ vertices with more than a
  quarter of the squared order in edges and every triangle degree sum
  at most $978t$, refuting the proposed asymptotic lower bound.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** The account ukniusanqian-alt's
[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/_index|Lean development]],
[Solution1033.lean](https://github.com/ukniusanqian-alt/erdos654-lean/blob/3146ec1b4c120e366c10bbb92dec8de596cd7aa1/Solution1033.lean),
`Erdos1033.erdos_1033`, at the revision of
[Palomar entry PALOMAR-2026-11-03-000006, version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-11-03-000006&version=1).
The entry, registered 3 November 2026 and read 20 December, lists
Apache-2.0 as both declared and detected.

**Statement.** It is false that for every real $\varepsilon>0$, for every
sufficiently large $n$, every simple graph on $n$ vertices with
$4e(G)>n^2$ has a triangle whose vertices have degrees in $G$ summing to
at least $(2(\sqrt3-1)-\varepsilon)n$.

**Proof pointer.**
[JspLean/Erdos1033.lean](https://github.com/ukniusanqian-alt/erdos654-lean/blob/3146ec1b4c120e366c10bbb92dec8de596cd7aa1/JspLean/Erdos1033.lean)
uses a blow-up of two triangles sharing a vertex. For integers $t\ge1$
the five parts have sizes $288t,170t,48t,81t,81t$. Two pairs use cyclic
rules for adjacency. The file gives $111561t^2$ edges and bounds the degree
sum of every triangle by $978t$. At order $668t$ this leaves a fixed gap
since $978/668<2(\sqrt3-1)$.

**Read status.** Claims checked. The challenge and solution statements,
the construction parameters and the last argument in the proof file were
read. No build or replay was made here.

**Bears on.** The proposed lower bound in
[[../wiki/problems/extremal_graph_theory/E1033/_index|Problem 1033]].
The registry credits the construction to the forum discussion and
[[../wiki/problems/extremal_graph_theory/E1033/claims/2026_07_27_wouter_cvb|Wouter CvB's Lemma 1]].
