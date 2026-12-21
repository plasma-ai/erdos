---
name: distance_problems/conjectures_io_2026_erdos_purdy_degenerate_quadruples/bounty_target
title: "Bounty.target: the Erdős–Purdy upper bound"
desc: |
  The target bounds the count of four-point subsets with a repeated
  distance by $n^{3+\varepsilon}$ for all large $n$, for each positive
  $\varepsilon$.
created: 2026-12-20T02:34:53Z
updated: 2026-12-20T02:34:53Z
---

***

**Source.** The account gus,
[[distance_problems/conjectures_io_2026_erdos_purdy_degenerate_quadruples/_index|Erdos Purdy Degenerate Quadruples]],
Conjectures.io, verified on 12 December 2026 and certified on 17 December. The
[task version](https://github.com/conjectures-io/conjectures-tasks/tree/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/versions/fc-v2-erdospurdydegeneratequadruples-conjecture-bbe55c45f9920f09302dffe9-formalized)
gives `Bounty.target` in `Challenge.lean`, with the type of
`FullOldProblemsCatalog.ErdosPurdyDegenerateQuadruples.conjecture`.
See also the
[statement collection, item 12](https://github.com/conjectures-io/conjectures-tasks/blob/f5dab9b843c460bf946e0ec7b0e6ad2f2f739eb8/staged/historical-open-20261023/statements/Statements.lean#L226-L237).

**Statement.** For each real $\varepsilon>0$ there is an integer $N$
such that every finite $A\subset\mathbb R^2$ with $|A|\ge N$ contains
at most $|A|^{3+\varepsilon}$ four-element subsets $Q$ in which two
distinct unordered pairs have the same length. The pairs can share one
point. Each $Q$ counts once, as in
[[../wiki/problems/distance_problems/E1087/_index|Problem 1087]].

**Proof pointer.** The platform's review describes an upper bound by
$2|A|$ times an isosceles triple count. It reports an argument by
contradiction for the exponent $2+o(1)$ for those triples, using
perpendicular bisectors, estimates for arithmetic overlaps and weighted
matching.

**Read status.** Claims checked on 20 December 2026. The review and task
metadata agree with the quantifiers and counting rule in the statement
collection. The challenge names the target and leaves a proof placeholder.
The original catalog module at the revision named by the platform and the
solver's Lean text were not read. No proof was verified here.
