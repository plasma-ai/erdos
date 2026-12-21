---
name: problems/diophantine_problems/E0935/claims/2026_12_16_alpoge_claude_sutherland
title: Sutherland's deduction from the Alpöge–Anonymous–Claude bound
desc: |
  Andrew Sutherland claims the eventual upper bound in Problem 935 by
  applying a bound on products of powerful parts from the work of Levent
  Alpöge, an anonymous collaborator and Claude.
authors:
- Levent Alpöge
- Claude
- Andrew Sutherland
status: claimed
claim: proved
scope: partial
settles:
- upper_bound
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

**Claim.** For each fixed integer $\ell\ge1$ and real $\varepsilon>0$,
Andrew Sutherland claims a Lean derivation of
$Q_2(n(n+1)\cdots(n+\ell))<n^{2+\varepsilon}$ for all sufficiently large
$n$ from a theorem in the development of Levent Alpöge, an anonymous
collaborator and Claude. Sutherland selected that theorem for his edition
and wrote the deduction with Claude Code. The original authors did not
announce the result on Problem 935.

**Covers.** Part (i) of
[[problems/diophantine_problems/E0935/_index|Problem 935]]. The deduction
states neither the infinite limsup nor the zero limit.

**Depends on.** Sutherland's
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_935|deduction of part (i)]]
assumes `ExplicitAbcConsequences.Statement` and uses its second conjunct,
a bound on the product of the individual powerful parts. The claim includes
the separate Lean theorem `ExplicitAbcConsequencesProof.theoremProved`
supplying the hypothesis from project 05.

**Dating.** The pages for the deduction and the further theorems bear
update times of 13:10 and 15:38 UTC on 16 December 2026. The repository
commit is dated the same day. These are the earliest dates found for the
deduction. The exact posting time is unknown.

**Standing.** Claimed. On 16 December Sutherland reports eight checks
passed for `ExplicitAbcConsequences` and only the three standard axioms
for the deduction. The statements and proof steps were read on 2026-12-20.
The source proof was not verified and no check was replayed here.
