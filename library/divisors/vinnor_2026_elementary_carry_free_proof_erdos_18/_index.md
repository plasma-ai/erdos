---
name: divisors/vinnor_2026_elementary_carry_free_proof_erdos_18
desc: |
  The account vinnor claims a bound of order $(\log n)^3\log\log(n+16)$
  for the number of distinct divisors needed to sum to any positive
  integer at most n!, using prime fields and the Chinese remainder theorem.
license: MIT
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/vinnor_2026_elementary_carry_free_proof_erdos_18

[[divisors/_index|..]]

[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5|erdos18_alpha5]]: The first version of vinnor's Lean development claims a fifth-power
logarithmic bound for every factorial of index at least two.

[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1|theorem_1_1]]: The release claims a uniform bound of order $(\log n)^3\log\log(n+16)$
for the number of distinct divisors of n! needed to represent a target
between 1 and n!.

***

vinnor, *An Elementary Carry-Free Proof of $h(n!)=O((\log n)^3\log\log n)$
for Erdős Problem #18*,
[release 1.0.0](https://github.com/vinnor/erdos-18/releases/tag/v1.0.0),
27 November 2026, TeX manuscript and Lean 4.36.0 with Mathlib. The
[Hexagon record](https://hexagonmath.org/2611.01177v1)
of the same day credits Google Gemini with assistance. The author uses
the account name vinnor.

**Digest.** A
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/erdos18_alpha5|fifth-power estimate]]
was posted on 26 November. The release claims a
[[divisors/vinnor_2026_elementary_carry_free_proof_erdos_18/theorem_1_1|sharper bound]]
using simultaneous representations in prime fields. Either would answer
all three questions of [[../wiki/problems/divisors/E0018/_index|Problem 18]].

**License.** The release's LICENSE gives MIT for the software. Hexagon
lists CC BY 4.0 for the preprint. Both were read on 2026-12-20. No file
of this source is held.

**Read status.** Claims checked on 2026-12-20 against the Lean statements
and the release's TeX manuscript. Its argument was read in part, the
Hexagon posting for the abstract and metadata only. Nothing was built
or verified here.
