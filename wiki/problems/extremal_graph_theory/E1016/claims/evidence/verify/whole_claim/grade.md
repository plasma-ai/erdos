---
name: problems/extremal_graph_theory/E1016/claims/evidence/verify/whole_claim/grade
title: "Problem 1016 — grade of the written proof review"
desc: |
  The grader gave the review a PASS for both bounds, the forest estimate
  and the consequences for Problem 1016.
created: 2026-12-22T03:58:27Z
updated: 2026-12-22T03:58:27Z
---

# Problem 1016 — grade of the written proof review

***

**PASS.** I accept the **refutation-failed** verdict in the adjacent
`report.md` for KNT, Theorem 1.1, including Theorem 1.2, both bounds
for every integer $n\ge3$ and the consequences for Problem 1016.
No repair or additional assumption is required.

## Subject and independence

Independent mathematical grader (GPT-6), 2026-12-22 UTC. I had a fresh
context separate from the author and the independent mathematical
reviewer (GPT-6). I had no role in the proof, extraction or report.
I read only the supplied frozen subject, verification contract, TeX
extract, four source images and final report. No earlier review,
advocacy or other excluded material entered my examination. The
reviewer's account of the refutation assignment and isolation agrees
with the supplied material. I found no evidence of exposure or a
change of subject.

