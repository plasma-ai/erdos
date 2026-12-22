# Problem 817

Frozen 2026-12-22 05:02:10 UTC.

## wiki/problems/additive_combinatorics/E0817/_index.md

**Statement.** Let $k\geq 3$ and define $g_k(n)$ to be the minimal $N$ such that
$\{1,\ldots,N\}$ contains some $A$ of size $\lvert A\rvert=n$ such that

$$
\langle A\rangle = \left\{\sum_{a\in A}\epsilon_aa: \epsilon_a\in \{0,1\}\right\}
$$

contains no non-trivial $k$-term arithmetic progression. Estimate $g_k(n)$. In
particular, is it true that

$$
g_3(n) \gg 3^n?
$$

**Formulation.** The erdosproblems.com wording, accessed 2026-09-18 (the page
showed no last-edited date). $\langle A\rangle$ includes the empty sum $0$; a
$k$-term progression $\{x,x+d,\ldots,x+(k-1)d\}$ is non-trivial when $d\ne0$
(Korsky's "nonconstant").

## wiki/problems/additive_combinatorics/E0817/claims/2026_09_05_costa.md

**Claim.** The displayed question of
[[problems/additive_combinatorics/E0817/_index|Problem 817]], whether
$g_3(n)\gg3^n$, has a negative answer:

$$
\liminf_{n\to\infty}\frac{g_3(n)}{3^n}=0,
$$

so no constant $c>0$ and no $n_0$ make $g_3(n)\ge c\,3^n$ for every
$n\ge n_0$ (Corollary 1.2). The preprint's Theorem 1.1 is the quantitative
form: for every $\varepsilon>0$ there is an integer $d\ge2$ with
$g_3(d\ell)\le\varepsilon3^{d\ell}$ for all large $\ell$; the integer $d$
depends on $\varepsilon$, and for a fixed $d$ the construction gives only a
constant multiple of $3^{d\ell}$.

## Written proof

Simone Costa, [arXiv:2609.06303v1](https://arxiv.org/abs/2609.06303v1),
5 September 2026. `costa.pdf` contains the definitions, Theorem 1.1,
Corollary 1.2 and §§2–3, pp. 1–3. The subject is the estimate along
multiples of $d$ and its consequence for the displayed $k=3$ question.

## External premises

- S. Korsky, [arXiv:2606.24139v1](https://arxiv.org/abs/2606.24139v1),
  23 June 2026, `korsky-ternary.pdf`, pp. 6–7, Proposition 4.1
  and Corollary 4.2. These give the ternary characterization in
  Costa Proposition 2.1.
- OpenAI, [An explanation of the proof of Erdős Problem 1](https://www.erdosproblems.com/static/1-proof.pdf),
  September 2026, `coefficients.pdf`, §§2–6, pp. 2–8. The source
  is the edition with the determinant inequality (16), coefficient
  equations (21)–(23) and injectivity (25). Costa Proposition 2.2
  states the required inequalities, limit and range of injectivity.
