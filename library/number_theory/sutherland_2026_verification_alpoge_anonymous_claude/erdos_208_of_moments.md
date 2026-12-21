---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_of_moments
title: The implication from positive moments to Problem 208 (i)
desc: |
  Sutherland's second argument bounds a single squarefree gap using
  convergence of the moment of order $1/\varepsilon$.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Assume `ExplicitAbcConsequences.Statement`. From its
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate|first conjunct]]
alone the bridge concludes that, for the squarefree positive integers
$s_1<s_2<\cdots$ and every real $\varepsilon>0$,

$$
s_{n+1}-s_n=O_\varepsilon(s_n^\varepsilon)\qquad(n\to\infty).
$$

**Source.** Andrew V. Sutherland, 16 December 2026,
[`SquarefreeGapsBridge.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/SquarefreeGapsBridge.lean#L280-L315),
`erdos208_of_rate` and `SquarefreeGapsBridge.fc_erdos_208_parts_i_of_alpoge`
at line 415. The
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|edition]]'s
`NOTICE` credits the bridges to Sutherland under Apache-2.0.

**Read status.** Claims checked on 2026-12-20 in the definitions and
theorem. The single-term bound and axiom log were read. Nothing was replayed.

## Proof pointer

Set $A=1/\varepsilon$ and take $a=\lceil A\rceil$. The moment of order
$A$ is eventually bounded by $|L|+1$ for its asserted limit $L$. At the
cutoff $N=s_n$ the gap starting at $s_n$ contributes one nonnegative
summand. Thus $(s_{n+1}-s_n)^A\le N(|L|+1)$ for large $n$.

## Bears on

- [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]] (i)
  also follows in the edition by
  [[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_part_i|the short-interval argument]].
