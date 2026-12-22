---
name: ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_5_2
title: "Theorem 5.2. Null-blocker compactness"
desc: |
  Approximate intersection bounds allow deletion of at most a−1
  vertices and a partition avoiding each color's forbidden hyperedges.
created: 2026-10-08T15:32:02Z
updated: 2026-12-22T05:43:51Z
---

***

## Statement

**Theorem 5.2** (p. 13; the paper's "Null-blocker compactness"). Fix
integers $q\ge2$, $a\ge1$ and $r_*\ge1$. There is
$\varepsilon_0=\varepsilon_0(q,a,r_*)>0$ with the following property. Let $X$
be a finite set and, for each $i\in[q]$, let $(\Omega_i,\mu_i)$ be a finite
probability space, $A_i(x)\subseteq\Omega_i$ an event for each $x\in X$, and
$\mathcal C_i$ a hypergraph on $X$ with nonempty edges and rank at most
$r_*$; put $\rho_i(x)=\mu_i(A_i(x))$. Suppose $0\le\varepsilon\le\varepsilon_0$
and

- (A1) $\sum_{i=1}^q\rho_i(x)\ge q-1-\varepsilon$ for every $x\in X$;
- (A2) $\min_{i\in[q]}\mu_i\bigl(\bigcap_{x\in S}A_i(x)\bigr)\le\varepsilon$
  for every $a$-element subset $S$ of $X$;
- (A3) $\min_{j\ne i}\mu_j\bigl(\bigcap_{x\in E}A_j(x)\bigr)\le\varepsilon$
  for every $i\in[q]$ and every $E\in\mathcal C_i$.

Then there are a set $Z\subseteq X$ with $|Z|\le a-1$ and a partition
$X\setminus Z=X_1\sqcup\dots\sqcup X_q$ in which $X_i$ is independent in
$\mathcal C_i$ for every $i$.

Here a set is independent in a hypergraph if it contains no edge, and the
rank of a hypergraph is the largest order of an edge (p. 2). Theorem 5.1
(pp. 10--11, "Exact null-blocker rounding") is the exact form for finite or
countable $X$ and arbitrary probability spaces, with (A1)--(A3) at
$\varepsilon=0$ as its conditions (N1)--(N3), measurable events, hypergraph
edges only nonempty and finite with no rank bound, and in addition a choice of the partition placing all but finitely many $x$ in a
class $X_{h(x)}$ with $h(x)$ a coordinate minimizing $\rho_i(x)$.

**Source.** [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/_index|Eric Li, v1]],
Theorem 5.2 on p. 13 and Theorem 5.1 on pp. 10–11.

**Read depth.** Proof verified for Theorems 5.1 and 5.2 in the
[[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/report|combined review]]
and [[../wiki/problems/ramsey_theory/E0550/claims/evidence/verify/whole_claim_3/grade|independent grade]].
These proofs in §5 do not use the embedding of §3.

## Proof sketch

For the exact theorem, draw one point independently in each
probability space. By (N2) at most $a-1$ vertices meet all their
events almost surely. The deficit bound (N1) implies that the
expected number missing at least two is at most the expected number
meeting all. In the countable case the minimizing probabilities
are summable, which controls the tail of this comparison. Choose
a draw with at most $a-1$ multiple misses and with no null blocker
realized. Delete the multiple misses. Assign each single miss to
the missed coordinate and each vertex meeting all events arbitrarily.
By (N3) this avoids all forbidden edges. Only finitely many vertices
need depart from their minimizing coordinates, called their homes.

For the finite theorem, suppose there are counterexamples with
errors tending to zero. At bounded order take a limit with fixed
hypergraphs. At unbounded order, sort by decreasing minimum event
probability and pass to limits of the laws and homes on fixed
prefixes. Summability forces the minimum probability to vanish
at every position tending to infinity.

An edge of color $i$ threatening transfer of the limiting coloring
can have diverging positions only with actual home $i$. In a fixed
blocking coordinate $j\ne i$ each such position misses its event
with probability tending to zero by (A1). Bounded rank makes the
sum of those probabilities tend to zero. By (A3) the remaining
fixed positions have intersection of measure zero in coordinate
$j$. They form a nonempty edge in the limit, called a shadow.
Use the exact coloring up to a cutoff covering all deletions and
departures from home, and actual homes beyond it. A failed transfer
would give a monochromatic shadow.

This restriction on the shadows matters in §9. For $q=2$, $a=1$
and $X=[\nu]$, take the first events full and the second empty.
Let $\{\nu\}$ be the only edge, of color 1. Conditions (A1)–(A3)
hold with zero error. This edge escapes entirely, but its vertex
has home 2 and cannot threaten the transferred coloring in the tail.

## Dependencies

Theorem 5.1 and Lemmas 5.3–5.6, pp. 10–16. The proof on p. 16
calls the four lemmas theorems.

## Bears on

- [[../wiki/problems/ramsey_theory/E0550/_index|Problem 550]].
  In §8, p. 19, the rank bound $r_*=a+b$ suffices to reassign
  exceptional vertices while preserving the absence of a red
  $K_{a,b}$ in each part in the proof of
  [[ramsey_theory/li_2026_resolution_erdos_problem_550_tree_versus/theorem_1_1|Theorem 1.1]].
