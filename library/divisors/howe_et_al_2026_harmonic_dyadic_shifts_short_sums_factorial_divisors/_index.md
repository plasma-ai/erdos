---
name: divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors
desc: |
  Howe, Huffman, Kohlmeyer and Kruer claim a ninth-power logarithmic bound
  for the number of distinct divisors needed to represent every integer
  from 1 to n! as a sum of divisors of n!. Their manuscript and Lean
  development address all three questions of Problem 18.
license: unstated
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

# divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors

[[divisors/_index|..]]

[[divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/corollary_6|corollary_6]]: The authors claim all three bounds of Problem 18, using exponent ten
for each strict polylogarithmic inequality.

[[divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/theorem_1|theorem_1]]: The manuscript claims that every integer from 1 to n! can be represented
by at most a constant times the ninth power of log n distinct divisors
of n!, for every sufficiently large n.

***

Will Howe, Grant Huffman, Jensen Kohlmeyer and Liam Kruer, *Harmonic
dyadic shifts and short sums of factorial divisors*, 1 November 2026,
[manuscript and Lean 4.34.0 development](https://github.com/Ghuffy1/erdos18-harmonic-shifts/tree/4b2ed2d07693602fa3b87fb5aa72fe16933f98af).
The [submission](https://github.com/TheJustinSunPrize/awards/pull/5522)
to the Justin Sun Prize credits the authors equally and names Codex as
assisting the research, formalization and checks. The
[Hexagon edition](https://hexagonmath.org/2611.00748v1)
of 20 November 2026 identifies the same manuscript and reports no part
checked and understood by a human.

**Digest.** Harmonic random shifts of binary digits are the basis of
[[divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/theorem_1|the ninth-power bound]].
The authors credit Kohlmeyer and Kruer for earlier work on divisor digits
and lifting. They derive
[[divisors/howe_et_al_2026_harmonic_dyadic_shifts_short_sums_factorial_divisors/corollary_6|affirmative answers]]
to all three questions of [[../wiki/problems/divisors/E0018/_index|Problem 18]].

**License.** The repository's `ATTRIBUTION.md`, read on 2026-12-20,
assigns no overall license to the new work. The adapted formal-conjectures
definitions and targets carry Apache-2.0. Hexagon lists CC BY 4.0 for its
own edition. No file of this source is held.

**Read status.** Claims checked on 2026-12-20 in `paper/manuscript.md`
and the Lean declarations. Selected proof steps and the authors'
verification report were read. Only the abstract and record were read at
Hexagon. No proof was verified or built here.
