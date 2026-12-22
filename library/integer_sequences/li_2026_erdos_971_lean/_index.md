---
name: integer_sequences/li_2026_erdos_971_lean
title: "Li: Erdős Problem 971 in Lean"
desc: |
  Shisheng Li proves that for every sufficiently large modulus $d$ a
  positive proportion of the reduced residue classes have least prime
  greater than $(1+c)\phi(d)\log d$ for a fixed $c>0$.
license: Apache-2.0
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# Li: Erdős Problem 971 in Lean

[[integer_sequences/_index|..]]

[[integer_sequences/li_2026_erdos_971_lean/erdos_971|erdos_971]]: Li proves that for all large $d$ at least $C\phi(d)$ distinct
reduced classes have least prime above $(1+c)\phi(d)\log d$,
with $c,C>0$ independent of $d$.

[[integer_sequences/li_2026_erdos_971_lean/evidence/_index|evidence/]]: Lean source, reproduction and review records for Problem 971.

***

Shisheng Li,
[erdos-971-lean](https://github.com/daizisheng/erdos-971-lean/tree/5221258c2b44143832605ee77378224b9bbe8685),
28 September 2026, Lean 4.33.1. Li credits
[[../wiki/problems/integer_sequences/E0971/claims/2026_07_25_han|KyungMin Han]]
with priority for the affirmative claim. In his erdosproblems.com
comment Li credits GPT-6 with help finding the argument and Claude
with formalization. The statement follows
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/971.lean).

**Argument.** Li's
[[integer_sequences/li_2026_erdos_971_lean/erdos_971|least-prime theorem]]
uses a mixed moment of prime counts and counts of integers free of
small prime factors. Li relates this step to §8 of Friedlander and
Goldston's *Variance of distribution of primes in residue classes*.
The project proves the fundamental lemma of sieve theory by grouping
primes into blocks and applying Bonferroni inequalities. It draws on
[PrimeNumberTheoremAnd](https://github.com/kimihiro64/PrimeNumberTheoremAnd/tree/0f15a38c619298b5cd786d39a84dd4bb8997324c)
for the prime number theorem, the logarithmic integral asymptotic and
Mertens' product theorem, and on
[BombieriVinogradov](https://github.com/kimihiro64/bombieri-vinogradov/tree/7a1748306e026825ed6a5555516cc2f28989b2ac)
for the Bombieri–Vinogradov theorem.

**Held source.** The
[archive](evidence/assets/erdos_971_formalization.tar.gz) holds all
36 files at `5221258c2b44143832605ee77378224b9bbe8685`. To reconcile
the requirements of BombieriVinogradov and Robin1984, Li includes
ten unmodified Lean files from a
[later revision of PrimeNumberTheoremAnd](https://github.com/kimihiro64/PrimeNumberTheoremAnd/tree/f8f58c749d6cde8a641348fcd5e4702993651cd6).
The
[[integer_sequences/li_2026_erdos_971_lean/evidence/_index|reproduction instructions]]
use these files to replace four files and add six in the dependency.

**License.** The project `LICENSE` and `README.md` give Apache-2.0.
The PrimeNumberTheoremAnd authors' files retain their own Apache-2.0
license and provenance in `vendor/PrimeNumberTheoremAnd-f8f58c7/`.
Both licenses were read on 22 December 2026.

**Read status.** Proof verified for `Erdos971.erdos_971` by the
[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/replay_receipt|kernel replay]]
on Lean `v4.33.1` and two graded comparisons on 22 December 2026.
The [[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/grade|first review]]
covered the problem and claim excerpts. A
[[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/report|fresh review]]
also compared the full result statement with the challenge.
Its [[integer_sequences/li_2026_erdos_971_lean/evidence/verify/statement_fidelity/erdos_971/grade|grade]]
confirms the affirmative answer for distinct reduced classes.

The vendor files contain ten `sorry` placeholders, nine in
`ZetaSummary.lean` and one in `RosserSchoenfeldPrime.lean`.
None enters the theorem's proof dependencies.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0971/_index|Problem 971]]
  counts distinct reduced residue classes for every sufficiently large
  modulus.
