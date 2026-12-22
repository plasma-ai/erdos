---
name: arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness
title: "Høystad (2026): Erdős 1144 and almost-sure positive unboundedness"
desc: |
  Høystad proves in Lean that the normalized partial sums of a random
  completely multiplicative sign function almost surely have infinite
  positive limsup.
license: Apache-2.0
created: 2026-12-22T05:09:35Z
updated: 2026-12-22T05:33:55Z
---

# Høystad (2026): Erdős 1144 and almost-sure positive unboundedness

[[arithmetic_functions/_index|..]]

[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144|erdos1144]]: Høystad proves that for independent fair signs on the primes extended
by complete multiplicativity, $S(M)/\sqrt M$ almost surely exceeds
every real threshold at arbitrarily large cutoffs.

[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 1144.

***

**Source.** Sigurd Høystad,
[*Erdős Problem #1144: A Lean 4 proof of almost-sure positive unboundedness*](https://github.com/saasom/Erdos1144/tree/a0050daf4bf4992355b5ab189ee9c75cd44795a3),
version 1.0.0, released 6 September 2026. The tag `v1.0.0` names commit
`a0050daf4bf4992355b5ab189ee9c75cd44795a3`.

**Credit.** In his
[submission of 6 September 2026](https://www.erdosproblems.com/forum/thread/1144/proof-claims#proof-claim-272),
Høystad credits GPT 6 Astra, GPT 5.6 Sol Pro and Fable 5. Plasma AI
adapted the [statement and definitions](evidence/assets/comparator/Challenge.lean)
for comparison.

**Files and license.** The
[archive](evidence/assets/erdos_1144_formalization.tar.gz) preserves all 627
files at this revision, including the Lean 4.30.0-rc2 toolchain file,
Lake manifest and third-party notices. Lake fetches Mathlib and its
dependencies separately. The root `LICENSE`, `CITATION.cff`,
`THIRD_PARTY_NOTICES.md` and the license files in
`Erdos/Problem520/External/`, read 22 December 2026, give Apache-2.0.
The archive retains the shared Problem 520 code, the adaptations of
PrimeNumberTheoremAnd and LeanArchitect, Arend Mellendijk's sieve
files and their original notices. The
[additional notice](evidence/assets/NOTICE) also credits Henrik
Böving's DocGen4 routines.

**Digest.** The
[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144|limsup statement]]
concerns independent fair signs on the primes, extended by complete
multiplicativity. On a single event of probability one, the partial
sum divided by the square root of its cutoff exceeds every real
threshold at arbitrarily large cutoffs. The sign matters here.
Large negative values alone would give no such conclusion.

**Read status.** Proof verified for `Erdos.Problem1144.erdos1144`
by the
[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/replay_receipt|kernel replay]]
and
[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/statement_fidelity/grade|graded statement review]]
of 22 December 2026. The
[[arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/_index|evidence]]
includes the [reproduction script](evidence/util/replay.sh).
The earlier draft of 5 September, the proof guide and other results
in the archive fall outside these checks.

**Bears on.** The theorem gives an affirmative answer to
[[../wiki/problems/arithmetic_functions/E1144/_index|Problem 1144]].
