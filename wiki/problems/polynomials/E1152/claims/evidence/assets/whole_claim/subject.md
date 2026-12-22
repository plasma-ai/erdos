# Problem 1152

Frozen on 22 December 2026 at 04:01:54 UTC. The contract was
`docs/verification.md`. The original problem and claim extracts follow,
with the two brief booklet quotations paraphrased.

## Problem and formulation

wiki/problems/polynomials/E1152/_index.md, Statement and Formulation

**Statement.** For $n\geq 1$ fix some sequence of $n$ distinct numbers
$x_{1n},\ldots,x_{nn}\in [-1,1]$. Let $\epsilon=\epsilon(n)\to 0$.

Does there always exist a continuous function $f:[-1,1]\to \mathbb{R}$ such that
if $p_n$ is a sequence of polynomials, with degrees $\deg p_n<(1+\epsilon(n))n$,
such that $p_n(x_{kn})=f(x_{kn})$ for all $1\leq k\leq n$, then $p_n(x)\not\to
f(x)$ for almost all $x\in [-1,1]$?

**Formulation.** The erdosproblems.com wording, accessed 2026-12-05 (page last
edited 23 January 2026), of item 2.42 of the 1999 booklet [Va99]. The array and
the sequence $\epsilon(n)$ are fixed first, and $f$ may depend on both; the
conclusion must hold for every sequence of interpolants within the degree bound,
the exceptional null set depending on the sequence. A smaller $\epsilon(n)$ only
shrinks the class of admissible sequences, so nothing is lost by taking
$\epsilon(n)>0$; when $(1+\epsilon(n))n\le n$, every admissible $p_n$ is the
Lagrange interpolant of degree below $n$. The booklet allows arbitrarily slow
convergence of $\varepsilon_n$ to zero and asks for almost-everywhere
divergence (PDF p. 5). The online question asks for
$p_n(x)\not\to f(x)$ almost everywhere, which also allows convergence to a
wrong value.

There is no separate modified Statement. The historical text is
item 2.42 on the left leaf of PDF p. 5 of
*Some of Paul's Favorite Problems*, Budapest, July 1999, held in
library/number_theory/various_1999_some_pauls_favorite_problems/.

## Claim and consequences

wiki/problems/polynomials/E1152/claims/2026_09_04_gu.md, Claim and Depends on

**Claim.** For each $n$ let $X_n\subset[-1,1]$ have $n$ distinct points, and
let $r_n\ge0$ be integers with $r_n/n\to0$. Theorem 1 of the write-up
*Almost everywhere divergence of polynomial interpolation with sublinear
excess degree* (Zenodo record 10.5281/zenodo.22549777, version 7 of
2026-09-06 under the concept record 10.5281/zenodo.22312935, whose record
lists its creator as anonymous) states that
there is a continuous $f:[-1,1]\to\mathbb R$ such that every sequence of real
polynomials $p_n$ of degree at most $n+r_n$ with $p_n=f$ on $X_n$ satisfies

$$
\limsup_{n\to\infty}\lvert p_n(x)\rvert=\infty
\quad\text{for almost every }x\in[-1,1],
$$

the exceptional null set depending on the sequence. This answers
[[problems/polynomials/E1152/_index|Problem 1152]] yes, in a stronger form:
given $\epsilon(n)\to0$, put $r_n=\max\{0,\lceil\epsilon(n)n\rceil-1\}$, so
that $\deg p_n<(1+\epsilon(n))n$ implies $\deg p_n\le n+r_n$, and
unboundedness at $x$ excludes $p_n(x)\to f(x)$. The same $f$ serves every
admissible sequence, as the question requires, and the quantifier order
matches: the null set may depend on $(p_n)$. The write-up presents the
theorem as the extension of the Erdős–Vértesi almost-everywhere divergence
of Lagrange interpolation, for arbitrary arrays, to non-unique interpolation
with $o(n)$ excess degree, in contrast with the theorem of Erdős, Kroó and
Szabados [EKS89] in the erdosproblems.com commentary, that for a fixed
$\epsilon>0$ suitable arrays give every continuous $f$ uniformly convergent
interpolants of degree below $(1+\epsilon)n$. Its inputs are a construction of
Olevskii and Ulanovskii in Bernstein spaces and the uniform Christoffel–Darboux
kernel asymptotics of Kriecherbauer, Schubert, Schüler and Venker; a finite
interpolation construction forces large values on a fixed fraction of a
local interval uniformly over the admissible corrections, finitely many such
data sets rule out common sets of bounded values, and the Baire category
theorem gives one $f$.

