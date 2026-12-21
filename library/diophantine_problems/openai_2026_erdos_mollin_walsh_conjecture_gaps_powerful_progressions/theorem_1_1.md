---
name: diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_1
title: Theorem 1.1 (Erdős–Mollin–Walsh and step two)
desc: |
  OpenAI claims that an arithmetic progression of three powerful positive
  integers has common difference at least three if it is increasing.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** For integers $n>d>0$ suppose that every prime dividing
any one of $n-d,n,n+d$ divides that term at least twice. Then $d\ge3$.
Thus two is the maximum number of consecutive powerful integers, attained
by $8,9$. This is Theorem 1.1, p. 1, of the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|December 2026 preprint]].

**Proof.** The
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_4|height and parity bounds]]
restrict the center $n=r^2s^3$ with $s$ squarefree. The larger ranges of
the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/proposition_16_1|finite search]]
on p. 174
include every possibility for steps one and two, since
$2^{112.15}<2^{114}$ and $2^{127.35}<3\cdot2^{126}$. For every surviving
pair $n,n+d$ the paper reports a prime dividing $n-d$ exactly once.

**Read status.** Claims checked against p. 1. The deduction on p. 174 and
the search summary on p. 184 were read. The height proof and the
computations have not been verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  would have a negative answer by taking $d=1$.
