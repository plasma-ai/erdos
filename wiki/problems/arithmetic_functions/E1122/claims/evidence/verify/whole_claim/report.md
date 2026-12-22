---
name: problems/arithmetic_functions/E1122/claims/evidence/verify/whole_claim/report
title: "Adversarial review of Problem 1122"
desc: |
  Review for Problem 1122. The assessment covers the written claim and the
  independent derivations.
created: 2026-12-22T04:36:39Z
updated: 2026-12-22T04:36:39Z
---

# Adversarial review of Problem 1122

***

## Subject and independence

**Reviewer** — independent mathematical reviewer (GPT-6), in a fresh context,
with no role in constructing the proof or checking it for its author. Examined
2026-12-22 UTC, starting at 04:24. The mathematical assignment was to seek a
counterexample, an invalid transfer, or an unsupported essential premise.

**Frozen subject** — the Statement of
`wiki/problems/arithmetic_functions/E1122/_index.md` and the Claim of
`wiki/problems/arithmetic_functions/E1122/claims/2026_09_08_gu.md` as supplied
in `subject.md`, frozen at 04:22:08 UTC on 2026-12-22. The written proof is
*Almost everywhere monotone additive functions*, archive record 22652136,
`paper/PROOF.tex` supplied as `gu.tex`, Theorem 1.1 and sections 1–6 through
line 561. The replacement source statements were frozen at 04:23:45 UTC that
day. The scope is the complete real, coprime-additive theorem, including its
hypotheses, its comparison with the question, and the deductions from external
inputs.

**Allowed and actual reading** — only the supplied private extraction. I read
`subject.md`, the governing contract and checklists in `verification.md`,
`gu.tex` including the bibliography, and the supplied pages listed under
Premises below. I checked ambiguous formulas against page images, including
the denominator in Theorem V. I used the frozen copies as given, made no
changes to them and saw no replacement during review. I did not compare them
with a live checkout or online edition. I had no author work history, private
rationale, sibling judgments, prior attacks, external searches, or substantive
outside communications. No excluded material reached me. All independent
mathematics is below. There is no numerical, code or formal proof component.

## Restatement

For **each** real function on the positive integers satisfying
$f(ab)=f(a)+f(b)$ whenever $\gcd(a,b)=1$, assume the fraction of $1\le n\le X$
with $f(n+1)<f(n)$ tends to zero through all large $X$. Then one real $c\ge0$
works simultaneously at every positive integer, with $f(n)=c\log n$. Ties are
allowed. There is no growth condition, including at prime powers, and no
complete additivity hypothesis. In particular $f(1)=0$ by additivity. This is
exactly the manuscript theorem and answers the frozen question affirmatively.
The sign strengthens the stated conclusion and follows from the hypothesis.

## Premises and source boundaries

The text consumes no native lemma, ledger row, pending claim or batch
dependency. I checked this from the proof and consequences. The following are
source statements checked at the cited locations, without verification of
their external proofs. The ordinary elementary inequalities, Fourier inversion
for integrable functions with integrable transform, and basic facts about weak
convergence used below have their usual real or complex meanings.

- **Mangerel, arXiv:2108.12351v1**, supplied pages 1, 2, 4, 6, 7, 30, 35.
  Theorem 1.1 on p. 2 gives the dyadic first absolute moment bound displayed
  below for arbitrary additive $g$, with $B_g^2=\sum_{p^k\le Y}|g(p^k)|^2/p^k$
  on p. 1. The center $A_g$ on p. 6 is Gu's $A_0$. Page 7 gives Chebyshev's
  $\pi(y)\ll y/\log y$ and Lemma 2.2 uniformly for $Y\ge3$,
  $E_Y|g-A_g|^2\ll B_g^2$. Lemma 2.3 gives the comparison with
  $\min_{b\in\mathbb R}(B_{g_b}^2+b^2)$, with $g_b=g-b\log$ as on p. 30. I use
  only the real specialization of the first comparison. The complex statement
  as printed has a problem explained below. Pages 4 and 35 report and identify
  the density-one rigidity assertion attributed to Hildebrand. I did not check
  the journal numbering or the original Ruzsa paper.
- **Elliott, Canadian Journal of Mathematics 32 (1980), pp. 893–894**, Theorem
  1, exponent four. With $A_E=\sum_{p^k\le Y}g(p^k)/p^k$, the bound for
  $E_Y|g-A_E|^4$ is $C_4(B_g^4+\sum_{p^k\le Y}|g(p^k)|^4/p^k)$ for every
  additive $g$ and real $Y\ge2$. The subsequent remarks imposing other
  hypotheses are unnecessary.
- **Villarino, arXiv:math/0504289v3**, supplied p. 4, Theorems 3–4. I use only
  Theorem 3, $P(x)=\sum_{p\le x}1/p=\log\log x+B+o(1)$. Theorem 4 displays a
  negative series as $B$, inconsistent with the positive numerical value later
  on that page. Neither this identification nor its sharper error enters. The
  book cited by Gu was unavailable. Chebyshev and Theorem 3 suffice for all
  the prime estimates here.
