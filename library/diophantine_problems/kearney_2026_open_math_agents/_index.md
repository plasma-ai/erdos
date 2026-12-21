---
name: diophantine_problems/kearney_2026_open_math_agents
title: Steven Kearney's Lean developments on powerful numbers
desc: |
  Lean developments claiming bounds on powerful parts of consecutive
  products and finiteness for powerful neighbors of powers of two and
  factorials.
license: Apache-2.0
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# Steven Kearney's Lean developments on powerful numbers

[[diophantine_problems/_index|..]]

[[diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_i|erdos_935_parts_i]]: Kearney claims the eventual $n^{2+\varepsilon}$ bound using polynomials
with prescribed roots and an abc estimate for a fixed difference.

[[diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_ii|erdos_935_parts_ii]]: Kearney adapts Veljjanoski's Lean proof of the infinite limsup for
every block of at least three consecutive integers.

[[diophantine_problems/kearney_2026_open_math_agents/erdos_935_parts_iii|erdos_935_parts_iii]]: Kearney claims the zero limit for all blocks of at least three factors
by applying abc to three of them and controlling their common primes
with the rest.

[[diophantine_problems/kearney_2026_open_math_agents/erdos_936|erdos_936]]: Steven Kearney claims eventual failure of powerfulness for both
neighbors of powers of two and factorials from the finite obstruction
in OpenAI's Lean development of abc.

***

Steven Kearney,
[Erdős 935 in Lean, v1.0.0](https://github.com/steven-khimba/open-math-agents/releases/tag/erdos935-v1.0.0)
and
[Erdős 936 in Lean, v1.0.0](https://github.com/steven-khimba/open-math-agents/releases/tag/erdos936-v1.0.0).
Both releases were posted on 12 December 2026. Kearney credits OpenAI Codex
for assistance. The corresponding standalone registry packages are
[`palomar935`](https://github.com/steven-khimba/palomar935/tree/8cfba7dcdb2d3a9d616c43e7e7aaf8e140fbfc25)
and
[`palomar936`](https://github.com/steven-khimba/palomar936/tree/54135e8a65b7e07f5342c5704538535021c88e47).
Palomar published version 1 for
[#935 on 18 December](https://palomar-registry.org/entry?id=PALOMAR-2026-12-18-000130&version=1)
and for
[#936 on 19 December](https://palomar-registry.org/entry?id=PALOMAR-2026-12-19-000261&version=1).

Both packages draw on OpenAI's unrefereed Lean development of the $abc$
conjecture. For #935 the release describes a polynomial construction and
a fixed-shift estimate for part (i). It credits Daniel Veljjanoski for
part (ii) and Left to Solve contributors for part (iii). For #936 the
argument applies a finite-obstruction theorem to consecutive integers and
bounds the radicals of powers of two and factorials. The resulting claims
about $2^n\pm1$ and $n!\pm1$ give no list of exceptional indices.

**License.** Apache 2.0 as recorded by Palomar and in the #936 package's
LICENSE and NOTICE, read on 2026-12-20. The #935 package credits the
adapted source for part (ii) under MIT. No file of this source is held.

**Read status.** Claims checked against the #935 release declarations and
the #936 registry package declarations. The dependency and proof outlines
were read in the release source and package README. The Lean proofs were
not verified here.

**Bears on.** [[../wiki/problems/diophantine_problems/E0935/_index|#935]]
and [[../wiki/problems/diophantine_problems/E0936/_index|#936]].
