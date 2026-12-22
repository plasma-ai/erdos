---
name: problems/set_theory/E0592/claims/evidence/verify/whole_claim
desc: |
  Review of Theorem 1 on countable powers of omega in Problem 592.
created: 2026-12-22T06:38:29Z
updated: 2026-12-22T06:38:29Z
---

# problems/set_theory/E0592/claims/evidence/verify/whole_claim

[[problems/set_theory/E0592/claims/evidence/verify/_index|..]]

[[problems/set_theory/E0592/claims/evidence/verify/whole_claim/grade|grade]]: PASS for refutation-failed in both directions. A durable check requires
the three independent programs and the exact clock certificate.

[[problems/set_theory/E0592/claims/evidence/verify/whole_claim/report|report]]: Independent review on 22 December 2026 found refutation-failed for both
directions of Theorem 1. The clock check is historical.

***

## Review inputs

The [frozen extracts and source locators](../../assets/whole_claim/subject.md)
identify the subject of the [review](report.md) and [grade](grade.md).
The freeze was on 22 December 2026 at 04:36:31 UTC under
`docs/verification.md` as read that day. The Statement, the supplied
part of the Formulation and the opening of the
[[problems/set_theory/E0592/claims/2026_12_16_gil_canete|Claim]]
are unchanged. Page 1 of the English draft dated 16 December 2026 was
supplied through the table of examples, followed by pp. 2–44. The seven
files from the archive were supplied as text. The readers examined the
source programs without running them.

The GPT-6 reviewer worked in a fresh context under a charge to refute
both directions. A different GPT-6 grader in a fresh context examined
the same material, the report and its three programs. Neither had a
prior role in the proof. The grader found no independence defect and
gave **PASS** for **refutation-failed** in both directions. The record
does not assess the Lean proof, priority or the other December draft.

## Independent calculations

The reviewer and grader each ran the following checks. The report gives
the commands, the separate cost calculation and four failing controls.
Use Python 3.9 or later with assertions enabled. The names in its
commands are relative to a directory containing the three programs.

- [negative592.py](util/negative592.py) checks Lemma 16 and the shape
  comparisons in §17. The four rows give 288, 1,600, 95,776 and 0
  words before the strict comparisons exclude all survivors. The
  argument forcing an edge in every full copy is separate.
- [interval592.py](util/interval592.py) checks 43,690 instances and 285
  boundary cases for Lemma 22. The review also gives the general proof.
  These two programs need no external data.
- [verify592.py](util/verify592.py) checks the regular languages of
  Lemma 6. The **historical** check on 22 December 2026 closed all
  26 libraries and 1,889 subproofs, with empty final residual. The
  cost scan charges at most 35 pieces. On line 64194 it charges 16
  sectors plus 19 for library 15. This is a sufficient bound.

## Missing input

The clock calculation and cost scan require the exact certificate.
The [archive](https://erdos-592-ordinal-partitions.enriquegil50.chatgpt.site/r/09eb4d67bb90/Erdos592-verified.zip)
read on 22 December 2026 supplies it as `Erdos592/paper/clocks.cert`.
Extract just that member unchanged as `clocks.cert.txt` alongside
copies of the three programs in a separate directory. It has 3,380,517
bytes and 64,948 lines. Compare its SHA-256 with the value in the
[frozen subject](../../assets/whole_claim/subject.md) and §20.1 on
p. 35 before using the report's commands. No archive program is needed.

No redistribution license was found for that input. The checkers
validate a supplied certificate. They do not regenerate it. The clock
calculation for the positive three-term cases therefore cannot be
repeated from an ordinary clone. The full claim remains **claimed**.

Filing added page metadata and a separator below each title. The
report and grade are otherwise unchanged. The three programs are
unchanged under `util/`. The subject keeps the extracts and source
specifications verbatim, omits the internal revision and introductory
instructions, and identifies the first-page cut and source credits.
