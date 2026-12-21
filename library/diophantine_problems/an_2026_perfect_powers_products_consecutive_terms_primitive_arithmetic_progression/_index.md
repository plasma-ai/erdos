---
name: diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression
title: Perfect powers in primitive arithmetic progressions
desc: |
  An claims that no product of four or more consecutive terms of a positive
  arithmetic progression with positive step coprime to the first term is
  a perfect power. A supplement follows a second proof in Lean.
license: unstated
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Perfect powers in primitive arithmetic progressions

[[diophantine_problems/_index|..]]

[[diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/erdos_672|erdos_672]]: An's Lean theorem claims the exclusion for every length at least four
and every exponent at least two, using a separate argument for short
progressions.

[[diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/theorem_1|theorem_1]]: An claims that for coprime positive $a,d$, the product of $k\ge4$ terms
beginning with $a$ and increasing by $d$ cannot be a perfect power.

***

An Xiru (the profile name of
[dawncx0825](https://github.com/dawncx0825), the byline),
[Perfect powers in products of consecutive terms of a primitive arithmetic progression](https://github.com/dawncx0825/JSP-000546/blob/f099e49fcb2d4271068bc8839af42cb9d3cdacbd/paper/main.pdf),
version 1, and
[Lean development](https://github.com/dawncx0825/JSP-000546/blob/dd98d13275dcf6375532dc907b1ec586c449e864/lean/JSP546/Erdos672.lean),
15 December 2026. The supplement
[A second proof of the negative answer to Erdős Problem 672](https://github.com/dawncx0825/JSP-000546/blob/42df82f64f7d85cf791057d154f135521ba10885/supplement/JSP546-supplement.pdf)
is dated 17 December 2026. Both writings credit OpenAI Codex with
assistance.

**Holding terms.** On 2026-12-20 no general license was stated in the
repository root. `lean/Erdos672/LICENSE` gives Apache 2.0 for the adapted
four-squares proof. The build guide identifies the separate OpenAI sources
as Apache 2.0. No file of this source is held.

**Digest.** Both
[[diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/theorem_1|Theorem 1]]
and the
[[diophantine_problems/an_2026_perfect_powers_products_consecutive_terms_primitive_arithmetic_progression/erdos_672|Lean theorem]]
claim a negative answer to
[[../wiki/problems/diophantine_problems/E0672/_index|Problem 672]].
The first proof uses published short-length exclusions. The second derives
short-length bounds within the formal development.

**Read status.** Claims checked. The paper's statement and reductions,
the supplement's opening, attribution and reproducibility account, the
Lean entry file and its reduction to three cases were read on 2026-12-20.
The spectral inputs, finite tests and proofs were not verified.
