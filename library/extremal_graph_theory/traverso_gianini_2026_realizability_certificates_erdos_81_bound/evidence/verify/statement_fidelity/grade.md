---
name: extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/evidence/verify/statement_fidelity/grade
title: "Problem 81 statement fidelity grade"
desc: |
  Grade for Problem 81. The main estimate applies at every order. The exact
  extremal formula holds eventually.
created: 2026-12-22T03:16:34Z
updated: 2026-12-22T03:16:34Z
---

# Problem 81 statement fidelity grade

***

**PASS** for all 21 registered declarations. I accept the **refutation-failed**
verdicts in `report.md` on statement fidelity. Theorem A suffices for a full
affirmative answer to Problem 81. Theorem B also gives the sharp eventual
maximum for unrestricted clique partitions.

## Subject and independence

I examined the complete report and the statements on 2026-12-22 at 02:56 UTC
as an independent mathematical grader (GPT-6). I worked in a fresh, isolated
context, distinct from the author and the independent mathematical reviewer
(GPT-6). I had no part in preparing the subject or the report and had no
prior work relying on them. The reviewer records the same separation from
authorship, a fresh context and no excluded exposure. The stated reading
matches the assignment. I find no independence defect.

My allowed and actual read set was the following four files. I received no
outside mathematical guidance and made no external searches.

- `verification.md`, the supplied copy of `docs/verification.md`.
- `subject.md`, the target list and source excerpts frozen on 2026-12-22 at
  02:51:16 UTC. These cover `wiki/problems/extremal_graph_theory/E0081/_index.md`
  lines 23–25, `wiki/problems/extremal_graph_theory/E0081/claims/2026_09_22_traverso.md`
  lines 56–65 and 146–178, and
  `library/extremal_graph_theory/traverso_gianini_2026_realizability_certificates_erdos_81_bound/corollary_4_2.md`
  lines 17–24 and `theorem_4_1.md` lines 17–20 in the same directory.
- `Challenge.lean`, the supplied `PaperIVChallenge.lean` from registry entry
  `PALOMAR-2026-11-01-000021-v2`, including the definitions and all statements
  in `ErdosPaperIV`.
- `report.md`, the 2026-12-22 02:52–02:56 UTC review, including findings 1–21, the three
  interface checks and the concluding checklist.

## Why the targets answer the question

The reviewer checks both directions of the graph convention. A chordless
simple cycle of length at least four induces exactly the forbidden subgraph.
The edge test uses unordered pairs, so traversing a cycle edge backwards
cannot make it a chord. Relabelling by `Fin n` and deciding adjacency cost
no generality. Each piece contains at least two vertices and all its
non-diagonal pairs are edges. Disjointness and union equality give exactly
one piece per edge. Single edges give a feasible partition even under the
order cap, with the empty family for an edgeless graph.

For `theorem_A` the same natural number $b$ works for every graph and order.
The displayed witness implies the entire Corollary 4.2 chain
$$
\operatorname{cp}(G)\le c_4(G)\le M(n)+b\le n^2/6+n/6+b,
\qquad M(n)=\lfloor n(n+1)/6\rfloor.
$$
For $n\ge1$ the error is at most $(1/6+b)n$. The claim fixes the intended
upper-bound reading of the question. A two-sided estimate for each graph
would already fail for the empty edge set.

A possible failure of `theorem_B` would be optimality only among partitions
of order at most four. The distinction matters even for a complete graph on
five vertices, where one unrestricted piece suffices and one capped piece
cannot suffice. The witness at **each** sufficiently large order is compared
with every partition. In conjunction with the universal upper bound, this
establishes the exact maximum for both minima. The upper bound supplies
the conclusion of Theorem 4.1 unconditionally. It gives no verification of
that note's Inputs 3.1 and 3.2. For `quadratic_constant_isLeast`, the
coefficient is attained with a uniform linear allowance. The report's
density argument excludes a smaller real coefficient even though the set
in the declaration is rational.

## Checks on the other declarations

- **Mixed and fractional packings.** In `theorem_3_1` a single threshold
  for each positive tolerance covers every graph and packing. The one-sided
  gain comparison uses savings of 2 and 5 per triangle and four-clique.
  I checked the possible vacuity of `proposition_6_4`. Projecting away
  irrelevant weights leaves a nonempty bounded rational polytope since
  each item loads an edge. The report's active-constraint argument gives
  a rational maximizer, also for the real problem. Filling the unused
  edge capacities gives exactly $F_4=|E|-w$. The bounds use $s\le n$ and
  subtract $\binom{s+1}2$ when $4s\le n$. In
  `proposition_6_4_integral` the threshold precedes $s$ and the additive
  error is $\varepsilon n^2$ in both ranges.
