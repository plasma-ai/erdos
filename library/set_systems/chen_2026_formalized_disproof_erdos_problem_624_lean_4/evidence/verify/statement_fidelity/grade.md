---
name: set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/evidence/verify/statement_fidelity/grade
title: "Problem 624 statement fidelity grade"
desc: Pass for the Problem 624 statement review. The qualitative disproof establishes neither quantitative family.
created: 2026-12-21T22:16:12Z
updated: 2026-12-21T22:16:12Z
---

# Problem 624 statement fidelity grade

***

**PASS** for independence and the complete report contract. The verdict
**refutation-failed** holds for the qualitative disproof of Problem 624 in
full. The registered statement covers only part of each quantitative account.

## Subject and independence

On 2026-12-21 at 22:09 UTC a fresh GPT-6 grader, distinct from the author
and the independent GPT-6 reviewer, graded the report examined below.
I had no part in preparing the subject or the review. The report is
`evidence/verify/statement_fidelity/report.md` under
`library/set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/`.
I read only the assignment with the three frozen extracts, the full
`docs/verification.md` contract, the supplied challenge and the report.

The 2026-12-21 UTC freeze covers the following subjects.

- `evidence/assets/erdos_624_formalization.tar.gz member Challenge.lean`, supplied as
  `Challenge.lean`, with `Erdos624Challenge.erdos_624` and its definitions
  `ExistsEventuallySurjective` and `H` in that namespace.
- The Statement in `erdos_624.md` under the library directory above.
- The Statement in `wiki/problems/set_systems/E0624/_index.md` and the
  Claim in `claims/2026_11_13_howe_huffman_kohlmeyer_kruer.md` relative
  to that problem directory.

The assignment charges refutation and supplies the relevant clauses,
definitions and exclusions. The reviewer records a fresh, isolated context,
no authorship or prior reliance, the allowed and actual reading, and no
outside input. The challenge comments repeat the intended interpretation.
They are part of the supplied source and immaterial to the judgment. The
reviewer expressly sets them aside, derives the transfer independently
and attacks both leastness and the claimed quantitative implications.
I find no evidence of contamination or missing statement material. I rely
on the supplied identification of the frozen extracts.

## Contract and reasoning

The independent restatement, three derivations, strongest attack, premise
inventory and limited verdict meet the contract. All ten checklist items
have explicit findings. The grouped findings also address the named
failure modes, including dependence on hypotheses, uniformity and the
limits of composition. No computation, repeated cycle, batch, verifier
quotation or ledger dependency enters this comparison. The two accounts
are comparison subjects. Neither is assumed true.

One function must work for every qualifying set simultaneously. Its image
on all subsets, including the empty subset, must contain every point of
the ambient set. Transporting both subsets and values across a bijection
preserves this assertion in both directions. For positive size n, assigning
each singleton its point and all remaining subsets a fixed point suffices
at threshold n. Thus the feasible natural thresholds form a nonempty upper
set with an attained minimum. At size one the minimum is zero. Size zero
is outside the application and dropping it leaves both tails unchanged.

Universal divergence for admissible thresholds implies divergence for
the minimum by specialization. The converse follows by pointwise order.
For real thresholds the same argument applies after rounding up on the
tail, with error less than one. The registered negation says that one
real B bounds the real gap strictly from above at arbitrarily large
positive sizes. This supplies an admissible counterexample to necessity.
It does not require every admissible sequence to fail divergence. The
reviewer's threshold n demonstrates that distinction.

## Quantitative scope and limits

The result requires $H(2^{8k}) \le 8k+31$ for every integer $k \ge 30$.
The Claim asks for maps equivalent to $H(2^{100k}) \le 100k+1217$ for
every integer $k \ge 2000$. Each bound suffices separately by taking B
equal to 32 or 1218 respectively. The type specifies neither sequence,
starting index nor constant. The finite changes at exponents 240 and
200000 test what admissibility and a tail statement alone can force.
The report correctly excludes their use as counterexamples for the
minimum. Neither quantitative family is verified or refuted here.

No mathematical correction is required. For typesetting, the doubled
backslashes before `log`, `le` and `ge` in the supplied report should be
single backslashes in inline mathematics. The prose fixes their meaning.

The challenge contains a placeholder proof. This grade concerns what the
type would settle if proved. It certifies no solution, build, replay,
manuscript, tier or standing.
