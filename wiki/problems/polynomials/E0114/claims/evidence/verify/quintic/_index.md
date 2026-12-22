---
name: problems/polynomials/E0114/claims/evidence/verify/quintic
title: The quintic estimate in Lemma 13.2
desc: |
  Focused check of the quintic line deficit on the two closed parameter domains.
created: 2026-12-22T06:04:13Z
updated: 2026-12-22T06:38:29Z
---

# The quintic estimate in Lemma 13.2

[[problems/polynomials/E0114/claims/evidence/verify/_index|..]]

[[problems/polynomials/E0114/claims/evidence/verify/quintic/grade|grade]]: Independent PASS grade for the two area bounds and their transfer under the stated line formula.

[[problems/polynomials/E0114/claims/evidence/verify/quintic/report|report]]: Focused check of the quintic line deficit on the two closed parameter domains.

***

The [subject](../../assets/quintic/subject.md) was frozen on
22 December 2026 at 04:37:39 UTC. The independent reviewer
(GPT-6) examined the estimate from 05:18 to 05:25 UTC. The
[report](report.md) found **refutation-failed** within the
assigned scope. The distinct grader (GPT-6) gave
[PASS](grade.md) at 05:30 UTC that day.

This grade covers the two uniform area bounds, the five rows
of Table 9 and (13.3) assuming (3.2). The deduction for
Proposition 13.1 also assumes (13.2) and Lemma 13.3. The shape
estimate, transfer to circles and equality for maximizers are
outside the focused verdict.

The [driver](../../assets/quintic/check.py) builds
[area.cpp](../../assets/quintic/area.cpp) with Apple Clang.
Run the first command in the report with `D` set to an
absolute writable scratch directory containing copies of these
two files. The second is the optional comparison with the two
sine tables and eighteen parameter and count files. The grader
reran both. The integer bounds suffice for the deduction.

The optional comparison with external data uses the inert
supplement described in the subject. The mathematical check
runs without those files.

The [original report](../../assets/quintic/report.md) and
[original grade](../../assets/quintic/grade.md) are unchanged.
The reading pages add metadata and a title separator and use
dollar delimiters for mathematics. The
proposed filing paths in those copies point to the retained
files under `assets/quintic/`. The commands refer to the
directory of the original report.
