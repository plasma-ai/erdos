---
name: integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/gcd_tables
title: Computable gcd tables for the normalized maximum
desc: |
  Rational tables indexed by a greatest common divisor approximate the
  normalized maximum with computable thresholds and characterize its
  unique limiting profile.
created: 2026-12-17T09:35:54Z
updated: 2026-12-21T18:55:27Z
---

***

## Statement

Write $f_c(n)$ for the maximum cardinality of a subset of
$\{1,\ldots,\lfloor cn\rfloor\}$ with no subset summing to $n$.
For a positive integer $Q$ and a function $T$ from the natural numbers
to the rationals, put $t(n)=T(\gcd(n,Q))$.

1. For positive rational $c,\varepsilon$ there are positive integers
   $Q,N$ and a rational table $T$ such that
   $|f_c(n)/n-t(n)|\le\varepsilon$ for every integer $n\ge N$.
2. The same assertion holds for positive real $c,\varepsilon$, still
   with a rational table.
3. For each positive real $c$ there is exactly one function $h$ from
   the natural numbers to the reals satisfying both conditions below.
   For every real $\varepsilon>0$ there are $Q,T$ as above with
   $|h(n)-t(n)|\le\varepsilon$ for all $n\ge0$. For every real
   $\varepsilon>0$ there is a natural $N$ with
   $|f_c(n)/n-h(n)|\le\varepsilon$ for every $n\ge N$, taking division
   by zero to give zero.
4. There is a total computable function of two rational codes. Whenever
   these encode positive $c,\varepsilon$, its output gives $Q,N,T$ as in
   item 1, with $T$ represented by a list of length $Q+1$.
5. There is a total computable function of the same input and output
   types such that on codes for positive rationals $r,\varepsilon$ the
   resulting $Q,N,T$ work as in item 2 for every real $c>0$ with
   $|c-r|\le\varepsilon/3$. The list representing $T$ has length $Q+1$.

Each input and each list entry is a pair $(a,b)$ of natural numbers
coding $a/(b+1)$. The list uses indices from zero and reads zero beyond
the end. Only indices through $Q$ are needed. The output consists of
two natural numbers and this list.

## Proof and scope

Henriksson claimed approximation by gcd classes. Items 4 and 5 give
computable choices of the modulus, threshold and table.

The targets in `Erdos361`, in order, are `gcd_table_approximation`,
`real_gcd_table_approximation`, `limiting_profile`,
`computed_gcd_table_approximation` and `computed_real_gcd_table_approximation`.
See `Solution.lean` and `blueprint/proof.md` in the
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/_index|held tree]].
A change of the endpoint by one changes the maximum by at most one.
This controls the error in using a nearby rational cutoff. The computed
thresholds control approximation to the normalized maximum. They do
not give a threshold for the exact formula.

**Read status.** Claims checked. The statements and definitions were
read against the held source. See the graded
[[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/statement_fidelity/_index|statement review]].
The [[integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/evidence/verify/replay_receipt|replay receipt]]
records the Comparator check and kernel replay of the Lean targets.

**Bears on.**

- [[../wiki/problems/integer_sequences/E0361/_index|Problem 361]]: approximations to the normalized maximum.
