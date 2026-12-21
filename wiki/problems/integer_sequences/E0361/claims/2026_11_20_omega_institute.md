---
name: problems/integer_sequences/E0361/claims/2026_11_20_omega_institute
title: The Omega Institute's least-nondivisor limits
desc: |
  The Omega Institute claims limits on additional classes of targets and
  all limit points for $c=2/3$.
authors:
- The Omega Institute
status: claimed
claim: proved
scope: partial
published: 2026-11-20
submitted: null
links:
- url: https://github.com/the-omega-institute/trureturing/pull/32235
  kind: record
  date: 2026-11-20
- url: https://github.com/the-omega-institute/trureturing/blob/4a5b9d03ac386882cf015882baeca7c03a7cd819/Library/Combinatorics/matijasevick2026forbiddensubsets.md
  kind: preprint
  date: 2026-11-20
created: 2026-12-17T10:01:00Z
updated: 2026-12-17T10:01:00Z
---

***

**Claim.** Fix $0<c<1$ and a prime power $q$ with $(q-1)\min(c,1-c)\le1$.
Along integers $n$ with least positive nondivisor $q$, The Omega Institute
claims that the maximum in [[problems/integer_sequences/E0361/_index|Problem 361]] satisfies $f_c(n)/n\to\max\{c/q,c-1/2+(1-c)/q\}$.

**Covers.** The note claims the full set of limit points $\{1/4,5/18,1/3\}$
at $c=2/3$. It derives the range from Lev's theorem. Song and coauthors
had stated the same range and the limit $1/4$ along $n\equiv6\pmod{12}$.
The accompanying Lean result covers an obstruction at $q=4$ to decreasing
the range constant below three.

**Dating.** The [note and Lean result](https://github.com/the-omega-institute/trureturing/pull/32235)
appeared on 20 November 2026. The pull request credits Codex.

**Standing.** The claim is unrefereed. No independent verification is
recorded here.

**Depends on.** Nothing in this wiki.
