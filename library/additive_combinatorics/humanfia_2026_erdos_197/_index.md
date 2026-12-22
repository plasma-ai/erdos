---
name: additive_combinatorics/humanfia_2026_erdos_197
title: Two permutable sets cannot partition the positive integers
desc: |
  The written proof published by humanfia rules out two listings of
  complementary sets of positive integers that both avoid monotone
  three-term arithmetic progressions.
license: unstated
created: 2026-12-22T05:19:50Z
updated: 2026-12-22T05:43:51Z
---

# Two permutable sets cannot partition the positive integers

[[additive_combinatorics/_index|..]]

[[additive_combinatorics/humanfia_2026_erdos_197/main_theorem|main_theorem]]: For every split of the positive integers into two sets and every pair of
listings, at least one listing contains a monotone three-term arithmetic
progression.

***

The GitHub organization `humanfia` published the
[Problem 197 development](https://github.com/humanfia/math/tree/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197)
on 3 December 2026. The written argument has no named author. The
date identifies the public development. The two notes are not
separately dated.

- [Two permutable sets cannot partition the positive integers](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/proof.md)
  gives the opening argument and §§1–11.
- [Corrections to the informal proof](https://github.com/humanfia/math/blob/439eca295b9a8da3349bdc804287835b93d629f2/erdos/erdos_197/reference/corrections.md)
  discusses the preservation of frequencies, alternatives to parts
  of the limiting argument and a larger allowance for the errors in §4.

The
[[additive_combinatorics/humanfia_2026_erdos_197/main_theorem|main theorem]]
answers [[../wiki/problems/additive_combinatorics/E0197/_index|Problem 197]]
negatively. In a listing with no monotone three-term progression,
the midpoint of three equally spaced values cannot come between the
endpoints. The proof transfers this restriction to limiting ranks,
then rules out all possible cases for their behavior on residue classes.

**Read status.** Proof verified for the written negative answer,
including the finite-part case. The
[[../wiki/problems/additive_combinatorics/E0197/claims/evidence/verify/whole_claim/report|independent review]]
and [[../wiki/problems/additive_combinatorics/E0197/claims/evidence/verify/whole_claim/grade|grade]]
cover the opening and §§1–11 together with the mathematical notes
from line 6 of the corrections. The result page explains the reading
of the conditional mean in §2 and which parts of §4 require the main
text. The Lean proof and formalization reports are outside scope.

**Terms.** The repository and project directories examined on 4 December
2026 gave no license for the original development. The notes read on
22 December print none. The Apache 2.0 notice for imported definitions
does not establish terms for the notes. No file of this work is held.
