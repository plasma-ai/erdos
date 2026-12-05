---
name: problems/additive_bases/E0158/claims/evidence/verify/second_reader_sqrt6_construction
desc: |
  A second reader's examination, on 2026-12-05, of the proof of Plasma AI's
  root-six-minus-two construction on Problem 158: verdict stands, every step
  marked correct; one reader's examination, not a graded review and not a
  sign-off.
tags: []
sources: []
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

# problems/additive_bases/E0158/claims/evidence/verify/second_reader_sqrt6_construction

[[problems/additive_bases/E0158/claims/evidence/verify/_index|..]]

[[problems/additive_bases/E0158/claims/evidence/verify/second_reader_sqrt6_construction/report|report]]: The report of 2026-12-05 of a second reader on the proof that one infinite
set with at most two representations of each integer has counting function
at least x^(sqrt6-2) exp(-C sqrt(ln x ln ln x)): verdict stands, with every
step of the proof marked correct.

***

## What this record is

One reader's examination of the statement and proof of
[[problems/additive_bases/E0158/claims/2026_12_05_plasma_ai|Plasma AI's partial claim]]
on Problem 158. It is not a graded review and not a sign-off: no grader has
assessed the report, it confers no tier, and the claim is `claimed` until
Plasma AI signs off.

## What was examined

The statement: for $\gamma=\sqrt6-2$, there exist one infinite set
$A\subseteq\mathbb Z_{>0}$ and real constants $C>0$ and $x_0>e$ such that
every integer has at most two representations $a+b$ with $a\le b$ in $A$, a
diagonal counting once, and

$$
|A\cap[1,x]|\ge x^\gamma\exp\bigl\{-C\sqrt{\ln x\,\ln\ln x}\bigr\}
\quad\text{for every real }x\ge x_0,
$$

with the consequences for the lower counting exponent stated on the claim
page. The proof is
`wiki/research/leads/balanced_auxiliary_prime_density/loss_refinement.md`,
which the report cites from line 13 to line 700. The reader compared it with
the frozen copy
`wiki/research/leads/balanced_auxiliary_prime_density/evidence/assets/loss_refinement_reviewed.txt`.
For the locators of the outside theorems it cites
`wiki/theory/additive_bases/L4_random_modulus_exponent/_proof.md`, and for its
limits it cites the statement in
`wiki/theory/additive_bases/L4_random_modulus_exponent/_index.md`, a
transcription of Cilleruelo's paper that this repository does not hold, and
`wiki/problems/additive_bases/E0158/_index.md`. The examination was made on
2026-12-05.

The [entry put to the reader](../../assets/second_reader_sqrt6_construction/entry.md.txt)
is filed as the frozen subject of the examination. It is a verbatim copy but for
one sentence, on how the result would be filed, which is left out; it holds no
private path.

## Who read it

A second reader: GPT-6.2 Astra at reasoning effort max, in a fresh context on
2026-12-05. It could read only this repository's checkout and the entry, and had
no network. The reader wrote four programs for finite checks of its own: prime
counts and digit decoding, collisions and the reconstruction from factor pairs,
lattice counts and finite bounds, and exact scale and exponent comparisons. This
repository does not hold them. The report says that its arguments, not these
programs, establish the infinite and uniform conclusions.

## The verdict

In the [report](report.md)'s words: "VERDICT: STANDS". Its findings on the
proof, sections 2 to 10, 12 and 13, are each headed "Correct"; section 11
records its finite checks at the critical endpoint. Its section 1 gives the
statement for filing, which the claim page states, and ends: "The proof gives
the statement as submitted, with existential constants and a probabilistically
chosen auxiliary sequence."

The report makes two remarks, neither of which changes the proof. The entry
called the band of shell ratios "exact"; the report reads it only as a
necessary condition for a collision, as the proof itself states, and gives a
pair of shells inside the band at which no collision occurs. And the report
notes that the error of the divisor bound in the lower part of the band is
not small enough to be absorbed like the other errors; the fixed saving there
absorbs it, which is how the proof uses it.

Its section 14 sets the limits of what may be filed. The question of
Problem 158 stays open, and "Claims of an eventual positive constant times
$x^\gamma$, positive square-root lower density, an explicit infinite example,
optimality, or publication priority would exceed this result."

## What the reader did not check

In the report's words: "I checked the external theorem interfaces recorded in
the corpus and did not audit the original external proofs, the separate L4
proof as a whole, the earlier review or its grade." It "did not verify an
infinite auxiliary sequence computationally, perform formal verification, or
establish a literature priority", and it "identified no printed source for
this exponent for infinite $B_2[2]$ sets in the materials examined".

## Edits at filing

The report is filed as returned, except for these edits; no statement, check,
date or verdict changed.

- Page metadata and the separator `***` are added above the report.
- Four links into the reader's checkout of this repository are replaced by the
  repository paths and line numbers they named: the proof (line 13), the proof
  of L4 (line 898), the statement of L4 (line 47) and the problem page
  (line 24).
- The link to the transcription of Cilleruelo's paper, at its line 93, is
  replaced by a sentence saying that this repository does not hold that file.
- The four links to the reader's programs are replaced by the programs' names
  and a sentence saying that this repository does not hold them.
- The link to the report's own file is replaced by "this report".
