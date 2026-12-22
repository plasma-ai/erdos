---
name: arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/evidence/verify/statement_fidelity/grade
title: "Problem 415 statement fidelity grade"
desc: |
  Grade of statement fidelity for Problem 415.
created: 2026-12-22T04:13:18Z
updated: 2026-12-22T04:13:18Z
---

# Problem 415 statement fidelity grade

***

**Grade — pass.** I uphold the **refutation-failed** verdict in the adjacent
`report.md` for the full statement of `Erdos415.erdos_415_complete`.
It covers all three questions under the supplied conventions. Each answer
is negative.

## Subject and independence

I graded the report on 2026-12-22 at 03:57 UTC as an independent mathematical
grader (GPT-6) in a fresh, isolated context. I am distinct from the reviewer
and took no part in writing the source, the challenge or the report. I read
only the report and the supplied packet frozen at 03:51:09 UTC that day.
The independent reviewer (GPT-6) records a separate fresh context, no role
in preparing the subject, unchanged inputs and no outside search, advocacy
or other verdict. The supplied excerpts contain the comparison statements
and conventions. I found no excluded review material or evidence of an
independence breach.

I applied `docs/verification.md`, especially “A separate Lean formalization”,
to the following subjects identified in `subject.md`.

- `wiki/problems/arithmetic_functions/E0415/_index.md`, Statement lines
  24–39 and conventions from lines 41 and 46–54, with comparison excerpts
  from `claims/2026_04_19_chojecki.md` in the same directory, lines 50–58,
  62–66 and 68–73.
- Under `library/arithmetic_functions/nashar_2026_erdos_problem_415_complete_lean_4_formalization/`,
  `erdos_415_complete.md` lines 17–33 and the supplied
  `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json`. The configuration selects
  this one theorem in `Erdos415` against `Challenge`. The challenge imports
  only Mathlib. I checked the local definitions even though the configuration
  lists no separate definition targets.

## Grounds

- **Ranks and cutoffs (lines 23–57, 111–113).** The order equivalence
  forces distinct values since every distinct pair has strictly ordered
  permutation ranks in one direction. Conversely the ranks of distinct
  values form such a permutation. The start can depend on the permutation.
  Blocks run from $m+1$ through $m+k\le n$ with $m\ge0$. Comparing
  every ordered pair of indices is equivalent to strict monotonicity
  of adjacent entries in the stated direction by transitivity. Both
  finite suprema are attained, with zero always available. A gap below
  the maximum would invalidate the interpretation of “first”. Extending
  any shorter ranking by successively larger ranks and restricting a
  realization to its prefix rules out that gap. The assertions at 826
  therefore put a descent at the first incomplete length, four, where
  ascent fails. The result page needs no exact count of realized rankings.
  Infinite recurrence separately ranges over every fixed length and
  permutation, including the harmless empty case.
- **Asymptotics (lines 60–67, 98–110).** The prime summand is positive
  and bounded by $1/(p-1)-1/p$, summable even over all integers $p\ge2$.
  The infinite sum thus gives the stated logarithm of the product. Both
  iterates $L_3,L_6$ tend to positive infinity. For either
  maximum the normalized limit is exactly the second-order expansion
  after multiplying by $L_3/L_6^2$. The errors may differ. Dividing by
  $L_3/L_6$ gives the two leading ratios, and dividing the first ratio
  by $L_6$ gives the zero limit for $F/L_3$. This excludes all positive
  constants. Allowing zero would change the first answer.
- **Density comparison (lines 70–93, 114–118).** The strongest objection
  is that zero density alone need not disprove maximality. At length two,
  the diagonal comparisons are fixed and a single off-diagonal comparison
  determines the other. The natural pair is tied since both totients are
  one. Shifting the zero-based start by one identifies the three valid
  matrices exactly with the equality, increase and decrease counts.
  Invalid matrices give no rival. Requiring both entries by the cutoff
  loses at most one start. Either strict rival has density $1/2$ against
  zero, which suffices even if joint maxima are allowed.

The report restates the entire unconditional conjunction, addresses all
ten Erdős checklist items, derives the vulnerable implications and resolves
its strongest attack. Computation and reproduction are inapplicable to
this semantic comparison. I found no hidden local or literature premise.
The mathematical excerpts are comparison targets. The reading assumes
standard Lean and Mathlib meanings.

This grade covers statement fidelity only. The placeholder on line 119
supplies no proof. I did not check the external source, elaboration, equality
of the solution's definitions with the challenge, axioms or kernel replay.
This grade grants no tier or proof acceptance.
