---
name: problems/polynomials/E0114/claims/evidence/verify/terminal
title: The cubic area bounds in Lemma 12.1
desc: |
  Focused check of all 128 bounds in Lemma 12.1 under the stated line formula.
created: 2026-12-22T06:04:13Z
updated: 2026-12-22T06:38:29Z
---

# The cubic area bounds in Lemma 12.1

[[problems/polynomials/E0114/claims/evidence/verify/_index|..]]

[[problems/polynomials/E0114/claims/evidence/verify/terminal/grade|grade]]: Independent PASS grade for the terminal boxes and the Table 7 estimates.

[[problems/polynomials/E0114/claims/evidence/verify/terminal/report|report]]: Focused check of all 128 bounds in Lemma 12.1 under the stated line formula.

***

The [subject](../../assets/terminal/subject.md) was frozen on
22 December 2026 at 04:37:39 UTC. The independent reviewer
(GPT-6) examined the estimate by 05:31 UTC. The
[report](report.md) found **refutation-failed** within the
assigned scope. The distinct grader (GPT-6) gave
[PASS](grade.md) at 05:34:44 UTC that day.

The review assumes Lemma 3.1's line formula. It checks the
128 entries of Table 7 and the Table 8 cover for degrees six and
seven, including the implication $\Delta\ge s q_i$ in every
incident closed bin. The resulting upper bound on $s$ enters
[Proposition 12.2](../descent/_index.md). The later coefficient
and moment tests lie outside this review.

Use the [driver](../../assets/terminal/check.py),
[counter](../../assets/terminal/count.cpp),
[header](../../assets/terminal/lattice.h) and
[subdivision choices](../../assets/terminal/cover.txt) beside
the original report. The commands there need Python 3.13 and
C++20 with signed 128-bit integers. The grader rebuilt the
counter and checked the encoding against the published triples.
Each arithmetic test passed all 169,026 boxes using the same
coverage and incidence logic. The grade includes a separate
trial and a failing control. The terminal files in the whole
subject differ only in references in a docstring and comment.

The optional comparison with external data uses the inert
supplement described in the subject. The mathematical check
runs without those files.

The [original report](../../assets/terminal/report.md) and
[original grade](../../assets/terminal/grade.md) are unchanged.
The reading pages add metadata and a title separator. The
proposed filing paths in those copies point to the retained
files under `assets/terminal/`. The commands refer to the
directory of the original report.
