---
name: diophantine_problems/openai_2026_beals_conjecture_primes_order_three/corollary_7_3
title: Corollary 7.3 (Two terms with primes of order three)
desc: |
  OpenAI claims that every primitive sum of three 3-full integers has at
  least two terms divisible by a prime at least five to order exactly three.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|OpenAI's December 2026 manuscript]],
Corollary 7.3 (p. 35), let three pairwise coprime nonzero integers sum
to zero, each divisible by the cube of every prime dividing it. In at
least two of the three terms there is a prime $p\ge5$ of multiplicity
exactly three. In particular the terms cannot all be 4-full.

**Proof.** If two absolute values $x,y$ lack such primes, the first bound
of
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/theorem_1_2|Theorem 1.2]]
puts all three below $2^{65}$. When $v_2(xy)\ne3$, the supplementary bound
lowers this to $2^{57}$. Section 7.5 enumerates products of powers with
exponents from $r$ to $2r-1$ to list the $r$-full integers for $r=3,4$,
allowing factors of $27$ and $8$ separately. The table on p. 36 reports
no coprime hit for $x+y$ or $|x-y|$ in either case.

**Read status.** Claims checked against pp. 1–2 and 35–36 of the
[PDF](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf).
The proof of the corollary was read, without checking the height argument
or reproducing the search.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  at $r=4$ would supply just such a sum $a+b+(-a-b)=0$ with all terms
  4-full, since $\gcd(a,b)=1$ implies $\gcd(a,a+b)=\gcd(b,a+b)=1$.
