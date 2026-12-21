---
name: problems/integer_sequences/E0145/claims/2026_12_16_alpoge_claude
title: The Alpöge–Anonymous–Claude moment estimate in Sutherland's edition
desc: |
  A rate for positive moments in the Alpöge–Anonymous–Claude Lean
  development gives the full limit in Andrew V. Sutherland's bridge,
  including the zero exponent and real cutoffs.
authors:
- Levent Alpöge
- Claude
status: claimed
claim: proved
scope: full
published: 2026-12-16
submitted: null
links:
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/SquarefreeGapsBridge.lean
  kind: formalization
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html
  kind: record
  date: 2026-12-16
- url: https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html
  kind: record
  date: 2026-12-16
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** The readable edition of the Lean proofs of Levent Alpöge, an
anonymous collaborator and Claude claims a rate of convergence for
$N^{-1}\sum_{s_n\le N}(s_{n+1}-s_n)^\alpha$ over squarefree $s_n$, for
integer $N\to\infty$ and real $\alpha>0$. Andrew V. Sutherland's bridge
supplies convergence at $\alpha=0$ and for real cutoffs, completing
[[problems/integer_sequences/E0145/_index|Problem 145]].

**Depends on.** The
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate|first part of ExplicitAbcConsequences]]
in project 05 gives a rate uniform for $0<\alpha\le1$.
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145|Sutherland's bridge]]
passes a Cauchy bound to zero by continuity and uses
$\lfloor x\rfloor/x\to1$ to change the cutoff. The bridge takes the
standalone statement as a hypothesis. The edition supplies its proof
separately from the unrefereed development.

**Dating.** Sutherland dates the further theorems and bridges to
16 December 2026. He selected and named this result for the edition.
The original authors did not announce it separately. The edition dates
the release of the coded proofs to 12 December. The archives were not
checked for an earlier statement of this result.

**Standing.** Claimed. On 16 December Sutherland reported eight checks
of `ExplicitAbcConsequences` and listed only the three standard axioms
for the implication. He credits Claude Code with assistance. The statements
and the steps completing the argument were read here. No proof was
verified or replayed.
