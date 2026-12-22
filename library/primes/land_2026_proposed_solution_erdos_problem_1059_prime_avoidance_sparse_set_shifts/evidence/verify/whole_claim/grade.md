---
name: primes/land_2026_proposed_solution_erdos_problem_1059_prime_avoidance_sparse_set_shifts/evidence/verify/whole_claim/grade
title: "Problem 1059 — grade of the written proof review"
desc: |
  PASS for each refutation-failed verdict on 22 December 2026.
  The grader required no changes to the proof or its application.
created: 2026-12-22T05:33:55Z
updated: 2026-12-22T05:33:55Z
---

# Problem 1059 — grade of the written proof review

***

**PASS** for Theorem 1. **PASS** for Corollary 1 and its affirmative answer
to Problem 1059. I accept the [report](review.md)'s **refutation-failed**
verdict for each.

## Scope and independence

I examined `review.md` on 2026-12-22 at 05:04 UTC as an independent
grader (GPT-6). I had a fresh, isolated assignment and no role in authorship,
preparation of the extraction or review. I read only the report, the supplied
verification rules, the subject frozen at 2026-12-22 04:57:24 UTC and the two
specified source extracts. The reviewer (GPT-6) records a separate fresh
context, a charge to refute the whole proof, no contribution to the subject,
the allowed and actual reading, and no excluded exposure. The extraction
contains the mathematics and the necessary source statements. I found no
indication of an isolation breach.

The subject is the Statement in
`wiki/problems/primes/E1059/_index.md` and the Claim in
`wiki/problems/primes/E1059/claims/2026_09_05_land.md`, including the
5 September 2026 written argument, sections 1–5, pp. 1–7, in the edition
identified in the report. The restatement preserves the order of quantifiers,
the uniform threshold for each fixed function $K$, the endpoints, distinct
shifts, strict factorial cutoff and actual compositeness. The ten checklist
entries cover both conclusions and explain the inapplicable checks. The three
derivations, attack on multiplicities, test of the growth margin, separate
application and premise inventory meet the whole-claim contract. There is no
computational evidence to rerun and no native claim consumed by either proof.

## Checks supporting the grade

- **Lemma 1.** With the original reciprocal totient weights through
  $w=v^{1/4}$, each prime $z<q\le w$ divides the random divisor with
  probability $1/q$.
  The expected logarithm is at most $\log w+O(1)$, so at least half the mass
  has $d\le v$ eventually. After subtracting the unit and integrating from
  $z^{C_1}$ to $y$, the lower bound is a constant multiple of
  $(\log(\log y/\log z)-\log C_1)/\log z$, which tends to $1/100$ before the
  constant factor. The correction to each local weight is $O(q^{-2})$ and
  deletion costs $O(x^3/(z\log z))$. Thus $B$ stays bounded above and away
  from zero. The Euler product bounds the weighted sum over $d>y$.
  Using $d^\gamma-1\le\gamma d^\gamma\log d$ then gives the required
  additive $O(\gamma)$ moment error.
- **Lemma 2.** Dividing vectors by $\sqrt{\rho(m)}$ divides their pairings
  by $\rho(m)$. At a mismatched label this leaves absolute factor $\rho(q)$.
  The normalized off-diagonal row sum is $O(k\log D/z)$ even after restricting
  the tuple set. Collisions cost $O(k^2/z)$ of the diagonal. Both cutoff
  estimates work since $k\beta/u=k/\log D=o(1)$ uniformly. The unit term
  always remains when summing out a coordinate. Every discarded term is
  negative, so the retained sum is the missing absolute mass and is at most
  one. This supplies both the coefficient bound and the pointwise square
  inequality, including the constant polynomial when $k=1$.
- **Lemmas 3–4.** The strongest attack addresses a real counting issue.
  Once both reduced tuples are fixed, each conductor prime needs exactly
  one ordered pair of labels, allowing absence on either side but excluding
  two absences. There are $j^2+2j$ choices before imposing the cutoff.
  Dropping that cutoff after bounding coefficients by the reduced products
  preserves an upper bound. Each character factor costs at most $2/q$ by
  (18)–(20). The remaining absolute pairing sum is at most $2A^j$.
  Thus conductor support ends at $D^2$, with decay $r^{-9/10}$ for $r>1$.
  I checked Akbary and Hambrook, arXiv:1309.2730v2, pp. 1–2, Theorem 1.2
  (1.1). Its maximum covers both endpoints, the sum is over primitive
  characters and the weight is at least one. At $3X$ the mixed monomial
  is the geometric mean of the two other $Q$-dependent monomials. Removing
  higher prime powers costs $O(Q^2\sqrt X\log^2 X)$ in total. For
  $Q\le X^{1/50}$ this fits (23). The dyadic sum costs
  $O(x^4z^{-9/10})=O(x^{-86})$ relative to $XA^j$. Every prime used is a
  unit modulo $P$.
- **Conclusion and application.** After summing over the shifts the ratio
  $S_2/S_1$ still tends to zero. A positive-weight prime therefore has zero
  uncovered shifts. Each difference exceeds $X$ and has a prime divisor at
  most $y<X$. The empty list follows from the prime number theorem. Taking
  $K(X)$ to count positive-index factorials at most $X$ gives a single
  admissible function by the lower bound on $\log(m!)$ in the report.
  For $m\ge3$, $3m!<(m+1)!$, so the list covers every required value,
  including $0!=1!$ if allowed. The primes exceed $2m!$ and are unbounded.
  No positive proportion follows from the stated existence conclusion.

## Limits

This grade covers the frozen written proof and its application. I checked
the statement and use of the character estimate and relied on the supplied
prime number theorem and Mertens estimates. I did not review proofs of those
external inputs. The construction attributed to reference [3] is proved in
the manuscript itself. The grade makes no claim about priority, public
acceptance or formal verification.
