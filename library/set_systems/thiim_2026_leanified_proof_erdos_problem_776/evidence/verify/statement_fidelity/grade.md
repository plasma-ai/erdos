---
name: set_systems/thiim_2026_leanified_proof_erdos_problem_776/evidence/verify/statement_fidelity/grade
title: "Problem 776 — statement fidelity grade"
desc: |
  Grade of statement fidelity for Problem 776.
created: 2026-12-22T04:53:26Z
updated: 2026-12-22T04:53:26Z
---

# Problem 776 — statement fidelity grade

***

**PASS** for both statements in `report.md`, the independent review dated
2026-12-22 at 04:29:51 UTC. Both types match the proposed result. They
give the requested asymptotic estimate and cover only part of the exact
manuscript claim.

Graded by an independent grader (GPT-6) on 2026-12-22 at 04:32:10 UTC.

## Independence and subject

I worked in a fresh, isolated context. I had no role in the review
or the preparation of the result, adapted challenge or packet. The reviewer (GPT-6)
records a separate fresh context, the same separation from authorship,
the permitted and actual readings, unchanged inputs and no excluded
exposure. I found no evidence of contamination. My only materials were
the packet frozen 2026-12-22 at 04:24:08 UTC and the review. I read
`subject.md`, `Challenge.lean`, `comparator.json`, `LICENSE`,
`verification.md` and `report.md`.

I applied items 5 and 7 of “A separate Lean formalization” in
`docs/verification.md`. Under the source card
`library/set_systems/thiim_2026_leanified_proof_erdos_problem_776/`,
the intended filing path for the packet's `report.md` is
`evidence/verify/statement_fidelity/report.md`. The comparison inputs are
`evidence/assets/comparator/Challenge.lean` and
`evidence/assets/comparator/comparator.json`. The proposed text of
`is_erdos_threshold_of_ge_378.md` appears
in `subject.md`, lines 76–87. I compared the supplied excerpts of
`wiki/problems/set_systems/E0776/_index.md` (Statement and Formulation),
`wiki/problems/set_systems/E0776/claims/2026_07_17_thiim.md` (Claim) and
`library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/definition_1_3.md`
(maximum and Definition 1.3).

## Recheck

The adapted module `Challenge` imports only Lean and Mathlib. The
configuration selects exactly the following two names against
`Erdos776.Uniform.LowerWindow.PhaseAssembly`. The report correctly traces
the local definitions at lines 34–68 under ordinary Lean and Mathlib
semantics.

- `Family (Fin n)` represents all repetition-free families on an
  $n$-element set by relabelling $j$ as $j+1$. Repetition in an indexed
  list would violate noncontainment. `IsSperner` forbids inclusion between
  distinct members, equivalent here to forbidding proper containment.
  `level` filters by cardinality and `occupiedLevels` tests nonemptiness
  at every size from $0$ through $n$. `IsMultiplicityAntichain` requires
  at least $r$ distinct members at each occupied size.
- `extremalOccupiedLevels n r` counts sizes at the maximum. The finite
  universe includes the admissible empty family, so replacing invalid
  scores by zero preserves the attained maximum. In
  `OccupiedMiddleProfileExists n r` one admissible family has exactly
  $n-3$ sizes, with no prescribed levels. Keeping whole levels also
  converts at least that many to exactly that many for $n\ge3$.

**PASS — `Erdos776.Uniform.isErdosThreshold_of_ge_378` (lines 70–72).**
For every natural $r\ge378$, `IsErdosThreshold r (2 * r + 5)` gives
$g(n,r)=n-3$ for every $n>T=2r+5$ and $T\le M$ for every natural $M$
with that strict tail. Minimality forces failure at $T$, since otherwise
$T-1$ would qualify. Conversely that failure rules out every smaller
candidate, even if integer candidates are allowed. This checks the
report's strongest attack. Truncation of $n-3$ at $n=1,2$ changes some
individual tests but cannot change this threshold.

**PASS — `Erdos776.Uniform.extremalOccupiedLevels_eq_middle_iff`
(lines 74–77).** Both directions hold as stated for all $r\ge4$ and
$n\ge r+1$, endpoints included. I checked the report's separate bound
against the possibility that attainment understates the maximum. For
$r\ge2$, $n\ge4$, sizes $0,n$ are impossible. Two singletons force every
larger set to omit their two points, leaving at most one possible set of
size $n-2$ and none larger. Multiplicity then leaves only sizes $1$ through
$n-3$. Complementing handles size $n-1$. Without either outer size, the
range $2$ through $n-2$ also has $n-3$ sizes. This verifies the converse
in the required range. At $n=3,r=2$ the empty family attains zero sizes
but all singletons attain one, confirming the danger of unrestricted
extension.

## Scope and limits

For $r\ge378$ the equivalence covers $T$ and all larger $n$. The same
last failure therefore transfers to existence even for competitors below
$r+1$. The first inclusive guarantee is $2r+6$, with last failure 761 and
first guarantee 762 at $r=378$. No monotonicity in $n$ is assumed.
The ratio of the threshold to $2r$ tends to one. A family for multiplicity 378 works for
every smaller $r\ge2$, so the report's sufficient strict cutoff
$2\max(r,378)+5$ follows using the size bound above. This deduction
supplies an estimate for all $r$. The exact claim remains uncovered for
$4\le r\le10$ and $11\le r\le377$. The manuscript excerpt omits $r=2,3$,
and the selected statements give no exact threshold there either.

The report satisfies the statement-review contract, including the
assumptions, attacks, checklist and limits. Its consequences are conditional
on the two statements. The packet attributes Lean 4.30.0 to the source.
The challenge contains proof placeholders. I checked no external source,
proof, build, axiom closure, comparison run or kernel replay. This grade
concerns statement fidelity alone and confers no tier.
