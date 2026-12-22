---
name: integer_sequences/xu_2026_erdos_689_lean/evidence/verify/statement_fidelity/report
title: "Problem 689 · Fidelity of the eventual double cover"
desc: |
  Review for Problem 689. The declaration covers the two-fold question for
  every sufficiently large endpoint. The review addresses the statement alone.
  It gives no explicit threshold and does not cover higher multiplicities.
created: 2026-12-22T03:21:53Z
updated: 2026-12-22T03:21:53Z
---

# Problem 689 · Fidelity of the eventual double cover

***

## Subject and independence

**Verdict on statement fidelity — refutation-failed.** The registered
statement gives the full affirmative answer to Problem 689 and matches the
two-fold covering claim.

I examined the text on 2026-12-22 at 02:52 UTC. The subject frozen at
02:51:25 UTC was registration `PALOMAR-2026-09-20-000002-v1`, archive member
`erdos-689/Challenge.lean`, declaration
`Erdos689.Palomar.eventual_double_cover` (lines 21–25). The comparison texts
were the extracts of `wiki/problems/integer_sequences/E0689/_index.md`
(lines 25–47) and `wiki/problems/integer_sequences/E0689/claims/2026_04_30_chojecki.md`
(lines 40–45).

I was the independent mathematical statement reviewer (GPT-6). I had no role
in developing the statements or arguments and worked in a fresh context
isolated from the authors. The allowed and actual reading consisted of
`verification.md`, `subject.md` and the supplied challenge text in each of the
three frozen packets for Problems 689, 742 and 943. Only the 689 material
underlies this comparison. I used the frozen text unchanged. I saw no proof,
private reasoning, other review, outside search result or excluded
communication.

## Restatement

There is a natural number $N$ such that for each natural $n\ge N$ there
is one function $a:\mathbb N\to\mathbb N$ with the following property.
For every integer $m$ from $1$ through $n$, at least two distinct primes
$p$ from $2$ through $n$ satisfy $m\equiv a(p)\pmod p$. The function may
depend on $n$. All targets at that $n$ share it.

## Points most at risk

1. **Order of choices.** Eventual truth at `Filter.atTop` on the naturals
   means truth throughout some final interval. The existential for $a$
   is inside that interval quantifier and outside the universal for $m$.
   Requiring one choice for all future $n$ would strengthen the demand.
   Allowing a new choice at each target would weaken it.
2. **Representatives.** A selected congruence class modulo a positive prime
   has a representative between $0$ and $p-1$. Choose these representatives
   and extend by zero at every other natural argument. Conversely, reduce
   each $a(p)$ modulo $p$ and discard its values off the eligible primes.
   These operations preserve each incidence, since the displayed natural
   congruence compares remainders and is symmetric. All integer targets
   here are positive, so passing to natural numbers loses none.
3. **Multiplicity and endpoints.** Each occurrence of `Finset.Icc 1 n`
   includes both endpoints. On the prime side the filter removes $1$ and
   every composite. It retains $n$ itself when prime and incident. On the
   target side even a composite $n$ must be covered. A filtered set counts
   indices once, so each prime contributes at most one hit and equal
   numerical representatives at different primes may contribute separately.

## Strongest attempted refutation

A per-target choice would make the requirement trivial as soon as two
primes were available. At $n=3$ one could choose $a(2)=a(3)=m$ anew
for each $m$. A common choice cannot even cover both $1$ and $2$ twice,
since both would have to hit the same class modulo $2$. This separates
the quantifiers concretely. The declaration uses the common choice.
Likewise at $n=2$ only one prime can contribute, regardless of the number
of representatives of its class. This defeats an all-$n$ interpretation
and poses no problem for the actual eventual statement.

## Checklist

- **Quantifiers and exceptions.** Match. Every sufficiently large $n$ and
  every target at that $n$ are required. No density exception is available.
- **Circularity and induction.** No covering assumption occurs in a
  hypothesis. There is no inductive or termination premise to test.
- **Model and conventions.** Match by the two translations above. Selecting
  only a subset of primes would give the same existence question, since
  arbitrary classes at unused primes can only add hits.
- **Finite and statistical overreach.** Absent. The small cases distinguish
  readings only. No sample, average or limiting surrogate supplies coverage.
- **Uniformity.** Match. One unspecified threshold suffices for all later
  sizes. No quantitative threshold or uniform residue function is promised.
- **Extremal content.** The comparison is $2\le$ the number of incident
  prime classes. Extra hits are allowed. No maximum or sharp threshold is
  asserted.
- **Consequences and composition.** The stated claim and main question
  use the same closed interval and prime budget. No transfer from a
  right-open interval is needed. The historical variants for general
  multiplicities, arbitrary moduli or every small $n$ are outside the target.
- **Computation and reproduction.** Inapplicable. The checks are logical
  and arithmetic, with no numerical enclosures, executable tests, cached
  evidence or rerun claims.
- **Source and verdict fidelity.** The comparison uses the supplied question
  and claim extracts. No prior verdict was used or checked.

## Premises and limits

The comparison uses the ordinary meanings of the imported natural order,
eventual filter, finite intervals, primality, congruence and cardinality.
It needs no external theorem, premise from another problem or result about
the success of a construction. The challenge contains a proof placeholder.
The finding concerns its type alone. It does not certify a proof, inspect
the imported library, compare a solution file or establish a build or replay
result.
