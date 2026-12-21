---
name: number_theory/liu_2026_number_theory_notes/erdos_873
title: Corollary 2 of JSP-000724 on consecutive least common multiples
desc: |
  Liu claims that one block length for each positive exponent gives
  the strict bound for every sequence at every positive threshold.
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:30:32Z
---

***

**Source.** Peilin Liu, *Reciprocal moments of least common multiples of
consecutive terms*,
[version 1](https://github.com/peilinliu66-dev/number-theory-notes/blob/1dde1bf6063fa2469b7d0dcd6ddba22127ff6957/JSP-000724.md),
Corollary 2, dated 13 December 2026, posted 12 December UTC. See the
[[number_theory/liu_2026_number_theory_notes/_index|collection]].
The note has no license notice. The header of
[`JSP724.lean`](https://github.com/peilinliu66-dev/jsp-000737-lean/blob/103c3009c4563e483cc3c9ae883917f01f048851/JSP724.lean)
names Apache 2.0.

**Statement.** For every $\varepsilon>0$ there is a positive integer $k$
such that, for every strictly increasing sequence $A$ of positive integers
and every real $X>0$, fewer than $X^\varepsilon$ consecutive blocks of
$k$ terms have least common multiple strictly below $X$. This is uniform
in $A$, stronger than allowing $k$ to depend on $A$ in
[[../wiki/problems/integer_sequences/E0873/_index|Problem 873]].

**Proof pointer.** Take $s=\varepsilon$ in
[[number_theory/liu_2026_number_theory_notes/erdos_873_theorem_1|Theorem 1]]
and choose $k$ to make the moment less than one. Each counted block
contributes more than $X^{-s}$. The Lean proof, `Erdos873.uniform`
(lines 106–171), instead sums increments of $\log\min(a_i,X)$ using
the same short-interval divisor estimate. The theorem `Erdos873.erdos_873`
(lines 173–177) then takes the sequence first.

**Read status.** Claims checked against the note, Lean definition of
`F`, both formal statements and the closing deductions on 2026-12-20.
No build or replay.
