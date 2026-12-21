---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_935
title: "PowerfulPartsBridge.fc_erdos_935_parts_i_of_alpoge"
desc: |
  Sutherland deduces the eventual upper bound in Problem 935 from a
  bound for the product of the individual powerful parts in the
  Alpöge–Anonymous–Claude development.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

## Statement

Andrew Sutherland, with Claude Code,
[PowerfulPartsBridge.lean](https://math.mit.edu/~drew/alpoge-anon-claude/bridges/PowerfulPartsBridge.lean),
lines 58–94, 200–202, 373–407, 459–491 and 520–523, in the
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/_index|edition of 16 December 2026]].
The file agrees with the copy in `further/formal-conjectures/`. The
repository's `LICENSE` gives Apache-2.0.

The theorem takes `ExplicitAbcConsequences.Statement` as a hypothesis.
The second conjunct, `IocCondition`, states for integers $k,m\ge1$ and
$j\ge0$ that

$$
\prod_{m<a\le m+k}Q_2(a)\le C(k,j)m^{2+1/(j+1)},
$$

with the
[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_367|explicit constant used for Problem 367]].
Here $Q_2$ retains all prime powers of exponent at least two. Sutherland
deduces that for every real $\varepsilon>0$ and integer $\ell\ge1$,

$$
Q_2\left(\prod_{i=0}^{\ell}(n+i)\right)<n^{2+\varepsilon}
$$

for all sufficiently large integers $n$.

## Proof pointer

In the same edition,
[ExplicitAbcConsequencesProved.lean](https://github.com/AndrewVSutherland/alpoge-anon-claude/blob/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14/further/bridges/ExplicitAbcConsequencesProved.lean)
obtains the hypothesis in `ExplicitAbcConsequencesProof.theoremProved` from
project 05's `explicitAbcConsequences`. The separate `PowerfulPartsBridge`
file imports only Mathlib. Its `B2_window` bounds the powerful part of the
whole block by a constant depending only on its length times the product
of the individual powerful parts. Apply the displayed hypothesis with
$m=n-1$ and $k=\ell+1$. Taking $1/(j+1)<\varepsilon$ leaves a positive
power of $n$ to absorb both constants.

**Read status.** Claims checked. The second conjunct and its definitions,
the conclusion, the deduction and the application of the source theorem
were read on 2026-12-20. The proof in project 05 was not checked here.

## Bears on

- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]] asks in
  part (i) about the powerful part of the product. Shared prime factors are the
  reason for the comparison in `B2_window`.
