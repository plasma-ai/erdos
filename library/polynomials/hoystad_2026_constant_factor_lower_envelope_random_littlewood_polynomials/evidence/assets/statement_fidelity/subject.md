# Mathematical subject for Problem 524

Frozen 2026-12-22T02:38:51Z.

Registry PALOMAR-2026-12-09-000027-v1. Repository saasom/Erdos524 at e8cc36f25e1e074690e341a2b01b7348cf9f2dcf. Archive member Challenge.lean.

Targets Erdos.Problem524.erdos524_upperEnvelope, Erdos.Problem524.erdos524_theta1_bounds, Erdos.Problem524.erdos524_theta1_liminf, Erdos.Problem524.erdos524_theta1, Erdos.Problem524.erdos524_theta1_exact_liminf, Erdos.Problem524.erdos524_exactConstant, Erdos.Problem524.erdos524_lowerEnvelope_bounds, Erdos.Problem524.erdos524_lowerEnvelope, Erdos.Problem524.erdos524.

Source wiki/problems/polynomials/E0524/_index.md lines 27–45

**Statement.** For any $t\in (0,1)$ let $t=\sum_{k=1}^\infty
\epsilon_k(t)2^{-k}$ (where $\epsilon_k(t)\in \{0,1\}$). What is the correct
order of magnitude (for almost all $t\in(0,1)$) for

$$
M_n(t)=\max_{x\in [-1,1]}\left\lvert \sum_{k\leq n}(-1)^{\epsilon_k(t)}x^k\right\rvert?
$$

**Formulation.** The erdosproblems.com statement was corrected on 27 December
2025, after a thread comment, to the signs $(-1)^{\epsilon_k(t)}$ and the
interval $[-1,1]$; the earlier text used the digits $\epsilon_k(t)$ themselves
and the interval $[0,1]$, for which the maximum is just the digit sum. Erdős
[Er61, p. 253] defines $M_n(t)$ as the maximum over $\lvert x\rvert\le1$, says
that the law of the iterated logarithm gives its upper bound, asks for its exact
lower bound, which "seems very difficult", and attributes the problem to Salem
and Zygmund [SaZy54]. The question is read as Erdős reads it and as Letwin and
Sawhney read it: for almost every $t$, the signs are independent Rademacher
variables, and the question asks for the almost sure lower envelope of
$M_n(t)$, the upper envelope being Salem and Zygmund's.

Source wiki/problems/polynomials/E0524/claims/2026_12_08_hoystad.md lines 33–44

**Claim.** For the binary signs and $M_n(t)$ of
[[problems/polynomials/E0524/_index|Problem 524]], let
$a_*=(3\pi^2/4)^{1/3}$ and $\psi(n)=\sqrt n\exp(-a_*(\log\log n)^{1/3})$.
Sigurd Høystad claims that for one constant $K_*\in(0,\infty)$ and
Lebesgue-almost every $t\in(0,1)$,

$$
\limsup_n\frac{M_n(t)}{\sqrt{2n\log\log n}}=1,\qquad
\liminf_n\frac{M_n(t)}{\psi(n)}=K_*.
$$

The constant is independent of $t$ and is not evaluated.

Source library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_1.md lines 19–40

## Statement

Write $b_k(t)$ for the $k$th binary digit of $t\in(0,1)$, taking the
terminating expansion for dyadic rationals, and set

$$
M_n(t)=\max_{x\in[-1,1]}\left|\sum_{k=1}^n(-1)^{b_k(t)}x^k\right|,
\qquad a_*=(3\pi^2/4)^{1/3},\qquad
\psi(n)=\sqrt n\exp(-a_*(\log\log n)^{1/3}).
$$

The author claims that there are constants $0<c\le K_*\le C<\infty$
such that for Lebesgue-almost every $t$, simultaneously,

$$
\limsup_n\frac{M_n(t)}{\sqrt{2n\log\log n}}=1,\qquad
\liminf_n\frac{M_n(t)}{\psi(n)}=K_*,\qquad
\liminf_n\frac{\log(M_n(t)/\sqrt n)}{(\log\log n)^{1/3}}=-a_*.
$$

On that same set, $M_n(t)\ge c\psi(n)$ eventually and
$M_n(t)\le C\psi(n)$ infinitely often.

Source library/polynomials/hoystad_2026_constant_factor_lower_envelope_random_littlewood_polynomials/theorem_1_2.md lines 19–31

**Statement.** Let $g_1,\ldots,g_n$ be independent standard normal
variables and $G_n(s)=n^{-1/2}\sum_{k=1}^n g_k e^{-ks/n}$. The author
claims that there exist $K,C_0>0$ and $L_0\ge2$ such that for all real
$L\ge L_0$ and all integers $n\ge C_0 L^6 e^{4L}$,

$$
-\frac{2L^3}{3\pi^2}-K L^2
\le\log\mathbb P\left(\sup_{s\ge0}|G_n(s)|\le e^{-L}\right)
\le-\frac{2L^3}{3\pi^2}+K L^2.
$$

For the upper bound alone the paper gives $K=4+\pi/\sqrt2$,
$L_0=\max(2,\pi/\sqrt2)$ and $n\ge e^{4L}$.
