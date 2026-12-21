---
name: diophantine_problems/openai_2026_beals_conjecture_primes_order_three/theorem_1_2
title: Theorem 1.2 (Primes of order three)
desc: |
  OpenAI claims height bounds for a primitive sum of three 3-full integers
  in terms of the primes at least five occurring to order exactly three.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** Theorem 1.2, p. 1, of
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|OpenAI's December 2026 manuscript]].
Suppose $T_1+T_2+T_3=0$ with pairwise coprime nonzero integers $T_i$.
Every prime dividing any $T_i$ must occur there to order at least three.
Write $M=\max_i|T_i|$ and $P(T)=\prod_{p\ge5,\,v_p(|T|)=3}p$, the
product over primes. The bounds claimed are

$$
M<2^{65}P(T_iT_j)^{37500/5027}\quad(i\ne j),\qquad
M<2^{42}P(T_1T_2T_3)^{17550000/4362877}.
$$

If at least two terms have all their prime divisors other than $3$ to
order at least four, the manuscript also gives $M<2^{57}$.

**Proof.** Sections 3–7 compare heights on covers of the projective line
using Theorem 3.3 of OpenAI's *Absolute spectral height inequalities on
the projective line*. Section 7 combines prime-by-prime gains into the
bounds, finishing the estimate for the total product on p. 35.

**Read status.** Claims checked in the
[PDF](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf),
pp. 1–2. The end of the argument on p. 35 was read. Neither the proof nor
the companion's inequality was verified here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  at $r=4$ has $P(T_1T_2T_3)=1$, giving An's cutoff $2^{42}$.
