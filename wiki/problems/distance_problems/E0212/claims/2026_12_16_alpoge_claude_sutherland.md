---
name: problems/distance_problems/E0212/claims/2026_12_16_alpoge_claude_sutherland
title: Sutherland's deduction from the line or circle bound
desc: |
  Andrew V. Sutherland's edition of the Alpöge–Anonymous–Claude Lean
  development states a line or circle bound for rational-distance sets
  and derives the negative answer to the Erdős–Ulam problem.
authors:
- Levent Alpöge
- Claude
- Andrew V. Sutherland
status: claimed
claim: disproved
scope: full
published: 2026-12-16
submitted: null
links:
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/RationalDistanceSetsLineOrCircle.lean
  kind: formalization
  date: 2026-12-16
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/ErdosUlamBridge.lean
  kind: formalization
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html
  kind: record
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html
  kind: record
  date: 2026-12-16
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T02:40:53Z
---

***

**Claim.** Andrew V. Sutherland's edition of the Lean proofs of Levent
Alpöge, an anonymous collaborator and Claude claims the negative answer
to [[problems/distance_problems/E0212/_index|Problem 212]]. No dense
subset of the Euclidean plane has all distances rational. Sutherland
selected the underlying result and wrote its standalone statement and
the implication for Erdős–Ulam.

**Depends on.** Project 03's
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212_line_or_circle|line or circle theorem]]
puts any planar rational-distance set larger than
$\operatorname{ack}(12,5)$ on one line with at most four exceptions
or one circle with at most three.
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212|Sutherland's implication]]
takes this as a hypothesis and negates the Formal Conjectures Wikipedia
statement of Erdős–Ulam. The edition supplies the hypothesis separately
from the source theorem, leaving no additional assumption.

**Dating.** The edition of 16 December 2026 is the earliest public
statement located. Its README distinguishes the further theorems from
the 41 announced on 7 December. Sutherland reports receiving coded
archives on 12 December. That date does not establish a public posting
of this result.

**Standing.** Claimed. On 16 December Sutherland reported passing
comparison and kernel checks for the standalone theorem. The log for
the separate implication lists only `propext`, `Classical.choice` and
`Quot.sound`. The statements were checked here. No proof was verified
or replayed here.
