---
name: problems/diophantine_problems/E0672/claims/evidence/verify/whole_claim
desc: |
  Independent review and grade for Theorem 1, including the
  reductions and numerical bounds.
created: 2026-12-22T05:47:04Z
updated: 2026-12-22T06:05:09Z
---

# problems/diophantine_problems/E0672/claims/evidence/verify/whole_claim

[[problems/diophantine_problems/E0672/claims/evidence/verify/_index|..]]

[[problems/diophantine_problems/E0672/claims/evidence/verify/whole_claim/grade|grade]]: The independent grader passes the whole review and supplies a
second check of the numerical bounds.

[[problems/diophantine_problems/E0672/claims/evidence/verify/whole_claim/report|report]]: Whole review of An's written argument and its arithmetic. The
verdict is refutation-failed for positive common difference.

***

## Subject

The [frozen subject](../../assets/whole_claim/subject.md) gives the
Statement of [[problems/diophantine_problems/E0672/_index|Problem 672]],
[[problems/diophantine_problems/E0672/claims/2026_12_15_an|An's claim]]
and the versions and page ranges of the assigned sources. The
extraction time was 22 December 2026 at 05:03:01 UTC. The guide was
`docs/verification.md` as read that day. The subject includes the
whole argument in An's
[first paper](https://github.com/dawncx0825/JSP-000546/blob/f099e49fcb2d4271068bc8839af42cb9d3cdacbd/paper/main.pdf),
§§1–4, pp. 1–4, and the references on p. 5. The short filenames
in the record identify reading copies of the material cited in the
subject. The survey's §2.1 includes the image of the relevant passage
on p. 6. The author's numerical script was read as text.

## Scope and grade

The independent mathematical reviewer (GPT-6) examined the subject
from 05:06 to 05:10 UTC on 22 December. The [report](report.md)
found **refutation-failed** for Theorem 1 and its application to the
question with positive step. A distinct GPT-6 grader gave a
[grade of PASS](grade.md) at 05:13:39 UTC. They worked in separate
fresh contexts. Both the initial term and step are positive and
coprime. The exponent may be composite. A constant progression of
ones lies outside the assertion.

The report gives the hypotheses and applications of four classical
sources. It uses Theorem 2.1 of OpenAI's 14 December spectral height
preprint as a literature result at claims checked depth. The
[additional review](../spectral_estimates/_index.md) examines its
application over the rationals. Neither report certifies the general
spectral theorem or An's Lean development.

## Arithmetic

The two independent Python blocks contain their own inputs. In
this directory, with Python 3.9 or later, the following commands
run the reviewer's check and the grader's separate check.

```sh
nice -n 19 python3 -I -B -c 'from pathlib import Path; f=chr(96)*3; exec(Path("report.md").read_text().split(f+"python\n")[1].split(f)[0])'
nice -n 19 python3 -I -B -c 'from pathlib import Path; f=chr(96)*3; exec(Path("grade.md").read_text().split(f+"python\n")[1].split(f)[0])'
```

The first block checks exponential bounds by rational Taylor sums.
The second rounds down after each squaring. The report gives seven
changes that must cause a nonzero exit and the grade gives two for
the independent calculation. The grade records a fresh run of the
first check and all seven failures. No result depends on the output
of the author's script.

## Filing

The subject omits the internal revision identifier and review
instructions, describes the scope declaratively and keeps the
mathematical excerpts and source locators. The report and grade
gained page metadata and a separator below the title. Their text
and calculations are otherwise unchanged.
