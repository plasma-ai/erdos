---
name: analysis/anonymous_2026_bound_number_maximum_modulus_points
title: "A bound for the number of maximum modulus points"
desc: |
  For each nonmonomial entire function, twice its initial exponent gap bounds
  the number of exact maximum modulus points outside a countable set of radii.
license: CC-BY-4.0
created: 2026-12-22T04:37:16Z
updated: 2026-12-22T04:48:32Z
---

# A bound for the number of maximum modulus points

[[analysis/_index|..]]

[[analysis/anonymous_2026_bound_number_maximum_modulus_points/lemma_3_1|lemma_3_1]]: Each component of the logarithmic derivative correspondence contains points
with nonzero product arbitrarily close to zero and finite common value
different from the order at zero.

[[analysis/anonymous_2026_bound_number_maximum_modulus_points/proposition_4_2|proposition_4_2]]: Off a locally finite set on the image curve, the map sending a pair to its
product and common logarithmic derivative has at most $2k$ preimages in
total.

[[analysis/anonymous_2026_bound_number_maximum_modulus_points/theorem_1_1|theorem_1_1]]: The number of exact maxima on a circle is at most $2k$ outside a countable
set of radii, where $k$ is the first exponent gap.

***

Anonymous, *A bound for the number of maximum modulus points*,
[Zenodo 22548958, v6](https://doi.org/10.5281/zenodo.22548958),
6 September 2026. The [seven-page PDF](https://zenodo.org/records/22548958/files/erdos-1117-maximum-modulus-points.pdf)
is titled *A negative answer to a question of Erdős on maximum
modulus points*. All theorem numbers and pages refer to that PDF.

**Attribution.** The
[erdosproblems.com submission](https://www.erdosproblems.com/forum/thread/1117/proof-claims#proof-claim-260)
of 5 September credits Qiyuan Gu. The deposit lists Anonymous.
The declaration on p. 7 credits GPT-6 Astra with proposing the
mathematical proofs and generating the formalization, GPT-5.6 Sol
and Claude Opus 5 with editorial review. The author takes
responsibility for the manuscript.

**Terms.** The Zenodo record read on 22 December 2026 gives
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
No file is held here.

**Digest.** The logarithmic derivative $zf'(z)/f(z)$ takes a common
real value at all maximum modulus points on each circle outside
a countable exceptional set. The proof uses an analytic curve
to bound the number of points with this property. On each component
[[analysis/anonymous_2026_bound_number_maximum_modulus_points/lemma_3_1|Lemma 3.1]]
gives points with arbitrarily small coordinate product. This makes
a local count applicable to the entire covering in
[[analysis/anonymous_2026_bound_number_maximum_modulus_points/proposition_4_2|Proposition 4.2]].
The resulting [[analysis/anonymous_2026_bound_number_maximum_modulus_points/theorem_1_1|Theorem 1.1]]
rules out an infinite lower limit in
[[../wiki/problems/analysis/E1117/_index|Problem 1117]].

**Read status.** Proof verified for Theorem 1.1, including the
component and covering arguments, in the
[[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/report|second review]]
and [[../wiki/problems/analysis/E1117/claims/evidence/verify/whole_claim/grade|second grade]].
The external statements listed there remain inputs. The review
excludes sharpness in Remark 5.1 and the separate Lean archive.
