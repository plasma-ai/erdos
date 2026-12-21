---
name: problems/additive_combinatorics/E0819/claims/2026_12_12_discovery_lab
title: Discovery Lab's cyclic construction for the truncated sumset
desc: |
  Discovery Lab claims $\lim f(N)/N=1/2$ by lifting a colored cyclic set
  to integer intervals. It supplies a Lean proof of the limit.
authors:
- Discovery Lab
status: claimed
claim: answered
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/yukari-C-byte/erdos-problem-819/releases/tag/v1.0.0
  kind: record
  date: 2026-12-12
- url: https://github.com/yukari-C-byte/erdos-problem-819
  kind: formalization
  date: 2026-12-12
- url: https://github.com/yukari-C-byte/erdos-problem-819/blob/df4fa1527bdb4d3989f414476bf090aad1dd6de7/paper/erdos-problem-819.pdf
  kind: preprint
created: 2026-12-20T02:33:13Z
updated: 2026-12-20T02:33:13Z
---

***

**Claim.** Discovery Lab claims $\lim_{N\to\infty}f(N)/N=1/2$ for
[[problems/additive_combinatorics/E0819/_index|Problem 819]] with the exact
cardinality $\lfloor\sqrt N\rfloor$, the inclusive cutoff $N$ and repeated
summands allowed. The limit gives no rate of convergence.

**Depends on.** The manuscript's
[[../library/additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/theorem_1_1|Theorem 1.1]]
uses its
[[../library/additive_combinatorics/discovery_lab_2026_asymptotic_solution_erdos_problem_819/proposition_2_2|colored cyclic construction]].
The argument draws on Discovery Lab's unrefereed work on restricted
additive bases. The Lean proof includes the relevant modules.

**Dating.** Release v1.0.0 already states `E819.limit_f`. The
[submission of Howe and coauthors](https://github.com/TheJustinSunPrize/awards/pull/5759)
places the release at 05:43:40 UTC on 12 December 2026. Version 1.1.1,
dated 13 December in print, describes the proof as independent and credits
[[problems/additive_combinatorics/E0819/claims/2026_12_11_davis|Davis's earlier announcement]].

**Standing.** Claimed. Discovery Lab credits Codex with the proof and Lean
development and ChatGPT with review and research. Its `evidence/endpoint.log`
in v1.1.1 reports only `propext`, `Classical.choice` and `Quot.sound` for
`E819.limit_f`. The development has not been built or replayed here.
