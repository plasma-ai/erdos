---
name: arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/grade
title: "Problem 824 — statement fidelity grade"
desc: |
  Pass for the comparison with Xu's full result and the affirmative
  answer to Problem 824, including real cutoffs.
created: 2026-12-22T04:48:32Z
updated: 2026-12-22T04:48:32Z
---

# Problem 824 — statement fidelity grade

***

**PASS** for the independent review in
`library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/evidence/verify/statement_fidelity/erdos_824/report.md`.
I uphold **refutation-failed** for statement equivalence. The selected
challenge states the proposed result, matches the mathematical claim and
gives the **full affirmative answer** under the supplied problem formulation.

## Scope and independence

I graded the supplied `report.md` on 2026-12-22 at 04:40 UTC as a separate
grader (GPT-6) in a fresh, isolated context. I had no part in preparing the
subject, its extraction or the review. I read only the report, the frozen
excerpts, the review contract, `Challenge.lean`, `comparator.json` and
`NOTICE` in the supplied packet. The reviewer (GPT-6) records a separate
fresh context, no authorship or prior use, the permitted and actual reading,
unchanged inputs and no excluded exposure. The supplied attribution material
contains no argument for equivalence or prior verdict. I find no independence
defect on this record.

The subject was frozen at 2026-12-22 04:36:54 UTC. I checked the report
against the following excerpts and comparison files under items 5 and 7 of
“A separate Lean formalization” in `docs/verification.md`.

- `library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824.md`,
  proposed Statement, lines 1–16.
- `wiki/problems/arithmetic_functions/E0824/_index.md`, Statement and
  Formulation, lines 27–38.
- `wiki/problems/arithmetic_functions/E0824/claims/2026_10_14_xu.md`,
  mathematical Claim, lines 35–45.
- The supplied copies of `Challenge.lean` and `comparator.json` from the
  same library card's `evidence/assets/erdos_824_formalization.tar.gz`.
  The configuration selects `Erdos824.erdos_824` and `Erdos824.h` in
  module `Challenge` against module `Erdos824`. Lines 14–19 of the
  challenge supply both declarations directly. Item 7 needs no replacement.
  The packet identifies `lean-toolchain` (Lean v4.34.1), `lakefile.lean`,
  `lake-manifest.json` and `Erdos824/Theorem.lean` lines 17–18 as source
  locators. I did not inspect those files.

## Checks and reasons

The product of the two half-open intervals and the strict order test
give exactly one representative of each pair with $1\le a<b<x$.
Coprimality means gcd one. On these positive inputs the first divisor
power sum includes the integer itself. The cardinality counts pairs, even
when their sums coincide. As a separate check, $14$ and $15$ are coprime
and both divisor sums equal $24$. The pair enters at $16$, never at $15$,
and their proper divisor sums differ.

For each positive real $\varepsilon$, eventuality at the top of the naturals
is a threshold depending on $\varepsilon$ followed by **every** natural
argument above or at it. Raising the threshold to at least one gives exactly
the positive integer threshold and integer domain of the proposed result.
The converse is restriction to naturals. The real casts, real subtraction
and strict direction of the inequality agree with both displays.

For real $t>1$, the count is unchanged at $n=\lceil t\rceil$ because an
integer lies below $t$ exactly when it lies below $n$. I checked the
report's most important objection independently. For $\varepsilon\le2$
the power is nondecreasing. For $\varepsilon>2$ both powers lie strictly
between zero and one, so an integer count beating the smaller one also
beats the larger. The report's use of $\min(\varepsilon,1)$ works as well.
Restriction gives the reverse implication. The upper bound by the number
of increasing pairs and the eventual lower bounds give the stated growth
exponent, with no uniform threshold in $\varepsilon$.

The report includes its own restatement, all ten checklist judgments,
three derivations, attempted counterexamples, premises and scoped verdict.
The endpoint and reversed-power attacks test real distinctions. No
asymptotic inference rests on the examples. No external theorem, local
claim standing or computational result is needed for this comparison.

## Limits

This grade covers the supplied statement text and the usual meanings of
the imported definitions. I relied on the extraction for provenance. I did
not check the archive, library implementation, historical attribution,
solution, build, axiom audit or kernel replay. The challenge's placeholder
and the configuration give no evidence of a proof. This grade makes no
proof or tier determination.
