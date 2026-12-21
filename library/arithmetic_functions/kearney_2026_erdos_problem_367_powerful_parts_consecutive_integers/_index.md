---
name: arithmetic_functions/kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers
title: "Kearney (2026): powerful parts of consecutive integers"
desc: |
  Steven Kearney claims a Lean proof of the first bound in Problem 367.
  He takes integer powers of the bound for the powerful part of a
  product in Problem 935 to produce a single vanishing exponent.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Kearney (2026): powerful parts of consecutive integers

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers/erdos_367_parts_i|erdos_367_parts_i]]: Kearney states in Lean that the product of the powerful parts of any
fixed number of consecutive integers near $n$ is at most $n^{2+o(1)}$.

***

Steven Kearney,
[*Erdős Problem 367(i): powerful parts of consecutive integers*](https://github.com/steven-khimba/palomar367/tree/fc7eca507e6365f073981286848dac09f1215be1),
Lean 4.35.0-rc2, commit dated 14 December 2026. The
[Palomar record](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000259&version=1)
of 19 December identifies this version. Its license fields and
`formalization.yaml`, read on 2026-12-20, give Apache-2.0 for the package.
No file of this source is held.

Kearney credits OpenAI Codex with assistance. The
[[arithmetic_functions/kearney_2026_erdos_problem_367_powerful_parts_consecutive_integers/erdos_367_parts_i|theorem]]
uses a proof of the bound for the powerful part of the whole product in
`Support935.lean`. The metadata credits the fixed-shift argument to
Ribenboim, Lemma 4.2, the powerful-product lemmas to Daniel Veljjanoski,
and the reduction to integer powers and deduction from them to Oceanswave
of Left to Solve.

**Read status.** Claims checked on 2026-12-20 against `Challenge.lean`,
`Solution.lean` and the definitions and proof steps cited on the result
page. The source and its dependencies were not built or verified here.

## Bears on

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]] asks
  for this estimate in its first part.