- **Erdős, Annals of Mathematics 47 (1946), pp. 1–3**, truncation on p. 1 and
  Theorem V with converse on p. 3. The square of the truncation is
  $\min\{w^2,1\}$. There is a discrepancy in the forward formula. I give an
  independent proof of the exact criterion below.
- **Klurman, arXiv:1603.08453v1**, pp. 1–4, localization (2), correlation (3),
  polynomial distance and Theorem 1.3. The hypotheses, error and
  specialization are checked below. I also derive the specialization without
  that theorem.
- **Hildebrand, Trans. AMS 310 (1988), 257–276**, original Theorem 1, (1.4)
  and corollary **unread and unavailable**. The formula and its numbering
  remain unverified as attributions. I derive both conclusions actually used,
  including rigidity for the functions at this stage of the proof. The broader
  rigidity statement is checked only as reported on Mangerel p. 4. Historical
  notices, web posting, DOI-to-archive correspondence and any separate
  formalization are outside my verification. I checked the theorem against the
  supplied manuscript, whose author field is empty.

## Weakest steps and full deduction checks

### 1. A varying additive function, its centers and the short means

Write $E_Y=Y^{-1}\sum_{n\le Y}$. For a strongly additive $z$ with coefficients
$a_p$, write $V_z=\sum_{p\le Y}a_p^2/p$ and $\mu=\sum_{p\le Y}a_p/p$. For
$2\le Y<3$, $A_0=g(2)/4$, $B_g^2=|g(2)|^2/2$, and the two terms at 1 and 2
give the missing bounded-range Turán–Kubilius estimate directly. The interval
$1\le Y<2$ only needs $z(1)=\mu=0$.

Summing the geometric series through the last power $\le Y$ gives
$A_0-\mu=-\sum a_p p^{-k_p}$, where $p^{k_p}$ is the first excluded power. Its
absolute value is $\le Y^{-1}\sum|a_p|\le\sqrt{V_z}$, and is $\le L\pi(Y)/Y$
for $|a_p|\le L$. For Elliott's center the extra powers cost at most
$\sum |a_p|/[p(p-1)]\le \sqrt{V_z}(\sum 1/[p(p-1)^2])^{1/2}$. Each prime-power
sum of squares or fourth powers is bounded by twice its prime sum. The
triangle inequality therefore gives Gu's two bounds $O(V_z)$ and
$O(V_z^2+L^2V_z)$ with absolute constants, including for changing $z$.

For $10\le H\le Y/100$ integral, let $d_Y=(2/Y)\sum_{Y/2<n\le Y}z(n)$, and
$F=\mathcal A_Hz-d_Y$ with the last $H$ consecutive terms ending at $n$. The
exact Mangerel estimate is

$$
 (2/Y)\sum_{Y/2<n\le Y}|F(n)|\ll R(H,Y)B_z(Y),\qquad
 R(H,Y)=\sqrt{\log\log H/\log H}+(\log Y)^{-1/800}.
$$

There is no restriction to the special class of the second-moment theorem on
p. 4.

I challenged whether the unadorned implied constant on p. 2 could depend on
the function. Even a reading with a separate constant for each fixed additive
function, uniform in the displayed range, gives the needed uniformity.
Otherwise take violations with $B_z(Y)=1$ and ratios of the left side to $R$
tending to infinity. The left side is $O(1)$ by the centered second moment and
window multiplicity. The possible nonintegral band mass error in centering by
$A_0$ is $O(|A_0|/Y)=O(\sqrt{1+\log\log Y}/Y)$ by Cauchy–Schwarz. Thus $H,Y$
tend to infinity. For any fixed cutoff $U$, the coordinates $p^k\le U$
contribute $O_U(1/H+1/Y)=o(R)$, since their coefficients are bounded by
$\sqrt{p^k}$ and each exact-valuation indicator is periodic. The same decay
holds for any fixed preceding block of coordinates with its own constant.
Recursively choose a violation with ratio at least $4j$ so far out that both
these errors are $\le R$, taking $U$ to be the previous endpoint. Retain only
$U<p^k\le Y$ and multiply by $A\ge1$ at least the preceding function's
$B$-norm. At this endpoint the combined function has norm at most $2A$ and
discrepancy at least $A(4j-1)R-R$ by the reverse triangle inequality. Later
coordinates do not affect earlier endpoints. This constructs one additive
function contradicting even the fixed-function bound.

For $z=z_X,\ Y\le X$, $B_z(Y)^2\le2V$. Counting multiples by two floors gives
$d_Y-\mu_z(Y)=O(L\pi(Y)/Y)$. Jensen and at most $H$ uses of each index give
the band fourth moment $O(V^2+L^2V+L^4/\log^4Y)$. Hölder bounds the second
moment by the first raised to $2/3$ times the fourth raised to $1/3$. On each
of finitely many bands $Y=2^{-i}X,\ 0\le i<r$, the center difference from
$\mu_z(X)$ is $o(1)$ since $L[P(X)-P(Y)]=o(1)$. The missing portion
$H\le n\le 2^{-r}X$ costs $O_{L,V}(2^{-r/2})$ by Cauchy–Schwarz and the fourth
moment at $X$ with the same multiplicity argument. Taking first $\limsup_X$
for fixed $H,r$, then $H\to\infty$, then $r\to\infty$, proves the
whole-interval conclusion. This avoids uniformity claims over infinitely many
dyadic bands.

