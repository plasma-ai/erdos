---
name: problems/discrete_geometry/E0104/claims/2026_12_12_erdos_104_research_project
title: The Erdős 104 research project's unit-circle bound
desc: |
  The Erdős 104 research project claims a subquadratic bound on distinct
  unit circles through at least three points and gives a separate Lean
  proof of the same statement.
authors:
- Erdős 104 research project
status: claimed
claim: proved
scope: full
published: 2026-12-12
submitted: null
links:
- url: https://github.com/lefttosolve2/open-math-agents/pull/269990
  kind: formalization
  date: 2026-12-12
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/Proofs/Erdos104.lean
  kind: formalization
  date: 2026-12-13
- url: https://github.com/ThVerg/erdos-98-101-102-104-588-655-lean/blob/1b01ca07fdb61abe11e07cf935e28b5179f5e9cf/papers/erdos104-unit-circles.pdf
  kind: preprint
  date: 2026-12-13
- url: https://github.com/lefttosolve2/open-math-agents/issues/298258
  kind: discussion
  date: 2026-12-15
created: 2026-12-20T02:34:48Z
updated: 2026-12-20T02:34:48Z
---

***

**Claim.** The Erdős 104 research project claims that the largest possible
number of distinct unit circles through three or more points of an
$n$-point set in the real plane is $o(n^2)$. This answers
[[problems/discrete_geometry/E0104/_index|Problem 104]] in full.

**Depends on.** The
[[../library/discrete_geometry/thverg_2026_erdos_101_102_104_588_655_lean/erdos_104|draft's Theorem 1.1 and Lean submission]]
give two forms of the argument. The draft studies limiting arrangements
of lines in the plane of centers. The README describes the Lean proof
as using finite windows. Its conclusion `OMA.solution` targets the
Formal Conjectures statement directly.

**Dating.** ThVerg's submission 269990 dates to 12 December 2026 at
12:59:06 UTC, according to the
[priority discussion](https://github.com/lefttosolve2/open-math-agents/issues/298258).
The draft is dated 12 December and gives the project byline. It appears
in the companion repository's 13 December revision. The submission names
Codex with GPT-6.3 Astra, and the repository also credits Claude.

**Standing.** Claimed. ThVerg reports that the statement check passed and
that Lean listed only `propext`, `Classical.choice` and `Quot.sound`.
Left to Solve merged a shortened file on 14 December. The proof has not
been independently checked here.
