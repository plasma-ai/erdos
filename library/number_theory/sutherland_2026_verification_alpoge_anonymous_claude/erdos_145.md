---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145
title: The implication from the moment rate to Problem 145
desc: |
  Sutherland's Lean bridge derives the full moment limit, including order
  zero and real cutoffs, from the positive-order rate of convergence.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

`SquarefreeGapsBridge.fc_erdos_145_of_alpoge` assumes
`ExplicitAbcConsequences.Statement` and uses only its
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate|first conjunct]].
It concludes that for the positive squarefree integers $s_1<s_2<\cdots$
and each real $\alpha\ge0$ there is $\beta\in\mathbb R$ with

$$
\frac1x\sum_{s_n\le x}(s_{n+1}-s_n)^\alpha\longrightarrow\beta
\qquad (x\to\infty,\ x\in\mathbb R).
$$

**Source.** Andrew V. Sutherland, 16 December 2026,
[`SquarefreeGapsBridge.lean`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/formal-conjectures/SquarefreeGapsBridge.lean#L338-L422)
in the
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|readable edition]].
The edition's `NOTICE` credits the bridges to Sutherland under Apache-2.0.

**Read status.** Claims checked on 2026-12-20 in the definitions and
implication. The relevant proof steps and axiom log were read. No proof
was checked or replayed here.

## Proof pointer

`erdos145_of_rate` takes $a=\lceil\alpha\rceil$ for $\alpha>0$.
At $\alpha=0$, `tendsto_moment_zero` uses the same threshold for every
$0<A\le1$. The difference between moments at two sufficiently large
integer cutoffs is bounded by $2/(j+1)$. Continuity of each finite sum
in $A$ gives that Cauchy bound at zero. Finally `fc145_of_tendsto`
multiplies the moment at $\lfloor x\rfloor$ by $\lfloor x\rfloor/x$.

## Bears on

- [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] is
  exactly the conclusion. The proof of the premise belongs to the
  separate Alpöge–Anonymous–Claude development.
