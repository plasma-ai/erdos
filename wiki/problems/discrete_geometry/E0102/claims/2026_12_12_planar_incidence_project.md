---
name: problems/discrete_geometry/E0102/claims/2026_12_12_planar_incidence_project
title: The Planar incidence project's divergence theorem
desc: |
  The Planar incidence project proves $h_c(n)\to\infty$ for every
  fixed $c>0$ in the real affine plane. The proof gives no rate.
authors:
- Planar incidence project
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-12
submitted: null
links:
- url: https://github.com/lefttosolve2/open-math-agents/pull/275919
  kind: formalization
  date: 2026-12-12
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos101-102-588-four-point-lines.pdf
  kind: preprint
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/124784027553f41569eba2469c57f79dae1ee258/Proofs/Erdos102.lean
  kind: formalization
  date: 2026-12-14
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/00f18792b3c6700af903d51ef5d4102b4d655fd7/Proofs/Erdos102.lean
  kind: formalization
  date: 2026-12-15
created: 2026-12-20T02:34:48Z
updated: 2026-12-22T04:15:20Z
---

***

**Claim.** Fix $c>0$ and an integer $K\ge4$. The Planar incidence project
claims that for all sufficiently large $n$, any $n$ points of the real
projective plane with at most $K$ on each line determine fewer than
$cn^2$ lines containing at least four points. Thus in the affine plane
the hypotheses of [[problems/discrete_geometry/E0102/_index|Problem 102]]
eventually force more than $K$ points on a line. The draft asserts this
for every $K$, without a quantitative rate.

**Covers.** Acceptance covers only the qualitative divergence in the
real affine plane. For each $c>0$ and natural number $M$, every
qualifying set of size $n\ge N(c,M)$ has at least $M$ points on one
line. The optimal guarantee is infinite when no such set exists.
This settles the yes-or-no question. The request for an estimate
specifies no target and the rate remains open.

**Manuscript.** The argument after
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/theorem_1_1|Theorem 1.1]]
on p. 1 takes the contrapositive. The statement review explains the
equivalence for finite sets by choosing a projective line at infinity
that misses every point. Neither the projective statement nor this
transfer was a Lean target. The manuscript proof remains unchecked.

**Depends on.** ThVerg's
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_102|Lean theorem]]
`OMA.solution` (line 5657 of `Proofs/Erdos102.lean`) has the
formal-conjectures type `Erdos102.erdos_102`. The proof uses finite
configurations and applies a bound on the number of lines containing
at least four points when at most $M$ points are collinear.

**Dating.** ThVerg opened the proof submission at 20:43:18 UTC on
12 December 2026. The research draft carries that date and the byline
Planar incidence project. Its repository credits OpenAI Codex and
Anthropic's Claude. The shortened proof was merged on 14 December.

**Sources examined.** The search of 20 December 2026 covered the
statements, public reviews and selected proof steps for the claims of
JenW1N, the Planar incidence project and Nempnett Thrubwell. There was
no wider search for the optimal rate. On 14 December ThVerg reported
compilation and a Lean4Lean replay of 72,176 declarations with only
`propext`, `Classical.choice` and `Quot.sound`.

**Acceptance.** Formalized. On 22 December 2026 Plasma AI rebuilt
`Proofs.Erdos102` from the 15 December revision offline on Lean 4.33.1.
The shortened proof file is identical to that of 14 December.
Comparator accepted `OMA.solution` against `Checks.Challenge102` with
Lean and NanoDa. The
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/replay_receipt_2|replay receipt]]
records a separate kernel replay of the full dependency closure from
an empty environment. The type and statement dependencies matched the
challenge. The only axioms were `propext`, `Classical.choice` and
`Quot.sound`.

A fresh GPT-6 reviewer found the
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_2/report|affine statement faithful]]
to eventual domination of every finite threshold. A distinct GPT-6
grader in a fresh context
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/evidence/verify/statement_fidelity_2/grade|passed the review]]
on 22 December 2026, expressly excluding a quantitative estimate.
