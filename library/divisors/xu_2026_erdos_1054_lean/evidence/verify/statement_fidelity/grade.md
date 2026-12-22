---
name: divisors/xu_2026_erdos_1054_lean/evidence/verify/statement_fidelity/grade
title: "Problem 1054 — Grade of the statement fidelity review"
desc: |
  Grade for Problem 1054. The universal density-one conclusion uses a separate
  target. The comparison distinguishes ordinary and odd density and the
  convention for missing representations.
created: 2026-12-22T03:06:45Z
updated: 2026-12-22T03:06:45Z
---

# Problem 1054 — Grade of the statement fidelity review

***

**PASS.** I accept the **refutation-failed** verdict in `report.md` for all
21 registered statements. Together they cover the full three-part problem
and the supplied Claim under the conventions below. The decisive declaration
for the stronger third answer is `limsup_on_every_density_one`. The two
numbered third answers alone leave the set outside the limit.

## Subject and independence

I examined the report on 2026-12-22 at 02:30 UTC as an independent
mathematical grader (GPT-6). I had no part in writing the subject or the
report and no earlier work relying on either. I used a fresh, isolated
context. The statement reviewer (GPT-6) records a separate fresh review
beginning at 02:24 UTC, independent of authorship, with the frozen inputs
unchanged and no excluded exposure. The report's reasoning is supported by
those inputs. I found no indication of contamination.

My allowed and actual reading consisted of `verification.md`, `subject.md`
(Registered targets, Statement, Formulation and Claim), `Challenge.lean`
(the module header, four definitions, target descriptions and types), and
`report.md` (the review graded here). The subject was frozen on 2026-12-22
at 02:23 UTC. It identifies registry entry `PALOMAR-2026-10-05-000005-v1`
and archive member `erdos-1054/Challenge.lean` in `linrock/math-proofs`.
All declaration names below belong to `Erdos1054.Palomar`. I received no
excluded material and consulted no other source or judgment.

## Independent checks

### Minimum and exceptions

The outer witness minimized by `f` is the modulus. For a positive modulus
with $t$ positive divisors, the first $k\ge1$ terms contribute exactly the
first $\min(k,t)$ divisors because later terms are zero. Here $t\ge1$, so
padding preserves the nonempty prefix condition in both directions.
The empty divisor list at modulus zero produces only zero. Hence $f(0)=0$
and, for positive inputs, a zero result means no positive modulus works.
Allowing arbitrary negative moduli with positive divisors would leave no
least modulus even for $1$.

`f_undefined_at_2` and `f_undefined_at_5` give exactly the two stated
zero values. A prefix of actual divisors has sum $1$ at length one and
at least $6$ at length three or more. At length two the sum is $1+p$
for a prime $p$, since a composite second divisor has a smaller divisor
greater than one. Neither $2$ nor $5$ has this form. The report makes no
exhaustiveness claim.

### The quantifier in the third answer

`HasDensityOne` uses $[0,b)$ with denominator $b$. Setting $b=X+1$
gives the closed interval through $X$, and changing the denominator to
$X$ changes the quotient by at most $1/X$ for $X>0$. A density-one set
is unbounded, so its ordered subtype tails are cofinal with numerical
cutoffs. For positive indices the ratio is finite and nonnegative.
Little-o means convergence of that ratio to zero. Infinite extended-real
limsup means ratios above every finite bound in every tail.

- `answer_i` and `official_answer_i` deny global little-o.
  `answer_ii` and `official_answer_ii` deny its existence on a density-one
  subtype. The equivalences with false preserve the full negations.
- `answer_iii` and `official_answer_iii` use the global ratio sequence.
  The equivalence with true preserves the assertion. Taking all naturals
  supplies the unused density witness and also proves the existential
  restricted reading. Conversely unbounded ratios on a density-one
  subtype occur arbitrarily far out in the full sequence.
- `limsup_on_every_density_one` binds the ratio index to each such set.
  `odd_subtype_limsup` binds it to the surviving odds whenever the number
  of missing odds through $X$ is $o(X)$. Every density-one set qualifies,
  and $X/2+O(1)$ odds survive up to an $o(X)$ loss. Those witnesses give
  the universal assertion, which excludes little-o on each such set,
  including all naturals. It also settles the conjunctive reading because
  the almost-all little-o clause fails.