### 2. Normalization, the two clippings and the variance contradiction

Put $\mathcal P(f)$ for the existence of $c\in\mathbb R$ with
$\sum_p\min\{(f(p)-c\log p)^2,1\}/p<\infty$. Gu assumes no finite
concentration. This implies $\neg\mathcal P(f)$ by the printed converse on
Erdős p. 3, or by the independent argument below. **Only** $\neg\mathcal P(f)$
is used subsequently. Consequently the entire contradiction also proves
$\mathcal P(f)$ directly under the decrease hypothesis, without either
direction of Theorem V.

For fixed $X$, comparison with $c=0$ restricts every minimizer defining
$W_X(s)$ to the compact interval $|c|\le\sqrt{P(X)}$. Joint continuity gives
continuity of the minimum for $s>0$. The substitution $\lambda=sc$ makes every
candidate nonincreasing in $s$. The zero candidate tends to zero for
$s\to\infty$. For fixed $s$, bounded minima on any unbounded sequence give
bounded slopes by the penalty $c^2$. After taking a converging subsequence,
each fixed prime cutoff has bounded truncated mass at the limit. Letting the
cutoff increase and rescaling by $s$ costs at most $\max(1,s^2)$ and gives
$\mathcal P(f)$ with the rescaled slope, a contradiction. Thus the level $M>0$
is attained for large $X$ and **every** choice $s_X$ tends to infinity. The
bound $|c_X|\le\sqrt M$ and the same fixed-prime limit force $c_X\to0$, since
any nonzero limiting slope costs the divergent prime harmonic sum outside
finitely many primes.

With $u_p=f(p)/s_X-c_X\log p$, the truncated mass is exactly $M-c_X^2$. I
tried to generate a minimum at several simultaneous thresholds. Freezing the
unsaturated set $J=\{p:|u_p|<1\}$ gives a quadratic majorant touching the
minimum, so its derivative vanishes and $\sum_J u_p\log p/p=c_X$. At equality
one could also include just one boundary prime. The derivative would change by
$-2u_p\log p/p\ne0$. This excludes ties even when the slope minimizer is
nonunique.

Now fix $K>1,\ 0<M<1/4$. Write $T=\{|u_p|>1\}$,
$S_0=\sum_{p\mid n,p\notin T}u_p$, $S=S_0-a_X$, $a_X=\mu_{S_0}(X)$,
$\omega=\#\{p\in T:p\mid n\}$. All coefficients are zero beyond $X$. The
fourth moment gives $E_X S^4\ll M+M^2$. Ordered pairs of distinct tail primes
give $E_X\omega(\omega-1)\le(\sum_T1/p)^2\le M^2$ by floors. This alone does
not bound the effect of one huge tail value.

The adverse case is $p\in T$ near $X$, where the complementary integer samples
a very short segment and $a_X$ need not be bounded. For $y=X/p$,
$S_0(pm)=S_0(m)$ even when $p\mid m$. The second moment at $y$ and
Cauchy–Schwarz give

$$
 E_X S^2{\bf1}_{p\mid n}
 \ll p^{-1}(M+|a_X-\mu_{S_0}(y)|^2)
 \le C p^{-1}\{M+M[P(X)-P(y)]\}.
$$

The bound includes $1\le y<2$ by direct evaluation. To sum it, for
$p\le X^{1-M}$ the bracketed difference is $\le\log(1/M)+o(1)$. For larger
$p$, drop $T$. Terms with $q>X^M$ cost at most
$(-\log(1-M)+o(1))(\log(1/M)+o(1))$ in the double harmonic sum. For
$q\le X^M$, partial summation gives

$$
 \sum_{X/q<p\le X}1/p\ll 1/\log X+\int_{X/q}^X\frac{dt}{t\log t}
 \ll \log q/\log X
$$

since $X/q\ge X^{3/4}$. Chebyshev also gives $\sum_{q\le t}\log q/q\ll\log t$
by dyadic grouping. This last part costs $O(M)$. Hence
$E_X S^2{\bf1}_{\omega>0}\ll M^2\log(2/M)+o(1)$, uniform in $T$ for fixed $M$.

Here $\phi_K$ clips to $[-K,K]$, $g_X(n)=\phi_K(f(n)/s_X-c_X\log n-a_X)$,
$z_X(n)=\sum_{p\mid n}\phi_K(u_p)$, and $Z=z_X-a_X$.

