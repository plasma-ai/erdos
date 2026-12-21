---
name: problems/integer_sequences/E0208/claims/2026_12_16_sutherland
title: Sutherland's two deductions of the subpower gap bound
desc: |
  Andrew V. Sutherland relates two results in the Alpöge–Anonymous–Claude
  Lean proofs to part (i) of Problem 208. One gives squarefree integers
  in short intervals and the other bounds each positive moment of the gaps.
authors:
- Andrew V. Sutherland
status: claimed
claim: proved
scope: partial
settles: [i]
published: 2026-12-16
submitted: null
links:
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/SquarefreeInShortIntervals.lean
  kind: formalization
  date: 2026-12-16
- url: https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/SquarefreeShortIntervalsBridge.lean
  kind: formalization
  date: 2026-12-16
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

**Claim.** Andrew V. Sutherland's edition of the Alpöge–Anonymous–Claude
Lean proofs gives two arguments for the assertion that the squarefree
integers $s_1<s_2<\cdots$ satisfy $s_{n+1}-s_n\ll_\varepsilon s_n^\varepsilon$
for every real $\varepsilon>0$.

**Covers.** The first question of
[[problems/integer_sequences/E0208/_index|Problem 208]], part (i), for
every exponent asked for. Neither argument gives the bound in part (ii).

**Depends on.** Sutherland's
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_part_i|short-interval argument]]
uses the
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_short_intervals|existence theorem]]
at $N=s_n$. His
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_of_moments|second argument]]
bounds a single term of the
[[../library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate|moment of order $1/\varepsilon$]].
Each bridge takes a standalone statement as its premise. The edition
supplies the proofs of both premises separately from project 05 of the
unrefereed development of Levent Alpöge, an anonymous collaborator and
Claude.

**Dating.** The edition and its pages on the further theorems and the
bridges are dated 16 December 2026. Sutherland chose the standalone
statements and wrote the bridges with Claude Code. He dates the original
release of the coded proofs to 12 December. The authors did not announce
these results separately. The archives were not checked for earlier
statements of part (i).

**Standing.** Claimed. Sutherland reports on 16 December 2026 that the
two standalone results passed eight checks each. His logs for the bridges
list only `propext`, `Classical.choice` and `Quot.sound`. These are the
edition's own reports. The statements and reduction steps were read here
without replaying the proofs.
