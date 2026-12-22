---
name: problems/integer_sequences/E0985/claims/evidence/verify/whole_claim
desc: |
  Review of the written argument for Problem 985.
created: 2026-12-22T00:38:08Z
updated: 2026-12-22T00:40:59Z
---

# problems/integer_sequences/E0985/claims/evidence/verify/whole_claim

[[problems/integer_sequences/E0985/claims/evidence/verify/_index|..]]

[[problems/integer_sequences/E0985/claims/evidence/verify/whole_claim/grade|grade]]: Grade for Problem 985. The reviewed deduction uses the published bound under
Dirichlet GRH above 2791 and direct verification for every odd prime through
2791.

[[problems/integer_sequences/E0985/claims/evidence/verify/whole_claim/report|report]]: Review for Problem 985. The reviewed deduction uses the published bound
under Dirichlet GRH above 2791 and direct verification for every odd prime
through 2791.

***

## Review inputs

The [frozen extracts](../../assets/whole_claim/subject.md) are the `subject.md`
used by the reviewer and grader. They name the pages and sections read.
The contract `verification.md` is `docs/verification.md` as read on
22 December 2026 UTC.

The supplied `main.py` is the [claim's finite check](../../main.py).
The reviewer's [independent calculation](check.py) uses a sieve and
residue orbits. From this folder run `nice -n 19 python3 -I check.py`.

The reviewed deduction uses the published bound under Dirichlet GRH above
2791 and direct verification for every odd prime through 2791.

Filing added page metadata and a separator below each title.
