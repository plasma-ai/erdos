---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1
title: Theorem 1.1
desc: |
  The account vinnor proves a bound of order $(\log n)^3\log\log(n+16)$
  for the number of distinct divisors of $n!$ needed to represent any
  integer from $1$ to $n!$, uniformly for $n\ge2$.
created: 2026-12-20T02:37:44Z
updated: 2026-12-22T04:33:25Z
---

***

**Source.**
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/_index|vinnor]],
release 1.0.0, `paper/erdos18.tex`, Section 1, Theorem 1.1
(`thm:main`). The Lean theorem is `Erdos18.erdos18_alpha3_loglog1`
in `erdos18_lean/Erdos18/PrimeFieldMain.lean`, lines 894–898.

**Statement.** There is an absolute $C>0$ such that for every
integer $n\ge2$ and every integer $1\le t\le n!$ there is a finite
set $S$ of positive divisors of $n!$ with

$$
\sum_{d\in S}d=t,\qquad |S|\le C(\log n)^3\log\log(n+16).
$$

The logarithms are natural. The Lean statement asks for a real
constant. At $n=2$, $t=1$ forces $S=\{1\}$ and hence $C>0$.

**Proof pointer.** Sections 2–4 estimate entropy gain under dilation in
prime fields and combine the residues by the Chinese remainder theorem.
For large $n$ and $t<n!$, `mixed_radix_stage1` uses $O(\log n)$
digits. The proof applies `exact_digit_rep_primefield` to represent
each digit with $O((\log n)^2\log\log(n+16))$ summands. The disjoint
ranges for successive digits preserve distinctness. The proof uses
`stage2_tail_recursion_primefield` for the final quotient,
`erdos18_alpha3_loglog2` below a fixed threshold and the singleton
$\{n!\}$ for $t=n!$.

**Read status.** Proof verified for `Erdos18.erdos18_alpha3_loglog1`.
The
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/replay_receipt|kernel replay]]
of 22 December 2026 covers the Lean proof in release 1.0.0. The
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/evidence/verify/statement_fidelity/grade|graded statement review]]
of that day confirms the match to Theorem 1.1, including positivity.
Only selected steps of the manuscript's proof were read.

**Bears on.** The bound answers all three questions of
[[../wiki/problems/divisors/E0018/_index|Problem 18]]. Since
$\log\log(n+16)=o(\log n)$ and $\log\log(n!)\sim\log n$, all
sufficiently large $n$ satisfy both $h(n!)<(\log n)^4$ and
$h(n!)<(\log\log(n!))^4$. For every $\varepsilon>0$ this also
gives $h(n!)<n^\varepsilon$ eventually.
