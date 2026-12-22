---
name: problems/diophantine_problems/E0672/claims/evidence/verify/spectral_estimates/report
title: Independent review of the spectral estimates for Problem 672
desc: |
  Focused review of the spectral deductions. The first uses a
  written literature theorem. The second is separate.
created: 2026-12-22T05:47:04Z
updated: 2026-12-22T05:47:04Z
---

# Independent review of the spectral estimates for Problem 672

***

## Subject and independence

- **Reviewer.** Independent mathematical reviewer, Codex (GPT-6). Fresh isolated assignment to seek a refutation. I did not participate in the production of the arguments. I saw no prior assessment, proposed solution strategy from the preparer, sibling verdict or other excluded mathematical communication. I read the fixed extraction only, with no outside search, code execution from the sources, Lean build or kernel replay. I did not change the assigned inputs. My mathematical checks and witnesses are in this report.
- **Subject.** The Statement in `wiki/problems/diophantine_problems/E0672/_index.md` and the Claim in `wiki/problems/diophantine_problems/E0672/claims/2026_12_15_an.md`, extracted 2026-12-22 05:03:01 UTC. Spectral review materials frozen 2026-12-22 05:22:39 UTC. Examination on 2026-12-22 UTC. The scope is the two spectral inputs and their consequences for the ranges used by the first manuscript. No native L-claims occur. No separate grading is undertaken here.
- **Allowed material.** Only the supplied subject, verification contract and their enclosed sources. I used both instruction texts and the sources identified below. I excluded the unrelated classical reductions, later searches, status material and any outside sources. The named files are the frozen texts I assessed. The paths below identify the original repositories and editions, with short file references for the supplied copies. I have not checked remote files against them.
- **Primary.** `dawncx0825/JSP-000546`, `paper/main.pdf`, version 1 of 15 December 2026, all five pages (An). The four classical extracts were unnecessary for the spectral question. I take the output of An §1, specifically (1) and the power hypothesis, as the input for both range closures.
- **Written spectral sources.** The supplied `openai/math` edition of the five `preprints/` papers, with the original page numbers. I use *Absolute spectral height inequalities on the projective line* (Height, 14 December 2026), *The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions* (Gaps, 14 December), *Simultaneous adelic comparison and arithmetic tensor geometry* (Simultaneous, 14 December), *Adelic comparison for tensors and Hodge filtrations* (Adelic, 9 December in the 11 December directory), and *Arithmetic tensor geometry* (Tensor, 9 December in the 11 December directory). The premise of An [6] is in `preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026/paper.pdf`. The read set and depth for the supporting material are given below.
- **Secondary.** I read the 17 December 2026 draft in `dawncx0825/JSP-000546/supplement/JSP546-supplement.tex`, lines 1–129 and 220–786, and the supplied files under `lean/JSP546/` in the same repository, `Fits.lean`, `Stable.lean`, `Transfer.lean`, `Xi.lean`, `Padding.lean`, `SpectralLimit.lean`, `SharpXi.lean`, `Integral.lean` and `SharpProof.lean`. In `openai/math/lean/OAI/NumberTheory/` I read `Beal/Spectral.lean`, `Beal/SpectralBound/Inequality.lean`, `Beal/Band.lean`, `Beal/Jets.lean` and `Transcendence/Arith/Place/FixedEmbedding.lean`. These are mathematical source extracts in the frozen edition. No dependency closure, toolchain files, build manifest or declaration audit was supplied with them.

## Restatement

For every pair of coprime positive integers $a,d$, every $k\ge4,\ \ell\ge2,\ y\ge1$ integral, the assertion is
$\prod_{i=0}^{k-1}(a+id)\ne y^\ell$.
This addresses increasing progressions, including those starting at 1. Decreasing positive progressions with nonzero step reduce by reversal since the gcd is unchanged. If the literal question permits zero step, coprimality forces $a=1$, giving $1^k=1^\ell$ on the claim's convention for bases. That reading needs the positive step qualification or an exclusion of 1 as a power.

Write $n=k-1,\ X_i=a+id,\ M=X_n,\ H=\log M,\ s=\sqrt n$. My review tests the following implications for a putative perfect power. Take $H>\ell\log n$, and either $j=3,\ \ell\ge3,\ n\ge34$, or $j=2,\ \ell=2,\ n\ge100$. All logs are natural and $m_p=\max_i v_p(X_i)$ counts ordinary exponents. The task is to rule out every such tuple by the primary estimates or, separately, by the supplement's alternative. The supplement also admits $y=0$, excluded by positivity. I check the weighted spectral variant up to its stated certificate conditions. No verdict here extends to the remaining lengths.

## Primary route

**Verdict for the deduction from Height 2.1 and (1) — refutation-failed.** I find no missing sign, loss factor, exceptional prime or restriction on rational marks. The external theorem is a precisely stated preprint result with extensive derivation. My reading supports ordinary reliance on it subject to the proof coverage below. I have no disproof or demonstrated dispute with it. A complete independent validation of that external theorem remains open in this review.

### Weakest steps and attacks

**1. The available masses and stability.** For each $p$ remove one maximizing index, which need not be the same index at different primes. At every positive depth $r$ represented in the list the surviving multiples of $p^r$ number at most $\lfloor n/p^r\rfloor$. Indeed a divisor of a term misses $d$, and the deleted index lies in the single occupied residue class. Thus
$$
 \sum_p m_p\log p\ \ge\ \log\left(\prod_i X_i/n!\right)
 \ \ge\ n(H-\log n).
$$
Here the second inequality multiplies $X_i\ge iM/n$ for $1\le i\le n$ and uses $a\ge1$. Primes above $n$ occur at only one index, with multiplicity a positive multiple of $\ell$ if present. Each $m_p\log p\le H$. Put
$$
 \mathcal P=\{p>7:m_p\ge2\},\qquad
 Z=(n-4)H-n\log n-\sum_{7<p\le n}\log p.
$$
Then $\sum_{\mathcal P}m_p\log p\ge Z$. For $f(m)=\sqrt{m^2-1}-m/2$, the ratio $f(m)/m$ increases, exceeds $0.36$ at 2 and $0.44$ at 3. With $c=0.44$ for $j=3$ or $0.36$ for $j=2$, a prime with $1\le m_p<j$ needs at most one deduction of $c\log p$ even for $m_p=2,j=3$, since $f(2)>0.44$. Such a prime is $\le n$. Thus $\sum_{\mathcal P}f(m_p)\log p\ge cZ$ without spending a deduction twice.

Let $\vartheta(n)=\sum_{p\le n}\log p$. Primes above $\lceil n/2\rceil$ up to $n$ divide the middle binomial coefficient. The bound $2^n$ for even $n$, $2^{n-1}$ for odd $n$ (two equal central terms) inductively gives $\vartheta(n)\le n\log4<1.4n$, starting at 1. So $Z/(nH)>1-4/n-1/j-1.4/(j\log n)>0.3$ by the two left endpoints.

Height §§2.1–2.3, pp. 7–13, uses a finite Galois field, finite nonnegative weights, unimodular integer row bases, finite step profiles of positive integer order on compact support away from zero and projective marks there. Theorem 2.1 on p. 9 allows equality in the half-mass test. Take $\mathbb Q$, all local degree factors one, $P=[a:d]$, order 2 on $[1,T)$ only, $T=4s,\ t=1/T$, $R=2(1-t)$, $B=2\log T$. The bases $(-i,1),(1,0)$ have determinant $-1$, allowed by this source. The flag lines are distinct from $P$ since $X_i>0$. Choose a maximizing $i=i(p)$ and $w_p=\sqrt{m_p^2-1}\log p/(2s)$ on $\mathcal P$, zero elsewhere. Weight on any one line is $\le H/(2s)$ since its assigned prime powers jointly divide one $X_i$. Total $W\ge\sqrt3 Z/(4s)>0.129sH$, greater than both $R$ and $H/s$ already at the minimum $n,H$. Thus every line, including the mark of mass $R$, meets the bound $(W+R)/2$.

The metric on rows is $L=\left(\begin{smallmatrix}1/\sqrt b&0\\\sqrt b&\sqrt b\end{smallmatrix}\right)$ with $b=n/2$, real of determinant one. Primitive rows have no finite height correction. The squared norms are $((a+bd)^2+(bd)^2)/b\le M^2/b$ and $b+(b-i)^2/b\le n$, giving the claimed log bounds. No metric infimum is needed.

**2. Scalar contact and the reflection sign.** Theorem 2.1 says
$$
 \sum_v n_v\bigl(D_v^0-C_p^0/2-w_v h(\alpha_v)\bigr)
 \le \int a(u)h(P(u))\,du/u^2+(C_P+D_P)/2 .
