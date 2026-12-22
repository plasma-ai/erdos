# Problem 396, six finite contributions

Frozen on 22 December 2026 at 06:24:25 UTC. The supplied argument and
calculation are [derivation.md](derivation.md) and [check.py](check.py).
The extracts, scope and data references below reproduce the subject.

## wiki/problems/factorials_binomials/E0396/_index.md

**Statement.** Is it true that for every $k$ there exists $n$ such that

$$
\prod_{0\leq i\leq k}(n-i) \mid \binom{2n}{n}?
$$

## Boundary of the extraction

Each card uses "least". The written subject takes the complete finite
mathematical claim for the first three cards (k = 1–7). For the last
three it tests only the explicit witnesses for k = 8–16. Do not infer
minimality for those rows. Neither all k nor any third-party search,
formalization, historical priority or conjecture is being assessed.

## wiki/problems/factorials_binomials/E0396/claims/2024_07_29_stephan.md

**Claim.** For $k=1,2,3,4$ there is an $n$ with
$\prod_{0\le i\le k}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ are $2$, $2480$, $8178$ and $45153$. They are the first four terms
of the OEIS entry A375077, "Smallest k such that Product_{i=0..n} (k-i)
divides C(2*k,k)" (the entry's $n$ is the problem's $k$ and its $k$ the
problem's $n$), which Ralf Stephan authored on 29 July 2024 with these four
terms; the erdosproblems.com commentary points to the entry for the least $n$ of
each $k$.

## wiki/problems/factorials_binomials/E0396/claims/2024_08_01_wu.md

**Claim.** For $k=5$ there is an $n$ with
$\prod_{0\le i\le 5}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ is $3648841$, the term $a(5)$ of the OEIS entry A375077, which its
extension line credits to Chai Wah Wu on 1 August 2024.

## wiki/problems/factorials_binomials/E0396/claims/2025_02_25_alekseyev.md

**Claim.** For $k=6$ and $k=7$ there is an $n$ with
$\prod_{0\le i\le k}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ are $7979090$ and $101130029$, the terms $a(6)$ and $a(7)$ of the
OEIS entry A375077, which its extension line credits to Max Alekseyev on
25 February 2025.

## wiki/problems/factorials_binomials/E0396/claims/2026_03_18_kesarwani.md

**Claim.** For $k=8,9,10,11$ and $k=15$ there is an $n$ with
$\prod_{0\le i\le k}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ are

$$
339949252,\quad 1019547844,\quad 17609764994,\quad 1070858041585
$$

for $k=8,\ldots,11$ and $2394789405254721$ for $k=15$. They are the terms
$a(8)$ to $a(11)$ and $a(15)$ of the OEIS entry A375077, whose extension
lines credit them to Sharvil Kesarwani on 18 March 2026 and 14 July 2026.

## wiki/problems/factorials_binomials/E0396/claims/2026_03_23_dehorty.md

**Claim.** For $k=12$, $k=13$ and $k=16$ there is an $n$ with
$\prod_{0\le i\le k}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ are

$$
5048891644646,\quad 18253129921842,\quad 20021368432952099 .
$$

They are the terms $a(12)$, $a(13)$ and $a(16)$ of the OEIS entry A375077,
whose extension lines credit them to Justin Dehorty on 23 March 2026 and
28 July 2026.

## wiki/problems/factorials_binomials/E0396/claims/2026_04_03_dehorty_kesarwani.md

**Claim.** For $k=14$ there is an $n$ with
$\prod_{0\le i\le 14}(n-i)\mid\binom{2n}{n}$, as
[[problems/factorials_binomials/E0396/_index|Problem 396]] asks: the least
such $n$ is $359503904702190$, the term $a(14)$ of the OEIS entry A375077,
which its extension line credits to Justin Dehorty and Sharvil Kesarwani on
3 April 2026.

## Data and credit

OEIS A375077, https://oeis.org/A375077, revision 70 (28 July 2026),
data fields S, T, U, offset 1, author and extension credits. Ralf
Stephan supplied 1–4, Chai Wah Wu 5, Max Alekseyev 6–7, Sharvil
Kesarwani 8–11 and 15, Justin Dehorty 12–13 and 16, and Dehorty
and Kesarwani jointly 14. The later extension dates are 14 July for
15 and 28 July 2026 for 16. The joint result was also reported by
wibble132 on 3 April 2026.

Maciej Ulas, A note on Erdős–Straus and Erdős–Graham divisibility
problems (with an appendix by Andrzej Schinzel), Int. J. Number
Theory 9 (2013), 583–599, Table 4 on p. 593, already gives 210
for k = 1 and the same numerical witnesses for k = 2–9, with
letters reversed. The 210 check is supplementary. No Table 4
minimality or claim about k = 0 is assumed.
