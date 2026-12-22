---
name: divisors/guillabert_2026_crx_erdos_886/evidence/verify/statement_fidelity/report
title: "Problem 886 — Statement fidelity of the divisor bound"
desc: |
  Review for Problem 886. The target gives the full divisor bound with the
  stated interval convention.
created: 2026-12-22T03:07:51Z
updated: 2026-12-22T03:07:51Z
---

# Problem 886 — Statement fidelity of the divisor bound

***

## Subject and independence

An independent mathematical statement reviewer (GPT-6) examined the text on
2026-12-22 UTC, frozen at 02:58:24 UTC that day. The question is whether
`Erdos886.erdos_886` gives the complete proposed bound for positive divisors
in the specified open interval.

The allowed and actual read set for this problem was the supplied
`verification.md`, `subject.md` and `Challenge.lean`. The latter is the
[external statement file](https://github.com/max-otc/crx-erdos-886/blob/31d5dd97c997752523aa71c154dc4436db5a9fa8/Challenge.lean)
identified in the extraction. The relevant lines are 22–24 and 32–33. I
compared them with the supplied excerpts from these sources.

- `wiki/problems/divisors/E0886/_index.md`, lines 24–25 and 44–45.
- `wiki/problems/divisors/E0886/claims/2026_12_12_guillabert.md`,
  lines 24–27.
- `library/divisors/guillabert_2026_crx_erdos_886/erdos_886.md`, lines 17–20.

I worked in a fresh context, with no part in constructing the statement or
argument and no previous reliance on the claim. I read the unchanged frozen
material without outside search, author discussion or prior assessments.
The mathematical checks below use no proof or computation as evidence.

## Restatement and verdict

**`Erdos886.erdos_886` — refutation-failed.** The declaration gives a full
affirmative answer to the stated question. For every real $\epsilon>0$
there are a natural $K$ and a cutoff $N$ such that for every positive
integer $n\ge N$ at most $K$ distinct positive divisors $d$ of $n$ satisfy

$$
\sqrt n < d < \sqrt n + n^{1/2-\epsilon}.
$$

Both $K$ and $N$ may depend on $\epsilon$. The same $K$ controls the
entire tail for that $\epsilon$.

## Weakest points and attempted refutations

**Both endpoints at once.** Set $n=36$ and take
$\epsilon=\log 2/\log 36>0$. The interval has width $6/2=3$. Its endpoints
$6$ and $9$ are both divisors, and neither $7$ nor $8$ divides $36$.
Including either endpoint changes the count from zero. Both comparisons
in `Erdos886Divisors` are strict and the first compares the real power
with the divisor coerced to a real. To test that a genuine interior point
survives, take $\epsilon=\log(3/2)/\log 36$ instead. The width becomes
four, so $9$ is counted exactly once. These tests distinguish the actual
set even though changing endpoints by finitely many divisors could preserve
the asymptotic bound.

**Exponent and scale.** The auxiliary definition allows a real multiplier
$C$, which could make the interval empty. The theorem fixes it at one.
The type of $\epsilon$ is real from the argument position in the definition.
The two square-root exponents are explicitly real halves, and in the width
the subtraction of a real $\epsilon$ gives the real exponent $1/2-\epsilon$.
For positive $n$ these powers give precisely the displayed endpoints.
Truncating a negative exponent to zero would change the set. At $n=12$
and $\epsilon=1$, the gap from $\sqrt{12}$ to the divisor $4$ is less
than one but greater than $1/\sqrt{12}$, since $4\sqrt{12}>13$. Thus
a unit width would include $4$ and the stated width excludes it. The
expression also permits $\epsilon=1/2$, when the width really is one.

**Exceptional indices and constants.** A count that rose without bound
only at powers of two could obey a bound off a set of density zero. It
could also obey a bound chosen separately at every index. Neither reading
fits the declaration. The bound $K$ is chosen before the eventual quantifier
and `atTop` on the naturals requires every index from some point on,
including arbitrarily large powers of two. Conversely, no single $K$ for
all positive $\epsilon$ is demanded. A real eventual upper bound for a
nonnegative count can be rounded up to a natural bound, and a natural bound
is already a real one after coercion. This is precisely $O_\epsilon(1)$.

## Checklist

- **Quantifiers and scope — match.** Every positive real $\epsilon$ is
  admitted. The index type is natural from the first argument of the
  divisor definition. Raising the cutoff to at least one removes zero
  without changing the assertion.
- **Model and conventions — match.** For positive $n$, `Nat.divisors`
  contains the positive divisors of $n$ once each. Filtering the finite
  set retains precisely those passing both strict tests. The count involves
  neither divisor pairs nor multiplicities. Squares contribute no copy
  of their square root.
- **Uniformity — match.** Only $\epsilon$ is a free parameter when $K$ is
  selected. The interval has fixed multiplier one.
- **Extrema and boundaries — match.** An upper bound suffices. No optimal
  or effective $K$ is claimed. The boundary tests above address both strict
  inequalities and negative real exponents.
- **Consequences and composition — match.** The eventual cardinality
  bound is the entire question and claim. It supplies no bound for a varying
  $\epsilon(n)$ or a freely chosen interval multiplier.
- **Circularity and hypotheses — clear at statement level.** The filtered
  set is defined without a bound hypothesis. The only parameter condition
  is positivity.
- **Finite or statistical overreach — absent.** The examples discriminate
  between interpretations. No inference about the full tail uses a sample.
- **Computation and reproduction — inapplicable.** The checks are exact
  comparisons. No numerical certificate, executable test or replay result
  is relied on.
- **Source and verdict fidelity — limited to the listed excerpts.** The
  problem, claim and result page agree on the interval and the quantifiers.

## Premises and limits

I used the standard imported meanings of natural divisors, finite sets,
real powers, coercions and eventual truth at infinity. No local or external
theorem was assumed true. Imported implementations, build inputs and
elaborated terms were outside the read set. I did not inspect proofs, run
a replay or check the attribution or verbatim-copy claim in the file.
