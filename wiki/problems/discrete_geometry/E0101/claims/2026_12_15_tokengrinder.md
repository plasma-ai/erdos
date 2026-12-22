---
name: problems/discrete_geometry/E0101/claims/2026_12_15_tokengrinder
title: Tokengrinder's four-point case of the general line count
desc: |
  Tokengrinder proves the bound on four-point lines as the case k = 4
  of a theorem for every fixed k at least four.
authors: []
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-15
submitted: 2026-12-18
links:
- url: https://github.com/tokengr1nder/Erdos588/blob/aebd8ab627eee5789942ed4939baf9f8d441126b/Submission/E101/Official.lean
  kind: formalization
  date: 2026-12-15
- url: https://github.com/tokengr1nder/Erdos588
  kind: formalization
- url: https://data.palomar-registry.org/evidence/PALOMAR-2026-12-18-000143-v1/d6c949a4b9ce6d3a0f70666685467c5605fcaa501e62e6ea0465f05a088ef9ac/mechanical-report.json
  kind: record
  date: 2026-12-15
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000143&version=1
  kind: record
  date: 2026-12-18
created: 2026-12-20T02:34:48Z
updated: 2026-12-22T00:40:59Z
---

***

**Claim.** Tokengrinder proves that, for each fixed $k\ge4$, among
$n$ points in the real plane with no $k+1$ collinear the maximum number
of lines containing exactly $k$ points is $o(n^2)$. The case $k=4$
answers [[problems/discrete_geometry/E0101/_index|Problem 101]].

**Submission note.** The Palomar registry gives this abstract by
Tokengrinder in entry PALOMAR-2026-12-18-000143, version 1, registered
on 18 December 2026.

> For each fixed integer k ≥ 4, among all sets of n points in the real
> Euclidean plane with no k + 1 collinear, the maximum number of lines
> containing exactly k points is o(n²). The Lean proof adapts the four-point
> argument of Epoch Research for Erdős 101 to a fixed arbitrary bound on
> concurrency. It also proves that the extremal function in the Euclidean
> statement of Formal Conjectures equals the product-plane extremal function
> used in the proof, for all natural numbers k and n.

**Depends on.** The
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/erdos_588|Lean theorem for Problem 588]]
uses code adapted from
[[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_101|Epoch AI's four-point argument]].
The README credits OpenAI Codex agents with the adaptation and Gemini
with exploratory work. Thrubwell's cubic theorem is cited as motivation.

**Dating.** The first revision of `tokengr1nder/Erdos588` and Palomar's
check of that revision date to 15 December 2026. This is the first
documented outside access. The exact public push time is unknown. The
submission date follows the registration on 18 December.

**Acceptance.** Plasma AI accepted the four-point case on 22 December
2026. The
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/replay_receipt|replay for Problem 588]]
checked `Erdos588.erdos_588` with Lean `v4.35.0-rc2` against the registered
challenge. The kernel replayed all 87,779 constants from an empty
environment. Its only axioms were `propext`, `Classical.choice` and
`Quot.sound`.

A fresh GPT-6 reviewer checked the
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity_2/report|specialization to four]].
A distinct GPT-6 grader in a fresh context
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity_2/grade|passed that review]].
No five collinear is exactly the restriction for $k=4$. The maximum
bounds every admissible configuration, so its little-$o$ estimate gives
the required uniform bound. The other submissions remain separate.
