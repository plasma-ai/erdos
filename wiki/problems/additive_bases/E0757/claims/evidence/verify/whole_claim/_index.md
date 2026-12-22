---
name: problems/additive_bases/E0757/claims/evidence/verify/whole_claim
desc: |
  Review of both directions of Theorem 1 and the finite checks in
  Liu's version 3 of 15 December 2026.
created: 2026-12-22T04:51:38Z
updated: 2026-12-22T05:01:40Z
---

# problems/additive_bases/E0757/claims/evidence/verify/whole_claim

[[problems/additive_bases/E0757/claims/evidence/verify/_index|..]]

[[problems/additive_bases/E0757/claims/evidence/verify/whole_claim/grade|grade]]: Grade of 22 December 2026. The review received PASS for the written
proof of the optimal constant and the independent computations.

[[problems/additive_bases/E0757/claims/evidence/verify/whole_claim/report|report]]: Review of 22 December 2026. The verdict is refutation-failed for
both directions of Liu's Theorem 1 in version 3, including Theorem 2
and the independent finite checks.

***

## Review inputs

The [subject](../../assets/whole_claim/subject.md) records the Statement,
Claim and source editions frozen on 22 December 2026 at 04:35:35 UTC.
The two extracts match the corresponding sections of the problem and
claim pages. Their line numbers refer to the freeze. The supplied
`verification.md` was `docs/verification.md` that day.

The short filenames in the report and grade identify the reading copies
listed in the subject.

- `liu3.pdf` was Peilin Liu, *Five ninths for Sidon subsets of
  $(4,5)$-sets*, version 3, 15 December 2026, pp. 1–41. The extract
  omits links, annotations and the acknowledgement on p. 40.
- `verify_621.py.txt` was the full text of Liu's `verify_621.py` from
  that revision. The reviewer compared the tests and printed claims
  to the mathematical obligations. Neither the reviewer nor the grader
  ran this external program. The Python 3.10 or later requirement on p. 40
  applies to that program.
- `hall.pdf` was Philip Hall, *On Representatives of Subsets* (1935),
  pp. 26–30. The review checked the definitions and the statement of
  Theorem 1 on pp. 26–27 and its uses with repeated sets, capacities
  and maximum deficiency. The report gives an independent matching
  argument. Hall's published proof was outside the review.

## Independent computation

From this directory run the [reviewer's checker](check.py) with the
standard library and assertions enabled. The reviewer used Python
3.9.6. A full check takes about ten seconds.

```sh
nice -n 19 /usr/bin/python3 -IBS -u "$PWD/check.py"
```

The checker contains all inputs. It uses exact integers, fractions and
elimination modulo 1009 with a bound on minors. It recomputes the degree
inventories, middle assignments, affine copies through depth 18, state
table, block and cubic cases, intersections, rim partitions and merger.
The [report](report.md) explains why these finite checks suffice and
gives the expected counts. A successful run exits zero. A failed
assertion or disabled assertions give a nonzero exit.

The [grade](grade.md) records a separate successful rerun and a failure
control. Adding four compulsory singleton edges at 0, 1, 2 and 3 to
the old merger system in memory makes the empty requirement fail with
exit status one. The filed checker is unchanged.

## Scope and independence

The independent mathematical reviewer and distinct grader (both GPT-6)
worked in separate fresh contexts and reported no excluded exposure.
The reviewer developed the calculations from the paper before reading
Liu's code. The review began at 04:37 UTC on 22 December 2026 and found
**refutation-failed** for both directions of Theorem 1, including the
transversal theorem and the finite obligations. The grade at 04:49:53
UTC that day was **PASS**. No native L-claim, formal proof or other
version is used.

Filing omitted the local revision identifier and assignment instructions,
restated the scope and formatted program names in the subject. The report
and grade gained page metadata and a separator below each title. Their
math delimiters use dollars. The checker, rerun command, mathematical
content and verdicts are unchanged.
