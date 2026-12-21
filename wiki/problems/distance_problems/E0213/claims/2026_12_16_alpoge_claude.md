---
name: problems/distance_problems/E0213/claims/2026_12_16_alpoge_claude
title: The Alpöge–Anonymous–Claude bound for sets in general position
desc: |
  The Lean theorem in Andrew V. Sutherland's edition bounds the size of a
  planar rational-distance set in general position by Ackermann's function
  at (12, 5), which would rule out arbitrarily large integral examples.
authors:
- Levent Alpöge
- Claude
status: claimed
claim: disproved
scope: full
published: 2026-12-16
submitted: null
links:
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/RationalDistanceSetsGeneralPosition.lean
  kind: formalization
  date: 2026-12-16
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/projects/03-effective-mordell-skolem-ridout/src/P/DiophantineApplications/CurveAndDistanceBounds/UniformBounds.lean
  kind: formalization
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html
  kind: record
  date: 2026-12-16
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T02:40:53Z
---

***

**Claim.** The Lean development of Levent Alpöge, an anonymous
collaborator and Claude, as presented by Andrew V. Sutherland, states
that a set in the Euclidean plane with rational pairwise distances,
no three points collinear and no four concyclic has size at most
$\operatorname{ack}(12,5)$, using Mathlib's Ackermann function.
Integral distances are rational. Thus the bound would answer
[[problems/distance_problems/E0213/_index|Problem 213]] no for all
$n>\operatorname{ack}(12,5)$.

**Depends on.** Project 03's
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_213|rationalDistance_generalPosition]]
states the bound with no further hypothesis. Sutherland selected the
theorem and wrote its standalone statement. The step to integer distances
is the specialization above. The cited declaration concerns rational
distances and does not name Problem 213.

**Dating.** Sutherland's edition of 16 December 2026 is the earliest
public statement located. The authors did not include this theorem
among their 41 announced statements. The receipt of coded archives on
12 December does not establish a public posting of this result.

**Standing.** Claimed. Sutherland's report of 16 December records
passing comparison and kernel checks for the standalone statement.
The statement was checked here. No proof was verified or replayed here.
