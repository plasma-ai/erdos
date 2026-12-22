---
name: arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/evidence/verify/statement_fidelity/grade
title: "Problem 1144 • Statement fidelity grade"
desc: |
  Grade for Problem 1144. The graded statement review covers the full Problem
  1144 Statement and the claim, plus the statement and definitions in the
  proposed result page `erdos1144.md`. The comparison concerns the almost sure
  infinite positive limsup of the normalized sums of the completely
  multiplicative random sign function.
created: 2026-12-22T05:15:56Z
updated: 2026-12-22T05:15:56Z
---

# Problem 1144 • Statement fidelity grade

***

**PASS.** The independent reviewer's **refutation-failed** verdict is
supported for the full statement. The result page needs no mathematical
correction.

**Independent grader, GPT-6.** Examined 2026-12-22 04:48:46 UTC. I had a
fresh context distinct from the author and the independent reviewer (GPT-6).
I took no part in preparing the statement, comparison files, proof, result
page or report. I used only the supplied frozen subject, proposed mathematical
excerpt, comparison files, verification guide and report. The reviewer records
the same exclusions for the review, with no prior verdict or author context.
I find no evidence of contamination or of a missing mathematical input.

## Record and scope

Under the source card
`library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/`,
I graded `evidence/verify/statement_fidelity/report.md` dated 2026-12-22 at
04:46:59 UTC. I applied “A separate Lean formalization”,
items 5 and 7 of `docs/verification.md`. The subjects on 2026-12-22 were

- the Statement in `wiki/problems/arithmetic_functions/E1144/_index.md`
  lines 25–33 and Claim in
  `wiki/problems/arithmetic_functions/E1144/claims/2026_09_06_hoystad.md`
  lines 32–38, frozen at 04:05:38 UTC,
- the source card’s `erdos1144.md` lines 1–30, frozen at 04:37:08 UTC,
- its `evidence/assets/comparator/Challenge.lean` and
  `evidence/assets/comparator/comparator.json`, frozen at 04:45:50 UTC.

The report identifies the exact selection, reading boundaries and
conventions. It restates the quantifiers, rules on all ten audit items,
derives three potential points of failure, and attacks both the law and
the event. Its explicit exclusions for computation and reproduction fit a
mathematical comparison. No local claim, prior acceptance or external
research result is used to establish the equivalence.

## Independent checks

The configuration selects only `Erdos.Problem1144.erdos1144`. In the
comparison file its type unfolds through `Erdos1144` to `normSum`.
Neither the square subsequence `Y` nor `SquareTarget` enters this type.

Each assignment at $k$ distinct primes fixes one Boolean at each of those
indices. Under `mu` its probability is $2^{-k}$ regardless of the unused
coordinates. For positive $m$, the sign product over odd exponents is
exactly the product with multiplicity since each sign squares to one.
In particular $f(1)=1$ and $f(p^2)=1$. Adding valuations verifies complete
multiplicativity even for overlapping factors. This gives precisely the
random function of the Statement.

The inclusive sum and positive real square root both use $M=N+1$.
Write $x_M=S(M)/\sqrt M$. Failure of the frequency condition for some
real threshold means that a whole positive-integer tail lies strictly
below that threshold. Equivalently some tail is bounded above, since any
upper bound plus one provides such a threshold. This is exactly the
complement of $\limsup x_M=+\infty$. The failure event is a countable
union over integer bounds and cutoffs of intersections of finite-coordinate
events. Hence the joint prime law suffices for the single almost-sure
assertion over all real thresholds. This also confirms that the sign,
normalization and quantifier order agree throughout. All mathematical
clauses of the proposed result page match, and the affirmative answer covers
the entire Claim and Statement.

## Limits

The source locators, including `Erdos/Problem1144/Final.lean` line 266, are
supplied metadata. I did not inspect the source archive or verify its line
numbers. The challenge uses a placeholder proof. This grade establishes
statement fidelity only. It makes no finding on elaboration, proof validity,
actual axioms, agreement with the compiled solution or kernel replay.
