---
name: problems/polynomials/E0522/claims/evidence/verify/whole_claim/report
title: "Problem 522 — independent written review"
desc: |
  The reviewer reported refutation-failed for Chojecki's proof of the strong
  law with exponent $399/400$ on 22 December 2026.
created: 2026-12-22T05:08:42Z
updated: 2026-12-22T05:08:42Z
---

# Problem 522 — independent written review

***

## Subject and independence

**Reviewer.** Independent mathematical reviewer (GPT-6), charged to refute the
entire written claim and its application. I had a fresh, isolated review
context and no part in writing or developing the argument. The frozen
extraction is dated 2026-12-22 04:57:19 UTC. I examined the frozen text on
2026-12-22 from 04:59 to 05:02 UTC.

**Subject.** I used the Statement of
`wiki/problems/polynomials/E0522/_index.md` and the Claim of
`wiki/problems/polynomials/E0522/claims/2026_04_20_chojecki.md` as extracted
in `subject.md`. The proof is P. Chojecki, *A strong law for the roots of
random Littlewood polynomials*, revision identified in the extraction as
27 April 2026,
[source edition](https://www.ulam.ai/research/erdos522-final.pdf),
Theorem 1.1 and its entire written argument, pp. 1–10. The scope includes
the error exponent, one shared sequence, closed-disk multiplicities and
the affirmative answer. All independent arguments and test cases are below.
There is no computational evidence, code or rerun requirement.

**Read set.** The allowed and actual materials were the extraction, the
review contract `verification.md`, the complete supplied `chojecki.pdf` and
only pp. 1–3 of `nns.pdf` for definitions and Corollary 1.2. These filenames
denote the reading copies. I used the frozen texts unchanged. I
received no excluded advocacy, earlier ruling, sibling assessment or other
research context. I made no outside search or inspection of live files.
The dates and edition identification are those supplied with the copies.
The 20 April version, formal replay and the proof of the external moment
bound were outside scope.

## Restatement

Take any probability space carrying one sequence of independent signs
$(\epsilon_k)_{k\ge0}$, each equal to either sign with probability $1/2$.
At every degree $n$ take exactly its first $n+1$ entries in increasing order
as the coefficients of $P_n$. There is an event of probability one on which
there are finite $C(\omega)$ and $n_0(\omega)$ such that for **every**
integer $n\ge n_0(\omega)$,

$$
\left|\sum_{\alpha:\,P_n(\alpha)=0,\ |\alpha|\le1}
      \operatorname{mult}_{\alpha}P_n-\frac n2\right|
\le C(\omega)n^{399/400}.
$$

The sum runs over distinct locations and includes their full multiplicities.
On that same event the sum divided by $n/2$ tends to 1. The question leaves
multiplicity implicit. I use the convention fixed by the claim and assignment.
There is no assertion here about counting each location only once or drawing
a fresh independent row at every degree.

## Weakest steps and independent derivations

### 1. Dependence of two angles and the variance estimate (pp. 1–5)

Write $a=401/400$, $\rho=1-n^{-a}$ and $\tau=1/\rho$. On the whole
interval $[\rho,\tau]$, $|\log r|=O(n^{-a})$. Hence $r^{2k}-1=O(kn^{-a})$
for $0\le k\le n$, so $\sigma^2=\sum r^{2k}=n+1+O(n^{2-a})\asymp n$.
The weights $b_k=r^k/\sigma$ have squared sum 1 and
$\sum b_k^3\le\max b_k=O(n^{-1/2})$. For $B(t)=\sum b_k^2e^{ikt}$, the
geometric numerator $1-(r^2e^{it})^{n+1}$ is bounded, and
$$
|1-r^2e^{it}|^2=(1-r^2)^2+4r^2\sin^2(t/2).
$$
Thus $|B(t)|=O(n^{-1/2})$ when the distance modulo $2\pi$ from zero
is at least $n^{-1/2}$. This also checks the outer radius, where the
geometric ratio has modulus greater than one.

Let $F_\theta=\sum b_k\epsilon_ke^{ik\theta}$. For $D=B(\theta-\phi)$
and $S=B(\theta+\phi)$ the real cross-covariance block between the vectors
at $\theta$ and $\phi$ is
$$
\frac12\begin{pmatrix}
\Re(D+S)&\Im(S-D)\\
\Im(S+D)&\Re(D-S)
\end{pmatrix}.
$$
Indeed $D=\mathbb E F_\theta\overline{F_\phi}$ and
$S=\mathbb E F_\theta F_\phi$. Setting $\phi=\theta$ gives the diagonal
block with $D=1$. In particular the anti-diagonal $\phi=-\theta$ is a
real obstruction to pretending independence. Each of $2\theta,2\phi$ and
$\theta\pm\phi$ is uniform modulo $2\pi$ under normalized product angular
measure. The union of the four bad strips has measure at most
$4n^{-1/2}/\pi$. Elsewhere the joint covariance differs from $I_4/2$
by $O(n^{-1/2})$ in operator norm. One angle needs just the $2\theta$
strip and $I_2/2$.

For either dimension replace one centered summand at a time by an independent
Gaussian with its covariance. Conditional on all other retained summands,
the Taylor terms through degree two cancel in expectation. The remainder
costs at most a dimensional constant times the third derivative bound
times the sum of third absolute moments of the two summands. For covariance
$V$, $|V^{1/2}W|\le(\operatorname{tr}V)^{1/2}|W|$ for a standard normal $W$.
Also $(\operatorname{tr}V)^{3/2}\le\mathbb E|X|^3$ for the centered
summand $X$. This covers rank-one replacements. Since $|X|$ equals $b_k$
or $\sqrt2 b_k$, summing costs $O(n^{-1/2})$ times the derivative bound.
For the summed covariance on the good set, each eigenvalue is eventually
in $[0.4,0.6]$. Coupling both normals with the same $W$ and taking square
roots there costs $O(n^{-1/2})$ times the Lipschitz constant.

Put $A=\|h\|_\infty+\|h\|_{C^3}$ and $T=\int h(F_\theta)\,d\mu$ for
$d\mu=d\theta/(2\pi)$. Apply the preceding comparisons to $h$ and to
$h(z)h(w)$, whose derivative and Lipschitz bounds are $O(A)$ and
$O(A^2)$ respectively. On the strips the differences cost at most twice
the corresponding suprema. Boundedness allows integration and expectation
in either order. The target normal in dimension four has independent
complex coordinates of density $\pi^{-1}e^{-|z|^2}$ each. With
$g=\mathbb E h(G)$ this gives
$$
|\mathbb E T-g|\ll A n^{-1/2},\qquad
|\mathbb E T^2-g^2|\ll A^2 n^{-1/2}.
$$
Since $|\mathbb E T|,|g|\le A$, subtracting $(\mathbb E T)^2$ yields
Proposition 3.3's variance bound. All applied tests have finite indicated
norms. Constants are uniform in the degree and radius.

### 2. All degrees and the singular logarithm (pp. 2–3, 5–8)

Take $m=j^4\le n<(j+1)^4$. Then $n-m=O(m^{3/4})$. For each of the
three fixed radius rules $1,\rho_n,\tau_n$, differentiation of
$\pm\log(1-x^{-a})$ or of zero bounds the change in log radius by
$O(m^{3/4-a-1})=O(m^{-501/400})$. For $k\le m$ the powers have ratio
$1+O(m^{-101/400})$. The old terms change $\sigma^2$ by
$O(m^{299/400})$ in total and the new terms contribute $O(m^{3/4})$.
Thus the normalized old coefficients have ratio $1+O(m^{-1/4})$.
Their squared differences sum to $O(m^{-1/2})$ and the squared tail
to $O(m^{-1/4})$. With the **same signs** on old terms, orthogonality
and Cauchy–Schwarz give
$$
\|F_{n,r_n}-F_{m,r_m}\|_{L^1(\mu)}
\le \|F_{n,r_n}-F_{m,r_m}\|_{L^2(\mu)}\ll m^{-1/8}.
$$
This is deterministic for every degree in the block.

Set $\eta=1/100$, $\beta=1/200$ and $M=m^\eta$. At $m$ a deterministic
test with $A\ll M^3$ has bias $O(m^{-47/100})$ and variance
$O(m^{-44/100})$. Chebyshev at distance $2m^{-\beta}$ from the Gaussian
mean costs $O(m^{-43/100})=O(j^{-43/25})$ once the bias is below
$m^{-\beta}$. This proves the endpoint estimate of Lemma 4.2.

For Lemma 4.4 take a smooth nondecreasing $\psi$ equal to zero up to 1
and one from 2 onward. Use $1-\psi(M|z|/2)$, majorizing the closed
$2/M$ disk and supported in the $4/M$ disk. Its Gaussian mean is at most
$16/M^2$. The bias is smaller in order and the variance bound is as above.
At a fixed threshold $C/M^2$ sufficiently above the mean, Chebyshev costs
$O(m^{-44/100}M^4)=O(j^{-8/5})$. Both series converge. For either test
with Lipschitz constant $O(M)$ the cost to cover the entire block is
$O(m^{-23/200})=o(M^{-2})=o(m^{-\beta})$. Thus eventual endpoint bounds
give eventual all-degree bounds, in particular angular mass $O(M^{-2})$
where $|F|\le 2/M$. No union bound over the degrees inside the block is
needed.

For Lemma 4.3 put $U_n=\int|\log|F_{n,r_n}||^2 d\mu$ and
$q=\lfloor\log n\rfloor$. The product-space moment estimate below and
convexity on the probability circle give
$\mathbb E U_n^q\le (2Cq)^{12q}$. Consequently
$$
\mathbb P\{U_n>(\log n)^{20}\}
\le \left((2C)^{12}/(\log n)^8\right)^q\le n^{-2}
$$
eventually, since the base eventually lies below $e^{-4}$ and
$q\ge(\log n)/2$. This time the sum runs over **all** degrees. In each
summability argument the probability of any failure from an index onward
is bounded by the tail sum, which tends to zero. Dependence across
degrees or radii has no effect.

For Proposition 4.5 one must avoid a factor $\log M$ in the Lipschitz
estimate from cutting abruptly to zero. A permissible radial test at
$t=|z|$ for $M\ge2$ is
$$
\Lambda_M(t)=
\begin{cases}
-\log M+\psi(Mt)\log(Mt),&0<t\le M,\\
\log M+(1-\psi(t/M))\log(t/M),&t>M .
\end{cases}
$$
Extend constantly at zero. The pieces join smoothly, equal $\log t$
on $[2/M,M]$ and have supremum in modulus $O(\log M)$. On the
transition annuli the nonconstant parts are fixed smooth radial profiles
rescaled by $M$ or $1/M$. On the exact logarithm region derivatives of
order $i$ cost $O(t^{-i})$. Thus derivatives through order three cost
$O(M^i)$ for $1\le i\le3$. Finitely many initial blocks are irrelevant.

The Gaussian error is $O(M^{-2}\log M)$ by integrating
$2t(|\log t|+O(\log M))$ below $2/M$ and using the factor $e^{-t^2}$
above $M$. For the actual angular average, the upper tail $|F|>M$ has
mass at most $M^{-2}$ since $\int|F|^2d\mu=1$ identically. Together
with the small disk this bounds the mass of the entire change set by
$O(M^{-2})$. Cauchy–Schwarz with $U_n$ bounds the discarded absolute
log integral by $O_\omega(M^{-1}(\log n)^{10})$, and the cut version
there costs $O(M^{-2}\log M)$. Both are $o(m^{-\beta})$ because
$n\asymp m$ and $\eta>\beta$. Applying Lemma 4.2 to this fixed sequence
of tests proves, simultaneously for the three radius rules by finite
intersection,
$$
L_n(r_n)=\int\log|F_{n,r_n}|\,d\mu
=\mathbb E\log|G|+O_\omega(n^{-1/200}).
$$
The center is finite and identical at all three radii.

### 3. Two secants at a possible jump (pp. 8–10)

For a nonzero polynomial $H$ put $J_H(t)=\int\log|H(e^{t+i\theta})|d\mu$.
Factoring $H$, a root $\alpha\ne0$ contributes $\max(t,\log|\alpha|)$.
Indeed after removing the larger modulus and rotating, it remains to
average $\log|1-qe^{i\theta}|$ with $0\le q\le1$. For $q<1$ the
absolutely convergent log series has zero constant coefficient. For
$1/2\le q\le1$, $c|\theta|\le|1-qe^{i\theta}|\le2$ on $[-\pi,\pi]$
for some $c>0$, by the squared-modulus formula. This dominates the
absolute logarithm by an integrable constant plus $|\log|\theta||$ and
permits passage to equality. A zero at zero contributes $t$.
The leading constant cancels in differences. Summing each hinge difference
counts precisely the length in log radius above the root, proving Lemma 5.1
including endpoint roots and repeated factors.

Write $J=J_{P_n}$ and $u=-\log\rho=\log\tau\asymp n^{-401/400}$.
Each hinge has left derivative at zero counting strict inclusion and
right derivative counting closed inclusion. Convexity therefore gives
$$
\frac{J(0)-J(-u)}u\ \le\ R_n\ \le\ \frac{J(u)-J(0)}u .
$$
Checking the author's reciprocal route separately, both end coefficients
are nonzero. Factoring $Q_n=z^nP_n(1/z)$ replaces each factor by
$1-\alpha z$, preserving multiplicity. There are exactly $n-R_n$
strictly interior roots of $Q_n$, so $N_{Q_n}(t)\le n-R_n$ for $t<1$.
Reflection of the angle gives $J_{Q_n}(v)=nv+J(-v)$. Its backward
secant at zero is $n-(J(u)-J(0))/u$, at most $n-R_n$. This recovers
the upper inequality without applying any block argument to a reversed
sequence.

For $\ell(v)=\log\sigma_n(e^v)=\frac12\log\sum_{k=0}^n e^{2kv}$,
$\ell'(v)$ is the mean of $k$ under these exponential weights normalized
to sum to one, and $\ell''(v)$ is twice its variance. Thus $\ell'(0)=n/2$
and $0\le\ell''\le n^2/2$ by centering at $n/2$. Either secant differs
from $n/2$ by $O(n^2u)=O(n^{399/400})$. This checks Lemma 5.2 independently.
In its $r$ coordinate the first two derivatives of the squared norm are
$O(n^2),O(n^3)$ by summing the differentiated powers. Dividing by a
squared norm of order $n$ gives the claimed log curvature $O(n^2)$.
Also $\ell(u)=nu+\ell(-u)$ by reversing the finite sum.

At the three evaluated points $J(v)=\ell(v)+L_n(e^v)$. The common
Gaussian center cancels, so the extra secant error is
$O_\omega(n^{-1/200}/u)=O_\omega(n^{(401-2)/400})$. Thus both sides
give the stated exponent. Dividing the absolute count error by $n/2$
gives at most $2C(\omega)n^{-1/400}$ eventually, proving the exact ratio
and the affirmative answer on the specified convention.

## Strongest attack

I tried to exploit zeros at a fixed angle to invalidate both the log
comparison and the reciprocal upper bound. For every odd $n$ the event
$P_n(1)=0$ has probability $\binom{n+1}{(n+1)/2}2^{-(n+1)}>0$.
A pointwise absolute log moment at $\theta=0,r=1$ is infinite. Moreover
$P_3=1-z-z^2+z^3=(1-z)^2(1+z)$ occurs with probability $1/16$.
It has $R_3=3$ and its reciprocal has three closed-disk roots although
$n-R_3=0$. A subtraction using the closed reciprocal count would fail.

Neither failure occurs in the argument. The log moment is integrated over
the product with the circle, and the small-value estimate controls whole
neighborhoods even when a zero is present. The reciprocal calculation
uses only $t<1$ up to a null endpoint in the integral. The example has
zero backward slope and forward slope three at log radius zero, exactly
consistent with the two inequalities. These checks rule out reliance on
simplicity or almost sure absence of boundary zeros.

## Premises and reading depth

- **Native dependencies.** Checking the frozen claim, proof and consequence
  reveals no consumed local claim or standing row. No pending dependency,
  conditional antecedent or batch order applies.
- **External result, claims checked.** F. Nazarov, A. Nishry and M. Sodin,
  *Log-integrability of Rademacher Fourier series, with applications to
  random analytic functions*, arXiv:1301.0529v1 (3 January 2013), pp. 1–3,
  especially §1.2, Corollary 1.2 on p. 3. On the product of the sign
  probability space and $\mathbb R/\mathbb Z$ with normalized Lebesgue
  measure, every member $f$ of the closed span of
  $\xi_k e^{2\pi ikx}$, $k\in\mathbb Z$, for independent uniform signs,
  with product $L^2$ norm 1, satisfies
  $\int|\log|f||^p\,d(\mathbb P\times dx)\le(Cp)^{6p}$ for each $p\ge1$
  with absolute $C$. I rely on the stated corollary. I did not verify its
  proof or compare journal editions. In Theorem 4.1 and Lemma 4.3 set
  $x=\theta/(2\pi)$ modulo 1 and use the deterministic weights $b_k$
  on $0\le k\le n$, zero elsewhere. Unused negative signs can be adjoined
  on a product extension without changing the integral. The finite series
  belongs to the span, has norm one even for each sign realization by
  orthogonality, and uses $p=2q\ge2$. The universal bound permits this
  growing $p$. No Taylor-series growth hypothesis from the motivation
  on p. 2 enters the corollary.
- **Remaining inputs.** The sign hypotheses and counting convention are
  explicit above. Ordinary polynomial factorization over $\mathbb C$,
  finite Fourier orthogonality, Taylor's theorem, spectral diagonalization,
  integration and elementary probability inequalities suffice for the
  other steps. The first Borel–Cantelli implication was derived above.
  The paper's references for comparison on replacement and Jensen, its
  historical references and its mention of convergence in probability
  supply no additional premise. I inspected the full written proof of
  Theorem 1.1 to this external boundary.

## Checklist verdicts

### Problem-specific audit

1. **Quantifiers and scope — survives.** The first Borel–Cantelli
   argument and block coverage yield one eventual bound for every degree,
   with all three radii on the same event. Early undefined radii at $n=1$
   play no role. Multiplicities and the closed boundary are included.
2. **Circularity — survives.** The variance and log estimates use only the
   sign law, Fourier weights and the stated external inequality.
3. **Model and convention changes — survives.** Real signs enter a joint
   vector with both covariance terms. Gaussian comparison has a quantified
   error, and reversal is a deterministic identity at each degree.
4. **Finite and statistical overreach — survives.** The exceptional strips
   are measured, and dependence is included in the joint second moment.
   No sample frequencies or finite tests imply asymptotics.
5. **Uniformity — survives.** Comparison constants depend only on the
   fixed dimensions and indicated norms. The cutoffs use fixed profiles.
   The radius estimates are uniform on the stated interval. Only three
   deterministic rules are intersected probabilistically.
6. **Extremal conclusions — inapplicable.** No optimum, attainment or
   sharpness is claimed. The power and ratio were checked directly.
7. **Consequences and composition — survives.** Both secant errors have
   exponent $399/400$. The relative error tends to zero on the same event.
8. **Computation — inapplicable.** All inequalities were checked analytically.
9. **Reproduction — inapplicable to runs.** No program, numerical output
   or rerun claim supports the result. The derivations above reproduce
   the mathematical estimates.
10. **Source and verdict fidelity — survives within scope.** Theorem 1.1
    matches the extracted claim. The supplied Corollary 1.2 covers the
    specialized Theorem 4.1. No prior verdict enters the argument.

### Canonical failure modes

- **Almost all upgraded to all — absent.** The null set remains excluded.
- **Induction presupposing termination — inapplicable.** The replacement
  sum is a finite telescoping identity.
- **Probability or averaging heuristic — absent.** Each probability used
  for eventual avoidance has a summable upper bound.
- **Equivalent statement assumed — absent.** The root estimates first
  enter as conclusions of the two deterministic inequalities.
- **Exceptional sets dropped — absent.** Bad angles, both truncation tails
  and exceptional sign sequences are accounted for separately.
- **Finite verification overreach — absent.** The degree-three example is
  an attack on a possible inference only.
- **Relaxed or averaged convergence substituted — absent.** The estimates
  return to the actual untruncated polynomial on each realization in the
  full-measure event.

### Named patterns

- **Model-class transport instead of entailment — inapplicable to axiom
  extensions.** The actual model transfer is proved by the two-angle
  calculation and the block comparison.
- **Uniformity from finitely many instances — absent.** The bounds follow
  from sums and derivatives for arbitrary sufficiently large $n$.
- **Extrema in the claim's units — inapplicable.** No extremum is asserted.
  The relative bound is $2C(\omega)n^{-1/400}$.
- **Consequence sentences — survives.** The ratio and the answer to the
  question follow under the expressly stated convention.
- **Carried hypotheses — survives.** Shared prefixes, deterministic radius
  and test choices, nonzero end coefficients and the exact normalization
  are all available.
- **Composition inheriting unproved premises — survives.** The only
  specialized external input has the required range and uniformity.
- **Reproducibility notes — inapplicable.** No run or coverage claim.
- **Verifier quotations — inapplicable.** No such quotation appears in
  the blind subject. Any standing text lies outside this review.
- **Verdict words — satisfied.** The verdict below is spelled out.
- **Certified brackets — inapplicable.** No numerical enclosure or cap.
- **Harness with no failing input — inapplicable.** There is no harness.
- **Cached gate — inapplicable.** No computational gate is relied on.

## Verdict and grading

**refutation-failed** for the written Theorem 1.1, the extracted quantitative
claim and its affirmative answer to Problem 522 with the stated conventions.
The external moment estimate is relied on at statement depth. No formal
artifact, alternative coupling or distinct-root formulation is certified.
Grading and any standing decision belong to a separate grader of this
report.
