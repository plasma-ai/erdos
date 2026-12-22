---
name: problems/additive_combinatorics/E1187/claims/evidence/verify/whole_claim/grade
title: "Problem 1187, grade of the second-question review"
desc: |
  Grade for Problem 1187. Both colorings disprove the prime-step assertion for
  every length of at least three. The first question is separate.
created: 2026-12-22T00:38:08Z
updated: 2026-12-22T00:38:08Z
---

# Problem 1187, grade of the second-question review

***

**PASS.** I accept the **refutation-failed** verdict in `report.md` for
both colorings and the negative answer to the second question for every
integer $k\ge3$. The first question about progressions of primes lies
outside this grade.

## Record and independence

Graded on 22 December 2026 at 00:33 UTC.

An independent mathematical grader (GPT-6) examined `report.md` against
`subject.md`, frozen on 22 December 2026 at 00:30 UTC. These filenames are
relative to this grade. The subject comprises the Statement and Formulation
in `wiki/problems/additive_combinatorics/E1187/_index.md` and the Claim in
`wiki/problems/additive_combinatorics/E1187/claims/2026_04_08_bloom.md`.

The mathematical reviewer (GPT-6) records a fresh, isolated assignment,
no role in constructing or using the proof, and no excluded exposure.
I graded in a separate fresh context, distinct from both author and
reviewer. Both assignments allowed the two frozen subjects for Problems
1187 and 1205 and the verification rules. I also read the two reports.
The other subject supplies no premise or guidance for this argument.
I find no breach of independence.

## Contract and scope

The report identifies its reading and exclusions, restates the exact
quantifiers and gives a reasoned finding on each of the ten Erdős audit
items. It rederives both obstructions and tries to extend a same-color
prime pair. It also tests the even prime separately. These attacks cover
the point at which the two constructions differ. The proof is elementary.
There is no dependency on a local claim, an external theorem or a
computation. The report properly limits source fidelity to the supplied
formulation. This grade does not authenticate the website attribution.

## Independent checks

Each prime is nonzero modulo $4$, so the four-color rule separates the
first pair for any integer start. For the two-color rule, an odd step has
order four in the additive group modulo $4$. Its first three terms
therefore occupy three distinct residues. No color contains three
residues. A step of $2$ exchanges the two color classes on the first move.

The assertion in the proof that $p$ must be odd concerns a putative
monochromatic triple. The report's $1,3,5$ shows exactly why the
qualification matters. Its $0,5$ also shows why the two-color argument
must go beyond a pair. Neither example defeats the claim. Every longer
progression starts with such a triple, so one fixed coloring works at
all lengths in scope.
