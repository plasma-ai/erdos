---
name: extremal_graph_theory/leung_2026_formal_conjectures_proofs/evidence/verify/statement_fidelity/erdos_569/report
title: "Problem 569 · Statement fidelity"
desc: |
  Review for Problem 569. The statement gives the best constant for finite
  simple graphs.
created: 2026-12-22T00:48:30Z
updated: 2026-12-22T00:48:30Z
---

# Problem 569 · Statement fidelity

***

## Subject and independence

I reviewed the full statement of `Erdos569.erdos_569` as an independent
mathematical reviewer (GPT-6). I took no part in constructing it and had
no prior work on it in this fresh, isolated context. The subject was frozen
on 2026-12-22 at 00:32 UTC and examined on 2026-12-22 UTC. The inputs are
`subject.md` (problem, comparison claim and result statement) and
`Challenge.lean` (lines 50–74, registry PALOMAR-2026-12-08-000002-v1).
The convention is finite simple graphs and ordinary two-colour Ramsey
numbers, allowing non-induced copies.

I read only the assigned frozen subjects, challenges and common
`verification.md` for Problems 569, 620 and 643. I left them unchanged.
No author deliberations, outside searches, other verdicts or excluded
messages entered the review. The independent arguments are below. Scope
ends at the statement, excluding proof validity, builds and replay.

## Restatement

For every natural $k\ge1$, set $L=2k+1$. Let $S_k$ consist of the positive
real numbers $c$ such that for every natural $m$, every finite vertex type
$W$ and every simple graph $H$ on $W$ with decidable adjacency, all degrees
positive and exactly $m$ unordered edges, one has
$R(C_L,H)\le cm$. Line 58 fixes `erdos_569.answer` at $L$.
Lines 67–74 assert $\inf S_k=L$ in the reals.

Here $R(G,H)$ is the natural infimum of the host orders $n$ such that every
simple graph $C$ on $n$ labels satisfies one of two conditions. Either $C$
contains $G$ or the complement of $C$ contains $H$. A copy preserves
edges and is injective on vertices.

## Weakest steps

1. **Graphs and colours.** In `Challenge.lean` 50–52, choosing the first
   graph assigns precisely the red pairs and complementation assigns the
   others blue. The two containment tests allow extra edges. The length
   in line 73 is at least three, so cyclic adjacency gives the ordinary
   cycle, including a triangle for $k=1$. Positive degree excludes exactly
   the isolated vertices. Every finite graph can be relabelled on a finite
   initial segment with decidable adjacency. This preserves copies, degrees
   and the cardinality of the unordered edge set, so neither the universe
   of $W$ nor the decidability instance loses a graph.
2. **Natural infimum.** A minimum exists independently of the proposed
   linear bound. For positive clique sizes $a,b$ take $N(1,b)=N(a,1)=1$
   and $N(a,b)=N(a-1,b)+N(a,b-1)$ otherwise. From one vertex there are
   at least $N(a-1,b)$ red neighbours or $N(a,b-1)$ blue neighbours.
   Induction on $a+b$ gives a red $a$-clique or blue $b$-clique by adjoining
   that vertex to a smaller clique in its colour when needed. Use $a=L$
   and $b=|W|$. The cliques contain the required graphs. For $m=0$ positive
   degrees force $W$ empty, and the empty graph embeds even at order zero.
   Thus $R=0$ there and the extra zero-edge test imposes $0\le0$.
3. **Best constant.** For $H=K_2$ an all-red graph below order $L$ avoids
   both alternatives. At order $L$ a blue edge suffices and otherwise the
   red clique contains the cycle. Hence $R/m=L/1=L$, forcing every
   admissible constant to be positive and at least $L$. Conversely, if $L$
   works, this witness makes it the infimum. The reverse implication from
   the displayed infimum to an actual admissible $L$ needs the next check.

## Strongest attack

I tried making the real infimum an unattained endpoint, so that only
$c>L$ would work. In line 69 the empty real infimum would be zero, ruled
out by the asserted value $L>0$. For any eligible $H$ with $m>0$, the
exact ratio $R(C_L,H)/m$ is a lower bound of the entire nonempty $S_k$.
It is therefore at most $\inf S_k=L$. Multiplying back and including the
zero-edge case proves that $L$ itself works under the target equality.
This defeats the attack without assuming sharpness. Induced containment
would also break the one-edge test for $L\ge5$ on all-red cliques of
arbitrarily large order, but `IsContained` permits chords.

## Checklist

- **Quantifiers and scope.** Match. All $k\ge1$ and every eligible $H$
  occur, including disconnected graphs. No size threshold is present.
- **Circularity.** Clear. Existence of each Ramsey number uses decreasing
  clique parameters. The endpoint argument checks an implication only.
- **Model and convention changes.** Match. Relabelling, complements and
  copies give precisely the two-colour condition. No induced test enters.
- **Finite and statistical overreach.** Absent. The one-edge witness works
  symbolically for all $k$. No sampling or averaging is used.
- **Uniformity.** Match. One $c$ per $k$ must work for all $m,W,H$.
- **Extremal conclusions.** Match. Both infima have the required minima
  under the equality, and the exact worst ratio is attained by $K_2$.
- **Consequences and composition.** The problem gets $c_k=2k+1$, including
  $c_1=3$. The comparison claim gives this upper bound by taking $\ell=L$
  and using $1\le m$. Its $(\ell-1)m+1$ is smaller than $\ell m$ by
  $m-1$ for $m>1$. The target supplies neither that refinement nor a
  statement for even cycles.
- **Computation.** Inapplicable. All comparisons are exact hand arguments.
  There is no numerical enclosure, iteration cap or executable test.
- **Reproduction.** Inapplicable. No rerun, cached gate or computational
  coverage claim supports this conclusion.
- **Source and verdict fidelity.** Match to `subject.md` lines 10–16
  and 52–56. Lines 20–38 are compared separately above. No quotation of
  another review or assertion of external verification is used.

## Premises

No local claim or sibling result is required, so there is no ledger
standing or acceptance order to apply. I use the usual Mathlib meanings
of finite simple graphs, copies, cycles, cardinality and infima, including
the real empty-set convention. Imported implementations were outside the
read set. The comparison theorem is read only as stated in `subject.md`.
Its source and proof are unread and its truth is unnecessary here.

## Verdict and grading

**refutation-failed** for statement fidelity. The target gives the full
best constant asked for under the stated graph conventions. This finding
does not certify a proof. Grading is left to a distinct grader.
