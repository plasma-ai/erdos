---
name: diophantine_problems/an_2026_weighted_exclusion_primitive_fourth_full_sums
desc: |
  Xiru An's Lean development and companion paper claim an existence
  classification for powerful sums using a weighted bound and a finite
  exclusion at exponent four.
license: unstated
created: 2026-12-20T02:40:57Z
updated: 2026-12-20T02:40:57Z
---

# diophantine_problems/an_2026_weighted_exclusion_primitive_fourth_full_sums

[[diophantine_problems/_index|..]]

[[diophantine_problems/an_2026_weighted_exclusion_primitive_fourth_full_sums/theorem_1|theorem_1]]: The Lean classification states that the required set exists exactly
for $r\ge5$ among integers $r\ge4$.

***

Xiru An, *A weighted exclusion of primitive fourth-full sums*,
[companion paper](https://github.com/dawncx0825/jsp-000780-erdos-939-paper/blob/4b1281c6ce1d285d9589d420a8a540f79fc545a6/Lean/Erdos-939-Lean.pdf),
17 December 2026, and the
[Lean 4.34.1 development](https://github.com/dawncx0825/jsp-000780-erdos-939-lean/tree/ef6d003ba59eb2b1a5abf2c86fd9672a4c4e1daf)
of 16 December.
[Submission 5837](https://github.com/TheJustinSunPrize/awards/pull/5837)
credits OpenAI Codex with assistance. On 20 December 2026, `NOTICE.md`
identified the OpenAI and Eonwoo Yoo modules as Apache 2.0. No license
was found for the original proof or the companion. No file of this source
is held.

The
[[diophantine_problems/an_2026_weighted_exclusion_primitive_fourth_full_sums/theorem_1|classification]]
uses a bound of $2^{74}$ and a weighted sieve for the four-full case. The
[[diophantine_problems/an_2026_powerful_sums_erdos_problem_939/theorem_1|earlier paper]]
uses a different bound and computation.

**Read status.** Claims checked in the companion's opening theorem and
the Lean definitions and entry statements. The outline and selected proof
steps were read. No build or replay was made here.

**Bears on.**

- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  asks for existence separately for each $r\ge4$.
