---
name: problems/additive_bases/E0870/claims/evidence/verify/whole_claim
desc: |
  Review of Koch's Theorem 1 in version 2.0 and its application to Problem
  870.
created: 2026-12-22T04:13:54Z
updated: 2026-12-22T04:32:36Z
---

# problems/additive_bases/E0870/claims/evidence/verify/whole_claim

[[problems/additive_bases/E0870/claims/evidence/verify/_index|..]]

[[problems/additive_bases/E0870/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 870. Koch disproves the implication when all
representations count. The question about a growing disjoint count is
separate.

[[problems/additive_bases/E0870/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 870. Koch disproves the implication when all
representations count. The question about a growing disjoint count is
separate.

***

## Review inputs

The [frozen subject](../../assets/whole_claim/subject.md) gives the
statements, conventions and source locations examined on 22 December
2026 UTC. Its line numbers match the 04:02:09 UTC extraction cited in
the report. The formulation there summarizes the counting convention
on the problem page. The contract was `docs/verification.md` as read
that day.

The input names in the review and grade identify extracts of these
editions. The source locations below identify the passages in place
of copies of the TeX and page images.

- `koch.tex` comprised 154 lines of Bennet Luis Koch's
  [version 2.0](https://doi.org/10.5281/zenodo.24667305), 30 November
  2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
  Concatenate lines 3–7, 17–27, 31–166, 180 and 184 of
  `Polynomial_Representations.tex` in `Polynomial_Representations_Sources.zip`
  in that order. The proof ends in §5 on p. 6.
- `zhao-115.png` and `zhao-121.png` showed pp. 115 and 121 of
  [Zhao's lectures 16–17](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec16-17.pdf)
  (MIT 18.226, Fall 2022, read 22 December 2026).
- `er-85.png` and `er-86.png` showed pp. 85–86 of
  [Erdős and Rado](https://users.renyi.hu/~p_erdos/1960-04.pdf).
- `en-1.png` and `en-8.png` showed the abstract on p. 1 and the
  passage on Problem 3 on p. 8 of
  [Erdős and Nathanson](https://users.renyi.hu/~p_erdos/1988-25.pdf).

The [review](report.md) returned **refutation-failed** for Theorem 1
and the negative answer when all representations count. The independent
[grade](grade.md) was **PASS** for both. The theorem prescribes a finite
lower limit for the maximum disjoint count. No resolution of the question
with a growing disjoint count follows.

Filing omitted the local revision identifier and the handling note in
the subject. The report and grade have page metadata, a separator below
the title and wiki math delimiters. One sentence in the report on pairs
of balanced sets was rewrapped. The checks, verdict and grade are unchanged.
