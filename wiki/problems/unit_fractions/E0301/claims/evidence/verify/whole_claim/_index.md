---
name: problems/unit_fractions/E0301/claims/evidence/verify/whole_claim
desc: |
  Written review of Della Pietra's lower bound for Problem 301.
created: 2026-12-22T04:50:11Z
updated: 2026-12-22T05:01:40Z
---

# problems/unit_fractions/E0301/claims/evidence/verify/whole_claim

[[problems/unit_fractions/E0301/claims/evidence/verify/_index|..]]

[[problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 301. The result excludes the proposed half-density
asymptotic.

[[problems/unit_fractions/E0301/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 301. The result excludes the proposed half-density
asymptotic.

***

## Review inputs

The [subject record](../../assets/whole_claim/subject.md) identifies
the material frozen as `subject.md` on 22 December 2026 at 04:33:26 UTC.
The contract `verification.md` was
[docs/verification.md](../../../../../../../../docs/verification.md).
The two readers worked in separate fresh contexts. Both had the
Statement and Claim extracts, the one-variable deduction, the supplied
pages of `301.pdf` and `breteche.pdf`, and `301.py.txt` as inert text.
The grader also had the [report](report.md) and the reviewer's checker.
Neither reader reported excluded exposure.

The [grade](grade.md) of **PASS** upholds **refutation-failed** for
Theorem 1.1 and both consequences. The interval $(N/2,N]$ can be
beaten by a positive proportion for all sufficiently large $N$.
Thus $f(N)/N$ cannot tend to $1/2$. This establishes neither a sharp
estimate nor the existence of a limit. Separate upper bounds, sample
experiments and Lean proofs are outside the assessment.

## Qualifications

- Displays (4) and (5) in the draft require $Y\ge L$. For $Y<L$ no
  integer up to $Y$ fails regularity and only the unit is rough.
- The review proves the one-variable input directly and checks the
  printed three-form theorem at statement and application level.
  Its independent sieve proves the block bound (9) without that
  theorem. The general external proof, journal version and book
  attribution were outside the review.
- The loss relative to $N\rho_L$ can be made arbitrarily small by
  choosing $L$ large and then $N$ sufficiently large for that $L$.
  The report shows why a fixed $L$ can still give linearly many
  deletions.
- The original Claim says to delete the elements involved. The
  manuscript and current claim delete only the low heads. The two
  allowances of $N\rho_L/48$ suffice for heads. For deletion of all
  incident elements the review tightens both allowances to
  $N\rho_L/96$ to cover three elements per triple.

## Arithmetic

From this directory run the two independent checks with Python 3.
Each uses only the standard library and contains all its inputs.

```sh
nice -n 19 python3 -I -B -S check_window.py
nice -n 19 python3 -I -B -S check_margins.py
```

The reviewer [brackets the logarithms](check_window.py) by rational
bisection using degree-24 exponential bounds. The grader
[sums a different series](check_margins.py) through 100 terms with
a rational tail. Both establish all five strict margins in Table 1
for the seven inputs in (22). Plasma AI reproduced the five bounds,
the five pairs of floors in the grade and all six reported failure
tests on separate copies. No submitted code was run.

## Filing

Plasma AI matched the manuscript and control to the public file
records at the cited revision and compared the 14 supplied pages
with the two full sources. The subject record drops the local
revision and handling instructions. It retains the two extracts and
the one-variable deduction, with the latter set as paragraphs and
display math. It restates the scope and identifies the three reading
copies by edition, pages or functions in place of attaching them.

Filing added metadata and a separator below each title, wrapped prose
and one equation, and separated displays from prose. The report's
piped example for the first rejection is replaced by instructions to
run fresh copies for each test. Its checker is unchanged. The grade
directs readers here
for file locations and sets its five numbered checks as headings.
The Python in its shell example is preserved verbatim in
`check_margins.py`, with a link and file command in place of the
shell wrapper. The mathematics, test inputs, dates and verdicts
are unchanged.
