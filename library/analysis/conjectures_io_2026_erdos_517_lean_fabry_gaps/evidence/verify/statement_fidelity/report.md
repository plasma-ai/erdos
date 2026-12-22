---
name: analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/evidence/verify/statement_fidelity/report
title: "Problem 517 statement fidelity"
desc: |
  Review for Problem 517. The review covers the full affirmative answer when
  the powers enumerate the nonzero Taylor coefficients. It excludes lists with
  canceling repeated powers.
created: 2026-12-22T03:40:25Z
updated: 2026-12-22T03:40:25Z
---

# Problem 517 statement fidelity

***

## Subject and independence

Frozen 2026-12-22 03:30:50 UTC. Examined 2026-12-22 03:31:30 UTC.
The question is whether `Bounty.target` states the affirmative result and
covers the entire problem. The source card is
`library/analysis/conjectures_io_2026_erdos_517_lean_fabry_gaps/`.
The frozen inputs were

- `evidence/assets/comparator/Challenge.lean` under that card, module
  `Challenge`, lines 25 and 29–32, and the adjacent `comparator.json`
  selecting `Bounty.target` alone.
- `target.md` under that card, Statement, lines 20–24.
- `wiki/problems/analysis/E0517/_index.md`, Statement, lines 24–26, and
  `wiki/problems/analysis/E0517/claims/2026_12_07_jordan.md`, Claim,
  lines 33–40.
- The supplied source metadata type for `Erdos517.erdos_517`. The extraction
  identifies the selected declaration at line 9040 of the unwrapped
  submission.

I was the independent statement reviewer (GPT-6), in a fresh context
without authorship, collaboration or prior work on this subject. The
assignment allowed two isolated problem packets. For this review I read
the unchanged excerpts listed above, the challenge, the selector and
the supplied `docs/verification.md` contract. The license was allowed and
unused. I used no mathematical input from the other packet and saw no
working tree, advocacy, sibling verdict or outside search result.

## Comparison and attempted refutations

**Polarity and quantifiers.** For any complex-valued function on the
complex plane and any natural exponent sequence satisfying `HasFabryGaps`,
take any complex coefficient sequence, nonzero at every index. If the
displayed monomials sum to that function at every complex argument, then
every complex value has infinitely many distinct preimages. Implicit
binders are universal. The final value is independent of the variable in
the summation hypothesis. Infinitude concerns a set of points, so a
single root of high multiplicity cannot count repeatedly. The forward
direction of `True ↔ P` yields all of this by applying it to truth. The
reverse direction adds no constraint. This matches the supplied type
with the challenge's interpretation of its named gap predicate.

**Limit and indexing.** The two clauses of `HasFabryGaps` require strict
increase and eventual passage above every real threshold by the real
quotient. Neither arbitrarily large subsequence values nor mere growth
of the exponents suffice. Division at index zero has no effect on the
tail. Relabeling index $j$ by $k=j+1$ preserves every monomial and
multiplies the positive-index quotient by $j/(j+1)$, which tends to one.
This works in both directions and retains any constant term.

**Convergence.** I tried to separate ordinary convergence from the
unordered finite sums of `HasSum`, and pointwise equality from entirety.
For any $R>0$, ordinary convergence at $2R$ bounds the individual terms
there by some $M_R$. Throughout $|z|\le R$ their absolute values are at
most $M_R 2^{-n_j}\le M_R 2^{-j}$ by strict increase. This gives absolute
convergence, hence the same unordered sum, and uniform convergence on
each disk. The locally uniform limit of these polynomials is entire.
Conversely, initial segments are cofinal among finite index sets, so
`HasSum` gives ordinary convergence to the specified value. No extra
analytic hypothesis or exceptional point is needed.

**Missing convention in the problem sentence.** The claim and result
explicitly enumerate increasing nonnegative integer powers. The problem
sentence leaves this implicit. Even distinct powers listed out of order
would suffice. For any $L>0$, eventually $n_k\ge Lk$, so the number of
terms of degree at most $x$ is at most $K_L+x/L$ for a fixed $K_L$.
Thus the count is $o(x)$ and the sorted degrees still have degree divided
by rank tending to infinity. The convergence bound above holds eventually
using $n_k\ge k$, so sorting preserves the sum.

If repeated powers with cancellation are allowed, the bare wording has
a counterexample. Start at $k=1$ with $z$. For every $j\ge1$, at indices
$2j,2j+1$ put respectively $z^{d_j}/d_j!$ and $-z^{d_j}/d_j!$ with
$d_j=(j+1)^2$. All coefficients are nonzero, the ratios tend to infinity
and the series converges absolutely everywhere by comparison with the
exponential series. Its sum is $z$, with exactly one preimage per value.
This breaks the unrestricted reading and violates `StrictMono`.

## Verdict and limits

**`Bounty.target` matches the claim and result in full.** It gives the
full affirmative answer under the power-series convention that the listed
degrees enumerate the nonzero Taylor coefficients. The problem sentence
alone does not rule out the cancellation example. An unqualified extension
to arbitrary lists of monomials would be false.

This focused comparison assumes the usual Mathlib meanings of the imported
notation. The metadata excerpt names the gap predicate without its body.
I assessed the body in the challenge. I did not inspect a solution,
establish equality with external definitions, check a proof, build or
replay Lean, grade the report or assign a tier.
