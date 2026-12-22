---
name: problems/discrete_geometry/E0588/claims/2026_12_15_tokengrinder
title: Tokengrinder's extension of the four-point argument
desc: |
  Tokengrinder gives a Lean proof of the subquadratic bound for each
  fixed $k\ge4$ by extending Epoch AI's argument for $k=4$.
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
updated: 2026-12-21T22:39:15Z
---

***

**Claim.** Tokengrinder proves that, for each fixed $k\ge4$, the maximum
number of lines containing exactly $k$ of $n$ planar points, with no
$k+1$ collinear, is $o(n^2)$. Since the cap makes every line through at
least $k$ points contain exactly $k$, this is
[[problems/discrete_geometry/E0588/_index|Problem 588]].

**Submission note.** The Palomar registry gives the following description
by Tokengrinder in entry PALOMAR-2026-12-18-000143, version 1, registered
on 18 December 2026.

> For each fixed integer k ≥ 4, among all sets of n points in the real
> Euclidean plane with no k + 1 collinear, the maximum number of lines
> containing exactly k points is o(n²). The Lean proof adapts the four-point
> argument of Epoch Research for Erdős 101 to a fixed arbitrary bound on
> concurrency. It also proves that the extremal function in the Euclidean
> statement of Formal Conjectures equals the product-plane extremal function
> used in the proof, for all natural numbers k and n.

**Depends on.** The
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/erdos_588|Lean theorem]]
transfers a bound for points in product coordinates to the Euclidean
statement. The README credits OpenAI Codex with adapting
[[../library/discrete_geometry/epoch_ai_2026_lean_open_problems_results/erdos_101|Epoch AI's proof for Problem 101]]
and mentions Gemini in exploratory work. It credits
Thrubwell's paper as motivation and says the proof uses no cubic-curve
theorem from that paper.

**Dating.** The first revision of `tokengr1nder/Erdos588` and Palomar's
check of that revision both date to 15 December 2026. This dates the
claim to the first evidence of outside access. The precise day the
repository became public is unknown. The
[registry record](https://data.palomar-registry.org/entries/PALOMAR-2026-12-18-000143-v1.json)
gives 18 December as the registration day, used here for submission.
It gives no separate submission time.

**Standing.** Accepted by Plasma AI on 2026-12-21. Plasma AI rebuilt
the archived source offline with Lean `v4.35.0-rc2`. Comparator accepted
`Erdos588.erdos_588` against `Challenge.lean`. The
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/replay_receipt|replay receipt]]
records the kernel replay of all 87,779 constants in the proof's
dependency closure into an empty environment. The only axioms were
`propext`, `Classical.choice` and `Quot.sound`. The target type matched
the challenge and all 3,630 constants in the statement passed
comparison.

A fresh GPT-6 reviewer
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity/report|tried to refute the statement match]]
(**refutation-failed**). A distinct GPT-6 grader in a fresh context
[[../library/discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity/grade|passed that review]]
on 2026-12-21. The statement suffices for each fixed $k\ge4$. The
review used the definitions in the challenge. It did not check the
linked definitions file or the identification with Problem 101.