$$
Here $a(u)$ denotes order. In (2.2) the contact factor $4$ multiplies the integral of $dz/z^2$ over $[p^r,T)$, so $C_p=4\log p\sum_{r\ge1}(p^{-r}-t)_+$. It is supported on $p<T$. In (2.3) one interval contributes $R(\mathcal H(T)-\Gamma_0)$, where $\mathcal H(T)=\log(T/(T-1))+\log T/(T-1)$ and $\Gamma_0=\gamma+\log(2\pi)$. In (2.4) every conjugation fixes the rational mark and the coefficient is $-2^2/4=-1$ on the **full square**. Inverse frequencies give the integral of $1/(x+y)$ on $[t,1]^2$. Twice integrating yields
$D=F(2)+F(2t)-2F(1+t)$ for $F(x)=x\log x$.
Thus $A=C_P+D_P=R(\mathcal H-\Gamma_0)-D$.

My strongest local attack was to count an unused prime with several readings on one orbit as zero, or as a penalty. This would lose the short-range contradiction. At weight zero one integral basis change puts the constant primitive row in the first coordinate simultaneously at all slots. In the scalar calculation each prior layer contributes one kernel factor $\xi_h$. At slot $r$ previous same-slot factors disappear on division. Each different slot contributes $p^{-\max(h,r)}\log p$ after discount. Indeed the two terms in $\theta_r(\xi_h)$ have valuations $\log p,p^{r-h}\log p$. Thus every unordered pair of layers at distinct slots is counted once and integration gives exactly $D_p^0=C_p$. The net term is **positive** $C_p/2$. This argument needs the same scalar row at every frequency.

For the separate application in Height (3.10), p. 18, use the identity metric and basis $(0,1),(1,0)$, mark $[1:0]$, total finite weight $R$ (one prime suffices). Both lines have mass $R$ and height zero. Every layer reads the negative shift, so the pivot sum is $C_p-w_pB/2$. This proves $C=\sum C_p\le A+BR$. This is another application of the same theorem. There is no assumption that the excess in this scalar inequality vanishes.

**3. The second layer and integration.** I checked the needed rational ring facts against Gaps §§2.1–2.3, pp. 7–12, especially Lemmas 2.3 and 2.7. For $K=\mathbb Q_p$, the compatible root ring is perfect and ordered by divisibility via coordinatewise division. Witt operations are integral by the successive ghost congruences modulo $p^h$ (raise congruent inputs to $p$ to improve precision by one). Multiplication by $p$ shifts the coordinates with Frobenius, hence is injective. Expansion in brackets gives completeness and a domain by the first nonzero $p$-digit. Evaluation is a ring map by using the $h$-th ghost after inverse Frobenius, modulo $p^{h+1}$, and is onto by compatible roots. An element evaluating to zero has first digit divisible in the tilt by the roots of $p$. Subtract a multiple of $p-\langle p\rangle$, divide by $p$ and repeat. Completeness then gives exactly the kernel used by An. Rational $p$-adic units lift as scalars in this ring.

In Height Lemma 2.2 existence follows by elimination on a free lattice. Independent outputs after inverting $p$ at distinct slots use comaximal powers of their kernels. Clearing denominators gives a nonzero reading. Lift the ratios to a column of least valuation through the surjective evaluation, then multiply that column by its kernel generator. Adjacent exchanges have the same extra discounted cost because the minor valuations truncated at the contact are independent of the evaluating slot, by reduction modulo $p$. Increasing one shift shrinks each previous kernel inside the original column space. A common increment $x$ adds $x$ to a discounted pivot, giving a sup norm Lipschitz bound and continuous extension. Dropping earlier conditions at other slots can only decrease each pivot. In particular separation (2.7) is a **lower bound on the pivot sum**, with the whole scalar subtraction still due.

At $p\in\mathcal P$ write $u=\log p,\ m=m_p,\ z_0=X_i/d=p^m v$ with $v\in\mathbb Z_p^\times$. The representative $\alpha_i+z_0\beta=(a/d,1)$ is primitive at $p$. With bracket $\langle p\rangle^m\langle v\rangle$, subtracting the lifts, dividing by $\xi$ and evaluating yields
$$
 mp^{m-1}v + p^m\theta((v-\langle v\rangle)/\xi).
$$
The last evaluation is integral. The lower bound $(m-1)u$ survives $p\mid m$ and any cancellation. It is intrinsic since changing the bracket adds a multiple of $z_0$ in $\mathcal O_{\mathbb C_p}$.

For $x=zw_p$ the first pivot is $r=\min(x/2,mu-x/2)$. In the first layer cancel the larger-valued column using the bracket ratio, which is integral for that pivot choice. In the next layer the pivot column multiplied by $\xi$ gives $r$ again. The eliminated column gives valuation $\nu(\partial z_0)-r$ in either ordering. Thus the sum is at least $\min(x,(m-1)u,2mu-x)$, with measure $dz/z^2$, as in Lemma 2.4. Explicitly
$$
 z_\pm=2s\sqrt{(m\pm1)/(m\mp1)},\quad
 z_-\ge 2s/\sqrt3>1,\qquad z_+\le2s\sqrt3<4s.
$$
Integrate the three branches. The first gives $w_p\log z_-$, the middle $(m-1)u(1/z_--1/z_+)$, and the last $2mu(1/z_+-1/T)-w_p\log(T/z_+)$. The sum is $w_p\log s+f(m)u/s$. In particular the negative final part was retained.

### Composition and numerical margins

Combining selected and unused primes gives
$$
 cZ/s\le Rh(P)+(A+C)/2-\sum_{p\notin\mathcal P}C_p
 \le RH+R(\log(4\sqrt2)+\mathcal H(T)-\Gamma_0)-D-\sum_{p\le7}C_p .
$$
All discarded contacts are nonnegative. Using $T>23$, the first three constants in parentheses give a total below $-0.47$. The margin $0.47(44/23)+1.08+5.46>7.3$ proves (6). I checked the constants as elementary rational comparisons. At $23$, $\mathcal H<0.19$, $D>1.08$, and the small-prime sum is
$$
4[(15/16-4/23)\log2+(4/9-2/23)\log3+
(1/5-1/23)\log5+(1/7-1/23)\log7]>5.46 .
$$
The first decreases by differentiation, the others increase by inclusion or termwise monotonicity. One can use $\gamma>\sum_{i=1}^{63}1/i-6\log2>0.569$, $\log(2\pi)>\log6+1-6/6.28>1.835$. These imply $\Gamma_0>2.404$ as used also below.

Here are reproducible bounds for the small arithmetic in both routes. For $1\le r\le2$, $v=(r-1)/(r+1)$, use $2\sum_{i=0}^{6}v^{2i+1}/(2i+1)$ and add at most $2v^{15}/(15(1-v^2))$ for the upper bound by summing the geometric tail. Use powers of 2 for range reduction. In particular one may enclose $\log 2, \log 3, \log 5,\log 7,\log23,\log24$ in intervals of width $10^{-5}$ with lower ends $0.69314,1.09861,1.60943,1.94591,3.13549,3.17805$. The harmonic sum exceeds $4.728$ by adding fractions. The elementary circle bound $\pi>3.14$ also follows by the alternating series in $\pi/4=4\arctan(1/5)-\arctan(1/239)$, retaining two terms as a lower bound on the first and one as an upper bound on the second.

For the short prime sums, the primes from 11 through 124 are
$11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,101,103,107,109,113$,
by division through 11. Including $2,3,5,7$, upper bounds for $\vartheta$ at $31,37,41,103,107,109,113$ are respectively
$26.1,29.7,33.4,93.1,97.8,102.5,107.2$ by the same log bounds. Removing $\log 210>5.34$ gives the required $0.7n$ for $34$–$42$ at the possible jumps and $1.1n$ for $100$–$119$.

For An §4 the coefficient $cs-2-(4c-1/2)/s$ of $H$ is increasing and positive at the two starts. Substitution of $j\log n$ leaves the lower bound
$$
 G=((j-1)cs-2j-j(4c-1/2)/s)\log n-c\lambda s+7.3.
$$
The bounds below use a width $10^{-5}$ above each listed lower endpoint for $s,\log n$ (exact $s=10$ in row three), by squaring and the preceding series. Substitute the lower $s$ into the increasing coefficient, the upper $\log n$ since that lower coefficient is negative, and the upper $s$ in the subtracted term.

| $j$ | $n$ at start | $\lambda$ | $s$ | $\log n$ | $G>$ |
|---|---|---|---|---|---|
|3|34|0.7|5.83095|3.52636|0.15|
|3|43|1.4|6.55743|3.76120|0.22|
|2|100|1.1|10|4.60517|0.63|
|2|120|1.4|10.95445|4.78749|0.68|

Differentiation in $s$ gives the lower bound $2(j-1)c\log s-4j/s-1.4c$, increasing and already $>0.4$ at $\sqrt{34}$ for $j=3$, $>0.35$ at 10 for $j=2$. The omitted terms $2(j-1)c$ and $2j(4c-1/2)(\log s-1)/s^2$ are positive. This rules out (6) on both full ranges. No assertion about running the numerical script referenced by An is needed.

### External written premise and derivation

The reliance is on Height Theorem 2.1, not on a conjectured numerical fit or a consequence attributed to a paper on a different problem. Its **claims checked** include the stability clause, normalizations, extension and local definitions, and the whole inequality displayed above. **Proof partially verified.** I worked backwards through the following proof chain. I give extra detail on why the passage to degree two jets does not cost an extra factor or require strict stability. Degree two jets here means the readings of layers zero and one. The degree of the *symmetric power* used in the proof is unbounded.

