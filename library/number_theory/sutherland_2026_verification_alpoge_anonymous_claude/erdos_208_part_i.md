---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_part_i
title: The implication from short intervals to Problem 208 (i)
desc: |
  Sutherland derives a bound by every positive power for the gaps between
  consecutive squarefree integers from the short-interval theorem.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Assume
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_short_intervals|SquarefreeInShortIntervals.Statement]].
For the squarefree positive integers $s_1<s_2<\cdots$, the conclusion is
that for every real $\varepsilon>0$,

$$
s_{n+1}-s_n=O_\varepsilon(s_n^\varepsilon)\qquad(n\to\infty).
$$

**Source.** Andrew V. Sutherland, 16 December 2026,
[`SquarefreeShortIntervalsBridge.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/SquarefreeShortIntervalsBridge.lean#L139-L205),
`SquarefreeShortIntervalsBridge.fc_erdos_208_parts_i_of_alpoge`.
The
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|edition]]'s
`NOTICE` credits the bridges to Sutherland under Apache-2.0.

**Read status.** Claims checked on 2026-12-20 in the definitions and
theorem. The reduction and axiom log were read. Nothing was replayed.

## Proof pointer

`erdos208_of_shortIntervals` sets $a=\lceil1/\varepsilon\rceil$,
$N=s_n$ and $L=\lceil N^{1/(a+1)}\rceil$. For large $n$ the short-interval
hypothesis gives a squarefree integer strictly after $N$ and no further
than $L\le2N^\varepsilon$ away. This also bounds the gap to the next one.

## Bears on

- [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]] (i)
  is the conclusion. The bridge gives no logarithmic bound.
