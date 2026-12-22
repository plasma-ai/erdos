---
name: polynomials/chojecki_2026_strong_law_roots_random_littlewood_polynomials/theorem_1_1
title: Theorem 1.1
desc: |
  For one sequence of independent uniform signs, the closed-disk root count
  differs from $n/2$ by $O_\omega(n^{399/400})$ almost surely.
created: 2026-12-22T05:07:20Z
updated: 2026-12-22T05:07:20Z
---

***

**Statement.** In the
[[polynomials/chojecki_2026_strong_law_roots_random_littlewood_polynomials/_index|27 April revision]]
(p. 1), take one sequence $(\epsilon_k)_{k\ge0}$ of independent fair
signs. Let $R_n$ count the zeros of $P_n(z)=\sum_{k=0}^n\epsilon_k z^k$
with $|z|\le1$, repeated according to multiplicity. With probability
one there are finite $C(\omega)$ and $n_0(\omega)$ such that

$$
|R_n-n/2|\le C(\omega)n^{399/400}\qquad(n\ge n_0(\omega)).
$$

Consequently $R_n/(n/2)\to1$ almost surely.

**Read status.** Proof verified for Theorem 1.1 and its application.
The [[../wiki/problems/polynomials/E0522/claims/evidence/verify/whole_claim/report|review]]
and [[../wiki/problems/polynomials/E0522/claims/evidence/verify/whole_claim/grade|grade]]
cover the [ten-page note](https://www.ulam.ai/research/erdos522-final.pdf).
The proof uses the external corollary below at statement depth.

## The three angular means

Put $\rho=1-n^{-401/400}$ for $n\ge2$. Consider the three choices
$r=1,\rho,\rho^{-1}$, each as a fixed rule in $n$. With normalized
angular measure $\mu$, write

$$
\sigma_n(r)^2=\sum_{k=0}^n r^{2k},\qquad
F_{n,r}(\theta)=P_n(re^{i\theta})/\sigma_n(r).
$$

**Smooth comparison (pp. 2–5).** For $\rho\le r\le\rho^{-1}$ the
weights $b_k=r^k/\sigma_n(r)$ have squared sum one and maximum
$O(n^{-1/2})$. In particular $\sum b_k^3=O(n^{-1/2})$. The geometric
sum $\sum b_k^2e^{ikt}$ is $O(n^{-1/2})$ outside distance $n^{-1/2}$
of $2\pi\mathbb Z$. To compare two angles with independent complex
Gaussians one must exclude this strip for each of $2\theta,2\phi$
and $\theta\pm\phi$. The sum matters because opposite angles give
conjugate values. The excluded measure is $O(n^{-1/2})$.

On the remaining set the real covariance is within $O(n^{-1/2})$ of
half the identity. Replacing one summand at a time by a Gaussian with
matching covariance cancels Taylor terms through degree two. The sum
of third moments bounds the remainder. Coupling by covariance square
roots then gives the independent comparison. For a bounded smooth test
$h$ of norm $A=\|h\|_\infty+\|h\|_{C^3}$, Proposition 3.3 gives bias
$O(An^{-1/2})$ against the Gaussian mean and variance $O(A^2n^{-1/2})$
for the angular average. The second estimate uses $h(z)h(w)$.

**Shared signs (pp. 2–3, 6–7).** Put $m=j^4$ and $M=m^{1/100}$.
The smoothed logarithm and small-disk majorant have $A=O(M^3)$ and
Lipschitz constants $O(M)$. At degree $m$ the variance is $O(m^{-0.44})$.
At scales $m^{-1/200}$ and $M^{-2}$ the failure probabilities are
$O(j^{-43/25})$ and $O(j^{-8/5})$, respectively. Both are summable.
The first Borel–Cantelli lemma needs no independence between degrees.

For $m\le n<(j+1)^4$ the old coefficients change by $O(m^{-1/2})$
in squared norm and the added tail has squared norm $O(m^{-1/4})$.
The old signs agree. Orthogonality bounds the angular $L^1$ difference
by $O(m^{-1/8})$, so the test averages change by $O(Mm^{-1/8})$,
smaller than both scales. Thus the estimates hold throughout each
sufficiently late block.

## Removing the cutoff

**Dependency.** Theorem 4.1 (pp. 5–6) uses Fedor Nazarov, Alon Nishry
and Mikhail Sodin, *Log-integrability of Rademacher Fourier series,
with applications to random analytic functions*,
[arXiv:1301.0529v1](https://arxiv.org/abs/1301.0529v1), 3 January
2013. The readers checked the definitions and statement on pp. 1–3,
§1.2, Corollary 1.2 on p. 3. Its proof and the journal versions cited
in the note were outside scope.

On the product of the sign space and the circle $\mathbb R/\mathbb Z$
with normalized measure, take $f$ in the closed span of
$\epsilon_ke^{2\pi ikx}$ for independent fair signs indexed by
$k\in\mathbb Z$. If $\|f\|_2=1$ in this product, then for $p\ge1$
and an absolute $C$,

$$
\int |\log|f||^p\,d(\mathbb P\times dx)\le (Cp)^{6p}.
$$

Take $x=\theta/(2\pi)$ modulo one and coefficients $b_k$ on $[0,n]$,
zero elsewhere. Extra independent signs can be adjoined without changing
the integral. Orthogonality gives angular squared norm one for every
realization. A fixed angle would fail here. At $\theta=0$, $r=1$ and
odd $n$, equal numbers of positive and negative signs give zero with
positive probability.

**Logarithmic averages (pp. 6–8).** With $q=\lfloor\log n\rfloor$,
the bound for $p=2q$ and Jensen's inequality give
$\mathbb E(\int|\log|F_{n,r}||^2\,d\mu)^q\le(2Cq)^{12q}$.
The probability that the integral exceeds $(\log n)^{20}$ is at most
$n^{-2}$ eventually. This estimate sums over all degrees. The small-disk
bound and the angular squared norm control the two tails outside
$2/M\le|F_{n,r}|\le M$ by $O(M^{-2})$ in measure. Cauchy–Schwarz bounds
the omitted absolute log integral by $O_\omega(M^{-1}\log^{10}n)$.
The smoothed logarithm on these tails and its Gaussian truncation error
each cost $O(M^{-2}\log M)$. These errors are $o(n^{-1/200})$.

Proposition 4.5 therefore gives
$\int\log|F_{n,r}|\,d\mu=\mathbb E\log|G|+O_\omega(n^{-1/200})$
for a standard complex Gaussian $G$. Intersecting three events gives
one event of probability one for the three radius rules.

## Counting boundary roots

Set $J(v)=\int\log|P_n(e^{v+i\theta})|\,d\mu$ and
$u=-\log\rho\asymp n^{-401/400}$. Each root $\alpha$ contributes
$\max(v,\log|\alpha|)$ to $J(v)$ by Jensen's formula. The right
derivative at zero counts the closed disk. The two secants give

$$
\frac{J(0)-J(-u)}{u}\le R_n\le\frac{J(u)-J(0)}{u}.
$$

For the upper bound on pp. 9–10 the note instead takes the reciprocal
polynomial. Exactly $n-R_n$ of its roots lie **strictly** inside the
disk, since both end coefficients are nonzero. Using its closed
count would double-count boundary roots. The identity of means under
angle reversal recovers the upper secant without changing the sign
sequence in the block estimates.

The common Gaussian mean cancels. The function $\log\sigma_n(e^v)$
has derivative $n/2$ at zero and second derivative twice the variance
of $k$ under weights proportional to $e^{2kv}$, at most $n^2/2$.
The two errors $O(n^2u)$ and $O_\omega(n^{-1/200}/u)$ are both of
order at most $n^{399/400}$. Dividing by $n/2$ gives relative error
$O_\omega(n^{-1/400})$ on the same event.

**Bears on.**

- [[../wiki/problems/polynomials/E0522/_index|Problem 522]] for the
  successive partial polynomials of one sign sequence.
