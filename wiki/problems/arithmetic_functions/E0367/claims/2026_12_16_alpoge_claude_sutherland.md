---
name: problems/arithmetic_functions/E0367/claims/2026_12_16_alpoge_claude_sutherland
title: "The first bound from the Alpöge–Anonymous–Claude development"
desc: |
  Andrew Sutherland derives the first bound in Lean from an explicit
  estimate he identifies in the work of Levent Alpöge, an anonymous
  collaborator and Claude.
authors:
- Levent Alpöge
- Claude
- Andrew Sutherland
status: claimed
claim: proved
scope: partial
settles: [weak_bound]
published: 2026-12-16
submitted: null
links:
- url: https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html
  kind: record
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/bridges/PowerfulPartsBridge.lean
  kind: formalization
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#ExplicitAbcConsequences
  kind: record
  date: 2026-12-16
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude
  kind: formalization
  date: 2026-12-16
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T02:40:53Z
---

***

**Claim.** The Lean development of Levent Alpöge, an anonymous collaborator
and Claude, as presented by Andrew Sutherland, states that for all integers
$k,n\ge1$ and $j\ge0$,

$$
\prod_{n<m\le n+k}B_2(m)\le C(k,j)n^{2+1/(j+1)}
$$

with explicit $C(k,j)$. Sutherland's Lean deduction, written with Claude
Code, gives for each $k\ge1$ a real sequence $e(n)\to0$ such that
$\prod_{n\le m<n+k}B_2(m)\le n^{2+e(n)}$ eventually. Sutherland chose the
statement to extract. The authors did not announce it separately.

**Covers.** The first question (`weak_bound`) of
[[problems/arithmetic_functions/E0367/_index|Problem 367]]. The estimate
allows the ratio to $n^2$ to grow without bound.

**Depends on.** The
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_367|deduction from IocCondition]]
takes `ExplicitAbcConsequences.Statement` as a hypothesis and uses its
second conjunct. The claim here includes the source's theorem
`explicitAbcConsequences` supplying that hypothesis.

**Dating.** Sutherland's pages on the deduction and the additional
theorems are dated 16 December 2026 at 13:10 and 15:38 UTC respectively.
The [overview](https://math.mit.edu/~drew/alpoge-anon-claude/) gives
12 December for receipt of the source files. The estimate was outside
the 41 statements announced on 7 December.

**Standing.** Claimed. Sutherland reports on 16 December 2026 that all
eight checks of `ExplicitAbcConsequences` passed and that the separate
deduction uses only Lean's three standard axioms. The statements and
deduction were read on 2026-12-20. No check was replayed here.
