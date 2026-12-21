---
name: divisors/guillabert_2026_crx_erdos_886
desc: |
  Guillabert claims an eventual bound for every positive exponent in
  Ruzsa's divisor problem by applying a joint radical estimate to ratios
  of divisors.
license: Apache-2.0
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/guillabert_2026_crx_erdos_886

[[divisors/_index|..]]

[[divisors/guillabert_2026_crx_erdos_886/erdos_886|erdos_886]]: Guillabert's Lean theorem states that for each $\epsilon>0$ all large
$n$ have boundedly many divisors in the upper window of length
$n^{1/2-\epsilon}$.

***

Max Guillabert, *Erdős Problem #886: Lean proof from openai/math*,
[max-otc/crx-erdos-886](https://github.com/max-otc/crx-erdos-886/tree/31d5dd97c997752523aa71c154dc4436db5a9fa8),
README dated 12 December 2026. The metadata credits Claude models with
the proof and Lean development.

**Digest.** The development uses a polynomial in ratios of divisors to
control the size of a set in the upper interval. It includes a copy of the
relevant part of
[OpenAI's Lean development](https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1).
The README reports changes for Mathlib renames and a build on 12 December
using only `propext`, `Classical.choice` and `Quot.sound`.

**License.** Apache-2.0 in `LICENSE`, read 2026-12-20. No file of this
source is held.

**Read status.** Claims checked. Read the README, metadata, statement and
application of the joint radical bound on 2026-12-20. No proof verification
or build.

**Bears on.**
[[divisors/guillabert_2026_crx_erdos_886/erdos_886|The eventual bound]]
covers [[../wiki/problems/divisors/E0886/_index|Problem 886]] and supplies
the estimate used in the author's
[[divisors/guillabert_2026_crx_erdos_887/erdos_887_parts_ii|fourth-root bound]]
for [[../wiki/problems/divisors/E0887/_index|Problem 887]].
