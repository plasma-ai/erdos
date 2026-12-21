---
name: problems/divisors/E0486/claims/2026_12_14_openai_codex
title: OpenAI Codex's deterministic delayed sieve
desc: |
  OpenAI Codex claims a deterministic construction with lower logarithmic
  density zero and upper logarithmic density at least 99/100 for both
  conventions on when to start excluding residues.
authors:
- OpenAI Codex
status: claimed
claim: disproved
scope: full
published: 2026-12-14
submitted: null
links:
- url: https://github.com/lluiseriksson/jsp-000394-lean/tree/33453f05e7b7ff771e421f87521141d652f09fcf
  kind: formalization
  date: 2026-12-14
- url: https://github.com/TheJustinSunPrize/awards/pull/5816
  kind: discussion
  date: 2026-12-14
created: 2026-12-20T02:37:39Z
updated: 2026-12-20T02:37:39Z
---

***

**Claim.** OpenAI Codex claims one fixed choice of forbidden residues,
nonempty for infinitely many positive moduli, for which the survivors in
[[problems/divisors/E0486/_index|Problem 486]] have lower logarithmic
density $0$ and upper logarithmic density at least $99/100$. The same
bounds are claimed if an exclusion modulo $q$ starts at $q$ itself.

**Depends on.** The Lean development's
[[../library/divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/oscillation|oscillation bounds]]
give the
[[../library/divisors/openai_codex_2026_delayed_sieve_without_logarithmic_density/counterexample|failure of both logarithmic limits]].
Empty residue sets encode moduli outside $A$.

**Credit.** The README credits
[[problems/divisors/E0486/claims/2026_07_16_wang|Wang's earlier disproof]]
for the block construction. The argument uses deterministic weights
and imports only Mathlib and local modules.

**Dating.** The account lluiseriksson submitted the proof to the Justin
Sun Prize on 14 December 2026 at 09:17 UTC. Submission 5816 states the
bounds and identifies the version of the Lean development.

**Standing.** Claimed. The submission reports a local audit on 14 December
2026 with only the three standard axioms. No build or independent replay
has been made here.