I strengthened the report's sparse-square test. Take $g(n)=n^2$ on
powers of two from $4$ onward, $g(2)=g(5)=0$, and $g(n)=n$ elsewhere.
All six numbered answer forms and both exceptional values hold for $g$.
Yet deleting those powers costs only $O(\log X)$ inputs and leaves the
ratio eventually one. This separates the logical forms even with both
negative answers imposed. It cannot defeat the separate universal target.
For the actual definition, arbitrarily large positive ratios must occur
at represented inputs, independently of how common the missing inputs are.

### Quantitative conclusions

All four odd bounds count $n\in S$ with $n$ odd and $f(n)>An$, normalized
by $X$ over all naturals through $X$. They take real $A\ge1$ and
`HasOddDensityOne S`. Removing $o(X)$ odds changes the normalized count
by $o(1)$. In particular the full set recovers the Claim.

- `quantitative_odd_sharp_second_moment_logarithmic_endpoint` gives lower
  density at least $c/[A^3(1+\log A)^4]$ with one $c>0$ for all $S,A$.
  `quantitative_odd_sharp_second_moment_logarithmic_endpoint_eventual_count`
  gives the corresponding count bound times $X$ for all $X$ beyond a
  cutoff depending on $S,A$. Halving the first constant suffices for
  this transfer. Deleting an arbitrary initial interval rules out a
  common cutoff over $S$.
- `quantitative_odd_almost_full_three_plus_epsilon` allows $c$ to depend
  on each real $\varepsilon>0$ for exponent $3+\varepsilon$.
  `quantitative_odd_pure_power_six` gives exponent six, consistent with
  $\varepsilon=3$. The logarithmic factor divided by $A^\varepsilon$
  is bounded on $[1,\infty)$ for each such $\varepsilon$. No optimality
  follows. For each fixed $A$ a positive lower bound supplies unbounded
  witnesses without exchanging limits.
- `small_ratio_count_le_cubic` bounds the count of $0<f(n)\le\delta n$
  by $C\delta^3X$ with one $C>0$ for every real $\delta>0$ and natural
  $X$. The count vanishes at $X=0$ and includes $1$ at $X=\delta=1$.
  `small_ratio_upper_density_le_cubic` gives the corresponding limsup
  bound. `littleO_on_subtype_imp_represented_density_zero` concerns
  absolute density of represented members of any subset. On an infinite
  such set satisfying little-o, only finitely many represented members
  escape the count for each fixed $\delta$. Letting $\delta$ decrease
  after taking the upper limit forces density zero. Finite sets already
  have that conclusion.

### Additional results

`f_sigma_le` uses the full divisor sum at every $n\ge1$ and gives
$0<f(\sigma(n))\le n$. For $n=k!$, $\sigma(n)/n$ dominates the first
$k$ terms of the harmonic series. Thus $N=\sigma(n)$ can exceed any
specified cutoff with $0<f(N)<\varepsilon N$ for any $\varepsilon>0$,
as `frequently_represented_small_ratio` requires. The positivity
condition prevents a missing value from witnessing zero liminf.

`cofactor_two_lower_density_eq_even_aliquot` and
`cofactor_two_upper_density_eq_even_aliquot` equate the respective lower
and upper densities of distinct proper-divisor sums from positive even
inputs and even outputs from arbitrary positive inputs. Only the output
is bounded by $X$. The input $2d$ has largest proper divisor $d$, so its
sum uses exactly the indicated prefix. The first range contains $1$ and
excludes $0$, while the second contains $0$ and excludes $1$. The report
correctly infers simultaneous existence and equality if either density
exists, without asserting existence or equality of the sets.

## Contract and limits

The report meets the statement review contract. Its restatement, three
derivations, counterexample and checklist address the actual quantifiers,
conventions, uniformity, extrema and logical consequences. The reasoning
uses no circular transfer, finite extrapolation, statistical inference or
computational evidence. No reproduction step or claim standing is needed
for these conditional implications.

The parameter ranges come from the challenge where the short Claim omits
them. For additional results the supplied descriptions are the only
comparison text. I assume the ordinary meanings of the imported operations.
I did not inspect their implementations, separate result pages, linked
sources, proofs, build inputs or replay records. This grade establishes
statement coverage only. It confers no proof acceptance or tier.
