---
name: integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/evidence/verify/statement_fidelity/report
title: "Problem 1101, first question — focused statement review"
desc: |
  Review for Problem 1101. The review covers the polynomial question and
  eventual growth beyond every fixed power under the positive integer
  convention.
created: 2026-12-22T03:22:07Z
updated: 2026-12-22T03:22:07Z
---

# Problem 1101, first question — focused statement review

***

## Subject and independence

Frozen 2026-12-22T03:06:07Z. Examined 2026-12-22T03:07:16Z. I was the
independent mathematical reviewer (GPT-6), in a fresh, isolated context.
I had no part in constructing the statements, proofs or comparison files.
I read only the supplied frozen extracts, the relevant parts of the
verification guide, the challenge, the comparator configuration and the
accompanying license. These were the allowed inputs. I saw no author
deliberations, other reviews or outside search results. The inputs remained
unchanged during the examination.

The question is whether the two selected statements express the reported
growth result and suffice for a negative answer to the polynomial question.
The frozen subjects are

- `wiki/problems/integer_sequences/E1101/_index.md`, Statement, lines 25–42.
- `wiki/problems/integer_sequences/E1101/claims/2026_12_13_kruer_kohlmeyer.md`,
  Claim, Covers and Depends on, lines 30–42.
- `library/integer_sequences/kruer_kohlmeyer_2026_good_sieves_require_superpolynomial_growth/`,
  specifically `superpolynomial.md`, Statement, lines 13–23, and
  `evidence/assets/comparator/Challenge.lean`, lines 28–74, with
  `evidence/assets/comparator/comparator.json`.

I used `docs/verification.md` for the focused review. The supplied task
metadata excerpt gives the displayed equivalence and counterexample mode.
The configuration selects `Bounty.Sieve1101.Finish.superpolynomial` and
`Bounty.target` in `Solution` against `Challenge`. I checked the types in
`Challenge` and their local definitions. I assume ordinary Mathlib meanings
and take the correspondence to the submitted declarations as a premise.
The excerpt alone cannot establish elaborated type equality. No proof,
build, replay, axiom audit or external source check enters this assessment.
There is no local theorem premise or computation to rerun.

## Sieve and indexing

I read the increasing sieve and survivors as positive integers, with
moduli at least two. An increasing enumeration starting at a first survivor
cannot enumerate all signed survivors, since negating the positive ones
gives an unbounded set below. Zero would make a reciprocal undefined and
one would leave no survivors. The formal domain is the naturals.

I tried to exploit Lean's total division and default values. A zero modulus
would have to be coprime to a later modulus greater than one, which is
impossible. If any modulus equals one, the finite products over all finite
sets containing that index vanish, so the infinite product and its real
inverse are zero. For each fixed `k` take a sufficiently large natural `x`
above `A u k`. The strict gap inequality would give `A u (k+1) < A u k`
for every `k`, an impossible infinite descent even if the enumeration were
arbitrary. Thus the lower bound on moduli follows independently of the
reported lemma.

Even allowing finitely many negative moduli with positive survivors cannot
hide a polynomial example. A strictly increasing integer sequence is
eventually positive. An odd number of negatives makes the upper prefix
inequality impossible for large positive cutoffs. With an even number,
sort the absolute values. Coprimality precludes repeats, units leave no
survivors, and only a finite prefix changes. Large prefix products agree
and divisibility is unchanged. Each negative modulus replaced by its
absolute value increases the inverse density factor, so the positive sieve
inherits the gap bound. This is a sufficiency argument for that reading.

For the positive convention put `v_i = u(i-1)` for `i ≥ 1`. Strict increase,
pairwise coprimality for all distinct indices and convergence of the
positive reciprocal series are exactly the first three clauses of
`IsGood`. Write `D` for the product of `1 - 1/v_i`. Since
`0 ≤ -log(1-z) ≤ 2z` for `0 ≤ z ≤ 1/2`, the log series converges absolutely.
Hence the product over finite subsets converges to a positive number,
and the product of the inverses equals `1/D`. No divergent-product default
can change the scale.