The freeze at 03:45:55 UTC on 2026-12-22 covers Statement and Formulation
in `wiki/problems/extremal_graph_theory/E1016/_index.md` and The claim
in `wiki/problems/extremal_graph_theory/E1016/claims/2026_09_24_knt.md`.
I checked these extracts against the theorem and the report against
the supplied portions of KNT, [*The minimum number of edges in a pancyclic
graph*](https://github.com/JWKNT/erdos1016/blob/e4e9a4380e1de717835d40ffddd45a146eb1ee43/paper/erdos1016.tex)
(September 2026), definitions, Theorems 1.1 and 1.2, §1.3 and §§2–5.
I used the packet's identification of the editions and line ranges.

## Contract and premises

The report identifies its subject and conventions, restates the universal
bounds and forest estimate, gives verdicts on all ten Erdős checklist items
and preserves three rederivations, a specific attempted refutation and a
separate check of the extremal argument. The finite probability space,
exact inequalities and uniform estimates support the claimed coverage.
There are no computational legs, rerun claims, statistical samples,
native L-claim dependencies, pending premises or batch order. No ledger
standing is needed.

I checked the comparison against Kotani–Sunada (2000), pp. 7–8, Theorem
1.1, and Coste–Zhu, arXiv:1907.05603v3, pp. 1 and 3, (1.1)–(1.2).
Both are **claims checked** only. The former assumes connectedness and
minimum degree two, which need not survive deletion. The latter gives
the stated determinant relation on the needed domain $t^2\ne1$ for
the directed-edge convention used here. Neither identity is needed.
Bass (1992) is **unread** beyond the citation and attribution. The
report correctly distinguishes these comparisons from the direct
proof. No earlier pancyclic construction or bound is assumed.

## Mathematical checks

- **Cuts and reduction.** Internal parity completion on each contracted
  connected region gives equal projection fibers. With $a$ direct edges
  and $b$ common residual components, subtracting the single deletion
  rank changes from the joint change leaves $a+b-1$, even for an empty
  remainder. In the forest with terminal leaves at the cut incidences,
  paths from a partner into different residual components cannot share
  their first edge. Three links force a surviving branch vertex. Thus
  at most $d$ members of a disjoint family are exceptional. Conditional
  on zero cuts the inner even words factor, giving the second moment
  bound with $K=d+1$ and mean at least $k2^{-d-1}$. Splitting trees
  have unique parity completions. Adding all their edges to an expanded
  forest preserves acyclicity, and the selected edges off the marks are
  a subset. Suppression at a marked neighbor only removes a dead end
  off the marks. Loops and digons count in the short packing. The large
  packing contradicts the assumed excess, and otherwise the surviving
  cubic incidences give $v=(2+o(1))r$ and deficit $O(\sqrt r\log r)$.

- **Spectrum and walks.** The constant-vector quadratic is
  $v(t-1)(t-2+d_J/v)$ and $M(2)$ is positive semidefinite. The resulting
  singular point exceeds one. If $tu_j-u_i$ vanished in both directions,
  each nonisolated coordinate would vanish, and the factor $t^2-1$
  excludes support on isolates. In reverse, summing an eigenvector over
  outgoing edges gives $(t^2-1)f(i,j)=tu_j-u_i$ and then $M(t)u=0$.
  The scalar quadratic bounds nonreal squared moduli by two. Even powers
  and algebraic multiplicities suffice for the trace estimate. On the
  stated interval $Ld_J/v=o(1)$, and the even harmonic sum contributes
  $(1/8+o(1))\ln y$. A nonsimple cyclic word splits at a shortest return
  into a simple cycle and a positive closed walk with no internal reversal.
  The latter still contains a cycle. Uniqueness of its last $s$ steps
  given their ends bounds its normalized count by $(3/2)2^{-s}$.
  Root and orientation counting gives relative loss $O(L^2 2^{-s})$
  even for powers of shorter words.

- **Pair correlations.** Cubicity forces the exact cycle component on
  inclusion of its edges. Conditional internal probabilities cancel in
  the pair ratio. I checked the report's strongest attack by allowing
  separate links through every packed cycle. Deleting the two tested
  cycles leaves every packed cycle intact. Components meeting the marks
  cost at most $c$, large cuts cost at most $2L/t_0$, and small cyclic
  components cost $O(t_0 2^{t_0}/\epsilon)$ by the same forest event.
  A remaining tree has $d_i-2$ vertices and avoids the packing. Two
  selected routes in one block pair have distinct ends and disjoint
  interiors, so they would violate girth in $J$. This gives $c+o(x)$
  as a uniform upper bound on links. The maximal exceptional packing
  meets all exceptional partners on at most $L^2$ vertices. The row
  factor $O(L^3)2^{x/100-x/20+o(x)}$ vanishes. The second moment gives
  excess at most $(2+o(1))/\ln y<20/z$, as required.

- **Lower bound.** Identifying one vertex per component preserves
  simplicity and rank. In the large interval case the first missing
  length is available at each preceding rank $s<2R$ and its new edge
  strictly raises rank. Summing the two length bounds over distinct ranks
  gives $m+1\le2^R+5R+\Phi(R)(2^{2R}-2^R)$ even with skipped ranks.
  Overshoot helps since $t\ge2R$. The outside projection has kernel
  dimension $t$. A mixed cycle leaves a forest and at most $m+1$
  lengths per word. Counting pure cycles separately gives the displayed
  recurrence, with both witness bounds satisfied. Scaling by $2^j$
  gives summable additive errors and multiplier increments. The tower
  comparison with $U_0\ge\max(R_0^2,512^2)$ and monotonicity cover
  intervening ranks. Increasing the absolute constant covers small
  ranks. With $r=h+1$, $n/(n-2)\le3$ and $b(n)\le b(r)+2$ give the
  stated bound in excess edges.

- **Upper bound and consequences.** I checked orders three through six
  directly. For larger orders the chosen arc leaves at least two edges
  outside. The two binary intervals can miss only $2^k+k+1$ between
  them, at $n=2^{k+1}+k+1$, and a chord spanning one fewer edge supplies
  it. Each prefix step lowers the binary tower index by exactly one,
  including the stop at two. Thus at most $k+b(k)+1$ chords suffice.
  The complete graph ensures the minimum exists. The same minimum
  satisfies both inequalities. The tower thresholds give divergence of
  $b(n)$, sublogarithmic growth and a bounded difference under both
  alternative stopping conventions as derived in the report. The explicit
  upper constant uses binary iteration stopping at one.

This acceptance covers the written proof in the identified extracts.
It confers no native tier or formal verification and makes no judgment
about historical priority, material outside the extracts or the proofs
of the comparison sources.