For the strong substitute $g_X^*=\phi_K(S+\sum_{p\mid n,p\in T}u_p)$ and
$Z=S+\sum_{p\mid n,p\in T}\phi_K(u_p)$, split by $\omega$. At zero the squared
error is at most $S^4/K^2$, at one at most $4S^2$ by the Lipschitz property,
and at two or more at most $2S^2+9K^2\omega(\omega-1)$ by
$(\omega+1)^2\le(9/2)\omega(\omega-1)$. Opposite huge tail values are covered.
For $p^k\Vert n,\ k\ge2$, the true input differs by
$(f(p^k)-f(p))/s_X-c_X(k-1)\log p$, tending to zero individually. Outside a
finite list the sum of reciprocal prime powers can be made $<\epsilon$. At
most $\epsilon X$ integers are divisible by any of the omitted powers. The
finite list costs $o(1)$ uniformly and the omitted set costs at most
$4K^2\epsilon$ in squared clipped error. Taking $X$ to infinity before
reducing $\epsilon$ proves

$$
 \limsup_X E_X|g_X-Z|^2\ll M/K^2+M^2\log(2/M)+K^2M^2
$$

with an absolute constant. No unbounded prime-power contribution was
integrated before clipping.

For $v_p=\phi_K(u_p)$, let $V=\sum v_p^2/p$ and $L=\sum v_p\log p/p$. Then
$M-o(1)\le V\le K^2M$ and $|L|\le |c_X|+KM\log X$. Partial summation from
$P(t)=\log\log t+B+o(1)$ gives $\sum_{p\le X}(\log p)^2/p\sim(\log X)^2/2$.
Indeed the main measure is $dt/(t\log t)$, and the residual $o(1)$ costs
$o(\log^2 X)$ by splitting at a large fixed cutoff. Dropping the nonnegative
penalty and higher powers **before** taking the infimum in the real Ruzsa
lower bound leaves exactly $V-L^2/\sum(\log p)^2/p$ by completing the square.
The difference of the second moments at $A_0$ and $\mu$ is $o(1)$ since the
shift is $\le K\pi(X)/X$ and the centered second moment is bounded for fixed
$K,M$. This yields $c_0M-C_0K^2M^2$ as a lower bound on the liminf.

**Independent test of this lower bound.** The complex quantifier of preprint
Lemma 2.3 cannot literally work with real slopes. Take $g=i\log$. The centered
moment is bounded since $A_{\log}(X)=\log X+O(1)$ and
$X^{-1}\sum\log^2(n/X)\le2$. The center estimate follows by counting exact
valuations with error $O(X^{-1}\sum_{p^k\le X}k\log p)=O(1)$ by Chebyshev and
$O(\sqrt X\log X)$ higher powers. Yet the real-slope minimum is at least
$\sum(\log p)^2/p$. This does not refute the real assertion. To remove even
the possibility of a function-dependent constant in that assertion, here is a
separate proof of the entire lower bound needed for the changing $v$.

For completeness, even a pointwise-in-function reading of the real lower
comparison gives uniformity. Let $D_X(g)$ be the square root of the penalized
minimum, a distance to a line in the prime-power space augmented by one
coordinate. Let $T_X(g)=\sqrt{E_X|g-A_0|^2}$. Both obey the triangle
inequality and are $O(B_g(X))$. If uniformity failed, normalize $D_X=1$ along
violations with $X\to\infty,\ T_X\to0$. Every fixed $g(p^k)$ then tends to
zero. Indeed compare $g(mp^k)$ and $g(m)$ about the same center over
$m\le X/p^k$ coprime to $p$, a set of size $\gg_{p,k}X$. Thus deleting any
fixed initial segment of coordinates changes both quantities by arbitrarily
little. Choose successive violations, deleting the previous prefix so each
remaining block has $D_X\ge1/2$ and $T_X\le1/j$ at its endpoint. Scale block
$j$ by at least $j(1+B_{\rm old})$, where the norm is that of all previously
chosen coordinates. Then at these endpoints the fixed assembled function has
$T_X/D_X\to0$, contradicting pointwise comparison. The upper comparison
follows by applying the uniform second moment to $g-b\log$ and the bounded
centered moment of $\log$ itself.

Use coordinates $x_p=\log p/\log X$, masses $1/p$, the associated real inner
product, and the symmetric operator $H$ with kernel ${\bf1}_{x_p+x_q>1}$
against those masses. Expanding the square using
$\lfloor X/p\rfloor,\lfloor X/(pq)\rfloor$ for distinct primes yields

$$
 E_X|z_X-\mu|^2=\|v\|^2-\langle v,Hv\rangle+o(1).
$$

Indeed ordered pairs with $pq\le X$ number $O(X(1+\log\log X)/\log X)$, by
taking the smaller prime $\le\sqrt X$ first. Their floor errors vanish for
bounded $K$, as do the single-prime and mean errors since $|\mu|\le KP(X)$.
The diagonal correction is bounded by $\sum v_p^2/p^2=o(1)$ by fixed-prime
convergence and domination.

The prime measures converge on every $[\delta,1]$ to $dx/x$ by $P$. Thus
product integrals there converge for the kernel and its product with $xy$ by
rectangular approximation, since the boundary line has zero area. The omitted
kernel mass for $x_p<\delta<1/4$ is $O(\delta)$ by the preceding small-$q$
harmonic estimate with variables interchanged, and likewise for the other
coordinate. Consequently

