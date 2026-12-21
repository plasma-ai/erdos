---
name: number_theory/sutherland_2026_verification_alpoge_anonymous_claude
title: "Alpöge–Anonymous–Claude Lean proofs: readable edition"
desc: |
  Andrew V. Sutherland edits the Lean proofs of 41 announced statements,
  including a sum-product bound over number fields. He states 60 further
  theorems separately and relates several to Erdős problems on squarefree
  gaps, powerful parts and rational distances.
license: Apache-2.0
created: 2026-12-20T02:30:32Z
updated: 2026-12-20T02:37:44Z
---

# Alpöge–Anonymous–Claude Lean proofs: readable edition

[[number_theory/_index|..]]

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145|erdos_145]]: Sutherland's Lean bridge derives the full moment limit, including order
zero and real cutoffs, from the positive-order rate of convergence.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_145_moment_rate|erdos_145_moment_rate]]: The readable edition of the Alpöge–Anonymous–Claude proofs states a rate
of convergence for the moments of squarefree gaps, uniform in positive
exponents up to any fixed integer.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_of_moments|erdos_208_of_moments]]: Sutherland's second argument bounds a single squarefree gap using
convergence of the moment of order $1/\varepsilon$.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_part_i|erdos_208_part_i]]: Sutherland derives a bound by every positive power for the gaps between
consecutive squarefree integers from the short-interval theorem.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_208_short_intervals|erdos_208_short_intervals]]: The Alpöge–Anonymous–Claude development claims a squarefree integer in
every interval $(N,N+L]$ with $N\le L^{a+1}$ and $L\le N$ above an
explicit threshold for $N$.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212|erdos_212]]: Sutherland's Lean theorem deduces the negative answer to the Erdős–Ulam
problem from the line or circle bound of project 03.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_212_line_or_circle|erdos_212_line_or_circle]]: The Lean statement puts a planar rational-distance set larger than
Ackermann's function at (12, 5) on one line with at most four exceptions
or one circle with at most three.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_213|erdos_213]]: The Lean statement bounds the size of a planar rational-distance set
with no three points collinear and no four concyclic by Ackermann's
function at (12, 5).

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5|erdos_311_tower_condition_5]]: The Lean theorem gives a logarithmic determinant inequality outside a bounded
polynomial exceptional set. Astra uses the rational case for Problem 311.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_367|erdos_367]]: A bound with explicit constants in the Alpöge–Anonymous–Claude source
gives the $n^{2+o(1)}$ estimate for the product of powerful parts in a
fixed block, by Andrew Sutherland's Lean implication.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_52|erdos_52]]: Claims a uniform bound for many-fold sums and products in number fields
of bounded degree. The two-fold bound over the rationals gives the
integer sum-product estimate.

[[number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_935|erdos_935]]: Sutherland deduces the eventual upper bound in Problem 935 from a
bound for the product of the individual powerful parts in the
Alpöge–Anonymous–Claude development.

***

Andrew V. Sutherland, editor,
*Alpöge–Anonymous–Claude Lean proofs: readable edition*,
[repository of 16 December 2026](https://github.com/AndrewVSutherland/alpoge-anon-claude/tree/91ea0fd91b5fa65ae27c3b5a743ea0b3a856fb14).
The README dates Levent Alpöge's announcement of the 41 statements to
7 December and the release of the proofs to 12 December 2026. The edition
keeps the 14 original archives and presents the 15 Lean projects with
descriptive names in place of codes. Sutherland reports editing some proofs
to let the independent checkers finish, with the statements unchanged.

**The statements.** The files in `statements/` give the announced
propositions with placeholders for the proofs. In `projects/` the files
named `XProved*.lean` connect the source theorems to those propositions or
their named parts. Sutherland also selected results from within the proofs
that the authors had not announced separately. For 60 of them,
`further/statements/` gives a formulation over Mathlib and `further/bridges/`
derives it from the source theorem.

**The applications.** Sutherland wrote the
[bridges to Formal Conjectures](https://math.mit.edu/~drew/alpoge-anon-claude/bridges/index.html),
dated 16 December 2026, with Claude Code. Each Lean file in
`further/formal-conjectures/` imports only Mathlib. It takes a standalone
statement as a hypothesis and derives a consequence in the language of
[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/dafc97c41c5b3807281840878d096534769e7876).
The source project supplies the argument for the hypothesis separately.

**Bears on.**

- For [[../wiki/problems/additive_combinatorics/E0052/_index|Problem 52]],
  take two terms over $\mathbb Q$ in the `ManyTerms` half of the announced
  `ErdosSzemeredi.Statement`. This would give the sum-product bound for
  nonempty finite sets of integers.
- `SquarefreeGapsBridge.lean` uses the first clause of
  `ExplicitAbcConsequences.Statement` for the moment limits in
  [[../wiki/problems/integer_sequences/E0145/_index|Problem 145]] and the
  first gap bound in
  [[../wiki/problems/integer_sequences/E0208/_index|Problem 208]].
  `SquarefreeShortIntervalsBridge.lean` gives a second implication for that
  bound from the existence of a squarefree number in a short interval.
- `ErdosUlamBridge.lean` uses bounds for rational-distance sets to rule out
  a dense set in
  [[../wiki/problems/distance_problems/E0212/_index|Problem 212]].
  Project 03's general-position bound would also rule out arbitrarily
  large sets with integer distances in
  [[../wiki/problems/distance_problems/E0213/_index|Problem 213]].
- `PowerfulPartsBridge.lean` uses the second clause of
  `ExplicitAbcConsequences.Statement` for two bounds. The first question of
  [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]]
  concerns the product of the powerful parts of consecutive integers.
  The first question of
  [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]]
  concerns the powerful part of their product.

**Verification.** In `VERIFICATION.md` and his
[report of 16 December 2026](https://math.mit.edu/~drew/alpoge-anon-claude/),
Sutherland reports that the edition built with Lean 4.34.1 and Mathlib,
that the checks of the 41 published statements and the 60 further statements
passed, and that Lean's kernel and lean4lean replayed the proof files and
their imports. He leaves open whether the formal statements capture the
intended mathematics.

**License.** `LICENSE` and `NOTICE`, read 2026-12-20, give the Apache License
2.0. The notice credits Levent Alpöge for the original source and Andrew V.
Sutherland for the edition, the explorer and the statements and bridges in
`further/`. No file of this source is held.

**Read status.** Claims checked for the sum-product statement, the relevant
clauses on squarefree gaps and powerful parts, the rational-distance bounds
of project 03 and the corresponding implications above. The statements,
selected proof steps and the editor's reports were read on 2026-12-20.
No proof was verified here and nothing was built or replayed.
