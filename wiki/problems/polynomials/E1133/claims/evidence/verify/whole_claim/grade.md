---
name: problems/polynomials/E1133/claims/evidence/verify/whole_claim/grade
title: "Grade of the written proof report for Problem 1133"
desc: |
  Grade for Problem 1133. The proof gives the qualitative obstruction, with
  repetitions allowed among the nodes. It gives no numerical error bound.
created: 2026-12-22T02:43:23Z
updated: 2026-12-22T02:43:23Z
---

# Grade of the written proof report for Problem 1133

***

**PASS**. I uphold **refutation-failed** for Proposition 3.1 and
**refutation-failed** for the full statement of Problem 1133 in
Theorem 1.1. The report establishes the strict density inequality in
the precise case the deduction needs, including the critical endpoint.

## Subject and independence

I graded `report.md` on 2026-12-22 at 02:42 UTC as an independent
mathematical grader (GPT-6). The subject frozen at 02:32:20 UTC includes
the Statement in `wiki/problems/polynomials/E1133/_index.md`, the
Claim in `wiki/problems/polynomials/E1133/claims/2026_04_29_chojecki.md`,
and the sections “Bernstein space premises and finite assertion” and
“Written deduction of Proposition 3.1 and Theorem 1.1” in `subject.md`.

I worked in a fresh, isolated context. I had no part in authorship or
in the independent refutation review (GPT-6). My allowed and actual
reading was `verification.md`, `subject.md` and `report.md` in each
of the Problem 1133 and 1040 packets. The reviewer records reading only
the first two files in each packet, with the subject unchanged and
without author deliberations or earlier verdicts. I find no evidence
of excluded exposure. Problem 1040 supplies no premise here.

## Finite obstruction

**PASS**. Negation fixes $C$ and supplies, for each $L,\eta$, a list
admitting every label vector in $[-1,1]^L$ with norm bound $C$.
Opposite labels exclude ties and force separation at least $2/C$.
If $C<1$, even a single label one is impossible.
I checked the strip estimate by the quadrant growth bound followed by
the bounded half-plane principle. In the derivative calculation the
residues at $a_k=\pi(k+1/2)$ have coefficient $(-1)^{k+1}/a_k^2$.
The residue at zero and the test with sine give the asserted constant
one, also for complex functions.

The same maximizing index gives both a tail of length tending to
infinity and the required upper bounds on its coordinates. Fixing the
limiting positions before choosing data is essential. The common strip
bound gives compactness for each data sequence, and the derivative
bound makes the moving-node error vanish. Thus a single separated set
admits all bounded real data with the same bound for unit data.
Two interpolations suffice for the complex data in Definition 2.1.
The first $k+1$ points lie in $[0,\pi k]$. This only forces $D^+\ge1/\pi$,
so a non-strict necessity theorem would leave a gap.

## Checking the strict endpoint

I checked the report's independent exclusion of equality. A common
minimum spacing bounds counts on compact intervals and the endpoint
error in translation averages before division by length. Limits of
the translated sets retain interpolation by finite prescriptions and
compactness. The limiting law has intensity $\rho$. In particular
$\Pr(d<u)\le2\rho u$ for $0<u<1$, so $\log(1/d)$ is integrable.
Jensen's upper bound on $J_R$ has expectation $O(\log R)$, while its
exact mean is $2R(\rho-1/\pi)$. If $\rho\ge1/\pi$ equality follows.
For any invariant event of probability strictly between zero and one,
the same upper bound holds after conditioning on the event or its
complement. Both conditional intensities must equal $1/\pi$ since
their weighted average does. No ergodicity assumption enters.

The three cases for the real space of vanishing functions exhaust the
possibilities. Compactness of norm balls for local uniform convergence
and closed evaluation conditions
justify the measurability tests in the report.

- With two independent members, stationarity excludes a common zero
  at the origin almost surely. Division of the cancelling combination
  at $w$ preserves the prescribed zeros and gains a factor $1/R$ on
  large circles. Applying reverse Fatou to $J_R/\log R$ gives a mean
  upper limit at most $-1$, contrary to conditional mean zero.
- In dimension one, division excludes multiple zeros at the nodes.
  The sign test first bounds a sum weighted by $1/|h'(\lambda)|$.
  Each weight is at least one. If the half-height set were unbounded,
  sending one evaluation point to infinity for each finite sum would
  force summable reciprocal distances. The event of such summability
  has zero probability by the conditional intensity and bounded counts
  per unit length. A bounded half-height set containing an interval
  also contradicts stationarity by averaging its length fraction.
- In dimension zero, uniqueness gives the absolute cardinal sum bound
  by testing finite sign data. Translation and nonnegative integration
  give expected total $L^1$ norm at most $2AC$ in the window. The sinc
  remainder has norm at most $C/A$, so a cardinal function in that
  window has the claimed nonzero evaluation. The contour damping poles
  lie in the opposite half-planes. Hence the boundary integrals vanish,
  and the Poisson kernels after multiplication by $|y|$ tend along each
  nonreal ray to a constant independent of the integration variable.
  This gives the decay needed for Jensen's bound to tend to $-\infty$.
  The logarithmic angular singularity is integrable. The window norm
  sum and $\log(1/d)$ give an integrable bound independent of the
  chosen node, justifying both reverse Fatou steps.

This proves the necessary strict inequality for the uniform real-data
interpolation obtained above, which suffices for the contradiction.

## Polynomial conclusion

**PASS**. Put $D=(1+\eta)L$. The number of good full blocks minus
$\epsilon n$ is at least
$$
\frac{\eta-\epsilon(1+D)}{D}\,n-1-\frac1D .
$$
This accounts for both the incomplete block and rounding the scale
upward. The proposed strict bound on $\epsilon$ makes the surplus
positive uniformly for large $n$. The polynomial composed with the
scaled cosine has frequencies of modulus at most $m/M<1$ and the
required real-line norm if the original maximum is at most $C$.
The substitution preserves the endpoint values. Each good block then
costs a distinct missed index even with repeated nodes. More than
$\epsilon n$ misses exclude equality at the match threshold. The
chosen labels work simultaneously for all real and complex polynomials.

## Contract and limits

The report preserves both statements' quantifiers and conventions,
addresses every checklist item and tests the critical failure modes.
The estimates and strict necessity precede Proposition 3.1, which
precedes Theorem 1.1. No pending local premise or computational test
enters. The grade covers the supplied written proof and the independent
derivation of the needed analytic facts. It does not verify the original
draft or references [1] and [5], the general complex-sequence reduction,
or the converse of the stated interpolation criterion.