$$
 \|H\|_{\rm HS}^2\longrightarrow\int_0^1\frac{-\log(1-x)}x\,dx
 =\sum_{k\ge1}k^{-2}<2,\qquad
 \langle x,Hx\rangle\longrightarrow 1/2,\qquad \|x\|^2\longrightarrow 1/2.
$$

The series identity follows by nonnegative termwise integration. In an
orthonormal basis starting with $e=x/\|x\|$, the first diagonal entry tends
to 1. The sum of squares of all remaining entries is eventually $\le\rho^2$ for
an absolute $\rho<1$. For $v=ae+w,\ w\perp e$, this gives
$\langle v,Hv\rangle\le \rho\|w\|^2+O(|a|\|w\|+a^2)\le (1+\rho)\|w\|^2/2+O(a^2)$.
Here $a=L/(\log X\|x\|)=O(KM)+o(1)$. This proves the asserted lower bound with
absolute constants directly.

**Closing the contradiction.** A downward step of the clipped function costs
at most $b_n=2K$ at a decrease of $f$, and at most $b_n=|c_X|\log(1+1/n)$
elsewhere, since $s_X>0$. Total variation equals the endpoint difference plus
twice the downward variation. This gives the stated
$2K+4KD_f(X)+2|c_X|\log X=o(X)$ for integer $X$. For real $X$, telescoping
alone uses $\log\lceil X\rceil$. Even the displayed bound holds for large real
$X$. If $\delta_1=(g_X(1)-g_X(2))_+$, the unused amount in $2K+2\sum b_n$ is
at least $K+g_X(1)+2(b_1-\delta_1)\ge b_1$, since $K+g_X(1)\ge\delta_1$. This
covers $2|c_X|\log(\lceil X\rceil/X)$ for $X\ge3$.

For fixed $H$, the sum of absolute deviations from the backward mean is at
most $H$ times total variation, and the individual deviations are at most
$2K$. Thus their mean square tends to zero. With $m_X=\mu-a_X$, add and
subtract $g_X,\mathcal A_Hg_X,\mathcal A_H Z$ in $Z-m_X$. Jensen and window
multiplicity give contraction of the averaged error. The first $H-1$ indices
cost $O_{K,M}(\sqrt{H/X})$ for the centered square by the fourth moment.
Squaring the four terms costs a factor four, with two clipping errors, hence a
factor eight after $\limsup_X$ and then $H\to\infty$ using step 1 with
$V_z\le K^2M$. The resulting upper bound divided by $M$ is at most
$C_1/K^2+C_1M\log(2/M)+C_1K^2M$. First take $C_1/K^2<c_0/4$, then
$C_1M\log(2/M)+(C_1+C_0)K^2M<c_0/4$. The upper limsup would be strictly below
the lower liminf. This proves finite concentration and, by the same argument
starting with $\neg\mathcal P(f)$, the prime criterion itself.

### 3. Symmetry, density and rigidity without the missing formula

Take $h(n)=f(n)-c\log n$ using $\mathcal P(f)$. For each **fixed** real $t$,
$F(n)=e^{ith(n)}$ is multiplicative of modulus one, and $\overline F$ is its
conjugate. In Klurman Theorem 1.3 take $P(n)=n+1,\ Q(n)=n$, with resultant of
absolute value one. The unit-disc convention includes functions bounded by one
as in pp. 1–2. The theorem compares $X^{-1}\sum_{n\le X} F(n+1)\overline F(n)$
to the product of local means for $p\le X$, with error

$$
 O\big(D_P(1,F;\log X;X)+D_Q(1,\overline F;\log X;X)+1/\log\log X\big).
$$

The first sums in the squares of these distances are tails of
$\sum_p(1-\cos(th(p)))/p$, finite by $\mathcal P(f)$ and
$1-\cos u\le\min(2,u^2/2)$. For the additional sets $N_P(X),N_Q(X)$, primes
$p\ge X$ occurring to exact positive exponent must satisfy $X\le p\le X+1$,
with exponent one for large $X$. Hence each extra sum is $O(1/X)$, including
endpoints. This proves $o(1)$ error.

Definitions (2) and (3) use the phase at the exact prime power, or 1 at
valuation zero. The events $p^k\Vert n$ and $p^k\Vert n+1$ each have density
$(1-1/p)p^{-k}$ and are disjoint for $k\ge1$. The omitted valuations beyond
$k=r$ have upper density at most $2p^{-r-1}$. The local mean is therefore

$$
 L_p(t)=1-2/p+2(1-1/p)\sum_{k\ge1}p^{-k}\cos(th(p^k)).
$$

This is real, has modulus at most one and equals 1 at zero. For $p=2$ the
first mass vanishes, which is harmless. The sum of $|1-L_p(t)|$ converges
uniformly on compact $t$-intervals by the truncated prime sum for $k=1$ and
$O(p^{-2})$ for higher powers. Finite products thus converge locally uniformly
by telescoping, even if a factor vanishes or changes sign. The limit is
continuous at zero with value 1. Restoring the logarithm changes the empirical
characteristic function by at most $|tc|\log(\lfloor X\rfloor+1)/X$. The
harmless probability normalization $\lfloor X\rfloor$ in place of $X$ costs
$O(1/X)$. The continuity theorem yields a limiting probability law, symmetric
by reality and uniqueness of its characteristic function.

