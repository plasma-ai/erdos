---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_short_intervals
title: SquarefreeInShortIntervals in the readable edition
desc: |
  The Alpöge–Anonymous–Claude development claims a squarefree integer in
  every interval $(N,N+L]$ with $N\le L^{a+1}$ and $L\le N$ above an
  explicit threshold for $N$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

For all $a,N,L\in\mathbb N$ satisfying
$N\ge N_0(a)$, $N\le L^{a+1}$ and $L\le N$, the statement asserts the
existence of a squarefree integer $m$ with $N<m\le N+L$. Here $N_0(a)$
is `squarefreeShortIntervalThreshold arithmeticInProof_131 a 1`, the
explicit function defined in the standalone statement.

**Source.** Alpöge–Anonymous–Claude, in Andrew V. Sutherland's
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|readable edition]]
of 16 December 2026,
[`SquarefreeInShortIntervals.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/statements/SquarefreeInShortIntervals.lean),
`SquarefreeInShortIntervalBound` and `Statement`. The edition's `NOTICE`
and `LICENSE` give Apache-2.0.

**Read status.** Claims checked on 2026-12-20 in the standalone statement
and project 05 theorem. The agreement step was read. No proof was verified
or replayed here.

## Proof pointer

Project 05,
`P/DiophantineApplications/PolynomialValueRadicals/ExplicitConstantsFormLamIdentity.lean`,
line 105, states `exists_squarefree_shortInterval` via `unfoldRange_2` and
`arithmeticInProof_318`. In
`further/bridges/SquarefreeInShortIntervalsProved.lean`,
`statement_agree` identifies the copied definitions with the source's,
and `theoremProved` applies that agreement to the source theorem.
Sutherland reports eight checks of this standalone result on 16 December
2026 in `VERIFICATION.md`.

## Bears on

- For [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]],
  [[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_part_i|Sutherland's bridge]]
  applies the result with $N=s_n$ to obtain (i).
