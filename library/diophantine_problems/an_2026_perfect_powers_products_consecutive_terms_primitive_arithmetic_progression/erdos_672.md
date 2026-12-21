---
name: diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/erdos_672
title: The Lean theorem and Theorem 1.1 of the supplement
desc: |
  An's Lean theorem claims the exclusion for every length at least four
  and every exponent at least two, using a separate argument for short
  progressions.
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

***

**Statement.** In
[[diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/_index|An's development]],
`JSP546.erdos_672` in `lean/JSP546/Erdos672.lean` and Theorem 1.1 in
Section 1 of the supplement give the following claim. For positive
integers $a,d$ with $\gcd(a,d)=1$, integers $k\ge4$ and $\ell\ge2$, and
every integer $y\ge0$, the product $\prod_{i=0}^{k-1}(a+id)$ differs from
$y^\ell$. Including $y=0$ is harmless since every term is positive.

**Proof pointer.** The argument uses the spectral inequality in OpenAI's
Beal development and an adaptation of Piscitelli's four-squares proof.
In `ThirdCheckpoint.lean`, `third_checkpoint` reduces a putative solution
to a point on a sextic curve, a cube at lengths $12$ through $14$, or a
prime exponent at least five at lengths $6$ through $11$. The entry file
invokes the descent, cube and high-exponent arguments in that order.

**Read status.** Claims checked. The two Lean declarations and the TeX
source of the supplement's statement were read on 2026-12-20. The imported
development was not audited and the theorem was not replayed here.
