# Mathematical subject for Problem 935

Frozen 2026-12-22 02:23 UTC.

Registry PALOMAR-2026-12-18-000130-v1, steven-khimba/palomar935 at 8cfba7dcdb2d3a9d616c43e7e7aaf8e140fbfc25, archive member Challenge.lean.

Targets Erdos935.erdos_935.parts.i, Erdos935.erdos_935.parts.ii, Erdos935.erdos_935.parts.iii.

**Statement.** For any integer $n=\prod p^{k_p}$ let $Q_2(n)$ be the powerful
part of $n$, so that

$$
Q_2(n) = \prod_{\substack{p\\ k_p\geq 2}}p^{k_p}.
$$

Is it true that, for every $\epsilon>0$ and $\ell\geq 1$, if $n$ is sufficiently
large then

$$
Q_2(n(n+1)\cdots(n+\ell))<n^{2+\epsilon}?
$$

If $\ell\geq 2$ then is

$$
\limsup_{n\to \infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^2}
$$

infinite?

If $\ell\geq 2$ then is

$$
\lim_{n\to \infty}\frac{Q_2(n(n+1)\cdots(n+\ell))}{n^{\ell+1}}=0?
$$

**Claim.** Steven Kearney claims all three assertions of
Problem 935 in Lean. For
$M=n(n+1)\cdots(n+\ell)$ and fixed $\ell\ge1$, $Q_2(M)<n^{2+\varepsilon}$
eventually for every $\varepsilon>0$. For fixed $\ell\ge2$, $Q_2(M)/n^2$
has infinite limsup and $Q_2(M)/n^{\ell+1}$ tends to zero.

# erdos_935_parts_i

For every real $\varepsilon>0$ and integer $\ell\ge1$, Kearney states that
$Q_2(M)<n^{2+\varepsilon}$ for all sufficiently large integers $n$, where
$M=n(n+1)\cdots(n+\ell)$ and $Q_2$ retains each full prime power of
exponent at least two.

# erdos_935_parts_ii

For every integer $\ell\ge2$ and real $C$, Kearney states that
$Q_2(n(n+1)\cdots(n+\ell))>Cn^2$ for arbitrarily large positive integers
$n$, where $Q_2$ denotes the largest powerful divisor.

# erdos_935_parts_iii

For every integer $\ell\ge2$, Kearney states that the largest powerful
divisor of $n(n+1)\cdots(n+\ell)$, divided by $n^{\ell+1}$, tends to
zero as $n\to\infty$.
