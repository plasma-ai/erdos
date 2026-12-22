---
name: problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four
desc: |
  Review of McKenna's deduction for each fixed odd cycle of length at least nine.
created: 2026-12-22T06:38:29Z
updated: 2026-12-22T06:38:29Z
---

# problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four

[[problems/ramsey_theory/E0554/claims/evidence/verify/_index|..]]

[[problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four/grade|grade]]: Grade of the review of the Ramsey comparison and its application.

[[problems/ramsey_theory/E0554/claims/evidence/verify/fixed_n_ge_four/report|report]]: Independent review of the two-term Ramsey comparison for fixed $n\ge4$.

***

## Scope and verdict

On 22 December 2026 the independent [reviewer](report.md) (GPT-6)
returned **refutation-failed** at 06:24:25 UTC. A separate independent
[grader](grade.md) (GPT-6) gave **PASS** at 06:26:38 UTC. Both worked
in fresh contexts. The project owner authorized acceptance on graded
written evidence without a Lean proof. Plasma AI's checks cover
[[problems/ramsey_theory/E0554/claims/2026_08_01_mysticflounder|McKenna's implication]]
and its application using both external bounds. They give the zero
limit for each fixed $n\ge4$. Neither $n=2,3$ nor varying $n$ is
covered. No priority or formal verification was assessed.

## Premises at acceptance

The following checks on 22 December 2026 confirm the statements and
the basis for relying on them. The review takes both bounds at
statement depth. It does not verify their proofs.

- The [[problems/ramsey_theory/E0183/claims/2026_10_06_openai|accepted claim for Problem 183]]
  includes the explicit bound of
  [[../library/ramsey_theory/openai_2026_ten_advances_mathematics_theoretical_computer_science/chapter_9/theorem_1_1|Chapter 9, Theorem 1.1 (3)]]
  with one absolute $c>0$ and every integer $k\ge2$. The claim
  counts T. F. Bloom's credit and Rob Morris's exposition as reviewed
  evidence for the unrefereed report. Mere divergence of the $k$th
  roots would be insufficient.
- [[../library/ramsey_theory/axenovich_2025_improved_upper_bound_multicolour_ramsey_number/theorem_1_1|Theorem 1.1 of Axenovich and coauthors]]
  gives the upper bound for the exact cycle with $\ell=n$ and the
  same palette size $k$. The work appeared in J. Combin. Theory
  Ser. B 179 (2026), 293–298. The statement checked is from the
  preprint. No comparison with the journal text is claimed.

The live statements support both terms of the deduction, including
the additive $1$ in the upper bound. If either premise is withdrawn,
the written implication remains valid and the application needs the
missing input.

## Subject and filing

The [subject](../../assets/fixed_n_ge_four/subject.md) froze at
06:20:56 UTC on 22 December 2026. Its mathematical extracts match
the Statement, Formulation, comparison and Covers. The contract was
[docs/verification.md](../../../../../../../../docs/verification.md).
The following names identify the reading copies.

- `comparison.md` supplied §1, lines 64–74, and §4, lines 201–235,
  of [the 2 August revision](https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/f72a1eba454efcc1674dfe69de335151c2a7eaa4)
  of `erdos-554-research-report.md` at 19:48:39 UTC. The
  [1 August version](https://gist.github.com/flound1129/e986a2c564c3851b5e8203afd875d150/70d5a2ef179a2c1636bdd123294ac878f2bdcfa1)
  of `research-report.md` already gives the argument in §4,
  lines 127–164. Only the final revision was under review.
- `triangle-original.pdf` and `triangle-revised.pdf` supplied
  [1 August, p. 228](https://cdn.openai.com/pdf/ten-proofs-oai-original.pdf)
  and [6 August, p. 230](https://cdn.openai.com/pdf/ten-proofs-oai.pdf).
  Both give the same lower bound.
- `cycles.pdf` supplied the definition and Theorem 1.1 on
  [pp. 1–2 of arXiv:2510.17981v1](https://arxiv.org/pdf/2510.17981v1).

The excerpts above are identified by source and location. The
reading copies are not attached. Filing omits the internal revision,
checksum and delivery instruction from the subject and clarifies the
location of the excerpts. The reports have page metadata and separators.
The review has line wrapping and display spacing changes. The checks,
scope and verdicts are unchanged.
