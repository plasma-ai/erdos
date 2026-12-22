---
name: factorials_binomials/guillabert_2026_crx_erdos_373/evidence/verify/statement_fidelity/report
title: "Problem 373 — statement fidelity"
desc: |
  Review for Problem 373. The list represents a nonincreasing tuple. Every
  factor is at least two.
created: 2026-12-22T02:33:45Z
updated: 2026-12-22T02:33:45Z
---

# Problem 373 — statement fidelity

***

## Subject and independence

**Subject.** Registry PALOMAR-2026-12-15-000036-v1, archive member
`Challenge.lean`, namespace `Erdos373`, definition `S` and sole registered
target `erdos_373` (lines 23–31). The comparison covers the supplied Problem
373 Statement and Claim, the finiteness sentence and the result
`erdos_373`, Statement. Frozen 2026-12-22 02:23 UTC and examined 2026-12-22
02:24 UTC. The question is finiteness across all lengths of the ordered
natural tuples.

**Reviewer.** Independent mathematical statement reviewer (GPT-6). I had a
fresh context, no role in constructing the subject and no prior assessment
of it. The allowed and actual reading for this problem consisted of the
frozen `subject.md`, `Challenge.lean` and `verification.md`. The same three
inputs for Problems 881 and 887 were in the joint assignment. Neither enters
the mathematics here. I used the supplied files unchanged, without other
searches, private argument, prior judgments or outside communication.
The independent check below is mathematical. There is no computational leg.

## Restatement

Take the set of all pairs of a natural number $n$ and a finite list
$(a_1,\ldots,a_k)$ of naturals. Retain a pair precisely when the product of
the factorials of its entries equals $n!$, each earlier entry is at least
each later one, the list head (default zero) is strictly less than natural
$n-1$, and each entry exceeds one. The target says this **entire set** is
finite. The written problem and result count tuples with a first entry and
$n-1>a_1\ge\cdots\ge a_k\ge2$.

## Weakest steps

1. **Empty list and subtraction.** The empty product is one. Thus an empty
   solution would need $n=0$ or $1$, since $n!\ge2$ for $n\ge2$.
   Both give truncated $n-1=0$, so the strict test would be $0<0$.
   For a nonempty solution the head is at least two. Its strict upper
   bound forces $n\ge4$, where natural subtraction is ordinary subtraction.
   This also rules out any effect of allowing zero as a natural.
2. **Ordering and multiplicity.** Pairwise comparison in list order implies
   every adjacent inequality. Conversely transitivity gives every earlier
   versus later comparison from the adjacent ones. Weak comparison permits
   ties. Mapping factorial and taking the list product counts every
   occurrence, even when two values agree. On such a nonempty ordered list,
   the universal entry test is equivalent to the lower bound on the last
   entry. The strict head test excludes $a_1=n-1$.
3. **Total finiteness.** Send a written tuple to its first coordinate and
   the list of the remaining coordinates. Reading the list in order and
   taking its length recovers that tuple, including $k$. The first two
   checks show that this map and its inverse preserve membership. Thus
   finiteness transfers both ways. A singleton list is harmless even under
   a convention requiring two factors, since $2\le a_1\le n-2$ implies
   $a_1!<n!$.

## Strongest attack

I tried to produce infinitely many codes for a single factorization by
appending units, then to recover a zero-length code through the default
head. For instance, $4!=3!2!2!$ illustrates the danger of relaxing the
strict upper endpoint. A valid repeated-factor example is
$9!=7!3!3!2!$, which can be padded by arbitrarily many copies of
$1!$ if the entry bound is omitted. The displayed theorem comment omits
the lower bound, but the membership test in `S` rejects both zero and one
at **every** position. The empty case fails by the first step above.
There is no additional coding freedom.

## Checklist

- **Quantifiers and scope.** Exact. One finite set contains all lengths and
  all $n$. There is no almost-all qualification or discarded exceptional set.
- **Circularity and termination.** Clear. The bijection uses no assumption
  of finiteness and requires no terminating search or inductive hypothesis.
- **Model and conventions.** Exact by the two inverse maps. Neither an
  averaged system nor a relaxation replaces the equation.
- **Finite and statistical overreach.** Absent. Examples test endpoints
  only. There is no inference from sampling, density or averages.
- **Uniformity.** Exact. No fixed-length bound is extrapolated to the union.
- **Extremal conclusions.** Inapplicable. No maximum length, sharp bound
  or enumeration of the solutions is claimed.
- **Consequences and composition.** Complete. The problem, claim and result
  ask for the same finiteness. The tuple transfer needs no extra hypothesis.
- **Computation.** Inapplicable. No numerical enclosure, iteration cap,
  executable test, failure exit or input range supports the conclusion.
- **Reproduction.** Inapplicable. No rerun assertion, cached result or
  computational gate is used.
- **Source and verdict fidelity.** The comparison uses the supplied
  statements and the definition reached by the target. No prior ruling
  or external attribution is relied on.

## Premises and limits

The only conventions used are the ordinary natural, list, factorial,
product and set-finiteness meanings of the notation imported from
`Mathlib`. These operations are defined independently of the target. There
are no local theorem premises, standing dependencies, batch order or
external theorem applications. I examined statements only. The imported
library, build inputs, proof and replay were outside the read set.

## Verdict

**refutation-failed** for `Erdos373.erdos_373`. It covers the full result,
claim and problem in both directions. This verdict concerns statement
fidelity only.
