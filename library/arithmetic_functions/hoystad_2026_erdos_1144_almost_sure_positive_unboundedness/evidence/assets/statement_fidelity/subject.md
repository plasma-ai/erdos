# Mathematical subject for Problem 1144

Corpus excerpts frozen 2026-12-22T04:05:38Z.
The verification guide is
`docs/verification.md`.

Source repository saasom/Erdos1144 at
`a0050daf4bf4992355b5ab189ee9c75cd44795a3`.
The archive is `evidence/assets/erdos_1144_formalization.tar.gz`.
The project root is `.` and the toolchain is `leanprover/lean4:v4.30.0-rc2`.

Comparison files frozen 2026-12-22T04:45:50Z.

Statement definitions

- `Erdos/Problem1144/Model.lean` lines 20, 27–29, 32–34, 37–38, 61–62, 120–121, 128–129
- `Erdos/Problem1144/Statistics.lean` lines 10–11, 41–42
- `Erdos/Problem1144/Targets.lean` lines 14–15, 35–36, 39–40

Selected statements

- `Erdos.Problem1144.erdos1144` in `Erdos/Problem1144/Final.lean` (266)

The comparison files are `evidence/assets/comparator/Challenge.lean`
and `evidence/assets/comparator/comparator.json` relative to the source card.
The challenge imports Mathlib modules and uses placeholders for the selected proofs.

Source wiki/problems/arithmetic_functions/E1144/_index.md lines 25–33

**Statement.** Let $f$ be a random completely multiplicative function, where for
each prime $p$ we independently choose $f(p)\in \{-1,1\}$ uniformly at random.
Is it true that

$$
\limsup_{N\to \infty}\frac{\sum_{m\leq N}f(m)}{\sqrt{N}}=\infty
$$

with probability $1$?

Source wiki/problems/arithmetic_functions/E1144/claims/2026_09_06_hoystad.md lines 32–38

**Claim.** Let $f$ be the random completely multiplicative function with
$f(p)\in\{-1,1\}$ chosen independently and uniformly at each prime, and
$S(N)=\sum_{m\le N}f(m)$. Then, with probability one,

$$
\limsup_{N\to\infty}\frac{S(N)}{\sqrt N}=\infty .
$$

## Proposed library result

The following statement and definitions were frozen at 2026-12-22T04:37:08Z.
The path names the proposed result page. The file in this packet
contains its mathematical excerpt alone.

Source library/arithmetic_functions/hoystad_2026_erdos_1144_almost_sure_positive_unboundedness/erdos1144.md lines 1–30

**Statement.** Choose $f(p)$ independently for each prime $p$, with
probability $1/2$ each for $1$ and $-1$. Extend $f$ to the positive
integers by $f(1)=1$ and $f(ab)=f(a)f(b)$ for all positive integers
$a,b$. For $M\ge1$ an integer, put $S(M)=\sum_{m=1}^{M}f(m)$. Then
with probability one,

$$
\limsup_{M\to\infty}\frac{S(M)}{\sqrt M}=+\infty.
$$

**Definitions in Lean.** In `Erdos/Problem1144/Model.lean`, `Omega` is
the space of Boolean sequences indexed by $\mathbb N$ starting at zero.
The law `mu` is the product of the fair Boolean law `coin` over all
coordinates. The sign `eps` at $p$ is $1$ for true and $-1$ for false.
For $m\ge1$, `sfKernel` selects the primes whose exponents in $m$ are
odd. The value $f_\omega(m)$ is the product of the signs at those
primes, with the empty product equal to $1$.

In `Statistics.lean`, `S` sums $f_\omega(m)$ over $1\le m\le M$.
In `Targets.lean`, `normSum` at $N$ is
$S_\omega(N+1)/\sqrt{N+1}$. The proposition `Erdos1144` in that file
states that for `mu`-almost every $\omega$, for every real $A$ and
every $N_0\in\mathbb N$, there is an $N\in\mathbb N$ with $N\ge N_0$ and

$$
A\le\frac{S_\omega(N+1)}{\sqrt{N+1}}.
$$

The declaration `Erdos.Problem1144.erdos1144` in `Final.lean`, line 266,
has type `Erdos1144`.
