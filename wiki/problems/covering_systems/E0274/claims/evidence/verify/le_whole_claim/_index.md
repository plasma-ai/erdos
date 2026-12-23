---
name: problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim
desc: |
  Theorem 1 of Nguyen Vu Le, its reconstruction and independent checks.
created: 2026-12-23T00:49:42Z
updated: 2026-12-23T00:49:42Z
---

# problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim

[[problems/covering_systems/E0274/claims/evidence/verify/_index|..]]

[[problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/grade|grade]]: PASS for the refutation-failed verdict on Le's bounded theorem with
the referee's reconstructions. Errors in ancillary claims do not enter
the proof.

[[problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/review|review]]: On 23 December 2026 UTC the referee found no counterexample or essential
gap in Le's Theorem 1 with the reconstructed bounds. The verdict was
refutation-failed for non-solvable groups of order at most 40319.

***

## Subject

The [assignment](../../assets/le_whole_claim/assignment.md) identifies the
revision and the lines supplied to the referee and grader on 23 December
2026 UTC. It gives source locators in place of third-party text. The
extraction kept the paper's statement and argument, six supporting notes
and three Lean source files. Excluded lines were blank. The
[[problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/review|review]]
records the parts read, including the selected Lean declarations. Its
subject is the theorem in that revision. No subsequent change to Le's
text is covered.

The assignment links Margolis and Schnabel v1, Sun v2 and Menon v1.
The packet included their papers and text extractions, the PerfGrp
manual and the rules in `docs/verification.md`, `docs/anatomy.md` and
`docs/evidence.md`. The referee and grader had GAP 4.16.1 with PerfGrp
1.0.0. They used their own programs. The
[[problems/covering_systems/E0274/claims/evidence/_index|rerun instructions]]
cover both checks.

## Independence and scope

The referee and grader worked separately in fresh contexts. The referee
resumed the same isolated review after a pause. Neither reported excluded
material. Line 66 of `shell/NONSOLVABLE.md` mentions a negative control.
The [[problems/covering_systems/E0274/claims/evidence/verify/le_whole_claim/grade|grader]]
found this immaterial. It explained a limit of Lemma X and did not direct
the attack on the exceptional extensions. No assignment defect remained.

The PASS covers the theorem with the referee's reconstructed certificates
and bounds. The review identifies errors in ancillary assertions and
explains why the proof does not rely on them. The acceptance of
[[problems/covering_systems/E0274/claims/2026_12_04_le|Le's partial result]]
does not establish the general conjecture or certify a Lean build.

## Filing

The review and grade gained page metadata and separators. The report is
filed as `review.md`. Links, program paths and rerun commands follow the
filed layout. The assignment links the repository's verification rules.
The two programs reside under `util/referee/` and `util/grading/`. The
referee's driver is named `check.py` and the grader reads the tables at
their filed paths. The shared entry point runs both. Spelling in prose
follows the repository convention. The mathematics, checks and verdicts
are unchanged.
