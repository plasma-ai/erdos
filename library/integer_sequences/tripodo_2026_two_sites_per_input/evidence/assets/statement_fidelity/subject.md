# Mathematical subject for Problem 708

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-14-000021-v1, jjtripodo-lgtm/erdos-708-unrestricted at 4d3cbb35f8f42a0c0bc2720d5f7fafd251a838aa, archive member Challenge.lean.

Targets Erdos708.Unrestricted.cover, Erdos708.Unrestricted.two_n.

**Statement.** Let $g(n)$ be minimal such that for any $A\subseteq
[2,\infty)\cap \mathbb{N}$ with $\lvert A\rvert =n$ and any set $I$ of $\max(A)$
consecutive integers there exists some $B\subseteq I$ with $\lvert B\rvert=g(n)$
such that

$$
\prod_{a\in A} a \mid \prod_{b\in B}b.
$$

Is it true that

$$
g(n) \leq (2+o(1))n?
$$

Or perhaps even $g(n)\leq 2n$?

**Statement (modified).** Let $g(n)$ be minimal such that for any
$A\subseteq [2,\infty)\cap \mathbb{N}$ with $\lvert A\rvert =n$ and any set $I$
of $\max(A)$ consecutive integers there exists some $B\subseteq I$ with
$\lvert B\rvert\le g(n)$ such that

$$
\prod_{a\in A} a \mid \prod_{b\in B}b.
$$

Is it true that

$$
g(n) \leq (2+o(1))n?
$$

Or perhaps even $g(n)\leq 2n$?

**Claim.** John Tripodo claims that for any set $A$ of $n$ distinct
positive integers at most $W$, every interval of $W$ consecutive integers
contains a subset of at most $2n$ elements whose product is divisible by
$\prod_{a\in A}a$. Taking $W=\max A$ and all inputs at least two gives
both bounds of the modified Statement of
Problem 708.

# cover

## Statement

Given $n,k\in\mathbb N$, call $k$ sufficient if for every $n$-element
set $A$ of integers at least two and every integer $s\ge0$ there exists
$B\subseteq\{s+1,\ldots,s+\max A\}$ with $|B|\le k$ and
$\prod_{a\in A}a\mid\prod_{b\in B}b$. Take the maximum of the empty set
to be zero. Tripodo states that $2n$ is sufficient for every $n$ and
that the infimum $g(n)$ of the sufficient budgets satisfies $g(n)\le2n$.
