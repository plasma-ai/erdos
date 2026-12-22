---
name: group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/evidence/verify/statement_fidelity/grade
title: "Problem 117 statement fidelity grade"
desc: |
  Grade for Problem 117. The four statements together give the full claimed
  logarithmic estimate and root limit for the unrestricted group class,
  including infinite groups. The auxiliary statements give the least universal
  bound and its independence of the universe. Optimality of the error and
  exact values for general indices fall outside the grade.
created: 2026-12-22T04:11:14Z
updated: 2026-12-22T04:11:14Z
---

# Problem 117 statement fidelity grade

***

**PASS** for all four targets together. I accept the report's
**refutation-failed** verdict on statement fidelity. The statements give
the full claimed asymptotic estimate and root limit for the group class in
Problem 117. The problem specifies no test of optimality for the error term.

## Record and independence

On 2026-12-22 UTC I graded the 03:54 UTC report supplied as `report.md`,
whose filing path is `evidence/verify/statement_fidelity/report.md`.
Paths beginning with `evidence/` and the two result pages below are relative to
`library/group_theory/haoruilee_2026_jsp_000125_erdos_117_lean_4_formalization/`.
The report examines the subject frozen at 2026-12-22 03:50:33 UTC.

The independent reviewer (GPT-6) records a fresh context, no authorship or
prior work, an unchanged extraction and no excluded exposure. The supplied
extract contains the relevant mathematical text without standing or advocacy.
I am a separate independent grader (GPT-6), distinct from the reviewer and
the authors of the challenge and result. I had a fresh context and read only
the frozen packet and report. I found no independence defect.

I checked `evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json` against the supplied excerpts of
`wiki/problems/group_theory/E0117/_index.md` (25–29),
`wiki/problems/group_theory/E0117/claims/2026_08_18_lecomte.md` (51–62,
through the first sentence of 62), `erdos_117_sharp_asymptotic.md` (13–24)
and `erdos_117_root_limit.md` (13–18). The configuration selects precisely
the following targets in `JSP000125`. The report also checks each local
definition reached by their types despite the empty definition list.

## Grounds

- **Group and cover definitions (29–41).** Quantification includes every
  group structure on every type in the given universe. The strict extended
  cardinality test includes infinite sets. Failure gives a set with no
  distinct commuting pair, hence an obstruction of size exactly $n+1$ by
  taking a subset. Conversely such an obstruction fails the test. Each
  admissible group gets its own family of at most $k$ genuine Abelian
  subgroups. Overlap is allowed, and deleting repeated subgroups preserves
  the union.
- **`erdos117H_isLeast` (55–57) and `erdos117H_univ_eq` (60).** The key
  attack is that a natural infimum could return zero for an empty set of
  bounds. Membership in the asserted least-bound theorem rules this out.
  For $n\ge1$ the trivial group forces positivity. If every admissible
  group needed fewer than $h_u(n)$ subgroups, $h_u(n)-1$ would work
  universally. This proves attainment and identifies the supremum in the
  claim. At zero no group qualifies, so the least bound is zero. Equality
  with universe zero for every $n$ rules out a change of function with the
  universe.
- **`erdos_117_sharp_asymptotic` (43–47).** One positive real constant
  precedes all positive natural indices. Universe equality lets the same
  constant work throughout. Real division preserves half-integers, the
  absolute value gives both bounds and the cube applies to the base-two
  logarithm of $n+2$. The choice of log base in the error changes only the
  constant.
- **`erdos_117_root_limit` (50–52).** The exponent is the real reciprocal
  and the limit is along all naturals at infinity. The zero term is
  irrelevant. Independently, dividing the log estimate by $n$ leaves an
  error bounded by $C(\log_2(n+2))^3/\sqrt n\to0$. Positivity then permits
  exponentiation to recover the stated limit $\sqrt2$.

The report meets the external statement review contract in
`docs/verification.md`. It checks the quantifiers, boundaries, model,
uniformity, extrema, composition and consequence, and identifies the limits
of the source comparison. None of the four types assumes the conclusion
or relies on a local claim as a premise. The reading uses ordinary Mathlib
semantics. No numerical, statistical or reproduction claim supports it.

The challenge uses proof placeholders. This grade covers the mathematical
meaning of its types only. It establishes no agreement with the external
solution, proof validity, axiom audit, build or kernel replay, and confers
no tier.
