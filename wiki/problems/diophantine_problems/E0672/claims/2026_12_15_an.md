---
name: problems/diophantine_problems/E0672/claims/2026_12_15_an
title: An's exclusion for all primitive positive progressions
desc: |
  An Xiru claims that a product of at least four terms of a primitive
  positive arithmetic progression is never a perfect power, in a preprint
  and a second proof in Lean.
authors:
- An Xiru
status: claimed
claim: disproved
scope: full
published: 2026-12-15
submitted: null
links:
- url: https://github.com/dawncx0825/JSP-000546/blob/f099e49fcb2d4271068bc8839af42cb9d3cdacbd/paper/main.pdf
  kind: preprint
  date: 2026-12-15
- url: https://github.com/TheJustinSunPrize/awards/pull/5834
  kind: record
  date: 2026-12-15
- url: https://github.com/dawncx0825/JSP-000546/blob/dd98d13275dcf6375532dc907b1ec586c449e864/lean/JSP546/Erdos672.lean
  kind: formalization
  date: 2026-12-15
- url: https://github.com/TheJustinSunPrize/awards/pull/5838
  kind: record
  date: 2026-12-15
- url: https://github.com/dawncx0825/JSP-000546/blob/42df82f64f7d85cf791057d154f135521ba10885/supplement/JSP546-supplement.pdf
  kind: preprint
  date: 2026-12-17
created: 2026-12-20T02:40:53Z
updated: 2026-12-20T02:40:53Z
---

***

**Claim.** An Xiru, posting as dawncx0825, claims that for all coprime
positive integers $a,d$ and all integers $k\ge4$, $\ell\ge2$, $y\ge1$,

$$
\prod_{i=0}^{k-1}(a+id)\ne y^\ell.
$$

This is a negative answer to
[[problems/diophantine_problems/E0672/_index|Problem 672]] for every
length, with no bound on the common difference or exponent.

**Depends on.** The
[[../library/diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/theorem_1|first proof]]
uses the
[[../library/diophantine_problems/gyory_2009_perfect_powers_products_consecutive_terms_arithmetic_progression/theorem_1_1|exclusion through length 34]]
and Theorem 2.1 of OpenAI's unrefereed
[Absolute spectral height inequalities on the projective line](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026).
The
[[../library/diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/erdos_672|Lean proof]]
uses a different argument from the paper. Both target statements were
checked. Neither takes an extra conjecture as a hypothesis.

**Inputs.** The formalization uses the spectral inequality from
[[../library/diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|OpenAI's Beal development]]
and adapts
[[problems/diophantine_problems/E0672/claims/2026_09_10_piscitelli|Piscitelli's four-squares proof]].

**Dating.** The prize submissions linking the paper and the Lean proof
were posted on 15 December 2026 at 14:50 and 16:41 UTC respectively. The
supplement is dated 17 December.

**Standing.** Claimed. The 17 December supplement reports a kernel replay
from an empty environment with cached compiled dependencies and only
`propext`, `Classical.choice` and `Quot.sound`. This is the author's
report. The papers are unrefereed and no rebuild or replay was made here.
