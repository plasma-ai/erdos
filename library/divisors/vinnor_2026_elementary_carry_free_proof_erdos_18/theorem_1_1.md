---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1
title: Theorem 1.1
desc: |
  The release claims a uniform bound of order $(\log n)^3\log\log(n+16)$
  for the number of distinct divisors of n! needed to represent a target
  between 1 and n!.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/_index|vinnor]],
release 1.0.0, `paper/erdos18.tex`, Section 1, Theorem 1.1
(`thm:main`). See also `check_alpha3_loglog1` in
`erdos18_lean/Verify.lean`, which invokes `Erdos18.erdos18_alpha3_loglog1`.

**Statement.** The manuscript claims an absolute $C>0$ such that for
every integer $n\ge2$ and every integer $1\le t\le n!$ a set $S$ of
positive divisors of $n!$ satisfies

$$
\sum_{d\in S}d=t,\qquad |S|\le C(\log n)^3\log\log(n+16).
$$

The Lean statement asks for a real constant. Positivity follows already
from $n=2$, $t=1$.

**Proof pointer.** Sections 2–4 estimate entropy gain under dilation in
prime fields and combine the residues by the Chinese remainder theorem.
The mixed-radix construction uses disjoint ranges for successive digits
and a recursion at half the preceding scale for the remaining quotient.

**Read status.** Claims checked on 2026-12-20. The theorem and Lean
statement were read, with selected steps of the manuscript's assembly.
The proof was not verified or built here.