**Depends on.** No page of this wiki: the inputs are cited from the
literature.

## Written proof

Anonymous, *Almost everywhere divergence of polynomial interpolation
with sublinear excess degree*, Zenodo v7, 6 September 2026,
[DOI 10.5281/zenodo.22549777](https://doi.org/10.5281/zenodo.22549777),
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The [archive](https://zenodo.org/records/22549777/files/erdos-1152-lean.zip)
contains `PROOF.tex` and `PROOF.pdf` in `erdos-1152/paper/`. The
[standalone PDF](https://zenodo.org/records/22549777/files/erdos-1152-interpolation-divergence.pdf)
is the same print.

Both readers had pp. 1–15 of the print and the original TeX,
including the bibliography on p. 16. Lines 1245–1264 of the TeX
were blanked, omitting the code and AI declarations. The theorem,
all arguments and all consequence sentences were included. The paper's
result covers all arrays and all nonnegative integer sublinear excess
sequences.

| Paper | Material |
|---|---|
| §1, pp. 1–2 | Theorem 1, (1.1), and the strict degree formulation |
| §2, pp. 2–4 | Localized functions and alternating peaks, Lemmas 2–3 |
| §3, pp. 4–6 | Equilibrium and kernel estimates, Lemmas 4–5 |
| §§4–5, pp. 6–10 | Local amplification and low density, Propositions 6–7 |
| §6, pp. 10–14 | Arbitrary arrays, (6.1)–(6.4), Lemmas 8–9, Proposition 10 |
| §7, pp. 14–15 | Common low sets, Proposition 11 |
| §8, p. 15 | Lemmas 12–13 and proof of Theorem 1 |

Theorem 1 has the quantifiers and conclusion stated in the Claim.
The following restatements identify the steps used in the proof.

- Lemmas 2–3, lines 111–256, supply entire functions with a logarithmic
  peak away from the prescribed nodes and summable tails. With $K$
  alternating peak intervals a polynomial correction of degree at most
  $d$ leaves at least $(K-d-1)/2$ intervals high.
- Lemmas 4–5, lines 261–417, compute the equilibrium density of mass
  $t$ and the kernel estimates for $m=\lfloor ts\rfloor$. The kernel
  uses a basis of the polynomials of degree below $m$ with the two
  half-weights. The scale is $c_s=s/2$. The normalized sine limit
  (3.6) uses bounded shifts at $y\in A=[-1/4,1/4]$. With
  $A\Subset J_0\Subset J_1$, (3.7) bounds $|K_s(x,z)|/c_s$ by
  $C/(1+s|x-z|)$ for $x,z\in J_1$ and (3.8) bounds it by $Cs^{-5/6}$
  for $x\in[-b,b]\setminus J_0$, $z\in A+O(s^{-1})$.
- Propositions 6–7, lines 423–775, force large values on a fixed
  fraction of a local interval using either weighted polynomials or
  trigonometric polynomials where the nodes are sparse. The growth
  bound off the kernel interval uses mass $(m-1+6k)/s$.
- In §6, lines 780–1075, a subsequence of node measures converges
  weakly. Above the minimum potential, exponential growth dominates
  the Remez bound. At the minimum, zero density gives the sparse case.
  At positive density, rescaling yields the field needed by Proposition
  6. Proposition 10 allows deletion of any fixed finite set of nodes.
- In §§7–8, lines 1080–1243, finitely many rows force a small common
  low set for all admissible choices of the interpolants. Stability
  and polynomial approximation give dense interiors. Baire category
  then supplies one function before the sequence is fixed.

## Outside analytic results

The source list records the statements supplied for review, including
the printed uniformity claim in (1.25). The review rejects unrestricted
uniformity across a change of formula. The supported ranges for
Lemma 5 are the common bulk interval and a fixed positive separation.
The source copies were assembled on 22 December 2026 UTC.

### Sampling

The paper cites A. Olevskii and A. Ulanovskii, *On irregular sampling
and interpolation in Bernstein spaces*, Proc. Steklov Inst. Math. 303
(2018), 178–192,
[DOI 10.1134/S0081543818080151](https://doi.org/10.1134/S0081543818080151),
Theorem C(i), Theorem 1(i) and the construction of Lemma 4.1.
That edition is unavailable here. The paper gives its own version
of the construction in §2. The two sampling results used there are
supplied independently in the same authors' earlier primary publication,
*On irregular sampling in Bernstein spaces*, C. R. Acad. Sci. Paris,
Ser. I 353 (2015), 47–50,
[DOI 10.1016/j.crma.2014.10.018](https://doi.org/10.1016/j.crma.2014.10.018),
pp. 47–48 (PDF pp. 1–2).

* Page 47 defines $B_\sigma$ by the bound
  $|f(x+iy)|\le C_f\exp(\sigma|y|)$ for entire $f$.
  A uniformly discrete set $\Lambda\subset\mathbb R$ has pairwise
  distances bounded below by a positive number. It is sampling if
  $\|f\|_{\infty,\mathbb R}\le K\sup_{\lambda\in\Lambda}|f(\lambda)|$
  for every $f\in B_\sigma$, with $K(\Lambda,B_\sigma)$ the least
  constant. Its lower density is
  $D^-(\Lambda)=\lim_{l\to\infty}\min_a\#(\Lambda\cap(a,a+l))/l$.
* The Beurling criterion at the top of p. 48 says a uniformly discrete
  set is sampling for $B_\pi$ exactly when $D^-(\Lambda)>1$.
* Theorem 1, (1), p. 48, gives for every uniformly discrete set with
  $D^-(\Lambda)=1$ and every $0<\sigma<\pi$ the lower bound
  $K(\Lambda,B_\sigma)\ge C\log(\pi/(\pi-\sigma))$, with an
  absolute positive constant. The convention on constants is printed
  immediately above the theorem.
* Theorem 3, (2), p. 48, supplies a separate check. On $M>n$
  distinct unit-circle points the sampling constant for degree
  at most $n$ is at least $C\log(n/(M-n))$.

### Weighted kernels and equilibrium measures

T. Kriecherbauer, K. Schubert, K. Schüler and M. Venker,
*Global asymptotics for the Christoffel–Darboux kernel of random
matrix theory*, [arXiv:1401.6772v2](https://arxiv.org/abs/1401.6772v2),
1 September 2015, the full preprint. All following references are to
its printed and PDF pages, which coincide. The article's own notation
is used in this list.

* Page 3, (1.5), defines $K_{N,V}(x,y)$ using the first $N$
  orthonormal polynomials for $e^{-NV(x)}dx$, with both half-weights.
  Page 6, (1.11), (GA)$_1$, (GA)$_2$ and Remark 1.1 specify
  hypotheses. For (GA)$_2$ the interval $J$ is compact, the field is
  real analytic, $\inf_J V''>0$, and $a_V<b_V$ lie strictly inside
  $J$ and solve the two moment equations
  $$
  \int_a^b\frac{V'(t)}{\sqrt{(b-t)(t-a)}}\,dt=0,\qquad
  \int_a^b\frac{tV'(t)}{\sqrt{(b-t)(t-a)}}\,dt=2\pi .
  $$
  The space $X_D$ consists of bounded holomorphic functions on an
  open complex neighborhood of $J$, real on its intersection with
  the real axis, with supremum norm.
* Definition 1.2, pp. 6–7, (1.12)–(1.24), gives the increasing
  affine map $\lambda_V$ from $[-1,1]$ onto $[a_V,b_V]$,
  the density factor $G_V$, the rescaled density
  $\rho_V(x)=\sqrt{1-x^2}\,G_V(x)/(2\pi)$ on $[-1,1]$, and the
  bulk, exterior and endpoint functions. Section 2, pp. 13–14,
  (2.1)–(2.3), Lemma 2.1 and Remark 2.2 describe the equilibrium
  probability measure, its physical density
  $\widehat\rho_V=(\rho_V\circ\lambda_V^{-1})/\lambda_V'$,
  the variational condition and its Hilbert transform.
* Theorem 1.3(a), pp. 7–8, gives the full piecewise vector $k$
  and identity (1.25), including its error matrix. In their notation,
  $$
  \lambda_V' K_{N,V}(\lambda_V(x),\lambda_V(y))
  =\frac{k_1(x)k_2(y)-k_2(x)k_1(y)}{x-y}
    +k(y)^T O(N^{-1}) k(x).
  $$
  See p. 8 for the four regions and Remark 1.4(b) for the diagonal.
  The source claims uniformity for $\delta$ in compact subsets of
  $(0,\delta_0]$ and $x,y$ in bounded subsets of $\lambda_V^{-1}J$.
  The review rejects this full range as explained above.
  Part (b) for a base field satisfying (GA)$_2$ gives an open
  neighborhood in $X_D$ with (GA)$_1$ throughout, a common $\delta_0$
  and uniform error. Lemma 2.4 on p. 16 gives $C^1$ dependence
  of the endpoints with bounded derivatives on a sufficiently small
  ball about the base field.
* Theorem 1.8, p. 10, uses the same hypotheses and neighborhood.
  For $0<\delta\le\delta_0$, $x\in[-1+\delta,1-\delta]$
  and $|s|,|t|<c_\delta N$ it gives
  $$
  \frac{\lambda_V'}{N\rho_V(x)}K_{N,V}\left(
    \lambda_V(x+s/(N\rho_V(x))),\lambda_V(x+t/(N\rho_V(x)))\right)
  =\frac{\sin\pi(s-t)}{\pi(s-t)}+O\left(\frac{1+|s|+|t|}{N}\right).
  $$
  The error is uniform in $x$ and in part (b) also $V$, for
  $\delta$ in fixed compact subsets of $(0,\delta_0]$.
  The manuscript uses this and (1.25) in its Lemma 5, then the
  endpoint dependence for the second mass in Proposition 6.
* For the real Airy bounds, see the NIST Digital Library of
  Mathematical Functions [§9.7(ii), (9.7.5)–(9.7.6) and
  (9.7.9)–(9.7.10)](https://dlmf.nist.gov/9.7#ii). As $u\to+\infty$
  the orders of $\operatorname{Ai}(u),\operatorname{Ai}'(u)$ are
  bounded by $u^{-1/4}e^{-2u^{3/2}/3},u^{1/4}e^{-2u^{3/2}/3}$
  up to constants, respectively. At $-u$ the corresponding bounds
  are $O(u^{-1/4}), O(u^{1/4})$. Both functions are continuous on
  compact real intervals.

### Remez inequality

E. Remes, *Sur une propriété extrémale des polynomes de Tchebychef*,
Kharkoff, ser. 4, vol. 13, no. 1 (1936), 93–95,
[original scan](https://history-of-approximation-theory.com/fpapers/remezppr.pdf),
PDF p. 2, right leaf p. 93, (1)–(4).
For a real polynomial of degree at most $n$ bounded by $k>0$
on a set of measure at least $\lambda$ inside a closed interval
of length $l$, $0<\lambda<l$, the extremal uniform bound on the
interval is $kT_n(2l/\lambda-1)$. Here
$T_n(z)=((z+\sqrt{z^2-1})^n+(z-\sqrt{z^2-1})^n)/2$ for $z\ge1$.

## Additional classical background

These general statements and short derivations are separate from
the submitted paper. Their specialization to the manuscript belongs
to the subject.

* **Fourier support.** For $g\in L^1(\mathbb R)$ entire with
  $|g(x+iy)|\le C e^{\sigma|y|}$, its transform
  $\widehat g(\xi)=\int g(x)e^{-ix\xi}\,dx$ vanishes for
  $|\xi|>\sigma$. Indeed insert $e^{-\epsilon x^2}$, shift
  the line to imaginary part
  $-\operatorname{sgn}(\xi)(|\xi|-\sigma)/(2\epsilon)$
  and bound the integral by
  $C\sqrt{\pi/\epsilon}\exp(-(|\xi|-\sigma)^2/(4\epsilon))$.
  The vertical sides vanish by Gaussian decay for fixed $\epsilon$.
  Dominated convergence on the real line gives the assertion.
  Fourier inversion then gives
  $g(x)=\int_{\mathbb R}g(t)\sin(B(x-t))/(\pi(x-t))\,dt$
  for any $B\ge\sigma$, by integrating the inverse transform over
  $[-B,B]$. The classical Bernstein space convention for functions
  of exponential type at most $\sigma$ bounded on the line has the
  same vertical growth bound by Phragmén–Lindelöf.
* **Bernstein inequality in the integrable case.** For $\sigma>0$
  in this setting, $\|g'\|_\infty\le\sigma\|g\|_\infty$.
  On $[-\sigma,\sigma]$ the Fourier expansion of $i\xi$ in the
  half-integer frequencies $\lambda_j=(j+1/2)\pi/\sigma$ has
  coefficients $(-1)^j/(\sigma\lambda_j^2)$ for $j\in\mathbb Z$
  by integration. The series converges absolutely and equals $i\xi$
  by completeness after modulation by a half frequency. Evaluating
  at $\xi=\sigma$ gives sum of absolute coefficients $\sigma$.
  Substituting in Fourier inversion for $g'$ gives an absolutely
  convergent sum of translates with these coefficients.
* **Equilibrium criterion on a compact interval.** For a mass-$t$
  positive measure $\mu$ with continuous logarithmic potential
  $V_\mu(x)=\int\log|x-y|\,d\mu(y)$ and a continuous field $Q$,
  constancy of $Q-V_\mu$ on the support and a weakly larger value
  elsewhere suffice for minimizing
  $-\int V_\mu\,d\mu+2\int Q\,d\mu$ at that mass.
  For a competitor of finite energy, expand the difference of the
  two energies. The linear term against the difference measure
  is nonnegative by the stated condition. The remaining logarithmic
  energy of the signed difference is nonnegative and vanishes only
  for zero difference. Indeed, for $r>0$,
  $-\log r=\frac12\int_0^\infty(e^{-ur^2}-e^{-u})\,du/u$.
  On truncating the integral, the constant term cancels by zero
  mass. The Gaussian has strictly positive Fourier transform, giving
  nonnegative quadratic forms and strict positivity for any nonzero
  finite signed measure. Truncations are bounded by $|\log r|$,
  integrable against the product of the sum of the two measures
  by compactness, finite energies and continuity of $V_\mu$.
* Standard background includes the Cauchy transform of arcsine
  measure on $[-a,a]$, $1/\sqrt{z^2-a^2}$ with the branch
  asymptotic to $1/z$, the subharmonic maximum principle, Cauchy
  estimates, Montel's theorem and the identity theorem. Probability
  measures on a compact interval are sequentially weakly compact.
  The Lebesgue differentiation and density theorems apply to finite
  measures and measurable sets. The Vitali covering theorem gives
  a disjoint countable subfamily covering up to a Lebesgue null set
  from a fine interval cover of a bounded measurable set.
  Real polynomials are uniformly dense in the continuous functions
  on a compact interval, and the Baire theorem gives a dense
  intersection for countably many open dense sets in a complete
  metric space.

## Context of the two interpolation comparisons

The historical comparisons in §1 and in the claim are distinct
from the sources of the analytic estimates. The readers had excerpts
from the originals in the following library directories.

* P. Erdős and P. Vértesi,
  Acta Math. Acad. Sci. Hungar. 36 (1980), pp. 71 and 73, equation
  (1.1) and the unnumbered theorem (3.1). The associated 1981
  correction on p. 263 does not amend these pages. The held copy is in
  library/analysis/erdos_1981_correction_misprints_our_paper_almost_everywhere/.
* P. Erdős, A. Kroó and J. Szabados,
  *On convergent interpolatory polynomials*, J. Approx.
  Theory 58 (1989), 232–241, the unnumbered theorem and (1)–(6).
  The degree in the print is at most $\lfloor n(1+\epsilon)\rfloor$.
  The held copy is in
  library/polynomials/erdos_1989_convergent_interpolatory_polynomials/.
