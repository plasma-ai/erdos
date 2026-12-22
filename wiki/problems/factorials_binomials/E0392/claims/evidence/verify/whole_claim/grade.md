---
name: problems/factorials_binomials/E0392/claims/evidence/verify/whole_claim/grade
title: "Problem 392 — Grade of the written proof review"
desc: |
  Grade for Problem 392. The quantitative reconstruction proves the asymptotic
  with a square cap. It does not cover the greedy algorithm.
created: 2026-12-22T01:06:28Z
updated: 2026-12-22T01:06:28Z
---

# Problem 392 — Grade of the written proof review

***

**PASS.** I sustain the **refutation-failed** verdict in [report.md](report.md).
The reconstruction proves the requested minimum for positive integer
factors bounded by $n^2$ and the corresponding asymptotic for bound $n$.

## Scope and independence

I examined the report on 2026-12-22 at 00:59 UTC as the independent
mathematical grader (GPT-6). I worked in a fresh, isolated context and
had no part in the authorship or review. My allowed and actual reading
comprised only the respective copies of `verification.md`, `subject.md`
and `report.md` for Problems 392 and 267. Neither result supplies a
premise for the other.

The independent mathematical reviewer (GPT-6) records a fresh context,
no involvement in constructing the proofs, only the two frozen subjects
and verification instructions as inputs, and no excluded exposure. The
report identifies the Statement in
`wiki/problems/factorials_binomials/E0392/_index.md` and the opening
asymptotic and Submission note in
`wiki/problems/factorials_binomials/E0392/claims/2026_01_03_tao.md`.
I checked the question and scope against [subject.md](../../assets/whole_claim/subject.md), frozen
2026-12-22 at 00:54:48 UTC. The assessed proof is the quantitative
reconstruction on lines 81–116. Positivity is specified in that scope
and matters because an upper bound alone would allow $-n!$ and $-1$.

## Grounds for the grade

- The open left endpoint gives $M\lceil n/M\rceil$ initial factors
  and waste at most $2n/M+2$. Counting multiples by subtracting floors
  handles exact endpoint hits. Summing the absolute errors over powers
  bounds the number of prime copies to correct, including repeated powers.
- The report tests a genuine risk to the second term. Restoring each
  small cofactor separately could cost order $n$ in log waste. For
  $n>M^4$ each deletion removes exactly one prime above $n/M^2$, leaving
  a cofactor at most $M^2$. When another cofactor cannot fit, the current
  product exceeds $n/M^2$. Thus all but at most one product cost at most
  $2\log M$ each. Packing preserves every small-prime valuation, and each
  subsequent correction changes just one valuation. The large primes
  have no higher powers up to $n$, so appending their required copies
  gives exactly $n!$.
- With $\pi(x)\le Cx/\log x$, the first powers cost at most
  $2C(M+1)n/M^2\le3Cn/M$. Higher powers cost
  $O_M(\sqrt n\log^2 n)$, and packing and large primes together cost
  $O_M(n/\log n)+O(\log n)$. For fixed $M$ these latter costs are
  $o(n)$. The minimum waste $W_n$ is nonnegative and independent of
  $M$, so $\limsup W_n/n\le(2+3C)/M$ for every $M$ proves $W_n=o(n)$.
- The minimum exists because the list from $1$ through $n$ is feasible.
  A length $t$ has waste $t\log n-\log(n!)$ under cap $n$. Pairing an
  optimal list and sorting gives at most half its length plus $1/2$
  under cap $n^2$. The independent lower bound $\log(n!)/(k\log n)$
  under each cap $n^k$ matches the upper bound to $o(n/\log n)$.

The report meets the whole-claim contract. Its checklist and attacks
cover all sufficiently large integers, both minima, the order of limits
and exact feasibility. The integral comparison and binomial coefficient
bound prove the two estimates used. No native claim, unverified external
premise or computation is needed. The grade excludes the separate greedy
decomposition, the original sketch as a standalone proof and source history.