**The volume comparison actually required.** Height Theorem 8.4 and Corollary 8.5, pp. 143–146, concern a totally imaginary Galois field $E$ of degree $e$, slots $(g,u)$ with counting measure in $g$, and the same $dB,dR$ in frequency. There are fixed rows $L_i$ in a block row space and a common list of at least two dyadic shares $c_l=2^{-\lambda_l}$ with positive integral exponents and sum one. Each packet order $q_i$ is a sum of indicator profiles $d_{il}$ of finite interval support away from zero. The active rows are independent at each slot. One can change them at each slot preserving every level $V_j=\mathrm{span}\{L_i:q_i\ge j\}$, with determinant product $D_{\rm mult}$ over the levels. Each new row is assigned to its last block with nonzero component. Its restriction there is a leading row, and these rows must be independent in each block. Flags have unimodular integral bases and decreasing zero-sum shifts, supported on finitely many places. The allowed blocks are scalar or symmetric powers with flag weights $w_v(i-N/2)$, monomial leading rows $\lambda^i\mu^{N-i}$ of orders $b+ai$ with $a,b$ nonnegative integral profiles, and stability for the finite flags plus the slot directions of mass $a\,dR/e$. This condition includes equality.

Let $B_i,R_i$ integrate the packet orders, $B_h,R_h$ the sum of orders assigned to block $h$, and $\Delta_h=R_h/(e r_h)$ for its rank $r_h$. For conjugation-compatible Hermitian metrics use quotient metrics on the blocks. Write $G_h$ for mean log volume of the coordinate basis and $S_v$ for the sum over blocks of the flag weights times the mean log Gram–Schmidt lengths. Put
$$
 C(f)=\sum_v n_v C_v(f),\quad
 \mathcal W(f)=A_\Gamma(f)+\tfrac12 D_E R(f^2)+B(f)R(f)/e-C(f),
 \qquad D_E=e^{-1}\log|\mathrm{disc}(E)|.
$$
Here $C_v$ is the distinct-slot pair contact with multiplicity product (6.17), and $A_\Gamma$ is (5.2) with $\tfrac12\log(2\pi\exp(1))R(f^2)$ subtracted. The needed weighted version bounds $\sum_v n_v\sum_h D_v(h)$, with $D_v(h)$ the local discounted leading pivot volume, by
$$
 \sum_h\Delta_h(B_h-eG_h)+e\sum_v n_v S_v+
 \sum_i\left[C(q_i)-B_iR_i/e+\sum_l \mathcal W(d_{il})/c_l\right]
 +\int \mathrm{avg}\log|D_{\rm mult}|\,dR
 -\sum_{i:R_i>0}R_i\,\mathrm{avg}\log t_i .
$$
For every column $y$, $\sum t_i^2|L_i y|^2\le\|y\|_*^2$ is required at each embedding with $t_i>0$ on active packets, compatible with conjugation. This is important. Charging a cost growing like $\log N$ per unit of order needs a separate size check.

**Passage from this comparison to the rational inequality.** I verified this reduction for the two constant rational marks and the two metrics used here, taking the comparison and ordinary background theorems as given. My argument also applies to the rational metrics specified later whose Gram matrices are positive real multiples of rational matrices. No general claim about interlacing unrelated flags is needed.

Adjoin $i=\sqrt{-1}$ and then $\zeta_M$ for a large auxiliary odd prime $M$. In this discussion $M$ denotes that prime, not the top term. All marked rows, flags and weights repeat unchanged, and local degrees above each rational place sum to one. The rational marks give the same row at every conjugate. Thus stability holds after extension. Let $N>0$ be even, $r=N+1,\ J=N(N+1)(N+2)/6$. Use a primitive rational integer representative $\lambda$ and a rational determinant-one completion $\mu$, orthogonal in this metric by projection. Given integral compact step $t_0\ge a/2$, put $q_i=Nt_0+a(i-N/2)$ for $0\le i\le N$. Where $a=0$ all orders coincide, so we may use the standard pair at those slots by a determinant-one change on full levels.

* At a rank-two pivot of valuation $x$ put the pivot in column one and clear the second entry on the current layer. The quotient matrix with that row divided by its attained kernel power has evaluation $\left(\begin{smallmatrix}X&0\\ *&Y\end{smallmatrix}\right)$ with valuations $x,z-x$, $z$ the accumulated other-slot contacts at this slot, by taking its determinant. In the degree $N$ substitution matrix, the $(i,l)$ entry is divisible by $\xi^{\max(i-l,0)}$ since at most $l$ first-row factors can use column one. To add $i$ readings on row $i$, at offset $b$ the acquired column factors are $\xi^{\min(b,l)}$. Dividing active rows $i>b$ by $\xi^b$ kills all columns $l\le b$ on evaluation. The rest give a triangle with diagonal $X^iY^{N-i}$. Hence each active column acquires one more factor. This recovers exactly the new symmetric kernel basis at the end. No factorial must be inverted when $p\le N$. The sum of the pivots before discount is $\sum i[ix+(N-i)(z-x)]=J(x-z/2)+r(N/2)^2z$. Additional full layers contribute just $r$ times the change in scalar contact of the mean by the same determinant calculation. This checks Height Lemmas 9.1 and 9.3, pp. 167, 169–171.
* In the larger frame $S=A\otimes_\mathbb Z\mathcal O_E$ the rational input consists of $e$ independent copies over $A$. Reading one layer simultaneously at the $e$ embeddings mixes their evaluations by the embedding matrix of an integral basis with determinant valuation $e\delta_v/2$, where $\delta_v$ is the local different valuation. The other factor comes from $\xi_s=w_\tau\xi_\tau$ with $\nu(\theta_\tau w_\tau)=\delta_v$. Indeed the uniformizer Eisenstein polynomial applied to the Teichmüller lift is a unit times $\xi_s$ by reduction modulo $p$, and its first-order term in $\xi_\tau$ is minus the derivative at the uniformizer, generating the different. The layer $j$ has extra determinant valuation $e(j+1/2)\delta_v$. These evaluation matrices are invertible over the completed algebraic closure, so the kernels are still independent copies. Summing $j=0,\ldots,q_i-1$ and using $p^{-s}dR(u)=dR(p^su)$ gives
$$
 D_v(\mathrm{sym})/e
 =J(D_v^0-C_p^0/2)+r C_p^0(Nt_0)
   +(\delta_v/2)\int\sum_iq_i^2\,dR
$$
for primitive $\lambda$, as in Lemma 9.2 and (9.8). In particular no ramified term is silently dropped. Since $\sum n_v\delta_v=D_E$, this term cancels the discriminant in the packet calculation.
* For the quotient of tensor metrics, the successive log lengths in decreasing $i$ are $(2i-N)\log\|\lambda L\|-\tfrac12\log\binom Ni$ by triangular orthogonalization and averaging the distinct tensor words. Pairing $i,N-i$ cancels the binomial term against $e\Delta G$ for the monomials, or directly for the flag weights. The height coefficient is $\sum_i(2i-N)q_i=Ja$ and the flag coefficient is $Jw_v$. The order dot product at two frequencies is $rN^2t_0t_0'+(J/2)aa'$. Equal indices can be matched everywhere since the mark is fixed and rational. For a repeated profile the conjugate pairing in $A_\Gamma/e$ has coefficient $-1/4$ on the full square, as $e/2$ unordered pairs occur per embedding. Thus the centered term yields exactly $(C_P+D_P)/2$ after division by $eJ$. The multiset of orders is preserved level by level. Each auxiliary scalar block has leading row 1 and its net right-side cost is precisely $\mathcal W(f)$ for its order $f$.
* These checks give Proposition 9.5, p. 174, with excess
$$
 (rN^2/J)\mathcal W_{\mathbb Q}(t_0)
 +(\epsilon_{\rm disp}+\epsilon_{\rm res}+\epsilon_\Gamma+\epsilon_{\rm met})/(eJ)
$$
where $\mathcal W_{\mathbb Q}(f)=A_{\rm real}(f)+B(f)R(f)-\sum C_p^0(f)$. The four errors of Definition 9.4 measure the cost of splitting packets into leaves, scalar residue, excess archimedean pair terms and metric cost. In particular the scalar inequality used in An is not used to make the trace term small.

**Can the errors really be made small?** I attacked this at the order of limits, the sign of the zero formula and the simultaneous volume requirements.

1. Height Lemma 9.6 and Corollaries 9.7–9.8, pp. 175–182, use truncated binary carries
$$
 d_h(u)=\lfloor(U+V)u+\{ch/M\}\rfloor-\lfloor Uu+\{ch/M\}\rfloor-\lfloor Vu\rfloor ,
 \qquad U,V>0,\quad h\in(\mathbb Z/M)^\times .
