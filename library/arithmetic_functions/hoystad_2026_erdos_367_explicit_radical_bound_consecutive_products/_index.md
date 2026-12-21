---
name: arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products
title: "Høystad (2026): Erdős 367(i) and an explicit radical bound"
desc: |
  Sigurd Høystad claims an explicit lower bound for the radical of a
  product of consecutive integers and an upper bound for the product of
  their powerful parts, giving the first estimate in Problem 367.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Høystad (2026): Erdős 367(i) and an explicit radical bound

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/erdos_367_parts_i|erdos_367_parts_i]]: Høystad claims the product of the powerful parts of a fixed number of
consecutive integers is eventually at most $n^{2+e(n)}$ with $e(n)\to0$.

[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/powerful_part_product_effective_upper|powerful_part_product_effective_upper]]: Høystad states an upper bound with an explicit multiplier and
exponent $2+2\varepsilon$ for every positive starting point.

[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/radical_consecutive_product_lower|radical_consecutive_product_lower]]: Høystad claims an explicit positive constant in the radical lower
bound that Hughes takes as a hypothesis in Problem 367.

***

Sigurd Høystad,
[*Erdős 367(i) and an explicit radical bound for consecutive products*](https://github.com/saasom/erdos-367-part-i/tree/ca2c2781a5521dee10a441b05ef5a468542f0773),
Lean 4.35.0, release commit dated 13 December 2026. The README names
Gemini Neon and GPT-6.3 Astra as AI collaborators. It and the
[Palomar record of 19 December](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000058&version=1)
give Apache-2.0, read on 2026-12-20. No file of this source is held.

The
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/radical_consecutive_product_lower|lower bound]]
specializes Høystad's additive Granville inequality to the polynomial with
roots $0,-1,\ldots,1-k$. It supplies `GeneralK.RadLB` in the notation of
Scott D. Hughes. Prime valuations give an
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/powerful_part_product_effective_upper|explicit upper bound]],
from which the proof constructs a single
[[arithmetic_functions/hoystad_2026_erdos_367_explicit_radical_bound_consecutive_products/erdos_367_parts_i|vanishing exponent]].

**Read status.** Claims checked on 2026-12-20 for the statements in
`Erdos367Challenge.lean` and `Erdos367Solution.lean` and the cited proof
steps. The proof and its imports were not verified or built here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for the consequence with a vanishing exponent in its first question.
