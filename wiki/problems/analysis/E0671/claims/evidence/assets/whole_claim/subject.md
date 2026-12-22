# Problem 671

Frozen 2026-12-22 04:59:44 UTC. The contract was `docs/verification.md`.
No native L-claims are consumed.

## wiki/problems/analysis/E0671/_index.md

**Statement.** Given $a_{i}^n\in [-1,1]$ for all $1\leq i\leq n<\infty$ we
define $p_{i}^n$ as the unique polynomial of degree $n-1$ such that
$p_{i}^n(a_{i}^n)=1$ and $p_{i}^n(a_{i'}^n)=0$ if $1\leq i'\leq n$ with $i\neq
i'$. We similarly define

$$
\mathcal{L}^nf(x) = \sum_{1\leq i\leq n}f(a_i^n)p_i^n(x),
$$

the unique polynomial of degree $n-1$ which agrees with $f$ on $a_i^n$ for
$1\leq i\leq n$ (that is, the sequence of Lagrange interpolation polynomials).

Is there such a sequence of $a_i^n$ such that for every continuous $f:[-1,1]\to
\mathbb{R}$ there exists some $x\in [-1,1]$ where

$$
\limsup_{n\to \infty} \sum_{1\leq i\leq n}\lvert p_{i}^n(x)\rvert=\infty
$$

and yet

$$
\mathcal{L}^nf(x) \to f(x)?
$$

Is there such a sequence such that

$$
\limsup_{n\to \infty} \sum_{1\leq i\leq n}\lvert p_{i}^n(x)\rvert=\infty
$$

for every $x\in [-1,1]$ and yet for every continuous $f:[-1,1]\to \mathbb{R}$
there exists $x\in [-1,1]$ with

$$
\mathcal{L}^nf(x) \to f(x)?
$$

## wiki/problems/analysis/E0671/claims/2026_07_24_quietmethod.md

**Claim.** With $\lambda_n(x)=\sum_{i\le n}\lvert p_i^n(x)\rvert$ the Lebesgue
function of the $n$th row of nodes and $\mathcal{L}^nf$ the Lagrange
interpolant, the write-up constructs a node system with
$\limsup_n\lambda_n(x)=\infty$ for every $x\in[-1,1]$ such that every
continuous $f:[-1,1]\to\mathbb{R}$ has a point $x$ with
$\mathcal{L}^nf(x)\to f(x)$, which answers both questions of
[[problems/analysis/E0671/_index|Problem 671]] yes. As the tab entry
describes it, the construction runs in stages on nested protective
intervals. On each interval a family of rows indexed by pairs contains
coalescing nodes whose three principal Lagrange coefficients approach $A$,
$-A$ and $1$, so the Lebesgue function of such a row is at least $A$ there,
while the rows not selected keep their Lebesgue functions locally at most
$2$; a separate exterior row makes the Lebesgue function large outside the
stage intervals, and nesting gives unbounded Lebesgue functions at every
point. For a fixed continuous $f$, stage $k$ offers $N_k=k^2+1$ cluster
values, so two of them have $f$-values within $2\lVert f\rVert_\infty/k^2$ of
each other; choosing the row indexed by that pair and taking $A_k=k$ bounds
the interpolation error by $3\lVert f\rVert_\infty/k+\omega_f(1/k)$, which
tends to zero.

## Written proof

QuietMethod, [square-sample manuscript](https://quietmethod-erdos671.gintsuta-kobo.chatgpt.site/erdos-671-square-samples-proof.pdf),
24 July 2026. `quiet.pdf` contains the original Japanese §§1–8,
pp. 1–8. The scope is both questions for real continuous functions
and the choice $N_k=k^2+1$ in this construction. Interpret Lagrange
interpolation in the usual space of polynomials of degree at most
$n-1$ with $n$ distinct nodes in each row.

## External premises

- The Weierstrass approximation theorem invoked on p. 7 after (15)
  states that for any real continuous $f$ on $[a,b]$ and any
  $\varepsilon>0$ some real polynomial $p$ has
  $\lVert p-f\rVert_\infty<\varepsilon$. The application is to
  $[-1,1]$. A precise reference is Kim Morrison,
  [Mathlib, Weierstrass.lean, lines 90–96](https://github.com/leanprover-community/mathlib4/blob/d13f23b723b8a846827a245b89c10fc7d3f11612/Mathlib/Topology/ContinuousMap/Weierstrass.lean#L90-L96),
  24 September 2026, `exists_polynomial_near_continuousMap`.
- Use ordinary polynomial interpolation and elementary real analysis,
  including uniform continuity on a compact interval and the nested
  interval theorem. The finite node construction and its estimates are
  inside the proof to examine.
