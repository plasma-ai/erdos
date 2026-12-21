---
name: distance_problems/ukniusanqian_alt_2026_erdos654_lean
title: Lean formalizations of the Aletheia and butterfly counterexamples
desc: |
  Formalizations of the Aletheia point construction for Erdős Problem 654
  and a butterfly graph construction against the proposed triangle-degree
  bound in Problem 1033.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

# Lean formalizations of the Aletheia and butterfly counterexamples

[[distance_problems/_index|..]]

[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_1033|erdos_1033]]: The development claims a family on $668t$ vertices with more than a
quarter of the squared order in edges and every triangle degree sum
at most $978t$, refuting the proposed asymptotic lower bound.

[[distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_654|erdos_654]]: A formalization of the signed powers construction claims that for every
$m\ge10$ there are $4m$ points with no four concyclic and fewer than $3m$
distinct distances from each point.

***

ukniusanqian-alt (GitHub handle), *erdos654-lean*, 2026,
[revision registered for both problems](https://github.com/ukniusanqian-alt/erdos654-lean/tree/3146ec1b4c120e366c10bbb92dec8de596cd7aa1).

For #654 the repository formalizes the example from Feng et al.,
[*Semi-Autonomous Mathematics Discovery with Gemini*](https://arxiv.org/abs/2601.22401),
§3.1, Theorem 3. It uses signed powers of two and three on perpendicular
axes. For every $m\ge10$ it claims a set of $4m$ points with no four
concyclic in which each point determines fewer than $3m$ distances to the
other points.
The README attributes the formalization to Claude Fable 5.1 under the
repository owner's direction. For #1033 the repository formalizes a
butterfly blow-up with circulant bipartite graphs. The README credits the
Rickyc/ChatGPT construction and W. CvB's optimization. It claims graphs
on $n=668t$ vertices for each integer $t\ge1$, with more than $n^2/4$
edges and degree sum $978t$ on every triangle. This would refute the
proposed coefficient $2(\sqrt3-1)$ without determining the best one.

Palomar published version 1 of both registrations on 2026-11-03
([#654](https://palomar-registry.org/entry?id=PALOMAR-2026-11-03-000009&version=1),
[#1033](https://palomar-registry.org/entry?id=PALOMAR-2026-11-03-000006&version=1)).

**License.** Apache-2.0 in the repository's `LICENSE`, read on 20 December
2026. No file of this source is held.

**Read status.** Claims checked against `Challenge.lean` and
`Challenge1033.lean`. The construction and proof outlines were read in
the README. The Lean proofs were not verified here.

**Bears on.** [[../wiki/problems/distance_problems/E0654/_index|#654]]
and [[../wiki/problems/extremal_graph_theory/E1033/_index|#1033]].
