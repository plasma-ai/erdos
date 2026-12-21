---
name: divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density
desc: |
  A Lean development claims that a fixed system of delayed congruence
  exclusions leaves a set with lower logarithmic density zero and upper
  logarithmic density at least 99/100. It allows either convention for
  excluding a residue at its own modulus.
license: MIT
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density

[[divisors/_index|..]]

[[divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/counterexample|counterexample]]: The development claims that neither cutoff convention gives a limiting
logarithmic average for any set between the strict and inclusive survivors
of a single fixed system.

[[divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/oscillation|oscillation]]: One fixed system of excluded residues is claimed to give arbitrarily late
averages of at least 99/100 followed by averages tending to zero, for every
set between the two survivor sets.

***

OpenAI Codex, *A delayed sieve without logarithmic density*, Lean 4.34.1
with Mathlib,
[lluiseriksson/jsp-000394-lean](https://github.com/lluiseriksson/jsp-000394-lean/tree/33453f05e7b7ff771e421f87521141d652f09fcf),
as submitted to the
[Justin Sun Prize](https://github.com/TheJustinSunPrize/awards/pull/5816)
on 14 December 2026. The README credits Codex with the deterministic
argument, implementation and documentation for the account lluiseriksson.
It credits Wang with the negative answer and the idea of alternating
deletion blocks and gaps.

**Digest.** The claimed
[[divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/oscillation|oscillation of the logarithmic averages]]
uses a product of periodic weights to control the later cost of deleting
whole intervals. The resulting
[[divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/counterexample|failure of the real and integer limits]]
would give a negative answer to
[[../wiki/problems/divisors/E0486/_index|Problem 486]].
The construction allows many residues per modulus.

**License.** The repository's LICENSE and NOTICE, read on 2026-12-20,
give MIT for the original work and Apache-2.0 for the definition of
`Set.HasLogDensity` and the statement of `Erdos486.erdos_486` from
formal-conjectures. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in the Lean source. The
README and submission were read for the argument and credit. No proof was
verified and nothing was built here.
