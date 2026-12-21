# Mathematical subject

Frozen 2026-12-17T09:47:27Z.

## wiki/problems/integer_sequences/E0361/_index.md

**Statement.** Let $c>0$ and $n$ be some large integer. What is the size of the
largest $A\subseteq \{1,\ldots,\lfloor cn\rfloor\}$ such that $n$ is not a sum
of a subset of $A$? Does this depend on $n$ in an irregular way?

**Formulation.** The source, Erdős and Graham (1980, p. 59), asks how many
integers less than $n/k$, for fixed $k$ and large $n$, can be chosen with $n$
not a sum of a subset of them, and whether this depends on $n$ "in an
irregular way". erdosproblems.com's set $\{1,\ldots,\lfloor cn\rfloor\}$ with
real $c>0$ extends $c=1/k$, up to the endpoint $n/k$. Neither source defines
irregular. This page and its claims read the second question as asking whether
$f_c(n)/n$ fails to converge, the reading Beyer de Ryke's note states as its
interpretation.

## wiki/problems/integer_sequences/E0361/claims/2026_12_17_plasma_ai.md

**Claim.** For fixed real $c>0$ let $f_c(n)$ be the maximum number of
integers one can select from $\{1,\ldots,\lfloor cn\rfloor\}$ without
a subset summing to $n$. Plasma AI gives an
[[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts|arithmetic formula]]
for $f_c(n)$ for all sufficiently large positive integers $n$, and a
separate finite recurrence for every target. For $c\ge1$ the value is
$\lfloor cn\rfloor-\lceil n/2\rceil$ for all positive $n$.
For $0<c<1$ the sequence $f_c(n)/n$ has no limit. The
[[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/asymptotics|asymptotic formula]]
includes a square-root correction and leaves a bounded error at fixed
$c$. The other results give
[[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/gcd_tables|rational approximations]]
and the [[../library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/reciprocals|reciprocal formulas]].

**Covers.** The arithmetic formula gives the size for every fixed positive
real cutoff and all sufficiently large targets. It supplies no numerical
threshold. The exact value for $c\ge1$ implies $f_c(n)/n\to c-1/2$.
Together with nonconvergence below one this answers the second question
on the problem page's reading of irregularity. The reciprocal counts
also treat the strict inequality in the book.

## library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/exact_counts.md

## Statement

Let $c>0$ be real. For an integer $n\ge0$ let $f_c(n)$ be the maximum
cardinality of a subset of $\{1,\ldots,\lfloor cn\rfloor\}$ with no
subset summing to $n$. The empty sum is zero. Use zero as the maximum
of an empty family of cardinalities, so $f_c(0)=0$.

1. For every fixed $c>0$ there is a positive integer $N$ such that
   $f_c(n)=D(c,n)$ for all integers $n\ge N$. Here $D$ is the arithmetic
   function defined below.
2. If $c\ge1$, then $f_c(n)=\lfloor cn\rfloor-\lceil n/2\rceil$ for
   every positive integer $n$.
3. For every $c>0$, the function $f_c$ on all natural numbers is given
   by the finite recurrence below, with endpoint $\lfloor cn\rfloor$.

For $c\ge1$ use the expression in item 2 for $D$, with subtraction in
the natural numbers. For $0<c<1$ put $s=\min(c,1-c)$. Use the ordered
pair given by the following functions of $(s,n)$ in the held
`Challenge.lean` under `Erdos361`.

- For $s<1/6$ take the two entries of `Counts.outerDirectCounts`.
- For $1/6\le s\le1/2$ take the two entries of `Counts.sixthCounts`.

Take the first entry for $c\le1/2$, the second otherwise. The lower
endpoint parameter is $\lfloor sn\rfloor$. The reflected counts use
$n-\lfloor(1-s)n\rfloor-1=\lceil sn\rceil-1$ for $n>0$. Thus at an
integer $sn$ the two parameters differ by one. The definitions of the
entries, including their order of tests, are part of the definition of
$D$. They use cutoffs, arithmetic and divisibility tests, independently
of the finite search. No value of the general threshold $N$ is supplied.

For item 3 start at $(m,a,S)=(\lfloor cn\rfloor,0,\{0\})$ with target
$n$ fixed. Return zero if $n\in S$. Otherwise return $a$ if $m=0$.
In the remaining case return the larger of the values at
$(m-1,a,S)$ and
$(m-1,a+1,S\cup\{s+m:s\in S,\ s+m\le n\})$.

## library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/asymptotics.md

## Statement

Let $f_c(n)$ be the maximum number of distinct positive integers through
$\lfloor cn\rfloor$ with no subset summing to $n$. Fix a real $c>0$.
For $0<s\le1/2$ and natural $n$ define $H_s(n)$ as the supremum of
the union of these three sets of numbers.

- For every positive integer $k$, take
  $\sum_{j=1}^k\max(0,\min(s,j/k)-j/(k+1))$.
- For every prime $p$ not dividing $n$, take
  $\frac1p\sum_{j=0}^{p-1}\max(0,s-j/(p-1))$.
- For every prime $p$ and integer $e\ge2$ with $p^e\nmid n$, take $s/p^e$.

Set
$$
L_c(n)=\begin{cases}
 H_c(n)&0<c\le1/2,\\
 c-1/2+H_{1-c}(n)&1/2<c<1,\\
 c-1/2&c\ge1.
\end{cases}
$$
Put $k=\lfloor1/c\rfloor$. If $c<1/2$ and $L_c(n)=c-1/(k+1)$,
put $R_c(n)=\sqrt{2(1-kc)n}$. Otherwise put $R_c(n)=0$.

1. For every real $\varepsilon>0$ there is a positive integer $N$ such
   that $|f_c(n)/n-L_c(n)|\le\varepsilon$ for every integer $n\ge N$.
2. There are a real $C$ and a positive integer $N$ such that
   $|f_c(n)-nL_c(n)-R_c(n)|\le C$ for every integer $n\ge N$.
3. For $0<c<1$ the sequence $f_c(n)/n$ has no real limit as
   $n\to\infty$.

## library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/gcd_tables.md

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
   $|c-r|\le\varepsilon/3$.

Each input and each list entry is a pair $(a,b)$ of natural numbers
coding $a/(b+1)$. The list uses indices from zero and reads zero beyond
the end. Only indices through $Q$ are needed. The output consists of
two natural numbers and this list.

## library/integer_sequences/plasma_ai_2026_exact_values_for_forbidden_subset_sums/reciprocals.md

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
