---
name: problems/integer_sequences/E1101/claims/2026_12_13_kruer_kohlmeyer
title: Kruer and Kohlmeyer on the growth of good sequences
desc: |
  The JenW1N submission proves that every good sequence eventually exceeds
  each fixed power of its index, answering the first question of Problem
  1101 in the negative.
authors:
- Liam Kruer
- Jensen Kohlmeyer
status: accepted
claim: disproved
scope: partial
settles: [polynomial]
evidence:
- formalized
published: 2026-12-13
submitted: null
links:
- url: https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d
  kind: record
  date: 2026-12-13
- url: https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution
  kind: formalization
- url: https://conjectures.io/results/a5a12209-47df-42fd-bd72-880ff308b66d/solution/download
  kind: formalization
created: 2026-12-20T02:37:39Z
updated: 2026-12-22T03:39:02Z
---

***

**Claim.** Liam Kruer and Jensen Kohlmeyer claim that every good sequence
in [[problems/integer_sequences/E1101/_index|Problem 1101]] eventually
satisfies $u_n>n^k$ for each fixed $k\in\mathbb N$. In particular, no
such sequence has $u_n=O(n^k)$ for any $k$.

**Covers.** The polynomial question in full. Superpolynomial growth is
compatible with the subexponential growth of the second question.

**Depends on.** The
[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/superpolynomial|Lean theorem on growth]]
excludes a polynomial bound even on an unbounded set of indices. The target
negates the equivalence of `True` with the existence of a polynomially
bounded good sequence.

**Credit.** Conjectures.io credits only JenW1N. The
[[problems/divisors/E0018/claims/2026_09_16_jenw1n|Problem 18 record]]
identifies the account with Kruer and Kohlmeyer. Their
[[problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|Problem 624 submission]]
names additional contributors. No further names are given for this result.
The Lean file credits an earlier collaborative manuscript, *Polynomial
growth is impossible for a good sequence*, for the Fourier and lattice
strategy. A search by title and in the account's public repositories
on 2026-12-22 found no public copy.

**Dating.** Conjectures.io records receipt at 03:26:45 UTC on 13 December
2026. The claim uses the submission and verification date on that record.
The day Conjectures.io first made the solution file public is unknown.

**Conjectures.io check.** Conjectures.io reports Lean kernel verification
of `Bounty.target` at 03:34:22 UTC on 13 December and approval on
15 December 2026. The task pins Lean `v4.35.0-rc2`. The verification
report lists just that target and says the second kernel was not run.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the file
downloaded on 20 December. The build used the unchanged submission in
a reduced project on the task's Lean `v4.35.0-rc2`. Comparator accepted
both targets against an independent `Challenge.lean`. The
[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/replay_receipt|replay receipt]]
records the Lean kernel replay from an empty environment of the full
dependency closures of `Bounty.Sieve1101.Finish.superpolynomial` and
`Bounty.target`, with 58,321 and 58,327 constants respectively. The only
axioms were `propext`, `Classical.choice` and `Quot.sound`. Both types
matched the challenge. The statement comparison passed for all 1,834
constants in the growth theorem and all 1,843 in the target.

A fresh GPT-6 reviewer found
[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/statement_fidelity/report|both statements faithful]]
under the positive integer convention. A distinct GPT-6 grader in a fresh
context gave the review a
[[../library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/statement_fidelity/grade|PASS]]
on 2026-12-22. The target rules out an eventual polynomial upper bound.
The growth theorem also rules out such a bound on any unbounded set of
indices. The Claim and Covers paragraphs are as reviewed.
