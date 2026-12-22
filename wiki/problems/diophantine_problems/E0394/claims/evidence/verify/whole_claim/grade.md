---
name: problems/diophantine_problems/E0394/claims/evidence/verify/whole_claim/grade
title: "Problem 394 — grade of the written proof review"
desc: |
  The independent grade of 22 December 2026 was PASS for both
  refutation-failed verdicts on Koch's proof and its application to
  Problem 394. No correction was required.
created: 2026-12-22T05:07:13Z
updated: 2026-12-22T05:07:13Z
---

# Problem 394 — grade of the written proof review

***

**PASS** for the review of Koch's Theorem 1 and **PASS** for its application
to both questions. I accept **refutation-failed** for each.

**Grader.** Independent grader (GPT-6), 2026-12-22 05:04:58 UTC. I worked in a
fresh context, separate from the author and the independent reviewer (GPT-6).
I graded [the report](report.md) of 2026-12-22 05:01:29 UTC against the
supplied verification contract. I read only that report, the contract, the
frozen subject and its three source files. I had no role in developing the
argument or preparing the review.

**Scope.** The freeze of 2026-12-22 04:58:19 UTC covers the Statement in
`wiki/problems/diophantine_problems/E0394/_index.md`, the Claim in
`wiki/problems/diophantine_problems/E0394/claims/2026_12_12_koch.md` and
the proof in [Koch, 12 December 2026](https://doi.org/10.5281/zenodo.25129805),
`Koch-394-source.zip`, `main.tex` (supplied as `koch.tex`, lines 20–193).
The starting point is positive and each integer $k\ge2$ is fixed.

## Contract and independence

The reviewer records a separate fresh context, a whole-proof refutation
charge, unchanged inputs, allowed and actual reading, and no excluded
exposure. The supplied materials match that account. The guidance on the
prime estimates identifies the literature inputs and leaves their uniform
application to be checked. I found no private advocacy or prior verdict.
The report preserves the quantifiers, treats all ten checklist items,
rederives three vulnerable steps, tests a specific rank-two collision and
concentration in the excluded prime classes, and gives separate verdicts and
limits. No native claim, pending premise, batch order or computational check
is required by the proof or its consequences.

## Independent checks

- The coupling can vary by quadruple. Each retained word uses a large row,
  so the endpoint error after replacement sums to $O_k(K^{-6})$ over
  $K^4$ terms. In a full projection the digits force coordinate copies.
  Singleton classes vanish by centering. Let $Q$ be the product of the
  differing primes in a split pair. Reduction at each such prime makes
  the shift uniform on reduced fractions of denominator $Q$. At most
  $2\lfloor tQ\rfloor$ of them lie within distance $t$ of zero.
  Conditioning on the small rows leaves one independent uniform variable
  per class. The resulting extra factor of $t$ bounds the split terms after
  integration by $e^{o_k(s)}(1+\log K)/K^2$. The strict projection deficit
  absorbs the rank-three logarithm. The report also covers both tails and
  bounded $s$, yielding $\mathbb E G\ll_k 1/K$.
- For sieve indices $d,e$, progression spacing $a[d,e]$ in an interval of
  length $X/a$ gives the required second factor of $a$. Divisor inversion
  gives $X/(a^2 B)$, with $B\ge(\varphi(a)/a)\log z$. The error $O(z^4)$
  is absorbed throughout the range. The Chinese remainder construction
  gives an admissible start at most $nG$. Positivity permits this sieve
  bound in each unit class before taking the grid average. The small-prime
  intervals incur the summable loss $e^{-2^j}2^{(j+1)(1-1/k)}$. The cases
  $b=1$ and $D>x^{1/4}$ are paid for separately.
- In the lower bound $p-k>0$ makes replacement of every divisor count by
  $U/d$ an upper bound. At most $k\lambda\varphi(a)$ bad classes
  remove at most $O(k\lambda x/(a\log x))$ primes. In Thorner–Zaman v3,
  p. 1, (1.1)–(1.2) (`prime-counting.pdf`), the trivial extension counts
  ordinary primes. Both endpoints exceed or equal $x^{9/10}/2$, so the
  fixed-field errors are uniformly negligible. One small $\lambda$ works
  for every $a$. The unique prime above $\sqrt x$ prevents duplication.
  The mean-log bound and Markov's inequality retain at least half the
  weighted product for sufficiently small fixed $\beta$.
- Villarino v3, p. 4, Theorem 3 (`mertens.pdf`) suffices for the product
  of order $(\log x)^{1/k}$. The report correctly excludes Theorem 4's
  inconsistent constant. Partial summation of (1.2) independently gives
  the required bounded remainder.

**Application and limits.** The two-sided estimate gives a normalized
first sum of order $(\log x)^{c-1/2}$, bounded at $1/2$ and divergent for
larger $c$. Dividing opposite bounds gives the ratio of order
$(\log x)^{-1/(k(k+1))}$, hence little-$o$. This covers both questions.
The literature checks cover the supplied statements and their use only.
I did not authenticate external copies or verify the underlying literature
proofs. The grade excludes historical comparisons, supplementary examples,
formal verification, growing lengths and a leading constant.
