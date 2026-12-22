---
name: problems/polynomials/E0114/claims/evidence/verify/descent
title: The descent in Proposition 12.2
desc: |
  Focused check of Proposition 12.2 assuming Lemma 12.1 and the stated analytic reductions.
created: 2026-12-22T06:04:13Z
updated: 2026-12-22T06:38:29Z
---

# The descent in Proposition 12.2

[[problems/polynomials/E0114/claims/evidence/verify/_index|..]]

[[problems/polynomials/E0114/claims/evidence/verify/descent/grade|grade]]: Independent PASS grade for the conditional deduction of the two strict line estimates.

[[problems/polynomials/E0114/claims/evidence/verify/descent/report|report]]: Focused check of Proposition 12.2 assuming Lemma 12.1 and the stated analytic reductions.

***

The [subject](../../assets/descent/subject.md) was frozen on
22 December 2026 at 04:37:39 UTC. The independent reviewer
(GPT-6) examined the estimate from 05:18 to 05:28 UTC. The
[report](report.md) found **refutation-failed** within the
assigned scope. The distinct grader (GPT-6) gave
[PASS](grade.md) at 05:32:40 UTC that day.

Assuming [Lemma 12.1](../terminal/_index.md), the integral
formula and the indicated surrounding reductions, the review
checks the strict bounds $\Delta>73/100$ and $\Delta>367/500$
in degrees six and seven, respectively, at critical-value
diameter two on the target line. It covers all six lower bounds
on p. 54. Neither Proposition 3.18 nor the equality proof is a
conclusion of this review.

The [checker](../../assets/descent/check.py) needs only the
standard library of Python 3.10 or later with assertions enabled.
Run the report's command beside the original report. The
grader's independent multiplication check in the grade covers
269 variance witnesses. It uses the same `check.py`.

The [original report](../../assets/descent/report.md) and
[original grade](../../assets/descent/grade.md) are unchanged.
The reading pages add metadata and a title separator and use
dollar delimiters for mathematics. The
proposed filing paths in those copies point to the retained
files under `assets/descent/`. The commands refer to the
directory of the original report.