- **Chordal stability.** In `theorem_6_1` and `corollary_6_1a` the
  near-extremal premise concerns $c_4$ at large orders. The window is
  $0\le\delta\le n^2/(4\cdot10^{16})$. For a clique root the edits are
  precisely the outside edges and missing cross pairs. Their two weighted
  bounds and the $16\delta$ edit bound occur together. The corollary keeps
  one such root for all partitions and slacks, with allowance
  $\tau+48\delta$. Rounding $\delta$ down and using $\tau'=|Q|-M(n)$
  preserves the assertions for real parameters. In `identity_6_7b` each
  missing cross pair reduces the subtracted cross count by one, giving
  the positive sign. The signed baseline works even for the full root,
  where the report correctly qualifies the informal size comment.
- **Extrema and fixed defect.** In `corollary_6_2` and
  `corollary_6_3_equality` both minimum predicates require attainment
  and the two equivalences run both ways. For effective order $m=n$ or
  $m=n+s$, the baseline $B(m,p)=p(m-p)-\binom p2$ has successive
  difference $m-3p-1$. Thus the tie occurs exactly at $m\equiv1\pmod3$,
  with both sizes retained. At defect $s$ the baseline shifts by
  $-\binom{s+1}2$ with $p=|C|+s$. The report checks template membership
  for every induced vertex set and clique root, including the empty root.
  In `theorem_C` the threshold may depend on $s$. The witness again
  minimizes over all partitions at each eligible order. Natural subtraction
  is exact for $n\ge s$, which can be imposed on this eventual claim.
- **Stability and its obstruction.** In `theorem_C_prime` a positive
  window may depend on $s$. With $A_s=2\cdot10^{41}(s+1)^8$, one root
  gives the $A_s\delta$ edit bound, the $(1+4A_s)\delta$ baseline gap
  bound and simultaneous bounds $L=\tau+(1+7A_s)\delta$ and $10L$ on
  noncanonical pieces and their edges. The comparison in `corollary_6_3`
  permits another template of optimal size and adds
  $n\sqrt{(1+4A_s)\delta}$. In `proposition_6_3a` the deficit
  $\Delta=d^2+\binom d2$ is added back exactly. The distances to **every**
  optimal template are at least $nd/4$ and $n\sqrt\Delta/8$. The report's
  choice $n+s=3q$, $q=m^2$, $d=m$ meets $q\ge2s+2$ and $1\le d\le q/2$
  eventually at fixed $s$. It tests the claimed scale inside the stability
  window. `proposition_6_3a_deficit_one` permits arbitrarily large orders
  and distances at deficit one.
- **Sequences and explicit thresholds.** `theorem_6_5_partition_bound`
  controls the positive excess for arbitrary orders tending to infinity
  and defect $o(n)$. `theorem_6_5_stability` additionally requires eventual
  near-extremality. It places the clique root of size $n/3+o(n)$ and the
  common $o(n^2)$ error before all partition and slack choices. Rounding
  a real deficit up costs less than one. In `corollary_6_6` the explicit
  tower at height $c_T(S+1)^{1680}$ gives the upper bound simultaneously
  for $s\le S$. In `corollary_6_6_sMax`, zero is eligible by hypothesis
  and $T(P(S))>S$ ensures the finite search misses no eligible value.
- **Annex.** In `chordal_gap_linear_cliqueFree` the excluded clique has
  order $d+2$. Integral triangle counts form a nonempty finite set and
  the fractional supports make nonedge constraints automatic. The rational
  optimum argument applies again. The bound on every packing therefore
  gives the bound on the packing number, with the exact factor $10+d/2$.

## Limits of the grade

The report gives substantive tests of the possible changes in meaning,
especially restricted optimality, unattained fractional optima and
uniformity in partitions or defect. Its conclusions follow at the stated
scope. The short summaries alone cannot settle details of the preprint
that they omit. I assumed standard meanings for imported mathematical
notions. No proof, build, replay, archive provenance or external source
beyond the excerpts was assessed. This is a statement grade only. It
confers no tier or independent proof acceptance.
