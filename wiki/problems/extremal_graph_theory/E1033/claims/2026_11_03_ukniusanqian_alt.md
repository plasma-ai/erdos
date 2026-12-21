---
name: problems/extremal_graph_theory/E1033/claims/2026_11_03_ukniusanqian_alt
title: A Lean butterfly counterexample on multiples of 668
desc: |
  The account ukniusanqian-alt claims a Lean disproof of the proposed
  asymptotic lower bound by a butterfly blow-up of order $668t$.
authors: []
status: claimed
claim: disproved
scope: partial
settles: [conjectured_bound]
published: 2026-11-03
submitted: 2026-11-03
links:
- url: https://github.com/ukniusanqian-alt/erdos654-lean/tree/3146ec1b4c120e366c10bbb92dec8de596cd7aa1
  kind: formalization
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-11-03-000006&version=1
  kind: record
  date: 2026-11-03
- url: https://data.palomar-registry.org/entries/PALOMAR-2026-11-03-000006-v1.json
  kind: record
  date: 2026-11-03
created: 2026-12-20T02:39:15Z
updated: 2026-12-20T02:39:15Z
---

***

**Claim.** The account ukniusanqian-alt claims that for every integer
$t\ge1$ there is a graph of order $n=668t$ with $111561t^2>n^2/4$ edges
and every triangle degree sum at most $978t$. Since
$978/668<2(\sqrt3-1)$, these graphs refute the proposed lower bound of
[[problems/extremal_graph_theory/E1033/_index|Problem 1033]].

**Submission note.** The Palomar registry lists ukniusanqian-alt as the
author of entry PALOMAR-2026-11-03-000006, version 1, registered on
3 November 2026. Its abstract reads:

> Lean 4 / Mathlib proof that the Bollobás–Erdős question of Erdős Problem
> 1033 has a negative answer. For every t ≥ 1 an explicit blow-up of the
> butterfly graph (two triangles sharing a vertex) on n = 668t vertices has
> 111561t² > n²/4 edges, and every triangle has degree sum exactly 978t,
> while 978/668 < 2(√3 - 1). Hence it is false that every graph on n vertices
> with more than n²/4 edges has a triangle with degree sum at least
> (2(√3 - 1) - o(1))n.

**Covers.** The negative answer to `conjectured_bound` only. This family
leaves the asymptotic constant undetermined. Its ratio $978/668$ is
larger than the $183/125$ of
[[problems/extremal_graph_theory/E1033/claims/2026_10_19_plasma_ai|Plasma AI's rational realization]].

**Depends on.**
[[../library/distance_problems/ukniusanqian_alt_2026_erdos654_lean/erdos_1033|The Lean counterexample]],
read at claims checked. The submission identifies the construction as an
adaptation of
[[problems/extremal_graph_theory/E1033/claims/2026_07_27_wouter_cvb|Wouter CvB's Lemma 1]]
following the
[[problems/extremal_graph_theory/E1033/claims/2026_06_27_cipollini|original butterfly post]].

**Dating.** The registration at 02:13 UTC on 3 November 2026 is the first
public record found for this formalization. The source commit is dated
31 October, but its date does not establish when it was public.

**Standing.** Claimed. Palomar records verification on 2 November 2026
with nanoda and con-ron. No build or replay was made here.
