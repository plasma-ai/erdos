---
name: diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_1_2
title: Theorem 1.2 (Gaps and simple prime factors)
desc: |
  OpenAI states power lower bounds for the step of a powerful progression
  and for products of primes dividing consecutive integers exactly once.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|December 2026 preprint]],
Theorem 1.2 (p. 1), put $P(m)=\prod_{p\parallel m}p$ over primes,
$\beta=1-3/\sqrt{10}$ and $\chi=5/3-\sqrt{5/2}$.

1. For integers $n>d>0$ with $n-d,n,n+d$ all powerful, $d>n^\beta/52$.
2. Every integer $N\ge2$ satisfies both inequalities below.

$$
P(N-1)P(N)P(N+1)>\frac{N^\chi}{1173},\qquad
P(N)P(N^2-1)>\frac{N^\chi}{2345}.
$$

**Proof.** In Section 15.6, Corollary 15.14 specializes the
[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/theorem_15_3|weighted height estimate]]
to the second quadratic interval. Denominator one gives the two products.
For a powerful progression, on dividing out $\gcd(n,d)$, any prime of
multiplicity one in a reduced term must divide that common factor.
Corollary 15.15 uses this to bound $d$.

**Read status.** Claims checked against p. 1 and the deductions from
Corollaries 15.14 and 15.15. No proof verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0364/_index|Problem 364]]
  concerns $d=1$. The bound in (1) applies to equal gaps only.