**Independent check of the product and law.** Keep only the prime components
of $h$ at $p\le y$, including all their powers. For finite valuation cutoffs
the Chinese remainder theorem gives independent local frequencies, and the
preceding valuation-tail bound lets the cutoffs increase. Thus the limiting
characteristic function for these components is $\prod_{p\le y} L_p(t)$. For
$m=n,n+1$, outside an exceptional proportion bounded by

$$
 O\left(\sum_{p>y,\ |h(p)|>1}1/p+\sum_{p>y}p^{-2}\right)
$$

the omitted part equals the strong sum
$z(m)=\sum_{p>y,p\mid m, |h(p)|\le1} h(p)$, by counting divisibility up to
$\lfloor X\rfloor+1$. The difference $z(n+1)-z(n)$ has mean square
$O(\sum_{p>y, |h(p)|\le1} h(p)^2/p)$ by the second moment at that same
endpoint with one common center. This tends to zero uniformly in large $X$ as
$y\to\infty$. The phase error is at most twice the exceptional proportion plus
$|t|$ times the root mean square. This recovers the same product without any
correlation theorem. In particular a divergent first prime moment causes no
residual drift.

For the open negative half-line the limiting probability is at most the liminf
of the empirical probabilities, hence zero by $D_f(X)=o(X)$. Symmetry then
leaves only $\delta_0$. For each $j\ge1$ the closed set $\{|x|\ge1/j\}$ has
limiting upper probability zero. Write $B_j$ for the integers with differences
there. Choose strictly increasing $N_j$ so that $\#(B_j\cap[1,N])\le N/j$ for
all $N\ge N_j$. Delete $B_j$ in $[N_j,N_{j+1})$. At any endpoint in block $j$,
all deletions lie in $B_j$ by nesting, so the retained set has natural density
one and differences tend to zero there. This matches the implication reported
on Mangerel p. 4.

There is also a direct all-integer conclusion. Since the product is
identically 1, $|L_p(t)|=1$ for every $p,t$. Each real continuous factor must
be identically 1 by its value at zero. The positive weights in $1-L_p$ then
give $1-\cos(th(p^k))=0$ for every $t$ and every $p^k$, forcing $h(p^k)=0$.
Coprime additivity gives $h=0$ everywhere. Thus neither missing Hildebrand
assertion is an unproved premise of the conclusion here. A negative $c$
decreases at every step, while $c=0$ allows equality throughout.

## Strongest attempted refutation and independent concentration check

