---
name: discrete_geometry/tokengrinder_2026_erdos_588/evidence/verify/statement_fidelity_2/grade
title: "Problem 101 — statement fidelity grade"
desc: |
  Grade for Problem 101. The theorem for every fixed k at least four covers
  Problem 101 by specialization at four.
created: 2026-12-22T00:38:55Z
updated: 2026-12-22T00:38:55Z
---

# Problem 101 — statement fidelity grade

***

**PASS.** I accept the **refutation-failed** verdict in `report.md`.
The full claim for fixed $k\ge4$ matches `Erdos588.erdos_588`. Its case
$k=4$ gives the full Statement of Problem 101.

## Independence and contract

I am the independent grader (GPT-6), examining the report on 2026-12-22
UTC in a fresh context, separate from the authors and reviewer. I checked
`report.md` against `verification.md`, the extracts identified in
`subject.md` and `Challenge.lean` (registry
`PALOMAR-2026-12-18-000143-v1`), frozen on 2026-12-22 at 00:32 UTC.
My reading was confined to these four files for each assigned problem.

The reviewer (GPT-6) records a fresh context, no role in authorship,
the unchanged inputs and no excluded exposure. The separate assignment
on Problem 566 supplies no premise or verdict here. I find no breach.
The report restates all quantifiers, addresses all ten Erdős checklist
items, rederives three points of possible failure and tests the supremum
directly. It names the assumed Mathlib conventions and needs no local or
external theorem. The reasons for excluding computation and reproduction
are sound. The comparison is deductive.

## Mathematical check

For fixed $n$, take $n$ distinct points on a circle. A line intersects
it at most twice, so there is an admissible configuration even when
$n<k$. The empty choice covers $n=0$. For any admissible set, the
unordered pairs give at most $\binom n2$ distinct spans. Each qualifying
span accounts for $\binom k2$ pairs and no two such spans can share a
pair. Thus both cardinalities count finite sets, and the possible line
counts form a nonempty bounded subset of the naturals. Its supremum
really is attained.

A line meeting the set at least $k$ times is spanned by two of those
points. A further point beyond $k$ would give a forbidden subset. At
$k=4$ this counts each four-point line once and excludes every set
with five collinear points. For any fixed $k$, a bound on the maximum
by $\varepsilon n^2$ is equivalent to that bound on every configuration
of size $n$. Eventual validity for each $\varepsilon>0$ gives precisely
the stated little-$o$ condition, with the threshold allowed to depend
on $k$.

This grade concerns the supplied statements only. It certifies no proof,
build, replay or claim tier.
