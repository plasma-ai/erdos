---
name: additive_combinatorics/firsching_2026_erdos_789_lean/evidence/verify/statement_fidelity/grade
title: "Problem 789 statement review grade"
desc: |
  Grade of statement fidelity for Problem 789.
created: 2026-12-22T04:48:54Z
updated: 2026-12-22T04:48:54Z
---

# Problem 789 statement review grade

***

**PASS** for the statement review in
`library/additive_combinatorics/firsching_2026_erdos_789_lean/evidence/verify/statement_fidelity/report.md`
dated 2026-12-22 04:38 UTC. Its **refutation-failed** verdict is warranted
for the entire claimed asymptotic lower bound. This is a **partial result
for Problem 789**.

## Scope and independence

Independent grader (GPT-6), 2026-12-22 04:40 UTC. I worked in a fresh
context, distinct from the reviewer and the authors of the comparison,
result page and proof. I had no part in preparing them. I read the supplied
report, mathematical extraction, comparison module and configuration,
the license heading and the verification rules. The reviewer records a
separate fresh context, the allowed and actual reading, unchanged inputs
and no excluded exposure. I found no evidence of contamination or missing
subject material for this comparison.

I applied items 5 and 7 of “A separate Lean formalization” in
`docs/verification.md` and the report and grading rules. The extraction
dates the corpus excerpts to 2026-12-22 04:26:24 UTC and the proposed
page to 04:37:10 UTC that day. Under the source card named above I compared
`evidence/assets/comparator/Challenge.lean` lines 27–39 and
`evidence/assets/comparator/comparator.json` to the supplied proposal
for `erdos_789.md`. Under `wiki/problems/additive_combinatorics/E0789/`
I checked `_index.md` lines 24–47, `claims/2026_09_12_korsky.md` lines
32–44 and `claims/1966_01_01_straus.md` lines 29–33.

## Grounds

- The configuration selects only
  `Erdos789.erdos_789.variants.sqrt_loglog_div_log_isBigO` in the
  `Challenge` and `Solution` comparison. The supplied statement file
  imports only Mathlib. The report checks both local definitions and the
  theorem, including the order of quantifiers.
- In `IsSubsetSumSeparatingCard`, each finite integer set of size $n$
  gets one subset of size at least $m$ satisfying every comparison.
  Both subsets used for a sum comparison must be nonempty. Distinctness
  holds within each sum and the subsets may intersect. This matches the
  proposal and the problem's Formulation. The report's examples genuinely
  distinguish other readings. In particular, $\{1\}$ and $\{0,1\}$
  collide at different sizes, and cancelling their intersection would
  leave an impermissible empty side. Repetitions would already exclude
  $\{1,2\}$, which passes the actual test.
- For every $n$, zero is guaranteed by the empty witness. The interval
  $\{1,\ldots,n\}$ exists even at $n=0$ and rules out every guarantee
  above $n$. Thus the set in `subsetSumThreshold` is finite and nonempty,
  and its natural supremum is its maximum $h(n)$. Attainment gives the
  claimed witnesses. Conversely a uniform real size guarantee gives its
  ceiling as an integer guarantee. Both directions hold without assuming
  the lower bound.
- With $F(n)=\sqrt{n\log\log n/\log n}$, the written big O means
  $F(n)\le C h(n)$ on a natural tail after removing real norms. Both
  functions are nonnegative there. Taking $c=1/\max(1,C)$ gives the
  proposed lower bound, and $C=1/c$ gives the converse. The constants
  and cutoff are uniform in $n$ and the input set. Small logarithm
  arguments have no effect on this eventual statement.
- No outside theorem is needed for fidelity. The upper estimate requires
  the separate interval claim as an explicit hypothesis, applied to the
  particular input $A=\{1,\ldots,n\}$. The report correctly limits its
  reading to the excerpt. Even with that hypothesis the two scales
  differ by the divergent factor $\sqrt{\log n/\log\log n}$. The lower
  bound supplies no coefficient of one. The proposal preserves this
  distinction and leaves the order of growth open.

The report supplies the required restatement, checklist, independent
derivations, attacks, premise boundaries and limitations. Its reasoning
is mathematical and requires no computation to reproduce. I assessed
the written types under the standard Mathlib meanings. I did not inspect
the archived source, original literature, compiled declarations or replay
records. The empty list of separately selected definitions does not
establish agreement between modules. This grade makes no finding on that
agreement, proof validity, build or replay, and assigns no tier.
