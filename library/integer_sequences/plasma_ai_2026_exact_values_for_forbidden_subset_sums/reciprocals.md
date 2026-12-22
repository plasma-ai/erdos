---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/reciprocals
title: Exact counts for strict and inclusive reciprocal cutoffs
desc: |
  For each fixed positive integer $k$, the two cutoffs at $n/k$ have
  the same leading term and one formula gives both exact counts for
  all sufficiently large targets.
created: 2026-12-17T09:35:54Z
updated: 2026-12-21T18:55:27Z
---

***

## Statement

Fix a positive integer $k$. For positive $n$, let $q$ be the least
positive integer not dividing $n$. Consider the maximum number of
distinct integers from $1$ through $M$ with no subset summing to $n$.
Use $M=\lfloor n/k\rfloor$ for the inclusive endpoint and
$M=\lfloor(n-1)/k\rfloor$ for the strict one.

1. For every positive rational $\varepsilon$, at the inclusive endpoint
   the maximum divided by $n$ differs from $1/(k\min(q,k+1))$ by at most
   $\varepsilon$ for all $n$ above some positive integer threshold,
   including the threshold.
2. The same assertion holds at the strict endpoint.
3. There exists a positive integer $N$ such that for every $n\ge N$
   the maximum at each of these two endpoints is the following number,
   where $D=\lfloor(n-k(k+1)/2)/(k+1)\rfloor$.

$$
\begin{cases}
 \lfloor n/2\rfloor&k=1,\\
 \lfloor M/q\rfloor+q-2&k\ge2,\ q\le k,\\
 n/k-D+k-2&k\ge2,\ q>k.
\end{cases}
$$

## Proof and scope

The three targets in `Erdos361` are `reciprocal_leading_term`,
`strict_reciprocal_leading_term` and `reciprocal_exact`. For the last
one see `Erdos361/Exact/ReciprocalExact.lean` in the
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/_index|held tree]].
When $q>k$, every integer from $1$ to $k$ divides $n$. The last branch
therefore uses an integral quotient. For large $n$, the construction
$[1,k-1]\cup[D+1,n/k-1]$ in this branch works for either endpoint.
Theorem 3.1 on page 3 of the paper credits Cinna Davis's project for the exact
reciprocal formula for $k\ge2$. That project credits OpenAI Codex for
the argument. The case $k=1$ follows by pairing.

**Read status.** Claims checked. The statements and definitions were
read against the held source. See the graded
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/_index|statement review]].
The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/replay_receipt|replay receipt]]
records the Comparator check and kernel replay of the Lean targets.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]: both conventions at the reciprocal cutoff.
