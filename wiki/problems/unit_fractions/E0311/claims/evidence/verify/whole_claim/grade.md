---
name: problems/unit_fractions/E0311/claims/evidence/verify/whole_claim/grade
title: Problem 311 — grade of the written proof review
desc: |
  Grade of 22 December 2026. PASS for the full written deduction with
  the external premise and the indicated limits on imported definitions.
created: 2026-12-22T05:12:08Z
updated: 2026-12-22T05:12:08Z
---

# Problem 311 — grade of the written proof review

***

**PASS** for [report.md](report.md), whose verdict is **refutation-failed**.
The independent grader (GPT-6) examined the review on 2026-12-22 at 04:51:54 UTC.
The independent reviewer (GPT-6) examined the subject on 2026-12-22 at
04:48:47 UTC. The freeze was 2026-12-22 at 04:37:38 UTC.

## Scope and independence

I graded the full written argument in §§1–5 of the edition of
`paper/reciprocal-gap.md` identified in the report, against the Statement in
`wiki/problems/unit_fractions/E0311/_index.md` and the Claim in
`wiki/problems/unit_fractions/E0311/claims/2026_12_18_astra.md`.
This includes both minima, Lemma 1 and the answer to the question.

I was separate from the author and reviewer, with a fresh context and no
role in preparing either text. I read only the assignment, verification
contract, report, frozen paper, tower statement and six source extracts.
The reviewer's account of isolation and actual reading agrees with the
assignment. I found no advocacy, previous ruling or other excluded
material in the review inputs. The report identifies its subject,
conventions, edition, assumptions and reading limits. Its restatement
preserves the quantifiers. All ten checklist items have reasoned verdicts.
The three rederivations and attempted counterexamples address the essential
deductions. There is no computation to reproduce, native claim to check
for standing or batch order to resolve.

## Checks supporting the grade

I checked [AV] against the declaration of
`Arithmetic.V.SharpForm.towerCondition_5` and its predicates in the
16 December 2026 readable edition identified in
`library/number_theory/sutherland_2026_verification_alpoge_anonymous_claude/erdos_311_tower_condition_5.md`.
The exception is on the base alone. The other branch quantifies over
functions of the places, with nonvanishing required for every determinant.
The height sum is also on the base alone. At $n=t,d=1$ the fixed bound
is $E=T_4(2^{10^4(t+2)^3}(\beta+1))$.

On the ordinary rational interpretation, the real place has weight one
and the discriminant is one. For coprime $a,b$ with $b>0$, the finite
terms of the logarithmic height of $a/b$ sum to $\log b$, since only
denominator primes contribute. Adding the real term gives
$\log\max(|a|,b)$. Thus the height bound used for nonzero integers is
exact. In the supplied local sum the test for a nonunit is existential
over the list. Its charge at $p$ is one $\log p$, since the residue
field has size $p$.

Each equation uses its own auxiliary, with identity auxiliary Jacobian
and tangent derivative $a\delta_{sj}-b\delta_{sk}$. One fixed $\beta$
covers the finite inventory, the coefficient sums and $t$. The bounded
integer exceptions form a finite family, and adjoining the nonzero graph
forms to their product keeps it nonzero. Off that zero set expansion at
the pivot gives $v_k^{t-1}/(x_k\prod_{j\ne k}Y_j)$. With unit pivot its
net contribution is at least $(t-2)\log p$. Using the base list at
every prime dividing $Q_T$ instead loses at most
$(t-2)\log Q_T$ in aggregate, since base contributions are nonnegative.
This independently suffices for the paper's weaker bound. The reviewer's
odd-coordinate test at $p=2$ indeed gives $-\log 2$ with the nonunit
pivot, testing a genuine risk in the direct estimate.

For $N\ge2J^2$, the primes above $U=\lfloor N/J\rfloor$ through
$N$ occur once in $L_N$ and avoid $L_J$. The signed numerators
therefore reduce modulo each prime to a common scalar times their label
vector. If the labels all vanish, every numerator is divisible by the
prime. Only nonzero numerators enter Lemma 1. For $p\le U$ the exponent
in $L_N$ is at most $2e+1\le3e$, where $e$ is its exponent in
$L_U$. The binomial valuations bound each dyadic increase of
$\log L_m$ by $2m\log2$. These estimates justify the discarded
weight $3B_0N/J$.

At fixed $\eta$ the excess in (1) is at least
$((t/2+2)\eta-3B_0)N-C>0$ eventually. Scaling every witness by the
same $L_N$ makes distinct errors yield distinct grid nodes. Repetitions
are allowed in tuples, so interpolation on the entire Cartesian power
forces at most $D=\deg P$ values. With $m=D+1$ and $\eta=c/4$,
convergence puts the $m$ test values in disjoint intervals of radius
$cb/4$ above the threshold, a contradiction.

The residual construction stays strictly positive, even at equality
with $1/N$, and every excluded nonzero error is at least $1/N$.
Thus both minima agree. Taking logarithms gives exactly the proposed
limit equivalence, excluding every finite $c>0$ while leaving the
lower limit and convergence to zero undecided.

## Limits

This grade relies on [AV] at statement depth with the standard rational
height and place conventions. The extracts do not define all imported
symbols, including `logHeight₁`. Neither the match of those implementations
to the conventions nor the proof of [AV] was independently certified.
The grade covers no build, formalization, historical attribution or
comparison with an unavailable external formal target.
