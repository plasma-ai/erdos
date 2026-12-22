---
name: distance_problems/tripodo_2026_erdos_670_r29
title: Separated distances in the fixed space R^29
desc: |
  John Tripodo disproves the fixed-dimension diameter conjecture with
  $n$-point sets in $\mathbb R^{29}$ of diameter below $(499/500)n^2$
  and pairwise distances at least one apart for arbitrarily large $n$.
license: MIT
created: 2026-12-22T02:47:05Z
updated: 2026-12-22T02:47:05Z
---

# Separated distances in the fixed space R^29

[[distance_problems/_index|..]]

[[distance_problems/tripodo_2026_erdos_670_r29/erdos_670|erdos_670]]: In some fixed dimension the proposed asymptotic lower bound on the
diameter of sets with separated distances fails.

[[distance_problems/tripodo_2026_erdos_670_r29/erdos_670_variants_tripodo|erdos_670_variants_tripodo]]: For arbitrarily large $n$, a set of $n$ points in $\mathbb R^{29}$
has separated distances and diameter strictly below $(499/500)n^2$.

[[distance_problems/tripodo_2026_erdos_670_r29/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 670.

***

**Source.** John Tripodo, *Separated distances in the fixed space R^29*,
[jjtripodo-lgtm/erdos-670-r29](https://github.com/jjtripodo-lgtm/erdos-670-r29)
at `6d629227b1e8d21ab9f09d8a3a667015e78e468a`, dated 10 November 2026.
Palomar registered
[version 1](https://palomar-registry.org/entry?id=PALOMAR-2026-11-11-000002&version=1)
on 11 November 2026. Tripodo reports assistance from ChatGPT/Codex and
Claude on the construction, proof and formalization.

**Held source.** The
[archive](evidence/assets/erdos_670_formalization.tar.gz) contains the
entire registered tree with no omissions. The root `LICENSE` and
`formalization.yaml` give the MIT license. The README credits Formal
Conjectures for the proposition and separation predicate under Apache
2.0. These notices were read on 22 December 2026. The
[replay script](evidence/util/replay.sh) fetches the pinned dependencies
and checks the proofs offline.

**Digest.** The
[[distance_problems/tripodo_2026_erdos_670_r29/erdos_670_variants_tripodo|dimension-29 construction]]
gives Theorem 1.4 of Tripodo's
[Separated distances in fixed dimension](https://hexagonmath.org/2610.00254v2).
The sizes are unbounded, which suffices for the
[[distance_problems/tripodo_2026_erdos_670_r29/erdos_670|negative answer]]
to [[../wiki/problems/distance_problems/E0670/_index|Problem 670]].
The paper's bound for every sufficiently large size in Corollary 1.5
and its family of dimensions in Theorem 1.2 are outside this formalization.

**Read status.** Claims checked in `Challenge.lean` and `Solution.lean`. The
[[distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/replay_receipt|kernel replay]]
and
[[distance_problems/tripodo_2026_erdos_670_r29/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish both registered results.
