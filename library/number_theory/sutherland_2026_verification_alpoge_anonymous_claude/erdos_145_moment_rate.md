---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate
title: SquarefreeGapMomentRate in ExplicitAbcConsequences
desc: |
  The readable edition of the Alpöge–Anonymous–Claude proofs states a rate
  of convergence for the moments of squarefree gaps, uniform in positive
  exponents up to any fixed integer.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Let $s_1<s_2<\cdots$ be the positive squarefree integers and put

$$
M_A(N)=\frac1N\sum_{s_n\le N}(s_{n+1}-s_n)^A
\qquad (N\in\mathbb N,\ N\ge1).
$$

Part 1 of `ExplicitAbcConsequences.Statement` claims that for every
$a\in\mathbb N$ and real $0<A\le a$ there is $L\in\mathbb R$ such that
$M_A(N)\to L$ and for all natural $j,N$ with $N\ge R(a,j)$,

$$
|M_A(N)-L|\le\frac1{j+1}.
$$

Here $R(a,j)$ is the file's `squarefreeGapRate c a j` with
`c = factorialInProof_60 abcStatementTower_4`. It is independent of $A$.
The sum uses `Nat.count Squarefree (N + 1)` terms with indexing from zero.

**Source.** Alpöge–Anonymous–Claude, in Andrew V. Sutherland's
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|readable edition]]
of 16 December 2026. See the copy of the definitions and the statement in
[`SquarefreeGapsBridge.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/SquarefreeGapsBridge.lean#L121-L168)
and the first conjunct at line 239. The edition's `NOTICE` and `LICENSE`
give Apache-2.0.

**Read status.** Claims checked on 2026-12-20 in the standalone statement
as copied in the bridge. The project 05 proof was not read or replayed.

## Proof pointer

Sutherland's
[further theorems](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html)
identifies the source as `explicitAbcConsequences` in project 05,
`P/AbcPolynomialMethod/TowerConstants/AbcStatementTower.lean`. The
development uses its own abc estimates. Sutherland reports eight checks
for `ExplicitAbcConsequences` on 16 December 2026. He selected these
statements for his edition. The original authors did not announce them.

## Bears on

- For [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]],
  [[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145|Sutherland's bridge]]
  treats exponent zero and passes to real cutoffs.
- For [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]],
  [[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_of_moments|the moment argument]]
  bounds a single gap using a positive moment.