$$
Their polarizations for $\mathcal W/e$ against each other and against a fixed compact step profile tend to zero at common cutoff $X\to\infty$, with $M$ fixed. For the unshifted dyadic carry the first interval $[1/(2U),1/U)$ has value 1. A finite dyadic cover of the mark support followed by common truncation supplies integral $t_0\ge a/2$ with arbitrarily small $|\mathcal W_{\mathbb Q}(t_0)|$, since $a\le2$. Fix it before adjoining the large prime. For a fixed core $[u_-,u_+)$ containing this enlarged support, a subinterval $[l,r')$ on one cyclotomic fiber uses $ch=-1\bmod M,\ U+V=1/(Ml),\ U=1/(Mr')$. The first jump and cancellation are at $l,r'$, the opposite side starts no earlier than $(M-1)u_-$, and later jumps on the first side are delayed too. Summing these profiles gives monotone extensions $D_b$ for integral orders $b$ on both sides, with no other same-cluster activity below this threshold. The two fibers over $h,-h$ form a cluster.

2. I checked the analytic mechanism of the null-profile lemma against (9.15)–(9.19), assuming the classical explicit-formula ingredients, fixed-conductor zero counts, zero-free region, and standard local field facts used there. With transform $H_f(s)=\int f(u)u^{-s}dB$ the character form pairs $H_f(\omega)$ with the conjugate at $1-\bar\omega$ over primitive Dirichlet zeros, with factor $1/2$. This need not be a sum of squares. For the contact contribution, powers of Frobenius averaged over inertia give the primitive character values at prime powers. At equal frequency the different minus inertia contact leaves $\log q/2$ for conductor $q$. At $p=M$ the tame nonidentity inertia valuations are $\log M/(M-1)$, and the character sum off the identity is $-1$ for a nontrivial character. The even and odd gamma factors give the same diagonal and opposite reflection signs through duplication and the log derivative formula. The transform on compact steps is $O(1/T)$ on height bands $T$ in the strip. The contour shift pairs reflected zeros, with the principal pole accounting for the $BR$ term. In the shifted floors the jumps correspond to integers congruent to $-ch$ modulo $M$. Their character sums factor through the appropriate $L$-function, or zeta for the principal part, with the pole at 1 canceled by the carry. This gives vanishing at each nontrivial zero before truncation.

   Pointwise vanishing alone would be insufficient. For a dyadic tail block $[Y,2Y)$ after extracting $Y^{-\omega}$, (9.19) bounds its squared transform sum in a dyadic height band by $O_M(\log(2T)\min(1,Y^2/T))$, by the disk mean estimate with Plancherel and by variation $O(Y)$. For two blocks $Y\le Z$, the reflected product contributes at most $Y^{-1}(Z/Y)^{-c_M/\log(2T)}$ from the real parts. With fixed conductor a possible exceptional real zero can be included by reducing $c_M>0$. Summing first the larger block costs a log, and the dyadic $T$-sum up to $Y^2$ and its decaying tail cost at most $O_M((1+\log Y)^3)$ altogether. Summing $Y\ge X$ gives $O_M((1+\log X)^3/X)$. A fixed test supplies $T^{-1/2}$ decay up to logs, hence convergence to zero against it as well. This avoids any assumption on the critical line and any uniformity in the varying conductor. I checked the proof argument, not the external analytic number theory cited to justify those classical inputs.

3. Here is a direct construction for this application, using the two-line operation pp. 183–186. It avoids relying on the general several-mark construction. On each cluster and for each $i$ take one packet of order $Z$ on the cluster core and zero elsewhere, $Z=2^d-1$ least of this form above all $q_i$, allowing equality. Use $Z$ leaves of share $1/(Z+1)$ and divide the remaining share equally among a power of two of extra leaves sufficient for all the carries. Use this same list for the carry packets, setting unused leaves to zero. Compare the first packet with $D_{q_i}$ by the diagonal subspace and the difference quotient. They receive the minimum and the maximum order at every slot. The minimum is the desired order on this cluster alone. The maximum equals $Z$ on the core and $D_{q_i}$ outside. Lower it to $q_i$ in $K$ rounded steps on the core by taking minima with the extensions of successive intermediate orders. On the exterior the original extension persists by monotonicity. Each maximum left as residue is the next extension plus a perturbation of size $O(1+N/K)$ confined to the core. The final minimum is a null extension.

   The residue energy in the truncation limit is $O_M(K(1+N/K)^2)$ per line since the core partition is fixed. Dispersion is $O_M(N)$ per initial packet since $Z(Z+1)-Z^2=Z$, and tends to zero for the carry packets at fixed $M,K,N$. In a comparison only pairs with oppositely ordered inputs contribute excess, the product of the two gaps times the nonnegative magnitude of the kernel. These are confined to core/exterior pairs in the same cluster. The exterior has order $O(N)$ and starts at $(M-1)u_-$. The kernel in log frequency is bounded there by $2/u'$ for large $M$, and positive core gaps in all lowering steps telescope to at most $Z$. Thus the total archimedean excess per line is $O(N^2/M)$ independently of $K$. Other clusters do not interact in $A_\Gamma$.

   The diagonal and difference map preserves determinant volume on every level, by determinant one when both inputs occur and by unit quotient coefficient otherwise. Combine the lines for one $i$ over clusters using the sum quotient. At any slot at most one input reaches any positive level, so this preserves the same volumes, has zero-order kernel blocks and adds no pair cost. Combine over $i$ by direct sum, identifying the coordinates with the orthogonal monomials scaled to unit norms by limits of rational scalars. This last map preserves all level volumes in the limit. Changing to the requested leading basis contributes exactly its integrated log volume to the determinant term by lifting each positive order through the level subquotient (Lemma 9.10). Each comparison has norm at most two and there are $O_M(K+1)$ stages in parallel across $i$. The resulting operator norm $\Lambda\ge1$ can be bounded independently of $N$ for fixed $M,K$. Thus $t_i=1/\Lambda$ satisfies the frame condition. The remaining metric charge $\log\Lambda\sum R_i$ is $O_{M,K}(N^2)$ since all packet supports are above $u_-$ and each order is $O(N)$. The rational approximation can be taken after fixing the finite partition and all orders.

   There are $O(Mr)$ cluster lines and $e=2(M-1)$. After division by $eJ$ these estimates give upper errors $O(1/M)+O_M(1/K)+o_{M,K}(1)$ as $N$ grows after taking the truncation and metric limits at fixed $N$. Since $rN^2/J<6$, choose the trace first, then $M,K,N$, then the common cutoff and the rational approximations. This closes the transfer without interchanging limits.

**Evidence and limits below the volume comparison.** I checked the statements and the main interfaces in the following order. The entries at this depth identify why the external proof is plausible and what would still have to hold if no reliance on that proof were allowed. They are not extra axioms independently needed when invoking Theorem 2.1 as a literature result.

* **Height §8, pp. 143–165, proof partially verified.** The most dangerous point is the possible equality case of stability in Lemma 8.6. A basis of short auxiliary rows is needed on bands with bounded gaps in log frequency, not just once. For the rank-two lattice the log product of the first two minima is $-2s\Delta'+O(\delta s)+o(s)$, by the determinant, prime counts (8.5) and Minkowski. Here $s$ is the band start, $\delta$ its log width and $\Delta'$ the mean pole contribution per dimension. If the second minimum exceeds $-s\Delta'+\varepsilon s$ on the log scale, a first row is exceptionally short. A scalar clearing lost poles and changed shifts between consecutive bad bands costs $O(\delta s)+o(s)$. Choosing $\delta$ small relative to the fixed $\varepsilon$ forces the same short line on the two bands by independence otherwise. On that line the product formula applied to the last nonzero coefficients in the finite list of bases gives a lower bound at the later $s'$ of $-s'\Delta'-O(1+h(\mathrm{line})+\delta s')-o(s')$ by the half-mass condition. Its initial height is $O(s)$ at the first band, so the ratio of the last to the first $s$ is bounded. The strict difference needed here comes from $\varepsilon$, not from strict stability. Symmetric monomials in the two independent short rows then supply the basis in the larger block. These arguments use the fixed-field prime distribution estimates and geometry of numbers invoked by the paper.

* In Proposition 8.8 I tried allowing the required bands arbitrarily far up the positive axis. There must be a common arbitrarily large split prime $P$. For one pair of block and automorphism, neighborhoods of the good log centers have positive lower density. For each exceptional prime a short periodic interval indicator avoids this set in the tail. The periods $\log P$ for distinct primes have irrational ratios, hence their indicators are pairwise uncorrelated in limiting time average by Fourier approximation. For a finite sum with mean $\mu$ the variance is at most $\mu$ and at least $d\mu^2$ for some fixed $d>0$. Thus $\sum1/\log P$ over the exceptional primes converges. A finite union cannot exhaust the split primes. Covering each remaining log circle takes $O_\delta(\log P)$ bands per pair. Over a split prime the conjugates of the $e$-coordinate tile identify its independent residues by Chinese remaindering. The cost to restore each omitted tap is bounded by the difference of the costs for alphabets of sizes $(P+2M_0)^e,P^e$, with $M_0$ a fixed coordinate bound. Hence $\delta_P=O(1/P)$. For resonant $p$ elsewhere the scaled fraction is $z_p=m\log p/(p u_-)$. An order $q$ jet at $u/p$ supplies energy $q\log p$ at $u$ by one Frobenius step, paying for $p^{-q}$. Earlier blocks and the difference taps have the necessary depth to isolate the row because the change preserves $V_q$. Recession then bounds the extra deficit by $z_p\delta_P$. Each band has a bounded sum of $z_p$ by its fixed log length, even at unbounded frequency. Thus the total error tends to zero with $G,L$ fixed. This is an actual weighted exceptional-prime bound.

