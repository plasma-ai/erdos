---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums
title: Exact values for forbidden subset sums
desc: |
  Plasma AI's eventual exact count for forbidden subset sums at every
  fixed positive real cutoff, with the leading term and its square-root
  correction.
license: Apache-2.0
created: 2026-12-17T09:35:54Z
updated: 2026-12-21T18:55:27Z
---

# Exact values for forbidden subset sums

[[integer_sequences/_index|..]]

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/asymptotics|asymptotics]]: The linear term and square-root correction leave a bounded error,
and the normalized maximum has no limit for $0<c<1$.

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/_index|evidence/]]: The full source tree for Problem 361, including the paper, the arithmetic
tables and the Lean proofs of the 14 target statements.

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts|exact_counts]]: For each fixed positive real cutoff, an arithmetic formula gives the
maximum for all sufficiently large targets and a separate recurrence
computes $f_c(n)$ for every target, with $f_c(0)=0$ by convention.

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/gcd_tables|gcd_tables]]: Rational tables indexed by a greatest common divisor approximate the
normalized maximum with computable thresholds and characterize its
unique limiting profile.

[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/reciprocals|reciprocals]]: For each fixed positive integer $k$, the two cutoffs at $n/k$ have
the same leading term and one formula gives both exact counts for
all sufficiently large targets.

***

Plasma AI, *Exact values for forbidden subset sums*. The
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/_index|held source]]
is the complete tree of `plasma-ai/erdos-361` at commit
`6c786da6184443faad2d179ae1f33ed7e349e631`. It includes the paper, its TeX
source, the arithmetic tables, the proof guides and the Lean formalization.

## Results and scope

For fixed real $c>0$ the question asks how many positive integers
through $\lfloor cn\rfloor$ one can choose without a subset summing
to $n$. The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts|exact counts]]
give an arithmetic rule for all sufficiently large $n$ and a finite
search for all $n$. The rule gives no general numerical threshold below
one. The
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/asymptotics|asymptotic results]]
describe the error after the linear term and a square-root correction.
The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/gcd_tables|table results]]
include effective approximations to the normalized count. The
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/reciprocals|reciprocal results]]
treat both the strict endpoint of Erdős and Graham and the inclusive
endpoint of Bloom's catalog.

## Earlier work

Alon's theorem, the constructions of Adenwalla and Cambie, the work
of Principia Math, Beyer de Ryke and Matijasevick, and Lev's sumset
estimates inform the argument. The proof also uses the graph construction
of Král', Serra and Vena. Kitamura reported linear growth. Song and
coauthors and The Omega Institute stated inverse theorems in a linear
range. Henriksson claimed an exact finite recurrence and approximation
by gcd classes. ChanTinPing's project stated the lower limit.

Cinna Davis's project credits OpenAI Codex for the
[uniform count](https://github.com/1337isnot1337/solved-conjectures/blob/bb85c957b5aed5b8ac713c5df6b057b7c2a65bef/research/erdos-361/PROOF.md)
at the least nondivisor and for the argument in
[Theorem 1](https://github.com/1337isnot1337/solved-conjectures/blob/d169ea9ce6420e28ffe3ad8ca42cd1f5d04a047f/results/erdos-361-critical/PROOF.md#1-exact-results)
for both reciprocal endpoints at $k\ge2$. Its Theorem 2 gives a triangular
correction near these cutoffs. The project also claims all limit points
in the outer thirds and around one half. Zhuang, Li, Cai and Yang
stated the first-order formula and periodicity for every fixed positive
real cutoff. The [[../wiki/problems/integer_sequences/E0361/_index|problem page]]
gives the references and scope of the earlier results.

## Formalization

The 14 statements in `Challenge.lean` and the proofs in `Solution.lean`
use Lean and Mathlib v4.36.0. The project permits `propext`,
`Classical.choice` and `Quot.sound`. The source README and
`formalization.yaml` identify the contributions of GPT-6.2 Sol,
GPT-6.2 Astra, GPT-6.3 Astra, Qwen4 Max, Claude Opus 5.5 and Claude
Fable 5.2 to the mathematics, formalization and preparation of the work.
Under human direction, Codex agents developed and formalized the eventual
exact count and square-root estimate. The metadata does not list all
their models. The author and maintainer fields of `formalization.yaml`,
read 2026-12-21, name a member of Plasma AI's staff. The formalization
is Plasma AI's.

The project license and the notices in `vendor/` were read on
2026-12-21. Plasma AI's work is under Apache-2.0. The formalization
adapts code from Plasma AI's work on Problem 1017 and the part-size
estimate of Mathlib's triangle-removal proof by Yaël Dillies and
Bhavik Mehta, under Apache-2.0. The directory
`vendor/matijasevick/` holds excerpts of Principia Math's Apache-2.0
code and Matijasevick's MIT-licensed changes in `Asymptotics.lean`.
Both projects credit Claude for work on their Lean proofs. The other
three directories hold Apache-2.0 code from `misc-yd`,
`open-math-agents` and `vosper-theorem`. The vendor READMEs identify
the authors and revisions. They credit `gemini-4` in Antigravity for
the `open-math-agents` proof and Cursor Grok 4.6 in Cursor Cloud Agent
for the `vosper-theorem` proofs.

**Read status.** Claims checked. The 14 statements and their definitions
were read against the result pages. See the graded
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/_index|statement review]].
The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/replay_receipt|replay receipt]]
records the rebuild, Comparator check and kernel replay of the 14
targets. The paper's arguments require their own assessment.

## Bears on

- [[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]: the exact maximum and the
  dependence of the normalized maximum on the target.
