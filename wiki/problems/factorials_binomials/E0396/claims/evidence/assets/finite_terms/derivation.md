# Finite divisibility checks for Problem 396

The numbers and their attribution come from OEIS A375077, revision
70, 28 July 2026, with earlier results in Maciej Ulas, Table 4.
The argument and check.py are new checks by Codex (GPT-6). The
index here is the problem's $k$, the searched integer its $n$.
No conclusion for an arbitrary index follows.

| $k$ | $n$ | Claim to check |
|---|---:|---|
| 1 | 2 | least |
| 2 | 2480 | least |
| 3 | 8178 | least |
| 4 | 45153 | least |
| 5 | 3648841 | least |
| 6 | 7979090 | least |
| 7 | 101130029 | least |
| 8 | 339949252 | witness |
| 9 | 1019547844 | witness |
| 10 | 17609764994 | witness |
| 11 | 1070858041585 | witness |
| 12 | 5048891644646 | witness |
| 13 | 18253129921842 | witness |
| 14 | 359503904702190 | witness |
| 15 | 2394789405254721 | witness |
| 16 | 20021368432952099 | witness |

For positive $k$ and $0\le n\le k$ the product is zero and cannot
divide the positive central binomial coefficient. For $n>k$ the
block consists of positive integers. Factor each from $n-k$ through
$n$, accumulating exponents over the whole block. For every prime
$p$ occurring, compare that sum to

$$
\sum_{j\ge1,\ p^j\le 2n}
\left(\left\lfloor\frac{2n}{p^j}\right\rfloor-
2\left\lfloor\frac{n}{p^j}\right\rfloor\right).
$$

This is the available exponent since in a factorial each multiple of
$p^j$ contributes one unit for that $j$. Subtract the two factorial
denominator exponents. The block divides exactly when every required
exponent is available, by unique factorization. No other primes need
checking.

The program uses a prime table up to two million from striking the
multiples starting at each prime's square. Every composite has a
prime factor at most its square root, and no prime gets struck.
Remove each trial factor fully. If the table runs out before its last
prime squared reaches the residual, continue with all odd trial
divisors. A composite cannot divide the residual when all smaller
prime factors are gone. The loop stops with residual one or a prime.
The default run prints the complete required and available exponents
and also tests the separate earlier $k=1$ witness 210. It compares
the criterion to direct factorial arithmetic on small inputs.

## Exhaustion through index seven

For a proposed minimum $N$ set
$B=\max(2k,\lfloor\sqrt{2N}\rfloor)$. If a prime $p>B$ divides
$n-i$ with $k<n\le N$ and $0\le i\le k$, then $n\bmod p=i<p/2$
and $p^2>2N$. The available exponent at $p$ is zero. We can discard
any $n$ whose block contains such a multiple.

The minimal run scans the possible upper endpoints in consecutive
chunks from $k+1$ through $N$ inclusive. For each chunk beginning
at $f$ and ending at $l$, include the overlap and mark integers in
$[f-k,l]$. Mark multiples of each table prime exceeding $B$ by
starting at the first multiple in range. For primes above the table
limit $S$, mark products $jp$ for
$1\le j\le\lfloor l/(S+1)\rfloor$. For each such multiplier the
possible primes lie between
$\max(S+1,\lceil(f-k)/j\rceil)$ and $\lfloor l/j\rfloor$ inclusive.
Sieve that interval by all primes through its upper endpoint's
square root. These divisors are in the table and below the lower
endpoint, so striking their multiples removes only composites and
all composites. The flags are merged into the appropriate stride
using bitwise OR of equal-length byte strings encoded as integers,
so previous marks remain. Each marked integer has a disqualifying
prime, and every multiple in range is marked.

Each run of $k+1$ zero bytes starting at offset $s$ gives the block
ending at $f+s$. Search again starting one byte beyond the previous
start so overlapping blocks count. Exactly test each surviving
endpoint in increasing order. The program raises an error on any
earlier solution or failure to find the proposed minimum.

## Reproduction

Use standard Python 3.10 or later and the absolute path of the
frozen check.py. Run once without arguments and once with the
single argument minimal. No external files, packages, network
or search certificates are used. The second invocation should
list seven minima. These author calculations are subject matter
for independent verification. No external implementation or
claim of exhaustive coverage is assumed.
