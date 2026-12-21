---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_367
title: "PowerfulPartsBridge.fc_erdos_367_parts_i_of_alpoge"
desc: |
  A bound with explicit constants in the Alpöge–Anonymous–Claude source
  gives the $n^{2+o(1)}$ estimate for the product of powerful parts in a
  fixed block, by Andrew Sutherland's Lean implication.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Andrew Sutherland, with Claude Code,
[`PowerfulPartsBridge.lean`](https://math.mit.edu/~drew/alpoge-anon-claude/bridges/PowerfulPartsBridge.lean),
lines 58–77, 398–454 and 516–518, in the
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|edition of the Alpöge–Anonymous–Claude proofs]].
The
[bridges page](https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html)
is dated 16 December 2026, 13:10 UTC. The repository's `LICENSE` and
`NOTICE` give Apache-2.0 for the edition, including its bridges. The
file on the MIT site bore no separate notice when read on 2026-12-20.

The hypothesis of `fc_erdos_367_parts_i_of_alpoge` is the conjunction
[`ExplicitAbcConsequences.Statement`](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/main/further/statements/ExplicitAbcConsequences.lean).
Only the second conjunct, `IocCondition`, enters. It states that for
integers $k,n\ge1$ and $j\ge0$,

$$
\prod_{n<m\le n+k} B_2(m)\le C(k,j)n^{2+1/(j+1)}.
$$

Here $B_2$ takes the whole power of each prime of exponent at least two.
The constant is `factorialInProof_71 abcStatementTower_4` in the statement
file, lines 24–60. With $T(q,t)=2^{2^{2^{4(1+50(q+6)^2(t+2))}}}$ it is

$$
C(k,j)=(k+1)^{2k}
\left(3^{k T(k+1,2j+1)(1+(k+1)!)}+1\right)^2.
$$

The conclusion is that for every fixed integer $k\ge1$ there is a real
sequence $e(n)\to0$ with $P(n)=\prod_{n\le m<n+k}B_2(m)\le n^{2+e(n)}$
for all sufficiently large $n$.

## Proof pointer

In project 05 the
[further theorems page](https://math.mit.edu/~drew/alpoge-anon-claude/further/index.html#ExplicitAbcConsequences)
identifies the proof of the conjunction as `explicitAbcConsequences` in
`AbcPolynomialMethod/TowerConstants/AbcStatementTower.lean`. Sutherland's
`prod_Ico_le` takes the displayed bound at $n-1$ for $n\ge2$ and replaces
$n-1$ on the right by $n$. For each $\varepsilon>0$ fix $j$ with
$1/(j+1)<\varepsilon/2$. Eventually $\log C(k,j)/\log n<\varepsilon/2$,
so $\max(0,\log P(n)/\log n-2)$ can serve as $e(n)$.

**Read status.** Claims checked on 2026-12-20 against the second conjunct
and its definitions in the statement file and the bridge's hypothesis,
conclusion and deduction. The underlying proof was not checked here.
Sutherland reports eight checks on the conjunction in the edition of
16 December 2026. The bridge takes it as a hypothesis.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for the conclusion in its first part. The constants depend on $j$, so
  the estimate does not give the quadratic bound in the second part.
