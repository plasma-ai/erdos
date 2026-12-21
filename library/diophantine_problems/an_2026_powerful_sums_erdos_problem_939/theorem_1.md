---
name: diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_1
title: Theorem 1 (Existence of powerful sums)
desc: |
  An claims that for $r\ge4$ a jointly coprime set of $r-2$ positive
  $r$-full summands with $r$-full sum exists exactly for $r\ge5$.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/_index|An's preprint of 15 December 2026]],
p. 1, let $S_{r,k}$ consist of the positive $r$-full integers expressible
as sums of $k$ distinct positive $r$-full integers with joint gcd one. A
positive integer is $r$-full if every prime exponent in it is at least $r$,
including $1$ by the empty condition. For all integers $r\ge4$, An states
that $S_{r,2}$ is empty and $S_{r,r-2}$ is nonempty if and only if $r\ge5$.
For every $r\ge6$, $S_{r,r-2}$ is infinite.

**Proof.** For a coprime pair $a+b=c$ with all three terms 4-full,
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/theorem_1_2|OpenAI's Theorem 1.2]]
gives $c<2^{42}$. Section 2 lists 9,325 positive 4-full numbers below
that bound as products of fourth through seventh powers. An reports no
coprime pair of odd entries whose sum or absolute difference is an even
entry. This is separate from the search for OpenAI's Corollary 7.3.
For three summands at $r=5$ the witness is Cambie's. For $r\ge6$, take
$k=r-2$ in
[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_2|Theorem 2]].

**Read status.** Claims checked against pp. 1–2. The proof was read
without verifying the input theorem or the enumeration.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  asks about existence and finiteness for each $r\ge4$. Only finiteness
  at $r=5$ is left open by this classification.
