# Problem 1059

Frozen on 22 December 2026 at 04:57:24 UTC. The contract is
`docs/verification.md` as read on that day. No native L-claims
are consumed.

## wiki/problems/primes/E1059/_index.md

**Statement.** Are there infinitely many primes $p$ such that $p-k!$ is
composite for each $k$ such that $1\leq k!<p$?

## wiki/problems/primes/E1059/claims/2026_09_05_land.md

**Claim.** The manuscript "A proposed solution to Erdős Problem 1059: Prime
avoidance for a sparse set of shifts" (5 September 2026) states as its
Theorem 1 that for any function $K(X)=o(\log X)$, every sufficiently large
$X$ and any $k\le K(X)$ distinct integers $h_1,\dots,h_k\in[1,X]$, some
prime $p\in(2X,3X]$ has $p-h_i$ composite for every $i$. Its Corollary 1
takes $X=m!$ and the shifts $1!,2!,\dots,m!$: for every large $m$ there is
a prime $p\in(2\cdot m!,3\cdot m!]$ with $p-i!$ composite for each $i\le m$,
and since every $k$ with $k!<p$ then satisfies $k\le m$, these primes answer
[[problems/primes/E1059/_index|Problem 1059]] in the affirmative. The
argument gives one prime per interval $(2X,3X]$, so it asserts infinitude and
not a positive proportion of the primes.

## Written proof

Johan Land, 5 September 2026, [full proof](https://github.com/beetree/math_erdos_1059/blob/fc55de6105bbfc6108e8e40aa784950d54c7c079/erdos_1059_full_proof.pdf).
land.pdf covers §§1–5, pp. 1–7, Theorem 1 and Corollary 1.

## External premises

For (22) see Akbary and Hambrook, [1309.2730v2](https://arxiv.org/abs/1309.2730v2),
4 December 2013, akbary-hambrook.pdf, pp. 1–2, Theorem 1.2 including
the character and weight conventions. The truncated product cited as
[3] is constructed in the paper itself. Standard estimates used include
the prime number theorem $\sum_{p\le x}\log p\sim x$ and Mertens'
estimates $\prod_{p\le x}(1-1/p)^{-1}\sim e^\gamma\log x$ and
$\sum_{p\le x}(\log p)/p=\log x+O(1)$ for primes $p$ as $x$ grows.
