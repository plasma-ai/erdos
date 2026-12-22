---
name: arithmetic_functions/guillabert_2026_erdos_problem_367/erdos_367_parts_i
title: "Erdos367.erdos_367.parts.i"
desc: |
  Guillabert proves in Lean that the product of powerful parts of
  $k$ consecutive integers starting at $n$ is at most $n^{2+o(1)}$ for
  every fixed positive $k$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-22T03:14:38Z
---

***

## Statement

For each integer $k\ge1$ there is a real sequence $e(n)\to0$ such that
for all sufficiently large integers $n$,

$$
\prod_{n\le m<n+k} B_2(m)\le n^{2+e(n)}.
$$

Here $B_2(m)$ multiplies the prime powers exactly dividing $m$ with
exponent at least two. See `Challenge.lean` and `Solution.lean` in
[version 2](https://github.com/max-otc/crx-erdos-367/tree/aac0884771179a23cea6d36ba14e283c34ec3229)
of
[[arithmetic_functions/guillabert_2026_erdos_problem_367/_index|Guillabert's development]].
The challenge leaves the proof blank. The solution takes no hypothesis.

## Proof pointer

`Derivations.lean`, lines 430–538 and 617–675, uses the radical lower
bound on the product $Q=n(n+1)\cdots(n+k)$, including the extra endpoint
$n+k$. The product in the statement divides $B_2(Q)$. For each
$\varepsilon>0$, `erdos_935_parts_i_of_abc` gives
[[diophantine_problems/guillabert_2026_crx_erdos_935/erdos_935_parts_i|Guillabert's bound for Problem 935(i)]],
$B_2(Q)<n^{2+\varepsilon}$ eventually. The lemma `exists_exponent` converts the
family of estimates to a single $e$. The solution applies
`AbcCond.Erdos367.erdos_367_parts_i_of_abc` to
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|OpenAI's lt_constant_mul]].

**Read status.** Proof verified for `Erdos367.erdos_367.parts.i`. The
[[arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/replay_receipt|kernel replay]]
and
[[arithmetic_functions/guillabert_2026_erdos_problem_367/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026 establish the first bound. The review identifies the
half-open interval, the full prime powers retained by `B 2` and the
vanishing exponent for each fixed $k$. It gives no separate verdict on
the abc statement or the results for Problem 935.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for this bound first. The result allows $n^{e(n)}$ to be unbounded.
