---
name: problems/primes/E1212/claims/evidence/verify/whole_claim/grade
title: "Problem 1212 — grade of the written proof review"
desc: |
  Grade for Problem 1212. The assessment covers Theorem 1.1 and its
  application to the question.
created: 2026-12-22T05:06:36Z
updated: 2026-12-22T05:06:36Z
---

# Problem 1212 — grade of the written proof review

***

Graded 2026-12-22 05:04:31 UTC by an independent grader (GPT-6).

**PASS** for the review in `report.md` beside this grade, both for the
full statement of Theorem 1.1 and for its affirmative answer to Problem
1212. I sustain **refutation-failed** for each within the external premises
specified below.

## Subject and independence

The freeze of 2026-12-22 04:56:46 UTC covers the Statement and Formulation
in `wiki/problems/primes/E1212/_index.md`, the Claim in
`wiki/problems/primes/E1212/claims/2026_09_06_li.md` and the cited
6 September 2026 edition of *Infinite paths in the composite-restricted
visible lattice*, Theorem 1.1 and proof through §7. The report identifies
the external edition, source path and line ranges. I used only the frozen
`subject.md`, `li.tex.txt`, `verification.md` and `report.md`. I graded
in a fresh context and took no part in authorship or review.

The independent reviewer (GPT-6) records a separate fresh context, a
refutation charge, the permitted and actual reading, unchanged inputs,
and no excluded exposure. The supplied material contains the mathematical
subject and its premises without advocacy or previous verdicts. I found
no independence or subject defect.

## Contract and mathematical checks

The report restates the quantifiers, graph and direction convention,
addresses all ten checklist items, rederives three vulnerable steps and
tests a direction-dependent choice of obstruction. It records assumptions,
reading depth, witnesses and explicit verdicts. I traced the argument and
consequences without finding any native claim dependency. No computation,
rerun, batch order or prior-cycle material enters this written proof.

* The two sieve errors are uniformly negligible even at the minimum
  interval length. The integer-count error grows as $N^{1/10+o(1)}$
  against a main term at least of order $N^{9/10}/(\log z)^2$.
  The full-block average supplies at least $50u^2$ choices against
  $r=8u^2+O(u)$. Their separation by less than $z$ precludes a shared
  prime. The support construction accounts for the entire block. Scaling
  the gap bound by the extra prime costs $O(\ell^9(\log\ell)^5)$,
  strictly smaller than the available $\ell^{11}$ on each side.
* Between the last lower and first upper visits, a star step cannot
  bypass either safe column. The resulting distinct primes divide one
  evaluation of a nonzero polynomial, even for deficient interpolation
  rank. Indeed the minor deleting the extra column is nonzero. Since
  $r/u\ge 2d$, the logarithmic margin of at least $d\log N$ dominates
  the $O(L^4)$ coefficient and evaluation overhead. Negating the variables
  preserves the height.
* The exceptional intervals cover the real parts of all roots of every
  possible leading form at each scale. Their measure is summable
  because $j/\log j$ eventually dominates
  every fixed power of $\log j$. Outside their limsup, the independent
  lower bound $\rho_N^d\ge N^{-1/4}$ contradicts the lower-degree
  contribution of at most $N^{-1/2}$. This also handles a constant leading
  form. There is no need to fix the polynomial before the direction.
* The boundary parity and shifted-ray arguments justify both crossing
  alternatives, including diagonal steps only on the bad side. Restricting
  crossings to an overlap by first and last visits works without
  monotonicity. The interscale bridge has width $2h_j+1$ exceeding
  $(2N)^{9/10}$ at the larger scale. Unbounded reach gives arbitrarily
  long simple paths from one vertex. A ray in their union leaves every
  finite collection of early pieces, so the ratio limit holds along the
  entire ray. The direction interval has positive measure. This supplies
  the required escaping path with both coordinates above one and a
  composite coordinate at every site. Transposition and the excluded
  diagonal also give an infinite component on each side after any finite
  deletion.

## Limits

The two §3 qualifications are genuine and harmless. Negative $h$ breaks
the displayed estimate already at $h=-1$, but only positive primes and
their products are substituted. The report’s $N=2pq$ example can attain
the lower endpoint since $z(2M)/z(M)\to1$. The needed bound is
$t\ge N/2>2z$, sufficient for a proper divisor. Neither issue changes
the claim or requires an additional premise.

The grade uses the stated prime number theorem, Mertens product and §2
uniform Jacobsthal bound for arbitrary prime sets as supplied external
premises. The report checks the derived estimates and the specialization
to all block primes. It gives direct arguments for the measure and tree
steps. The original literature behind the estimates was outside the
reading set, so this grade does not authenticate its wording or proofs.
The historical prime route, monotonicity and bounded runs are outside the
conclusion.
