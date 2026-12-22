---
name: unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets
title: A positive-density improvement for all-length unit-fraction-free sets
desc: |
  Donald Della Pietra constructs sets of integers avoiding reciprocal
  relations of every length with a fixed positive density gain over
  the upper half interval for every sufficiently large order.
license: unstated
created: 2026-12-22T04:52:00Z
updated: 2026-12-22T05:02:36Z
---

# A positive-density improvement for all-length unit-fraction-free sets

[[unit_fractions/_index|..]]

[[unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/theorem_1_1|theorem_1_1]]: For some fixed $\varepsilon>0$ and every sufficiently large $N$,
at least $(1/2+\varepsilon)N$ integers in $[1,N]$ can be chosen
with no reciprocal equal to a sum of other distinct reciprocals.

***

Donald Della Pietra, *A positive-density improvement for all-length
unit-fraction-free sets*, [draft of 30 July 2026](https://github.com/donalddellapietra/erdos-301-proof/blob/789c6f045dbc81da3811031247d186a7128dafce/erdos-301-positive-density-della-pietra.pdf),
ten pages. The [proof claim](https://www.erdosproblems.com/forum/thread/301/proof-claims#proof-claim-169)
of the same day identifies GPT 5.6 Sol as an aid. On p. 9 the author
credits AI assistance with research, proof checking, parameter search,
computations and exposition.

**Terms.** The manuscript and the file listing for the cited revision,
read on 22 December 2026, give no license for the paper. Neither the
PDF nor the [author's arithmetic control](https://github.com/donalddellapietra/erdos-301-proof/blob/789c6f045dbc81da3811031247d186a7128dafce/controls/verify-rough-third-excess.py)
is held here.

**Digest.** The construction adds odd integers between $N/3$ and
$N/2$ to a large part of the upper half. This leaves only two-term
relations to eliminate. Prime-factor restrictions control their
number, so removing the offending integers below $N/2$ leaves a
fixed positive gain.
[[unit_fractions/della_pietra_2026_positive_density_improvement_all_length_unit_fraction_free_sets/theorem_1_1|Theorem 1.1]]
disproves the proposed half-density estimate in
[[../wiki/problems/unit_fractions/E0301/_index|Problem 301]].
The author credits work on Problem 327 as inspiration for the
parameter search on p. 2. No result from that work is assumed.

**Read status.** Proof verified for Theorem 1.1 with the qualifications
and independent arguments in the
[[../wiki/problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/_index|graded written review]].
The review covers §§1–7, pp. 1–8, with references on p. 10. It checks
the one-variable deduction directly and the three-form theorem at
statement and application level. It also proves the required special
case by a separate sieve. Section 8, the Lean development, finite
experiments and the separate upper bound are outside its scope.
