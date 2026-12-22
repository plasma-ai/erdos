# Problem 1156

Frozen on 22 December 2026 at 03:46:11 UTC. The contract was
`docs/verification.md`. Filenames below identify the supplied readings.
The cited editions and page references identify their contents.

## Problem

wiki/problems/graph_coloring/E1156/_index.md, Statement and Formulation

**Statement.** Let $G$ be a random graph on $n$ vertices, in which every edge is
included independently with probability $1/2$.

Is there some constant $C$ such that that chromatic number $\chi(G)$ is, almost
surely, concentrated on at most $C$ values?

Is it true that, if $\omega(n)\to \infty$ sufficiently slowly, then for every
function $f(n)$

$$
\mathbb{P}(\lvert\chi(G)-f(n)\rvert<\omega(n))<1/2
$$

if $n$ is sufficiently large?

**Formulation.** The first question allows any $C$ values, including widely
separated ones. The formulation in the 1992 appendix to Alon and Spencer's
*The Probabilistic Method*, as quoted by Heckel [He21], concerns intervals
of bounded length. The second question requires the strict probability
bound at every sufficiently large $n$.

There is no separate modified Statement. The historical quotation in
`premises/heckel.png` is from Annika Heckel, *Non-concentration of the
chromatic number of a random graph*, [arXiv:1906.11808v2](https://arxiv.org/abs/1906.11808v2),
p. 2, paragraph beginning “In his appendix”. This excerpt is from
library/graph_coloring/heckel_2021_non_concentration_chromatic_number_random_graph/heckel_2021_non_concentration_chromatic_number_random_graph.pdf.

## Claim and consequences

wiki/problems/graph_coloring/E1156/claims/2026_11_18_howe_huffman_kohlmeyer_kruer.md,
Claim, Covers and Depends on

**Claim.** For $G\sim G(n,1/2)$ and any fixed $0<d<1/4$, Howe, Huffman,
Kohlmeyer and Kruer claim that
$\sup_{t\in\mathbb R}\mathbb P(|\chi(G)-t|\le n^d)\to0$.

**Covers.** Both questions of
[[problems/graph_coloring/E1156/_index|Problem 1156]]. The mass of any
deterministic set of at most $C$ integers is bounded by $C$ times this
supremum, even for widely separated values. For every positive
$\omega(n)\to\infty$ eventually bounded by $n^d$, the supremum would also
give the strict bound $1/2$ for every center at every sufficiently large
order.

**Depends on.**
[[../library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1|Theorem 1.1 and §6]].
The paper uses estimates from Heckel and Panagiotou on tame colorings.

## Source and written proof

library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/_index.md, mathematical summary

The authors claim a
[[../library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/theorem_1_1|uniform bound over interval centers]]
for all sufficiently large graph orders. Section 6 applies it to both
questions of [[problems/graph_coloring/E1156/_index|Problem 1156]].
The argument uses the coloring profile estimates of
[Heckel and Panagiotou](https://arxiv.org/abs/2306.07253v3), §7.

### theorem_1_1.md

**Source.**
[[../library/graph_coloring/howe_et_al_2026_anti_concentration_chromatic_number_dense_random_graph/_index|Howe et al.]],
[version 1](https://hexagonmath.org/pdf/2611.00582v1), Theorem 1.1, p. 1,
and §6, p. 16.

**Statement.** Let $G_n$ have $n$ vertices and independent edges with
probability $1/2$. For every fixed $0<d<1/4$ the authors claim

$$
\lim_{n\to\infty}\sup_{t\in\mathbb R}
\mathbb P\bigl(|\chi(G_n)-t|\le n^d\bigr)=0.
$$

**Proof pointer.** Section 6 takes a subsequence on which the fractional
part of the independent set size parameter $\alpha_0(n)$ converges. The
limit determines which estimate to apply, including a separate comparison
at $1/3$ and endpoint estimates at $0$ and $1$. In the Gaussian comparisons
the interval shrinks after normalization.

### Full text

The supplied `proof.pdf` covered pp. 1–16, §§1–6. Will Howe, Grant Huffman,
Jensen Kohlmeyer and Liam Kruer, *Anti-concentration of the chromatic number
of a dense random graph*, manuscript dated 17 November 2026,
[Hexagon 2611.00582v1](https://hexagonmath.org/pdf/2611.00582v1),
18 November 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The supplied file was the unmodified versioned PDF. The printed formulas
control the reading.

## Outside results on colouring profiles

Reference [3] in the proof is Annika Heckel and Konstantinos Panagiotou,
*Colouring random graphs: Tame colourings*, [arXiv:2306.07253v3](https://arxiv.org/abs/2306.07253v3),
25 September 2024. The entire cited edition was supplied as `premises/hp.pdf`.
The page numbers below are **PDF pages**, two larger than the body
page numbers. The statements, hypotheses and proof passages in that
file are the originals. The index below uses the notation of [3].

Definitions 2.1 and 2.3, Lemma 2.2 and Proposition 2.4, PDF pp. 8–10,
distinguish complete and partial profiles, the ordered count $X$ and
unordered count $\bar X$, the independent-edge and fixed-edge laws,
and tame profiles. In [3], $b=1/(1-p)$, $m=\lfloor p\binom n2\rfloor$,
$\kappa_u=uk_u/n$, $\kappa=\sum_u\kappa_u$, and a partial profile
$\boldsymbol\lambda$ has $\ell_u=\lambda_un/u$ classes of size $u$.
Equation (1.6) defines the first-moment threshold $k_t$.
Lemmas 3.1–3.2, PDF p. 12, give the independent-set notation.

For §1.1 of the manuscript, use [3] §7.1, PDF pp. 39–41,
(7.1)–(7.7) and Lemmas 7.1–7.4 for the continuous optimum, the
tilt, derivative and threshold. In particular the optimizer for
$1<\rho<t$ is $p_u=e^{x_t(\rho)+uy_t(\rho)}/d_u$, normalized to mass
one and mean $\rho$. In §7.2, PDF pp. 41–42, Lemmas 7.5–7.7 and
(7.9)–(7.12) give the centered parameters and gap probabilities
$\xi_i$ for $i=\alpha-u$. For integer $t=\alpha_0-O(1)$ and
$2\le n/k=t-\Theta(1)$, $\mu_n,\lambda_n=O(1)$ and
$\xi_{i+1}\le C2^{-i}\xi_i$ for $\alpha-t\le i<\alpha-1$.
Lemma 7.8 on the limits is on PDF p. 43.

For integers $n,k,t$ with $t=\alpha-O(1)$ and $n/k=t-\Theta(1)$,
Lemma 7.17, PDF pp. 48–49, gives an integer profile $\mathbf k^*$
with $\sum_u|k_u^*-\xi_{\alpha-u}k|=O(\sqrt{\ln n})$, no classes
below some $u^*=\alpha-O(\sqrt{\ln n})$ and
$\ln\mathbb E_{1/2}\bar X_{\mathbf k^*}=L_0(n,k,t)+O(\ln^{3/2}n)$.
See also Lemmas 7.18–7.19, PDF pp. 50–51, on the total expectation.

For the relevance conditions used in manuscript §3.2, pp. 7–8,
see [3] Definitions 4.1–4.2, events $A_\pi,B_\pi,C_\pi,D_\pi$,
$Z_{\mathbf k}$ and Propositions 4.3–4.4, PDF pp. 15–16.
Lemmas 5.1–5.3 and their witness counts are on PDF pp. 16–21.
Definition 6.1, Fact 6.2, (6.1)–(6.2) and Lemmas 6.3–6.5,
PDF pp. 21–24, give the conditions in both directions, classification
of parts and split by identical vertex fraction. A part $S$ is
$z$-composed relative to $\pi$ if it meets exactly $z$ parts. For
two ordered partitions of the same profile, the requirements of
Definition 6.1 in each direction are $z\le2$ or
$z\ge u-2(\alpha-u)-1$ for each size-$u$ part, a $1,u-1$ split if
$z=2$, and at most $\ln^3 n$ two-composed parts that cover all but
at most one vertex of some part on the other side. Fact 6.2 and the
next paragraph describe the identical, scrambled and exceptional
parts and the $2\ln^3 n$ bound. The detailed overlap estimates are
in §§6.1–6.2, PDF pp. 24–36, and Appendix A.7–A.10.

Manuscript §§3.2, 4.2 and 5.1 cite estimates on intermediate masses.
See [3] Lemmas 3.3–3.6 on PDF pp. 12–13 and Appendix A.2–A.3.
For fixed $0<p<1$, a partial or complete profile supported in
$[0.1\alpha,10\alpha]$ with $\sum\kappa_u(\alpha-u)^2=O(1)$
has log unordered expectation under either law
$n\varphi(\boldsymbol\kappa)+O(n\ln\ln n/\ln n)$, where

$$
\varphi(\boldsymbol\kappa)=-(1-\kappa)\ln(1-\kappa)+
\frac{\ln b}2\sum_u\kappa_u(\alpha_0-1-2/\ln b-u).
$$

For a complete profile with this support and
$n/k>\alpha_0-1-2/\ln b+C$ at fixed $C>0$, Lemma 3.4 bounds
either log expectation above by $-Cn\ln b/2+o(n)$ without the
second-moment condition on gaps.

In Lemmas 3.5–3.6 take fixed $\varepsilon>\delta>0$ and fixed
$0<p<1$, integer $a=\alpha_0-O(1)$ with $\mu_a\ge n^{1+\varepsilon}$,
$u^*\sim2\log_b n$ and profiles supported on $[u^*,a]$.
Lemma 3.5 bounds either log unordered expectation below by
$n[-(1-\kappa)\ln(1-\kappa)-(1-\delta\ln b/2)\kappa]+O(\ln^2n)$.
Lemma 3.6 gives, for some $C(\varepsilon)>0$, uniformly over
$\boldsymbol\lambda\le\boldsymbol\kappa$ with
$\ln^{-3}n\le\sum_u\lambda_u\le C(\varepsilon)$,

$$
\mathbb E_p\bar X_{\boldsymbol\lambda}
\ge \exp(\Theta(n/\ln^3 n))\prod_u\binom{k_u}{\ell_u}^2.
$$

The other subprofile estimate cited on manuscript p. 8 is
[3] Lemma 7.20(d), equation (7.33), PDF pp. 51–52. Section 7
takes $p=1/2$. For $a\in\{\alpha-1,\alpha-2\}$ and
$k=k_a+o(n/\ln^2n)$, the lemma supplies a profile $\mathbf k^*$.
If $\mu_a\ge n^{1.05}$, then for each fixed $\delta>0$ there
exists $C_\delta>0$ such that eventually, simultaneously for all
subprofiles $\boldsymbol\lambda\le\boldsymbol\kappa^*$ with
$\delta\le\sum_u\lambda_u\le1-\delta$,
$\mathbb E_p\bar X_{\boldsymbol\lambda}
\ge\exp(C_\delta n)\prod_u\binom{k_u^*}{\ell_u}^2$.
The proof appears on PDF pp. 52–54. Its supporting estimates are
in §7.4, Appendix A.11 and Appendix B.

For the near-identical count cited on manuscript p. 15, see
[3] Lemma 6.5, PDF p. 24, and especially its counting argument
in §6.3, PDF pp. 36–39, (6.28)–(6.31). For a tame $a$-bounded
profile with $a=\alpha_0-O(1)$, the sum of
$\mathbb P(A_\pi\cap A_{\pi'})$ over similar pairs divided by
$(\mathbb E Z_{\mathbf k})^2$ is at most
$n^{O(1)}/\mathbb E\bar X_{\mathbf k}$. The probability here is
in the fixed-edge model. Equation (6.2) takes similar pairs to have
identical vertex fraction above $1-n^{-c/3}$ for the constant $c$
of Definition 2.3. The intermediate unweighted enumeration and
forbidden-edge estimates are printed separately in that argument.

## Probability results

The following source statements and elementary facts are supplied
separately from the authors' manuscript. They do not include any
application to the submitted argument.

**Poisson approximation.** An independent source for the
dependency-neighborhood form is R. Arratia, L. Goldstein and L. Gordon,
*Two moments suffice for Poisson approximations: The Chen–Stein method*,
Ann. Probab. 17 (1989), 9–25, §2 and Theorem 1, pp. 10–11,
[premises/agg.pdf, PDF pp. 2–3](https://dornsife.usc.edu/larry-goldstein/wp-content/uploads/sites/221/2023/06/AGG-1.pdf).
Let $I_i$ be Bernoulli indicators of means $p_i>0$, with
$0<\lambda=\sum_i p_i<\infty$. Suppose $i\in B_i$ and $I_i$
is independent of the joint family outside $B_i$ for every $i$.
Put $b_1=\sum_i\sum_{j\in B_i}p_ip_j$ and
$b_2=\sum_i\sum_{j\in B_i\setminus\{i\}}\mathbb E(I_iI_j)$.
Then $b'_3=0$ in Theorem 1 and

$$
\sup_A|\Pr(\textstyle\sum I_i\in A)-\Pr(\mathrm{Poisson}(\lambda)\in A)|
\le (b_1+b_2)(1-e^{-\lambda})/\lambda .
$$

Their variation norm on p. 11 is twice this supremum.

**Hoeffding.** W. Hoeffding, *Probability inequalities for sums
of bounded random variables*, JASA 58 (1963), 13–30,
[premises/hoeffding.pdf](https://www.cs.rpi.edu/academics/courses/spring06/random/hoefding.pdf),
pp. 13 and 16 (PDF pp. 2 and 5), Theorem 2, (2.6). Independent
$X_i\in[a_i,b_i]$ satisfy
$\Pr(\sum_i(X_i-\mathbb EX_i)\ge s)\le
\exp(-2s^2/\sum_i(b_i-a_i)^2)$ for $s>0$ and positive denominator.
The statement in print is for the average.

**Bounded differences and Efron–Stein.** For square-integrable
$F$ of finitely many independent coordinates, let $F^{(i)}$
replace coordinate $i$ by an independent copy. Then
$\operatorname{Var} F\le\frac12\sum_i\mathbb E(F-F^{(i)})^2$.
Indeed, reveal coordinates in order and add the variances of the
orthogonal conditional-mean increments. Conditionally on the past,
the variance at step $i$ is half the expected squared difference
of two copies of the conditional mean using independent $i$th
coordinates. Jensen with common future coordinates gives the bound.
If changing coordinate $i$ costs at most $c_i$, the centered
increment has conditional range of length at most $c_i$. Its log
moment generating function is bounded by $t^2c_i^2/8$, since the
second derivative is a tilted variance at most $c_i^2/4$ and
the value and derivative vanish at zero. Iterating and minimizing
over $t$ gives either one-sided tail at distance $s>0$ bounded by
$\exp(-2s^2/\sum_i c_i^2)$ for positive denominator.

**Harris.** For bounded increasing functions of independent
Bernoulli variables the covariance is nonnegative. In one coordinate
it is $p(1-p)$ times the product of the two increments. For more
coordinates, condition on the last coordinate, use induction on
the conditional covariance and the one-variable formula for the
two conditional means, which remain increasing. Negating one
function reverses the inequality.

**Pinsker.** With natural logs,
$D(P\|Q)\ge2\sup_A|P(A)-Q(A)|^2$ for finite probability vectors.
Group the outcomes into $A,A^c$ and apply the log-sum inequality
from convexity of $x\ln x$. For fixed $q=Q(A)$ in $(0,1)$ the
binary divergence as a function of $p=P(A)$ vanishes together
with its slope at $q$, and has second derivative
$1/[p(1-p)]\ge4$. Boundary cases follow by limits.

**Paley–Zygmund.** If $X\ge0$, $0<\mathbb E X^2<\infty$ and
$0\le\theta<1$, Cauchy–Schwarz on $\{X>\theta\mathbb EX\}$
gives probability at least $(1-\theta)^2(\mathbb EX)^2/\mathbb EX^2$.
Elementary background also includes Stirling's formula, Markov's
inequality, convergence of standardized Poisson variables of
diverging means to the normal law, and the continuity theorem for
moment generating functions on an open interval about zero.