I also tested whether `Nat.nth` might run past a finite survivor set.
Choose `m` so the reciprocal tail is less than `D/2`. For `N` a multiple
of the first `m` moduli's product, inclusion-exclusion counts exactly
`N ∏_{i≤m}(1-1/v_i) ≥ ND` survivors in `[1,N]` of those moduli. Every
intersection uses the product as its least common multiple by coprimality.
The tail removes at most `N ∑_{i>m} 1/v_i < ND/2` more. Such `N` are
unbounded, so there are infinitely many survivors. Every modulus divides
zero. Thus `ASet` omits zero and `A u k` is precisely `a_{k+1}`.

## Cutoffs and gaps

The first `m` factors have product `P_m ≥ 2^m`, with `P_0 = 1`. For
`x ≥ 1` the natural supremum is the largest `m` with `P_m ≤ x`. It counts
factors including equality and tends to infinity. For `x > 1` the eligible
left endpoints form a finite nonempty set containing one. Bounding every
such gap strictly is equivalent to bounding its maximum strictly. The real
subtraction is the positive gap, and the next survivor may lie beyond
`x`. The eventual threshold follows the choice of positive real tolerance
and precedes the universal gap index. It is uniform over the gaps.

The strongest attempted discrepancy was a real cutoff just below a prefix
product. Rounding down can drop the final eligible left endpoint. Rounding
up to `q = ⌈x⌉` preserves exactly the condition `a_k < x`, but if `q` is
a prefix product, `t_q` can exceed `t_x` by one. It cannot exceed it by
more, since the products are distinct integers. Use the natural-cutoff
bound with tolerance `ε/2`. For all sufficiently large real `x` we have
`t_x ≥ (2+ε)/ε`, hence

$$
(1+\epsilon/2)t_q \le (1+\epsilon/2)(t_x+1)
                    \le (1+\epsilon)t_x.
$$

Multiplication by `1/D` preserves order and the original gap inequality
is strict. The reverse direction restricts real cutoffs to integers. This
proves equivalence with the full tolerance quantifier.

## Growth, logical polarity and scope

Lines 65–66 say that for every good `u` and each fixed natural `k` there
is a threshold, allowed to depend on both, beyond which `u n > n^k` at
every index. For one-based `v_i` use exponent `k+1`, since eventually
`(i-1)^{k+1} > i^k`. In reverse, `(n+1)^k ≥ n^k`. No common threshold
over powers is asserted.

At lines 69–71 let `E` denote existence of a good sequence and a fixed
natural exponent giving the displayed real big-O bound at infinity.
`True ↔ E` is equivalent to `E`, so the outer negation gives exactly
nonexistence, the counterexample polarity. The norms reduce to nonnegative
values. A bound `u n ≤ C n^k` becomes strict below `n^{k+1}` once `n > C`.
Conversely any eventually bounded exponent in the informal polynomial
bound admits a fixed natural upper exponent for `n ≥ 2`. A one-place
index shift changes the power bound by at most a constant factor there.
Initial indices, including zero and one, do not affect either conclusion.

I tested the stronger consequence on sparse indices. For any fixed `C,k`,
lines 65–66 at `k+1` exclude even an unbounded set with `u n ≤ C n^k`.
The target alone only excludes an eventual upper bound. The distinction
matters even for increasing functions. Set `r_1 = 2`,
`r_{j+1} = r_j^{j+1}` and `f(n) = n² + r_{j+1}` on
`r_j ≤ n < r_{j+1}`. The values at `r_j` defeat every eventual polynomial
bound, but `f(r_{j+1}-1) ≤ (r_{j+1}-1)^3`. This tests the quantifiers
only and makes no claim of goodness.

**Focused verdict.** The statements match the stated claim under the
positive sieve convention. The target gives the full negative answer to
the first question. The growth theorem supplies the additional conclusion
about unbounded sets of indices. Neither decides existence at subexponential
growth. For instance `exp(√n)` outgrows every power while its logarithm is
`o(n)`, a comparison of rates alone. This review establishes statement
fidelity only and assigns no tier or grade.