* I checked the cancellations (8.13)–(8.21). In the graph metric the dual squared norm on columns is $\|y\|_2^2+\sum e^{-2B_i/e}|L_i y|^2$. Lowering block depths subtracts $\bar W\sum R_i$, canceling the leading marker cost. The three differences in (8.17) are essential. The loss from the prior recovers the prefix and leaf contacts. The reserve comparison recovers the excess overlap of (6.28), including the negative valuation of the change determinant. The pure versus mixed zero-scale difference removes the $t_h B_h$ contribution because the sum of pivot widths in block $h$ is $B_h$. The unit determinants eliminate the unweighted flag lengths. Summing the change determinants uses the product formula, with the archimedean log absolute values on the right. Large places (8.16) recover the old markers by Frobenius counts with the fixed-field effective error assumed there. Finally scale the rows by algebraic integers approximating $\exp(H'+B_i/e)t_i$ at the embeddings, add unmarked rows from a square root of the nonnegative remainder of the dual form, then take $G\to\infty$ before $H'\to\infty$. The block and determinant terms $+H'\sum R_i,-H'\sum R_i$ cancel and leave the stated weighted fee. My review of these steps is conditional on the comparison rules for taps, windows, overlaps and calibration.

* **Height Theorem 7.4, pp. 101–106, claims checked, proof largely unread.** Integral spanning packet rows, independent wherever active, fixed shares and indicators, fixed finite primes and fixed increment bound are required. One packet system works simultaneously for all prefix lengths $1\le L\le G^{40}$. It supplies the current jets through top $T/3^{\max\lambda_l}$ for scaled tops $0\le T\le sT_M$, has negligible prior defect, and in $L$-average has pure zero-scale increment $\Phi_L-\sum t_j\beta_j+o(1)$ versus mixed increment $\Phi_L+o(1)$. The latter uses integral test matrices with entries bounded by $G$ at all embeddings. The reserve's positive-scale base agrees to negligible error and every fixed prefix extension attains its length increment up to $o(1)$ in mean and $L$-average. Here $\beta_j$ integrates the dimension jumps in $V_a$ intersected with the coordinate prefix. Formula (7.3) prices the increments by the common residual width net of prefix plus the embedding sums of Gram–Schmidt log lengths. I checked the pivot sum, the depth ordering, how the fixed matrices enter the allowed range, and how (7.4) bounds any intermediate defect by the full extension defect. The binary tree exists by pairwise merging smallest equal shares, and its limiting child fractions $1/2$ permit the $1/3$ lower bound at each gate. I did not reprove the construction giving all five assertions on the *same* system, including its uniformity and the selection over candidate scales. This is a substantial dependency.

* **Height Theorem 6.8, pp. 81–83, claims checked, proof partially verified.** For orders $j\le J$, energy $uh(u)\le\min(n,p^{m-L})\log p,\ m>L\ge J+n-1$, the probes are compatible under raising precision. The needed rules include addition and floor change, scalar stability and unit invariance, first-layer identification with an ordinary window, addition of orders across a binary gate under the share energy bounds, and Frobenius transport of order $j$ to $k\le j$ at energy $\le(j-k+1)\log p/e_v$. On simple bands modulo $\log p^{f_v}$ even jointly dependent lifts of independent residue tiles incur the sum over digits of integrated maximum requested heights (6.13). I checked that the short-row use is unramified with $k=1$, precision can be chosen *after* all finitely many requests, and the split-prime use concerns independent tiles, not independent lifts. Lemma 6.9 reduces the fixed-energy jet to a scalar pull and extends by disjoint bands and the $L^1$ error bound. I did not verify all frame identifications, the whole gate construction or saturation proof.

* **Height Lemma 6.18, Proposition 6.20 and Theorem 6.21, pp. 90–100, proof partially verified.** At fixed precision and sufficiently high top the capacity is the linear $HB$ less the pivot colength and the scalar loss $\nu(P)R$ when pulled by $P$. A filtration-preserving row change adds the level determinant valuations. With widely separated block depths a leading restriction gives the pivot before the deeper earlier columns can lower it. The overlap after prefix removal is the difference of scalar and graph colengths. Indeed on the smaller quotient the prefix kernel identification $X\mapsto PX$ pulls the jets by $P$ while leaving the taps unchanged. The meet is killed by $p^l$ for $l$ at least the sum of the individual annihilator exponents in (6.30), independent of the prefix and the high top. Modularity then cancels both $HB$ and $\nu(P)R$ and leaves
$$
 \sum_h(t_hB_h+D_v(h))-\int \nu_v(g(D_{\rm mult}))\,dR-\sum_i C_v(q_i).
$$
The valuation sign reverses in undoing the row change. I checked the thresholds are taken in the order needed for the fixed extra digits of the reserve. This checks the algebraic and overlap calculation conditional on the underlying lattice of probes, its modularity and the capacity rules.

* **Gaps Theorem 6.6, pp. 44–46, and Height Theorem 5.1, pp. 36–42, claims checked, proofs not independently verified.** For constant-top tests at positive scale and any finite set containing the places of nonintegrality, the weighted finite losses $C(T)-\overline W_v(T)$ sum to at most the weighted archimedean changes $C(T'_v)-C(T)$ plus the window fees. At zero scale $C$ is homogeneous. Integral tests have $W_v\le C$, with equality for taps alone, and recession $W_v(\xi+\xi')\le W_v(\xi)+C(\xi')$ works even with denominators. The ordinary integral full-sector mode uses a second moment and $\psi$. The shift mode raises the top by $\kappa V_v/r$ when the signal has log size at most $V_v$, at cost $\kappa\omega\log 5/l$ for lower frequency $l$. Height adds a joint mode for $d$ integral signals with type sectors of common mass $\omega$, identical labelled lists $J$ on full sectors and a common root mean square bound $Y$ averaged over assignments, signals and embeddings. Its asymptotic cost is $\omega d[R(J)\log Y+A(J^0)+o(1)]$ for fixed list size and converging endpoints, uniformly in the other test data. I checked this follows from (5.3) and continuity at touching endpoints of the expression $x\log x$, and that actual widths, not limiting widths, multiply $\log Y$. The negative cross terms for conjugates are part of this strengthened mode. I did not rederive its cascade inequality or Gaps' construction of the test systems. In particular Gaps' separate Theorem 3.5, pp. 13–16, cannot simply be substituted for Height or the secondary premise. Definition 3.2(i) requires the conjugates of a row to span rank two. A rational row has rank-one orbit in every extension.

* **Simultaneous Theorem 1.3, pp. 2–3, 10–11, proof verified relative to Adelic A.1 and the compactness facts.** One homogeneous geometric tensor functional on the algebraic closure and a common law per prime on places and scale-one local functionals suffice. The marginal on every number field is the local degree distribution. On the support, integral placed tensors satisfy $P_\lambda(T)\le H(T)$ and $\sum_p\mathbb E[H(T)-P_\lambda(T)]\le\lambda h_\infty(T)$ where $h_\infty$ averages log Frobenius norms. Exhaust by number fields containing $i$, restrict to earlier fields, and take a diagonal limit of the geometric functions and laws. Movement of a leg is Lipschitz with constant log dimension, so rational placements and the countable coefficient set suffice. The support inequality for any fixed tensor is closed and passes to the limit. This avoids intersecting uncountably many probability-one sets. The finite-prime inequalities pass first, then nonnegative losses give the whole sum. Positive scaling is $P_\lambda(T;x)=\lambda P_1(T;x/\lambda)$. The later conversion to limit systems and their cone operations, including Simultaneous §§3–6 and 10 as used by Height and Gaps, remains external. I did not independently verify these sections.

* **Adelic Theorem A.1(1)–(3), pp. 5–25, proof partially verified.** On a totally imaginary field the geometric functional is scalar invariant, homogeneous in the placement, additive on products, monotone for restrictions and has direct-sum law $\mathrm{soft}_{W(S)}$. The local laws are additive with scalar value $\lambda\log|c|_v$, contractive for norm-at-most-one maps at a point, with direct-sum width $W(S)$ at finite places and $W(S)+\lambda/2$ at infinity. Both obey the movement bound. They satisfy $P_v(T)\le H(T)+\lambda\log F_v(T)$, $\sum n_v(\mathbb E P_v(T)-H(T))\ge0$, with maximum finite norm and Frobenius infinite norm. For integral inputs the finite norm is at most one, so this gives exactly the loss bound used above. I followed the bounded-block comparison, midpoint insertion and plane construction, the square amplification and unnormalized trace argument, and regularization and simultaneous selection. I checked that the trace does not divide by an uncontrolled field degree. The lifted entries away from the retained lift have mean zero. The second moment argument needs independence within the products of centered entries, and the simultaneous bounds use a union bound, not independent outputs. The $\exp(-10J^2 n)$ tail can dominate $\exp(O(Jn))$ entries with the amplification parameter fixed sufficiently large first. Separate high and low terms must be retained in the residue estimates. Finite simultaneous inequalities combine by products and compact convex selection. This checks the strategy and several vulnerable transitions. I did not independently reconstruct every lift and choice of parameters, every regularization inequality or the geometric input to the plane construction.

* **Tensor, pp. 6–16, 90–96, claims checked on the used geometric statements, proof partially verified only on the appendix mechanism.** The comparison needs a modular spectral plane (Theorem 5.8 in dimension two), then the minimal functional of Adelic Lemma A.5, the geometry and convexity of the space of functionals and label manipulations including Corollary 4.1, and the cut calculation in Appendix A used in Adelic's parity construction. I checked the use of successive digits and cosets in the code projection, the character calculation for a segment over a splitting field, and the passage from segment sums to the Gaussian normalization of widths. A segment has width its length, so the movement bound agrees between Adelic and Simultaneous. I have not verified the long proof of the plane theorem in the body, or its own external geometric dependencies. This is another substantial limit on any claim of a self-contained proof.

I read the stated sections selectively, including Height pp. 1–5, 7–14, 16–18, 36–42, 81–83, 90–106 and 143–194, Gaps pp. 7–16 and 44–46, Simultaneous pp. 1–4 and 10–12, Adelic pp. 5–25 and the Tensor ranges above. I scanned for theorem locations elsewhere. These ranges describe inspection, not line-by-line certification. The relevant mathematical checks are specified above. Proof portions not described as checked are unverified here. The version identifiers for these source references are the frozen links in `subject.md`. The entire written application depends on the stated external Height inequality. If that literature result is withheld, the unverified lower machinery, especially calibration and the stronger archimedean comparison, cannot be replaced by the endpoint arithmetic.

## Secondary route

**Verdict for the alternative deduction assuming the stated spectral inequality with the standard place normalizations — refutation-failed.** It replaces the proof over the two long ranges. It does not supply the exact extra terms in An (6). Verification of the underlying Lean theorem from the extracts is unavailable. No contradiction with its statement emerged from the specialization.

### External premise and source fidelity

`openai/math/lean/OAI/NumberTheory/Beal/Spectral.lean`, lines 21–131, gives the following interface. For *every* Galois totally complex number field $K$ and valid Input, a band $[l,u)$, $0<l<u$, has width $b=1/l-1/u$, length $L=\log(u/l)$, and $\theta=(\mathcal H(u/l)-\Gamma_0)/2$. Here and only in this formula $b$ means band width. The flags have integral determinant-one rows, $w,c\ge0,\ d'\le c$, nonzero pivot and the JBound of the embedded slope at units $c/\log p,d'/\log p$. All but finitely many flags are null in all three parameters. A common $\rho>b$ bounds below the signed half-weight of every nonzero field vector, a minus sign on the first-row line and plus otherwise. The point $x$ is a nonzero pair of algebraic integers and every Galois conjugate must be a designated row of the integral padded matrix $L_0$, whose two last rows are zero. The slots need not be distinct. Define $\Xi_\sigma=I+\sigma(L_0)^*\sigma(L_0)$,
$j_0=\mathbb E_\sigma\tfrac12\log|\det\Xi_\sigma|$,
$S_v=\mathbb E_\sigma[\tfrac14\log|\det\Xi_\sigma|+\tfrac12\log|\alpha_v\Xi_\sigma^{-1}\alpha_v^{\mathsf t}|]$, and $\delta_v=-\log\max(|x_1|_v,|x_2|_v)$. The conclusion is
$$
 \sum_v n_v(\psi_v+2b\delta_v-w_v S_v)
 \le b(j_0+2L+4\theta),\qquad
 \psi_v=\int_l^u\min(w_v,2c_v/t-w_v,d'_v/t)\frac{dt}{t}.
$$
The sum here is over finite places, not archimedean embeddings. The measure in the source is the image of real Lebesgue measure by the exponential, giving exactly this $dt/t$ on a positive band. The average in the metric terms is over all complex embeddings. The unit of the derivative inequality is a power of $p$, not the log valuation itself. These readings use `Band.lean` and `Jets.lean` along with the visible definitions.

**Claims checked at the interface, proof unread beyond the visible assembly.** `Beal/SpectralBound/Inequality.lean`, line 21, declares `OAI.NumberTheory.Beal.Spectral.inequality : SpectralInequality`. Its displayed proof introduces the field data and input, invokes `Cone.costs`, `bose`, `univBose`, `profiles` and `Degree.penaltyTheory`, obtains a window price from `Gauss.existence` and `WindowPrice.sensorFormula`, invokes `Jets.jets`, forms `SpectralBound.source` using `NeutralSubstitution.rule` and `PrimeEstimate.result`, and applies `SpectralBound.bound` with the prime estimate and `Calibration.calibrate`. The referenced inputs and theorems are unavailable in the extract. The final composition is visible. I cannot inspect the quantified hypotheses, proofs, axiom dependencies or elaboration of those imported facts. This is evidence of the *intended theorem and invocation*, not of a verified executable or kernel-checked theorem here.

For the rational reading I assume the usual finite-place absolute values restrict to $|p|_v=1/p$, the indicated embedding preserves them, and $\sum_{v\mid p}n_v=1$. The latter is the normalization required by `Weighted.total_resPrime` used in `Transfer.wsum_active` (in the JSP546 namespace). `FixedEmbedding.lean` gives the norm compatibility statement via imported place machinery. The definitions and full proofs of the place weights, `total_log`, `total_resPrime`, and other transitive imports are not all present. Mathematically the normalization follows for the local degree weights from $\sum_{v\mid p}[K_v:\mathbb Q_p]=[K:\mathbb Q]$. Parsing this as the ordinary mathematical theorem is justified by the displayed usages, while exact correspondence of every imported definition remains conditional. The Lean facts on jets are replaced below by independent inequalities. In particular no identification of the two papers' notions of derivative is needed.

### Weakest steps and strongest attack

**1. Field, fits and strict stability.** Use $K=\mathbb Q(\zeta_4)=\mathbb Q(i)$, as in `Transfer.lean`, lines 77ff., and `SharpProof.lean`, lines 311ff. It is Galois and totally complex. In this route the active set consists of *all* primes with $m_p\ge2$. Fix one maximizing index $i(p)$ at each prime, including ties. Every prime dividing a term misses $d$. For a positive integral scaling $N$, $x=N(a,d)$, take rows $\alpha=(-i,1),\ \beta=(-1,0)$, determinant $+1$. The pivot is $Nd\ne0$, and the slope is $-X_i/d$. Its norm is $p^{-m_p}$. This sign differs from the first basis convention and causes no cost.

For any approximate derivation in `Jets.lean`, the addition bound at zero gives $D0=0$, the multiplication bound at $1,1$ gives $|D1|\le1$, and repeated addition and then adding a number to its negative give $|Dz|\le1$ for all integers. For $q\in\mathbb Q$ integral at $p$ clear a unit denominator $v$. The multiplication bound on $qv$ gives $|Dq|\le1$. Induction multiplying by $p$ gives $|D(p^m)|\le p^{1-m}$ for $m\ge1$ since the two derivative terms have norms at most $p^{1-m}$ at the new exponent $m$, and the error is at most $p^{-m}$. Multiplying by a $p$-integral rational preserves that bound. This supplies JBound at $c=m\log p,\ d'=(m-1)\log p$ for **every** such jet. At other primes take the identity if $p\nmid a$, or $(0,1),(-1,0)$ otherwise. Pivots are $Na$ or $Nd$, slopes $d/a$ or $-a/d$, integral at $p$. Null flags must still fit. This verifies `Fits.lean`, especially lines 43–125, at the mathematical level.

Distinct indices give distinct first-row lines even over $K$. Indeed $-i z_2-z_1=0=-i' z_2-z_1$ with $i\ne i'$ forces $z=0$. Writing $W_i$ for the weight assigned to index $i$, the signed half-sum for a nonzero vector is at least $W/2-\max_i W_i$. Thus $W>R+2\max_i W_i$ gives the required common $\rho>R/2$ in `Stable.lean` and `Transfer.lean`. This is stronger than the first route's stability. There is no equality exception. Finiteness follows from the finite prime factors of the positive product and the finite fibers over rational primes.

**2. Padding and the moving support of the correction.** My strongest attack was to allow $N$ to acquire primes outside every fixed active set. A limit through that set including $\delta$ would be invalid. In `Padding.lean` and `SharpXi.lean` the matrix is $NA$ with two zero rows appended, where $A$ is nonsingular rational with first row $(a,d)$. All conjugates legitimately use the same first row. The displayed scalings are $(k+1)n$ in the first case and $4(k+1)n$ in the second, clearing their denominators. Every embedding gives $\Xi_N=I+N^2 C,\ C=A^{\mathsf t}A$. At every finite place above $p$, $\delta=v_p(N)\log p$ by coprimality, *including null flags*. Its exact total is $\log N$ at each $N$, as in `SpectralLimit.lean`, lines 27–62 and `SharpXi.lean`, lines 264ff. Extracting this sum first leaves a fixed finite support because $\psi=0=w$ at null flags. Thus no limit over moving support occurs.

Write $E=\sqrt{\det C}>0$, $V_i=\alpha_i\mathrm{adj}(C)\alpha_i^{\mathsf t}/E$. For $z=N^{-2}$, $\det\Xi_N=N^4(E^2+z\mathrm{tr} C+z^2)$, and $\alpha_i\mathrm{adj}(C+zI)\alpha_i^{\mathsf t}=EV_i+z(i^2+1)$. The fee is unchanged by scaling the metric matrix by a positive scalar. Thus $j_0-2\log N\to\log E$ and $S_v\to\sigma_i=\tfrac12\log V_i$. Positive definiteness prevents zero arguments to either logarithm. These are the general identities behind `Xi.lean`, `Padding.lean`, `SpectralLimit.lean`, lines 69–127, and `SharpXi.lean`. For $b_0=n/2$ use second row $(-a-2b_0d,a/b_0+d)$, giving
$$
 E=((a+b_0d)^2+(b_0d)^2)/b_0,\quad
 C/E=\begin{pmatrix}2b_0&-1\\-1&1/b_0\end{pmatrix},\quad
 V_i=b_0+(i-b_0)^2/b_0.
$$
For $b_0=n/4$ the second row is $(-2a-5b_0d,a/b_0+2d)$, giving
$$
 E=((a+2b_0d)^2+(b_0d)^2)/b_0,\quad
 C/E=\begin{pmatrix}5b_0&-2\\-2&1/b_0\end{pmatrix},\quad
 V_i=b_0+(i-2b_0)^2/b_0.
$$
Both give the rational comparison of the supplement §2 on $[1,T)$, since $2b=R$, $L=\log T$, $4\theta=2(\mathcal H(T)-\Gamma_0)$:
$$
 G=\sum_{\rm active}(\psi_p-w_p\sigma_{i(p)})
 \le R\left(\tfrac12\log E+\log T+\mathcal H(T)-\Gamma_0\right). \tag{S}
$$

There is also a direct independent check of this particular specialization if Height is accepted. Choose a real determinant-one row metric with $LL^{\mathsf t}=E C^{-1}=\mathrm{adj}(C)/E$. Then $A C^{-1}A^{\mathsf t}=I$ gives the first-row squared norm $E$, and the flag squared norm is $V_i$. Strict stability here implies Height stability, and the second-layer lower bound there integrates to $\psi_p$. By the scalar inequality of the primary route the right side of (S) can even be decreased by $D+\sum_{\rm inactive} C_p$. Thus the restricted numerical assertion has a written route to it as well. This does not verify the general Lean theorem, nor can one infer the stronger bound back from (S). In particular the scalar test with weight exactly $R$ would fail the secondary strict stability test.

**3. Local costs and the missing global savings.** For $m\ge2,\ u=\log p,\ \sigma\in\mathbb R$, choose $w=e^{-\sigma/2}\sqrt{m^2-1}\,u/\sqrt T$. The breakpoints of the integrand are $t_1=(m-1)u/w,\ t_2=(m+1)u/w$. Integrate on $[L_0,U_0]$ with $L_0=\min(1,t_1),\ U_0=\max(T,t_2)$. The three branches give $w\log(t_1t_2/(L_0U_0))+2w-2mu/U_0$. The two added portions are bounded above by the integrals of $w$ on the left and $2mu/t-w$ on the right, both with $dt/t$. Since $t_1t_2=Te^\sigma$, subtraction gives $\psi_p-w\sigma\ge2w-2mu/T$, even when one or both breakpoints are outside the band. This verifies directly the needed use of the cyclic gain inequality referenced by `Integral.lean` and `SharpProof.lean` after $t=Tz$. Under that substitution $c,d'$ are divided by $T$, and $dt/t=dz/z$. The imported general cyclic lemma itself was not supplied.

### Replacement over the original long ranges

I checked that the lost $D$ and unused-prime benefit are made up in the supplement. No weighted certificates are needed for these ranges.

First $H\ge j\log(2n)>8$ follows here from (1) and the same peak estimate as above. The number of distinct prime divisors is at least $n(1-\log n/H)\ge n(1-1/\ell)$. There are fewer primes up to $2n$ than this. To verify the last assertion, the positive numbers coprime to 210 in one period are
$$
 1,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97,
 101,103,107,109,113,121,127,131,137,139,143,149,151,157,163,167,
 169,173,179,181,187,191,193,197,199,209 .
$$
For the $h$-th entry $d_h$, $4h\le d_h+3$ by this list. Thus $4C(r)\le r+2$ for the number below $r$ coprime to 210, extending periodically since $4\cdot48<210$. Hence $\pi(x)\le4+C(x+1)<x/3$ at $x=2n\ge68$. For $200\le x<210$, $\pi(x)\le46$ by removing 1 and the five composites $121,143,169,187,209$ from the list and adding $2,3,5,7$. For larger $x$, $\pi(x)\le46+C(x+1-210)<x/4$. A prime $>2n$ therefore occurs with multiplicity at least $\ell$ in a single term.

Take $T=4s$, $w_p=\sqrt{m_p^2-1}\log p/(2s)$. Define $B_0=n(H-\log n)-\vartheta(n)$, $A_i=\sum_{i(p)=i,\ {\rm active}}m_p\log p$, $B=\sum_i A_i$. Only $p\le n$ can have $m_p=1$, so $B\ge B_0>0.3 nH$. Each $A_i\le H$. Therefore $W_i\le H/(2s)$, $W\ge0.433B/s$, and
$W-2\max W_i\ge(0.433\cdot0.3s-1/s)H>2>R$
even using $s\ge5,\ H\ge8$. Equation (S) gives $G<R(H-0.47)$ by the first metric and the constants checked above.

For $\sigma=\log s$ the local estimate gives the earlier $f(m)\log p/s$. This time take $c=0.44$ or $0.366$ for $j=3,2$ respectively. The latter is valid since $\sqrt3>1.732$. The same one-unit deduction at $p\le n$ gives $\sum f(m_p)\log p\ge cB_0$. For $u_i=(i/n)(1-i/n)$, $V_i=n(1-2u_i)$ gives $\log s-\sigma_i\ge u_i$. This is a genuine positional saving. From $u_i\le1/4$ and $\sum u_i=(n^2-1)/(6n)$,
$$
 sG\ \ge\ cB_0+0.433\sum u_iA_i
 \ \ge\ (c+0.433/4) B_0-0.433nH(1/12+1/(4n)+1/(6n^2)).
$$
The nonnegativity of the deficits $H-A_i$ is essential.

For $j=3,2$ respectively set $(\alpha,U)=(0.548,0.508),(0.474,0.436)$. The last penalty coefficient is at most $\alpha-U$ at the two starts and decreases thereafter, and $c+0.433/4\ge\alpha$. Thus $G\ge UsH-\alpha(n\log n+\vartheta(n))/s$. Since $Us>2>R$, insertion of $H\ge j\log(2n)$ and $\vartheta(n)\le\lambda n$ would give
$$
 F=V(s)\log(2n)+\alpha s(\log2-\lambda)+0.47R<0,\qquad
 V(s)=(jU-\alpha)s-2j+j/(2s).
$$
The short prime list in this report gives $\lambda=0.82$ on 34–39 and $0.95$ on 100–124 by checking the starts and the jumps. Else use $1.4$. At $r\le s$ set $D_0=jU-\alpha-j/(2r^2)$. I get the following lower bounds by rational substitution. The penultimate column bounds $V(r)z+\alpha r(0.69-\lambda)+0.47(2-1/(2r))$ from below.

| $j$ | $n$ | $r$ | $z$ | lower bound | $4D_0+\alpha(0.69-\lambda)>$ |
|---|---|---|---|---|---|
|3|34–39|5.83|5|0.21|3.6|
|3|$\ge40$|6.32|4|0.06|3.3|
|2|100–124|10|5|0.08|1.4|
|2|$\ge125$|11.18|5.45|0.09|1.2|

Only row one has $V(r)<0$, so there we require $\log(2n)\le5$, true since $2n\le128$. Else $\log(2n)\ge z$ follows from $2n\ge64,162,243$ respectively. Each $D_0>0$, and convexity gives $V(s)\ge V(r)+D_0(s-r)$. Using $\log(2n)>4$ on the increment and monotonicity of $R$, both columns together force $F>0$. This checks coverage through infinity, including the transitions, by the inequalities in the supplement §2.

### Weighted suffix comparison

I checked the weighted inequalities of the supplement §3 up to the certificate hypotheses. This variant is not necessary to replace An's long-range estimates. For an original last index $L$ and a suffix with last index $n\le L\le N$, let $a$ now denote its first term and $x=a/M$. A prime $p>N$ dividing the suffix still occurs at only one index of the original list. Its peak is at least $j$ under the stated original power assumption. The suffix itself need not have power product.

For $n\ge34,\ j=2$ or $n\ge9,\ j=3$, take the second metric, $T=3s$,
$c_i=e^{-\sigma_i/2}\sqrt{3s}/3,\quad w_p=c_t\sqrt{m^2-1}\log p/s$
at a peak $t$. Then $9c_i^4V_i=n$. Since $n/4\le V_i\le5n/4$, $1/2\le c_i\le1$ and $\sigma_i>0$. The preceding integral argument gives
$$
 s(\psi_p-w_p\sigma_t)\ge2sw_p-\tfrac23m\log p .
$$
Suppose $z_i=W_i/1000\ge0$ are certificate prices, now distinct from the earlier line weights. Require $z_i+2/3\le\sqrt3 c_i$ or $(2\sqrt8/3)c_i$ for $j=2,3$ respectively. Fourth powers are reversible here. Substituting $4nV_i=n^2+4(2i-n)^2$ yields exactly the factors $1,1$ or $27^2,32^2$ of the integer test. For $m\ge j$, monotonicity of $\sqrt{m^2-1}/m$ prices $r=m$ units at $z_t$. At $j=3,m=2$ the one retained unit is justified by $(2\sqrt3-2\sqrt8/3)c_t\ge2/3$ using $c_t\ge1/2$. In either case
$$
 z_t r\log p\le 2sw_p-\tfrac23 m\log p .
$$
Also $z_t\le2$, so the right-side deduction covers $z_t r\log p/3$ and $2sw_p\ge(4/3)z_t r\log p$ when needed.

For each $p\le N$ a valid $D_p$ must bound $W_t+\sum_{i\ne t} W_i v_p(|i-t|)$ for *every* possible peak. Since $p\nmid d$ at an occupied prime and the peak has at least each other valuation, the nonpeak losses are bounded by these gap valuations, even under ties. The single $W_t$ covers $m=1$ or the exceptional unit above. Thus the sum priced at active peaks is at least
$$
 \sum_{i=1}^n z_i(H-(1-x)\log(n/i))
       -\sum_{p\le N}D_p\log p/1000
$$
by concavity of $\log(x+(1-x)i/n)$ in $x$ and omission of the nonnegative first contribution. Suppose this expression is certified to be at least $(2s-2/3)(H-A+x)$ for every $H\ge H_0\ge8,\ 0\le x\le1$, with $A=0.90,0.77$ for $j=2,3$. It is enough to compare the coefficient of $H$ and both endpoint values at $H_0$ because the two expressions are affine in $H,x$.

Each line weighs at most $H/s$. The total is at least $\kappa(1-1/(3s))(H-A+x)$ with $\kappa=1,4/3$ respectively. Subtracting $R+2H/s$ leaves a quantity increasing in $x,H,s$ on these ranges. At $H=8,x=0$ its values are greater than 1.5 and 1.4 respectively at $s=5,3$. Hence the strict test holds. For the global cost, $E\le5(M+a)^2/(4n)$ since $a+2b_0d=(M+a)/2,\ b_0d=(M-a)/4$. It follows from (S) that
$$
 G/R\le H+x+\tfrac12\log(5/4)+\log3+\mathcal H(3s)-\Gamma_0 < H-A+x.
$$
In fact $\mathcal H(17)<0.25,\ \mathcal H(9)<0.4$ by direct log bounds, $\tfrac12\log(5/4)<0.125$ and $\log3<1.099$. This contradicts the priced lower bound for $sG$.

The integer rounding scheme in the supplement implies the needed affine comparison *if* its three displayed inequalities on $S,B,Q_0,C,r,u,v$ hold. The bit length of the floor of $(b/a)^{100}$ bounds $100\log_2(b/a)$ above, even at an exact power of two. The ceiling for $C$ increases a nonnegative target, $r\delta\le H_0,\ u\delta\le A,\ v\delta\ge1-A$ in the specified choices, with $\delta=\log2/100$. For squares $\log10500>13.35\log2$ by the same range reduction used above. The supplied `SharpProof.lean`, lines 416ff., states an exclusion for $n\ge34,\ n\le N,\ M\ge10500$ with peak at least 2 beyond $N$ and an explicit certificate hypothesis. The excerpt alone does not provide every definition and proof behind that certificate, nor the whole separate odd case. I did not verify the seventeen numerical certificates or any subsequent searches. The exclusion is conditional on the price and affine hypotheses.

## Checklist for both routes

The following judgments concern the spectral applications at the coverage stated above. They do not extend my reading of the external proofs.

| Item | Primary | Secondary |
|---|---|---|
| Quantifiers, boundary and exceptional sets | Pass. Every prime and both endpoints of each length range are included. Zero flags contribute contacts. Weak stability suffices even for the scalar auxiliary test. | Pass. Every nonzero field vector and every approximate derivation is covered. Null flags still fit and the correction includes all primes. Strict stability is established on the two long ranges and conditionally on the weighted certificate. |
| Circularity and termination | Pass. Peak counts come from divisibility alone. The scalar inequality is a separate instance of Height. The null-profile argument uses an analytic estimate independent of the desired progression conclusion. Eliminations and dyadic mergers decrease a finite count. | Pass. The stronger height lower bound uses prime counting and (1). Stability follows before invocation of (S). The suffix argument does not assume the suffix is a power. |
| Model, conventions and entailment | Pass for the rational specialization. The field extension repeats rational data with normalized local weights. No classification of axiom systems is attempted. | Pass subject to the named external interface. The slot map is allowed to repeat a row. A deduction in one direction from Height to (S) is supplied. The two general theorem statements are not identified by resemblance. |
| Finite verification, averaging and correlations | Pass. The short prime lists cover only bounded intervals. The rest follows from binomial estimates and monotonicity. The proof's log-circle argument uses pairwise equidistribution with an explicit exceptional-set bound. | Pass. The finite residue list proves periodic bounds, and convexity addresses the full unbounded ranges. All embedding averages here are constant. No statistical evidence or presumed independence of proofs is counted. |
| Uniformity, sums and limits | Pass in the application. Prime support is finite and the two breakpoints lie strictly in the band. In the checked transfer the cutoff is taken for a fixed field and finite presentation. The uniform calibration assertion remains external. | Pass. The moving scalar support is summed before taking limits. The remaining support is fixed. The integral lower estimate handles breakpoints outside the band. |
| Extremal claims in their own units | Pass. Maximal valuations exist in a nonempty finite list. Each assigned mass bound is in log units and follows from actual divisibility. No optimal metric or equality of the scalar bound is asserted. | Pass. Maximal valuations and per-line weights are actual finite extrema. The suffix bound requires an upper price over all peaks. The proof of the implication needs no claim that particular certificate prices are optimal. |
| Consequences, inventory hypotheses and composition | Pass as a deduction from Height and (1). All spectral terms and signs are accounted for. This yields the two range exclusions. Shorter lengths remain outside the review. | Pass as a deduction from the external theorem with the stated conventions and (1). The long exclusions use new savings and all active primes. The weighted implication requires its certificate and does not prove existence of certificates. |
| Computation, brackets and meaningful failure cases | No computational claim needed. The comparisons use explicit rational enclosures with analytic tail bounds and finite lists. The endpoint test would fail for a nonpositive lower margin. No iterative cap, periodic numerical cutoff, test harness or exit code is used. | Same. The sign of $V(r)$ changes the direction of rounding. A nonpositive margin or slope would invalidate the corresponding bound. The search harness and its failure exits are outside scope. |
| Reproduction and caches | No rerun claim in the assigned proposition. I replaced the short computations by the displayed mathematics. No cached success or executable result enters the verdict. | No rerun claim accepted. No Lean execution or external data were used. I make no finding about any reported build or certificate run. |
| Source and verdict fidelity | Pass for the checked text. Reliance is on Height 2.1 at its own strength, with explicit proof limits. No verifier ruling or standing text is in the subject. | Pass at the supplied interface. A visible declaration is distinguished from verification of its dependencies. No verifier quotation was supplied to check. |

## Verdict and limitations

* **Primary — refutation-failed** for the spectral deduction from Height Theorem 2.1 and the indicated inputs of An §1. Height is a source-owned written result with a matching statement, substantial proof and a rational specialization that survives the attacks above. I found no actual dispute or counterexample in the inspected material. I have not independently proved the full literature theorem from the foundations.
* **Secondary — refutation-failed** for the deduction assuming `OAI.NumberTheory.Beal.Spectral.inequality` with the place conventions above, and separately for the weighted implication given its certificate hypotheses. The conclusion over the two long ranges survives by a replacement argument. Establishing the general Lean premise from its transitive proof sources remains an explicit gap in independent verification. No defect in the statement follows from that gap.

There are no native premises to order or accept. The two routes are not evidence of independent theorem provenance. The primary literature premise also suffices for the secondary rational bound as shown above. If neither external premise is admitted, the elementary checks alone do not establish either full spectral comparison. This review gives no verdict on the unrelated classical reductions, later finite verifications or the unrestricted all-length claim as a whole. A separate grader would have to assess the review itself.

Reviewed 2026-12-22 05:39 UTC by Codex (GPT-6). Source editions in the extraction are `dawncx0825/JSP-000546` at `f099e49f` for the paper, `42df82f6` for the supplement and `dd98d132` for the nine JSP546 files, and `openai/math` at `d8a83e95` for the written and Lean spectral sources.