**Source defect.** The image on Erdős p. 3 actually prints
$\sum_p((f^+)'(p)/p)^2$ in the forward statement of Theorem V. This always
converges by the truncation on p. 1. For instance $f(p)=1$ at every prime
gives this convergence for any slope, while $\mathcal P(f)$ fails for every
slope. This distinguishes the formulas. The example does not satisfy the
concentration hypothesis. The displayed converse on the same page uses
$\sum_p((f^+)'(p))^2/p$, just as Gu needs. The word “converse” strongly
suggests a typographical error in the forward statement. Its literal formula
alone does **not** justify line 550. Step 2 already bypasses the issue for the
target theorem. To check the full equivalence claimed in the introduction too,
I give an independent argument.

Gu's finite concentration is a fixed $d>0$ and a fixed finite length $R$, with
at least $dX$ values in a moving interval for arbitrarily large $X$. Rounding
$X$ down, decreasing $d$ and enlarging $R$ converts to the strict inequalities
in Theorem V. Conversely a set of pairwise diameter $<R$ lies in an interval
of length $R$.

**Sufficiency.** Given $\mathcal P(f)$, the strong function with coefficients
$h(p){\bf1}_{|h(p)|\le1}$ has uniformly bounded second moment about its moving
prime center. The residual from $h$ occurs at large-value primes and at higher
powers. By choosing a sufficiently large finite list, the sum of reciprocal
weights of the remaining exceptional events is arbitrarily small by
$\mathcal P(f)$ and $\sum_{p,k\ge2}p^{-k}<\infty$. The finite list has bounded
total contribution, using exact valuations. Finally $c\log(n/X)$ is bounded
outside $n<\epsilon X$ for each fixed $\epsilon>0$. Chebyshev's inequality and
the union bound give intervals of fixed length containing any prescribed
proportion less than one at integral $X$, after choosing the length
accordingly.

**Necessity.** The following inverse estimate supplies the required uniformity
in the slope. For any multiplicative $u$ of modulus one, put
$S(x)=\sum_{n\le x}u(n)$. For fixed $\delta>0$ and large $x$, if
$|S(x)|\ge\delta x$, there is $|t|\ll_\delta1$ with

$$
 \sum_{p\le x}\frac{1-\Re(u(p)p^{-it})}{p}\ll_\delta1. \tag{*}
$$

Here are details to avoid assuming an additional mean-value theorem.

Writing $\log n$ by prime divisors gives

$$
 S(y)\log y=\sum_{p\le y}u(p)\log p\,S(y/p)+O(y).
$$

Replacing $\log y$ by $\log n$ costs at most $O(y)$ in total. Repeated powers
and the failure of $u(pm)=u(p)u(m)$ when $p\mid m$ cost
$O(y\sum_p\log p/[p(p-1)])$. Cut the outer sum at $p\le x^{1-\alpha}$ for
sufficiently small fixed $\alpha=\alpha(\delta)>0$. Its discarded part is
$O(x(1+\alpha\log x))$ by Chebyshev and partial summation. Apply the identity
again at $y=x/p$. Since $\log(x/p)\ge\alpha\log x$, the total new error is
$O(x/\alpha)$. Thus the sum

$$
 \sum_{\substack{p\le x^{1-\alpha},\ q\le x\\pqm\le x}}
 \frac{u(p)\log p}{\log(x/p)}u(q)\log q\,u(m)
$$

has modulus $\gg_\delta x\log x$. Average the cutoff $pqm\le xe^v$ over
$0\le v\le\eta$, keeping all other restrictions fixed. At an integer $n=pqm$
the sum of absolute weights is $\le(\log n)^2/(\alpha\log x)$ by summing over
its prime divisors twice. The extra strip costs $O((\eta x+1)\log x/\alpha)$,
so sufficiently small fixed $\eta=\eta(\delta)>0$ preserves the lower bound.

Set $\sigma=1+1/\log x,\ s=\sigma+it$. Define $U(s)=\sum_{m\ge1}u(m)m^{-s}$,
and let $A(s),B(s)$ be respectively the finite sums of the displayed $p$- and
$q$-weights times $p^{-s},q^{-s}$. The smoothed sum is

$$
 \frac1{2\pi}\int_{\mathbb R} x^s U(s) A(s) B(s)
               \frac{e^{\eta s}-1}{\eta s^2}\,dt.
$$

Indeed the averaged cutoff $w(r)=\eta^{-1}\int_0^\eta {\bf1}_{r\le e^v}dv$ has
Mellin transform $(e^{\eta s}-1)/(\eta s^2)$ by integration. Fourier inversion
on the log variable applies since the weighted function is continuous and
integrable and the transform decays quadratically. All series here are
absolutely convergent.

On every interval of $t$ of length one, $\int |B|^2\ll\log x$ and
$\int |A|^2\ll1/(\alpha^2\log x)$. To see this, majorize the interval by a
constant times a translated Gaussian of fixed width and expand the square. The
Gaussian integral bounds the cross weight at primes $p,q$ by
$C e^{-(\log p-\log q)^2/4}$. Each $[e^j,e^{j+1})$ contributes $O(1)$ absolute
coefficient mass including $p^{-\sigma}$ for $B$ by Chebyshev, and
$O(1/(\alpha\log x))$ for $A$. Summing the resulting Gaussian bounds over
differences of block indices costs a constant per block, with $O(\log x)$
blocks. Hence $\int |AB|\ll1/\alpha$ on each unit interval. Since
$|U|\le\zeta(\sigma)\ll\log x$, the portion $|t|>T$ costs
$O_\delta(x\log x/T)$. Taking $T$ large depending only on $\delta$, the lower
bound forces $|U(\sigma+it)|\gg_\delta\log x$ somewhere in $[-T,T]$. The
absolutely convergent Euler product gives

$$
 |U(\sigma+it)|\le C\zeta(\sigma)
 \exp\left(-\sum_p\frac{1-\Re(u(p)p^{-it})}{p^\sigma}\right)
$$

by expanding the local factors to first order, bounding the $O(p^{-2\sigma})$
tails and absorbing the prime 2 into the constant. Since
$p^{1-\sigma}\ge e^{-1}$ for $p\le x$, this proves (*).

Now use $u(n)=e^{ia f(n)}$ and integrate $|S(X)/X|^2$ against
$w(a)=b^{-1}(1-|a|/b)_+$ for sufficiently small $b>0$. Its Fourier transform
is the nonnegative $(\sin(bv/2)/(bv/2))^2$, at least $1/2$ on $|v|\le R$. At
the concentration endpoints the integral is at least $d^2/2$ by retaining
pairs from the interval. Since the squared average is bounded by one under the
probability weight, a measurable set $E$ of positive measure has
$|S(X)/X|\ge d/2$ infinitely often along a sequence of such endpoints, by the
positive lower bound on the measure of each success set and continuity from
above of the tail unions.

For each $a\in E$, compactness in (*) and fixed prime cutoffs give a slope
$t(a)$ with $|t(a)|\le C_d$ and
$\sum_p |e^{i(af(p)-t(a)\log p)}-1|^2/p\le C'_d$.
Any admissible slope with finite sum is unique. Otherwise the triangle
inequality gives $\sum_p(1-\cos(r\log p))/p<\infty$ for a nonzero slope
difference $r$. The Euler product then gives
$|\zeta(\sigma+ir)|\gg_r\zeta(\sigma)$ as $\sigma\downarrow1$, by taking real
logarithms of the moduli and bounding higher powers. Yet comparing the series
to $\int_1^\infty x^{-\sigma-ir}\,dx$ costs $O_r(1)$ by integrating the
derivative, so it stays bounded.

The parameters admitting a slope form a subgroup under addition, with slopes
additive by the triangle inequality for the phases and uniqueness. The
difference set $E-E$ contains a neighborhood of zero, since translating the
bounded measurable set $E$ by small amounts changes its indicator by little in
$L^1$ (approximate by finite unions of intervals). Thus the subgroup is all of
$\mathbb R$. On that neighborhood the slope is bounded by $2C_d$ and the
squared sum by $4C'_d$. A locally bounded additive real map is continuous at
zero by integer scaling, hence $t(a)=ca$. Averaging the squared sum over
$[-b',b']$ inside this neighborhood gives

$$
 \sum_p \frac{1-\sin(b'h(p))/(b'h(p))}{p}<\infty,\qquad h(p)=f(p)-c\log p,
$$

with the continuous value at zero. The numerator dominates a positive multiple
depending on $b'$ of $\min(h(p)^2,1)$ by Taylor expansion at zero, strict
positivity elsewhere and its limit at infinity. This proves $\mathcal P(f)$.
It removes the need to infer a stronger assertion from the printed
denominator.

## Checklist verdicts

- **Quantifiers and scope, including almost all versus all — sound.** The
  single hypothesis concerns natural density of strict decreases through all
  endpoints. The fixed-prime-power argument gives every value. The zero
  function and arbitrary ties are included.
- **Exceptional sets — sound.** The power tails, missing initial segments and
  both shifted endpoints have explicit bounds. The density-one extraction uses
  nested bad sets.
- **Induction and termination — inapplicable to the main proof.** The
  auxiliary recursive extractions can always take a later index by the
  displayed limits. No induction assumes a final bound.
- **Circularity — sound.** The concentration criterion and the distribution
  assertion were derived independently of monotonicity. The contradiction uses
  the decrease assumption only for variation.
- **Model and convention changes, including convergence of averaged
  substitutes — sound.**
  The centers, strong substitution, two clipping operations, backward windows
  and shifts have quantitative transfers. The prime-power law uses exact
  valuations.
- **Model-class transport — no axiom-system classification is involved.** The
  needed entailment in this setting is supplied by the real variance estimate
  and the recovery of $h(p^k)$ for every prime power.
- **Statistical and averaging heuristics — absent.** Pair counts use floors,
  local independence uses finite congruences, and overlapping windows use
  multiplicity. No statistical inference assumes independent samples.
- **Finite verification overreach — absent.** Finite cutoffs have summable
  tails or pass by positivity. No sampled cases are extrapolated.
- **Uniformity over infinite families — sound.** The first-moment estimate
  withstands varying coefficients, the second- and fourth-moment bounds have
  absolute constants, and the independent variance argument uses a fixed
  spectral gap. Constants in the final two inequalities are independent of
  $K,M$. Vanishing remainders may depend on them. The order of limits was
  preserved.
- **Extremal conclusions — sound.** Compact attainment, existence at the
  prescribed level, every choice of minimizer, boundary slopes and the exact
  weighted projection were checked. There is no numerical sharpness assertion.
- **Hypotheses used — sound.** The finite-concentration interval can move. The
  clipped coefficients alone have uniform size bounds. No bound on the
  original function or its prime-power growth is needed.
- **Consequences and composition — sound with the stated source
  qualifications.**
  Each of the finite-concentration, prime-sum, symmetric-law, point-mass,
  density-one, all-integer and sign deductions is established above. The
  literal forward formula in the scan does not supply the needed implication
  on its own.
- **Computation, certified brackets and cap exhaustion — inapplicable.** This
  is an analytic argument with no numerical enclosures.
- **Reproduction, rerun claims, meaningful failing inputs and cache-dependent
  gates — inapplicable.**
  No executable certificate, harness, rerun instruction or cached result
  supports the claim.
- **Source fidelity — qualified.** The exact limitations are the printing and
  range issues above and the missing originals. The replacements establish the
  consumed mathematical clauses. They do not verify the absent text or
  bibliographic identity.
- **Verifier quotations — inapplicable.** No prior verdict or standing was
  part of the mathematical extraction.
- **Verdict words — spelled out below.**

## Mathematical verdict and limits

**refutation-failed** for the whole mathematical conclusion of Theorem 1.1 and
its application to the frozen question, with the external interfaces checked
or independently established above. The strongest source objection succeeds
against a literal reading of one printed denominator. The proof of the needed
implication survives both by direct normalization and by the independent
concentration argument. I found no unresolved mathematical premise beyond
ordinary reliance on the identified source estimates. In particular this
finding does not certify the wording of Hildebrand (1.4), the complex
formulation of Mangerel Lemma 2.3 or the constant in Villarino Theorem 4.

This is a written mathematical review only. Contract grading, archival
placement and any acceptance decision belong to a separate reviewer of this
report.
