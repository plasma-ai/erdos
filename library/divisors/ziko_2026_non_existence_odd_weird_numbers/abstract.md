---
name: divisors/ziko_2026_non_existence_odd_weird_numbers/abstract
title: Nonexistence of odd weird numbers
desc: |
  The title and abstract claim that every odd abundant integer is a sum
  of distinct proper divisors. The abstract leaves the divisor set in its
  definition unspecified.
created: 2026-12-20T02:37:44Z
updated: 2026-12-20T02:37:44Z
---

***

**Source.**
[[divisors/ziko_2026_non_existence_odd_weird_numbers/_index|ziko's preprint]],
title and public abstract on Zenodo, record 18518571.

**Statement.** The title claims there is no odd weird number. On the
proper-divisor reading of
[[../wiki/problems/divisors/E0470/_index|Problem 470]], this means that
every odd positive integer $n$ with $\sigma(n)>2n$ is a sum of distinct
proper divisors of $n$. Equality would give the sum of all proper divisors.

**Interpretation.** The abstract writes $n\notin S(D(n))$ without
specifying $D(n)$. Allowing $n$ itself makes that condition impossible.
The stated reduction to representing $\sigma(n)-2n$ by a subset sum
supports the proper-divisor reading, since the sum of the proper
divisors is $\sigma(n)-n$.

**Proof pointer.** The abstract invokes Richert's theorem when $3\mid n$.
For $3\nmid n$ it splits according to the number of distinct prime factors,
at most six, seven, eight or at least nine. It mentions a set of thirteen
integers whose subset sums are said to cover $[35,446]$ and says that
all cases close without unproved assumptions.

**Read status.** Unread beyond the title and abstract, read on 2026-12-20.
The full statement, definitions and proof in the paper were unavailable.
