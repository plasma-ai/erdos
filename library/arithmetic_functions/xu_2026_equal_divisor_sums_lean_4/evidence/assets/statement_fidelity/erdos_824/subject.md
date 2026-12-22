# Mathematical subject for Problem 824

Frozen 2026-12-22T04:36:54Z.
The problem and claim excerpts and the review contract
`docs/verification.md` are from the corpus revision of
22 December 2026 at 03:47:25 UTC.

The source tree in `evidence/assets/erdos_824_formalization.tar.gz` is
`cadamcat/equal-divisor-sums-lean4` at
`6280393739de142f3c54160ce7083110ed55f194`.
Its toolchain is `leanprover/lean4:v4.34.1`. The project root holds
`lean-toolchain`, `lake-manifest.json` and `lakefile.lean`.
The selected declarations in `Erdos824/Theorem.lean` are

- `Erdos824.erdos_824` (lines 17–18)

`Challenge.lean` and `comparator.json` are the source tree's comparison
files. The configured solution module is `Erdos824`.

Source `wiki/problems/arithmetic_functions/E0824/_index.md` lines 27–38

**Statement.** Let $h(x)$ count the number of integers $1\leq a<b<x$ such that
$(a,b)=1$ and $\sigma(a)=\sigma(b)$, where $\sigma$ is the sum of divisors
function.

Is it true that $h(x)>x^{2-o(1)}$?

**Formulation.** The question is read, as by Li and Zhuang [LiZh26] and the
formal-conjectures statement, as asking whether for every $\varepsilon>0$
one has $h(x)>x^{2-\varepsilon}$ for all sufficiently large $x$. Trivially
$h(x)<x^2$, so this asks whether $h$ grows with exponent $2$. Since $h(x)$
depends only on the integers below $x$, $h(x)=h(\lceil x\rceil)$, and a bound
for natural $x$ gives the same bound for real $x$.

Source `wiki/problems/arithmetic_functions/E0824/claims/2026_10_14_xu.md` lines 35–45

**Claim.** Yao Xu's repository `equal-divisor-sums-lean4` (account cadamcat),
linked at its tag v1.0.0, made on 14 October 2026 when the repository was
created, claims a Lean proof of the theorem `Erdos824.erdos_824`: for every real
$\varepsilon>0$ there is an $X$ with

$$
x^{2-\varepsilon}<h(x)\qquad\text{for every natural }x\ge X,
$$

where `h x` counts the pairs $1\le a<b<x$ with $\gcd(a,b)=1$ and equal values of
Mathlib's $\sigma_1$, the definition of the formal-conjectures statement.

Proposed statement for `library/arithmetic_functions/xu_2026_equal_divisor_sums_lean_4/erdos_824.md`, frozen excerpt lines 1–16

## Statement

For a positive integer $n$, let $\sigma(n)$ be the sum of its positive
divisors. For a natural number $x$, let $h(x)$ count the pairs of integers
$(a,b)$ such that

$$
1\le a<b<x,\qquad \gcd(a,b)=1,\qquad \sigma(a)=\sigma(b).
$$

For every real $\varepsilon>0$ there is a positive integer $X$ such that
for every integer $x\ge X$,

$$
h(x)>x^{2-\varepsilon}.
$$
