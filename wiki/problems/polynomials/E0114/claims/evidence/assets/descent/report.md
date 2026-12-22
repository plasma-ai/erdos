# Problem 114 · Focused review of Proposition 12.2

## Subject

**Verdict — refutation-failed**, conditional on Lemma 12.1 as printed and the surrounding reductions specified below. Both degrees pass, including the six numerical lower bounds on page 54. This is a focused mathematical assessment with no tier or grade. It gives no verdict on the full paper.

- The reviewer was an independent mathematical reviewer (GPT-6), in a fresh isolated context with no role in authorship or development of the subject.
- The supplied extracts of `wiki/problems/polynomials/E0114/_index.md` (Statement) and `wiki/problems/polynomials/E0114/claims/2026_11_09_zhang.md` (Claim) were frozen 2026-12-22 04:37:39 UTC. The examination took place on 2026-12-22, 05:18–05:28 UTC. The mathematical subject is arXiv:2611.12830v1, §12.2, pp. 53–54, using §12.1, Table 7 and (12.1), with the application to Proposition 3.18. The line deficit is (3.1) in the units of (3.2).
- Independent derivation and evidence are here and in `check.py` beside this report. The proposed evidence directory is `wiki/problems/polynomials/E0114/claims/evidence/verify/114p/`. All mathematical inputs for recomputation are embedded. From that directory, run

```sh
nice -n 19 python3 -I -B -S "$PWD/check.py"
```

The check uses only Python's standard library, version 3.10 or later. I used Python 3.13.12, assertions enabled. A fresh process regenerates the envelopes, transfer bounds, scale exclusions, variance witnesses and all strip sums. Read the four `certified` lines and the two `paired sums` lines. A failed assertion or missing contour cell stops the run with a nonzero exit. The code rejects disabled assertions.

## Independence and reading set

I read the frozen assignment, the review contract and the assigned proof in the supplied `zhang.pdf`. I used (3.1)–(3.2), the statement of Proposition 3.18, the definition and estimate of \(c_*\) in §4, the root bounds from §§7–8, the coefficient and variance material in §9, §§10.1–10.2, §11 through the degree-eight test and symmetry argument, §12, the application on pp. 54 and 60, and Appendix A.1 and the relevant part of A.2 including Table 11. The rest of the paper, degree-three manuscript and other supplied external texts are outside the focused assessment. None supplies an additional premise I used directly.

I read inert material in the [supplement's verification directory](https://github.com/zhangteng2000/ehp-lemniscate-verification-20261108/tree/ca8c451bfbc7312b9c57acc5e672c0b69cd601ae/verification) in the supplied copy (with file names suffixed `.txt`). The relevant programs were `verify_small_scalar_primary.py`, `verify_cubic_shape_implication.py`, `verify_signed_source_moment.py`, `seeded_coefficient_descent.py`, `audit_small_scalar_profiles.py`, `audit_seeded_descent.py`, `audit_source_strips.py` and relevant functions of `verify_conditional_line.py`, `verify_peeled_line.py` and `audit_peeled_line.py`. I inspected the degree-six and degree-seven parts of `conditional_contours.json`, the A/B goals and fallback maps under `cubic_terminal_{6,7}/`, profile entries of `proved_cubic_sufficient_profile_{6,7}.json` and the `signed_moment_6_B_*` and `paired_moment_7_{A,B}_*` JSON records the fallback maps reference for the listed exceptions. Table 11 also points to `verify_terminal_cubic_tree.py` for Lemma 12.1. That antecedent is assumed.

I left the supplied material unchanged. I had no exposure to author deliberations, other assessments or external searches. I ran no supplied programs. The numerical argument below uses the table, meshes and trial contours, with newly computed witnesses throughout. It does not rely on recorded areas, coefficients, success fields, trees or sine data. I make no claim to reproduce the original software environment or every stored byte.

## Restatement and interface

For **each** \(n\in\{6,7\}\), every centered monic \(F=z^n+\sum_{j=0}^{n-2}c_jz^j\) and every affine line \(L=w_0+e^{i\psi}\mathbb R\) containing all its finite critical values, if their diameter is 2 then

\[
\Delta(F,L)=\lim_{R\to\infty}\left[2nR-\ell\big(F^{-1}(w_0+e^{i\psi}[-R^n,R^n])\big)\right]>L_n,
\qquad L_6=73/100,\quad L_7=367/500 .
\]

The conditional proof uses exactly \(\Delta\ge s q_i\) for the closed bins in Table 7. It assumes neither a strict cubic inequality nor a larger coefficient at any endpoint. The conclusion supplies the line hypothesis of Proposition 3.18 verbatim for these two degrees. That proposition concerns maximizers with critical values on the unit circle. The extra conclusion about arbitrary equality cases needs separate work.

## Weakest steps and independent checks

### 1. Transfer and exclusion of boxes

Replace \(F(z)\) by \(e^{-i\psi}(F(e^{i\psi/n}z)-w_0)\). This preserves centering, monicity, diameter and every truncated length. Assume \(\Delta\le L_n\) on the real target line. Write \(f=3|c_{n-2}|/\binom n2,\ g=|c_{n-3}|/\binom n3\). In chart A these are \(s^2,ys^3\) with \(0\le y\le5/16\). In B they are \(ys^2,s^3\) with \(0\le y\le9/4\). If \(g/f^{3/2}>5/16\), then \(f/g^{2/3}<(16/5)^{2/3}<9/4\). The two axes use \(y=0\) and the origin can use A with \(s=0\).

For each chart, divide the stated \(y\)-range into 32 equal closed bins starting at index zero. In bin \(i\), \(S_i=L_n/q_i\) bounds \(s\). Lower and upper endpoints of both variables give lower and upper bounds on both moduli because the monomials are nondecreasing. `PROFILES` transcribes all 128 integers \(100q_i\).

For each \(m=2,\ldots,n-2\) put \(k=n-m,\ G=m!F^{(k)}/n!,\ D_G=U(G)/(2c_*)\) and \(R=\max_{G(\xi)=0}|\xi|\). The coefficient of \(z^{m-j}\) in \(G\) equals \(c_{n-j}/r_j\), with \(r_j=\binom nj/\binom mj\). This follows by differentiating the monomial, so the ratio must multiply the outgoing bound and divide the incoming one.

For \(R>0\), \(R/D_G\in[0,1]\). Use \([1,1]\) when \(m=2\), and every closed interval \([a,b]=[i/128,(i+1)/128]\) otherwise. I recomputed the \(e_j\) of (10.4) in `envelopes`. For \(m=2\) use \(1,0,1\). In higher degrees take the maximum for each previous-degree coefficient across its whole partition. With \(u=m-1,\ \nu=1000/433\), minimize \((u-mat/(1+t))/(u-t)\) over the admissible (9.2) choices for \(A'\). Use the minimum of

1. the translation sum (9.3), with the absolute value around the binomial difference,
2. the moment convolution in (9.4),
3. \(\binom mj\min(b,\nu/m)^j\),
4. \(\binom uj v^j+b\binom u{j-1}v^{j-1}\) for \(v=\min(b,(\nu-a)/u,(\nu A'+b)/u)\).

For the second entry the checker maximizes over all chords spanning each integer index of the prefix caps, then checks nonnegative decreasing slopes. The resulting majorant dominates each cap by construction. If \(p_i\) are slope power sums, the exponential coefficients through the largest needed degree are
\(1,0,p_2/2,p_3/3,p_4/4+p_2^2/8,p_5/5+p_2p_3/6\).
This uses direct expansion in place of a recurrence and avoids relying on any particular convex hull implementation.

In `radius_rows` the 642 radius rows across both degrees use the contour choices embedded in `CONTOUR` as pairs of \(100T\) and repetition count. These are trial values. Each must satisfy \(T>1\) and the computed \(\rho<1\). Set \(\eta=T^{-2}\), \(\sigma=\min(1,\nu/(ma))\) or 1 at \(a=0\). The checker uses

\[
\begin{aligned}
z&=\max\{(1-\eta^2)^{m/2},1-\textstyle\sum e_j(\eta/a)^j\},\\
w&=\min\{(1+\sigma)^{m/2},1+\textstyle\sum e_j/a^j\},\\
\alpha&=\min\{(1-\eta^2)^{-1},1+\sigma\eta^2/(1-\eta),
1+\textstyle\sum j e_j(\eta/a)^j/(mz)\},\\
\rho&=(2\alpha)^k w/(T^{2n}z),\\
E&=2mT\big[\beta-1+\sqrt{\alpha/2}(1-v\cot v)\rho/(2n-1)\big],
\quad v=\pi/(2k),\quad\beta=v/\sin v .
\end{aligned}
\]

Sums run from 2 through \(m\). Drop entries with \(a\) in the denominator when \(a=0\). Use lower \(z>0\), upper \(w,\alpha,\rho,E\), and lower \(\beta\) for the gain \(K=2(913/1000)\beta-bE\). The code checks \(c_*>913/1000\) from (A.1) at \(3/2\) with the first eight positive terms and checks \(3>(433/250)^2\).

If \(K>0\), \(L_n/K\) bounds \(D_G\). A second way to obtain \(D_G\le A\) is to prove, for \(a>0\),

\[
\sum_{j=2}^m\min\{e_j/a^j,M_{n-j}/(r_j(aA)^j)\}<1 .
\]

Indeed, if \(D_G\ge A\), evaluating \(G\) at a largest root and dividing by its leading term forces the sum to be at least one. An unknown incoming cap contributes only the first option. `energy_cap` clears denominators using \(A=h/P\), \(P=10^{14}\). For the \(j\)-th term multiplied by \(P h^j\) it uses
\(\min(\lceil P e_j/a^j\rceil h^j,\lceil P M_{n-j}/(a^j r_j)\rceil P^j)\).
A bisection endpoint is accepted only if certified. In particular, the trial 32 where no geometric cap exists must pass this strict test.

For each surviving interval use \(r_j e_j A^j\) rounded up, and discard the interval only if some bound is strictly below its known lower endpoint. For each component take the maximum on the surviving intervals and intersect with the incoming cap. The case \(R=0\) gives all zero components for this derivative. It cannot be lost when allowed, and an empty positive-radius cover excludes the box only with an incompatible positive lower bound. Two passes use increasing \(m\), then round caps upward to multiples of \(10^{-4}\).

The 109 unsigned bins use all \(0\le s/S_i\le1\). The other 19 bins use four intervals with endpoints \(0,.80,.90,.95,1\) and split \([0,M_2]\) into halves, except 7B 26 and 27. Those two use \(0,.80,.88,.92,.95,.97,.99,1\), quarters for \(|c_2|\), both monomial lower bounds in the first two passes and one further pass after imposing both endpoints of the quarter. In these two bins the first pass retained these numbers of intervals for \(m=2,3,4,5\). A dash means the scale was already excluded.

| Scale in percent | 7B 26 | 7B 27 |
|---|---|---|
| 0–80 | 1,128,128,128 | 1,128,128,128 |
| 80–88 | 1,54,36,48 | 1,53,36,48 |
| 88–92 | 1,47,27,43 | 1,46,24,43 |
| 92–95 | 1,44,0,– | 1,42,0,– |
| 95–97 | 1,41,0,– | 1,40,0,– |
| 97–99 | 1,40,0,– | 1,38,0,– |
| 99–100 | 1,38,0,– | 1,36,0,– |

Every quarter in the first three scales survived. All 17 ordinary fallback bins retained eight boxes each. This leaves \(109+17\cdot8+2\cdot12=269\) boxes.

### 2. A lower bound for the linear term and the tests on each strip

On the real target line the centered critical-value sum \(V(F)=\sum (v_i-\bar v)^2\), with derivative multiplicities, is at least 2. Indeed the two extreme values alone contribute at least half their squared separation. By Lemma 9.3, the maximum of its modulus for coefficient bounds \(M_j\) is obtained at \(z^n-\sum_{j=1}^{n-2} M_jz^j\), ignoring the constant. To test \(M_1=u\), put \(m=n-1\) and \(d_i=(n-i)M_{n-i}/n\) for \(1\le i\le m\). The critical points are roots of \(z^m-\sum d_i z^{m-i}\). Logarithmic differentiation gives their power sums

\[
p_r=\mathbf{1}_{r\le m} r d_r+\sum_{i=1}^{\min(m,r-1)}d_i p_{r-i}.
\]

At a critical point, subtracting \(zF'/n\) gives \(-F=\sum_{j=1}^{m-1} b_jz^j\), \(b_j=(n-j)M_j/n\). Thus the test in `variance` is exactly

\[
\sum_{i,j}b_i b_j p_{i+j}-\frac1m\left(\sum_i b_i p_i\right)^2 < 2 .
\]

All powers are computed as integers scaled by powers of \(nP\). A successful positive \(u\) gives \(|c_1|>u\). I used multiples of \(1/512\) in the unsigned bins and \(1/1024\) in the others. As a check on the normalization and repeated roots, \(z^6-bz^3\) gives \(0,0,-b^2/4,-b^2/4,-b^2/4\), so the values must be \(6/5\) at \(b=2\) and \(96/5\) at \(b=4\). The checker verifies both.

For \(d=1,2\), now let \(m=n-d,\ C=\binom nd,\ B=\binom{n-2}d/C\). The real slice differentiated \(d\) times and divided by \(d!C\) has terms
\[
\frac{\binom jd}{C}\Im\!\left(c_j e^{ij\theta}(t+ih)^{j-d}\right),\quad j=d,\ldots,n .
\]
Its first three leading coefficients are \(a=\sin(n\theta),\,mh\cos(n\theta),\,-\binom m2 h^2a+B|c_{n-2}|\sin((n-2)\theta+\phi)\), with \(\phi=\arg c_{n-2}\). Suppose \(|a|=x>0\) and all roots \(r_i\) are real. Subtracting twice the pairwise sum from the squared sum gives
\[
x^2\sum r_i^2=mh^2(m-x^2)-2Ba|c_{n-2}|\sin((n-2)\theta+\phi).
\]
For the centered sum, subtract \(mh^2\cos^2(n\theta)\), leaving \(m(m-1)h^2\) in the first term.

Take \(H\ge|h|\), \(Y\le|\sin(d\theta+\gamma)|\) nonnegative and \(v\le|c_d|\), with \(\gamma=\arg c_d\). Put \(V_H=\sum_{j=1}^m\binom{j+d}d M_{j+d}H^j/C\), \(W=V'_H,\ Z=V''_H,\ D=vY/C-V_H\). These give \(|Q_0|\ge D,\ |Q_1|\le W,\ 2|Q_2|\le Z\). If \(D>0\), then all roots are nonzero and
\[
\sum r_i^{-2}=(Q_1/Q_0)^2-2Q_2/Q_0\le(W^2+DZ)/D^2.
\]
At \(0<X\le x\), use \(T(X)=mH^2(m-X^2)+2BM_{n-2}X\). The two ratios \(T(x)/x^2\) and \(T(x)/x^{2-2/m}\) decrease weakly since \(T(x)/x\) is nonnegative and nonincreasing. Applying the arithmetic-geometric mean to reciprocal squares and to squares, then Cauchy–Schwarz to both, forces all three inequalities
\[
m^m X^2 D^{2m-2}\le(W^2+DZ)^m,\quad
m^m X^{2m-2}D^2\le T(X)^m,\quad
m^2 X^2 D^2\le T(X)(W^2+DZ).
\]
For the first inequality the crucial substitution is
\[
m x^{2/m}\le\frac{W^2}{|Q_0|^{2-2/m}}+\frac{Z}{|Q_0|^{1-2/m}}
\le\frac{W^2}{D^{2-2/m}}+\frac{Z}{D^{1-2/m}} .
\]
This avoids replacing \(|Q_0|\) by a lower bound inside an increasing upper bound. For the mixed test \(W^2/D^2+Z/D\) is also decreasing in positive \(D\). In `unsigned`, a positive \(D\) and any strict reversal suffice.

### 3. Signs, measure and integration

The sign matters when the second term reduces the moment. Given \(b_0\le|c_{n-2}|\le b_1,\ X\le x\le X_1\), take \(j_0\) below \(\operatorname{sgn}(a)\sin((n-2)\theta+\phi)\) on the **whole** cell. An upper bound for the signed term is \(A=-2B j_0 b_0 X\) when \(j_0\ge0\) and \(A=-2B j_0 b_1 X_1\) otherwise. The latter bound still works if the sine changes sign. For this case use
\[
T=mH^2(m-X^2)+A,\qquad T_c=m(m-1)H^2+A .
\]
If \(T_c<0\) the centered sum already contradicts reality. Otherwise \(T\ge T_c\ge0\), and the forward product test works with this \(T\). In degree seven one also uses \(D_{\rm even}\) obtained by deleting odd powers in \(V_H\). The average of \(Q_0(h),Q_0(-h)\) has those terms canceled, so at least one sign attains the required absolute lower bound. Both moment estimates hold for either sign.

Write \(H_2\) for a height certified on both signs and \(H_1\) for one certified on at least one sign. The height measure is bounded below by \(H_1+H_2\) for \(H_1\ge H_2\). For each positive height sum the two indicator functions, counting two up to \(H_2\) and at least one from there up to \(H_1\). No choice of a fixed sign across heights is needed. These tests define measurable sets. In degree six the same height is used twice. Each nonreal pair reduces the number of distinct real roots by at least two, and Rolle's theorem propagates the loss back through differentiation. Thus (3.2) contributes at least one per unit area. Where \(a=0\) I take no credit, and in fact I skip whole angular cells on which \(X=0\).

The integrals of the bounds have period \(\pi\) in \(\theta\). In the unsigned case shifting \(\theta\) by \(\pi/n\) and \(\gamma\) by \(-\pi/n\), followed as needed by simultaneous reflection, reduces \(\gamma\) to \([0,\pi/(2n)]\) for \(d=1\). In the signed case the simultaneous shifts \((\pi/n,2\pi/n,-d\pi/n)\) in \((\theta,\phi,\gamma)\) negate both sine factors of the signed product and preserve the absolute sine in \(Y\). Reflection negates both again. Consequently \(\phi\) can be placed in \([0,\pi/n]\) and \(\gamma\) reduced modulo \(\pi\). The independent phase grid covers this entire product. Zero coefficients admit arbitrary phases with lower modulus zero.

| Bins | Angular cells | \(\phi\) cells | \(\gamma\) cells | Height denominator \(N\) | Largest tested \(k\) |
|---|---:|---:|---:|---:|---:|
| Unsigned | 432 | unused | 8 | 512 | 512 |
| Ordinary signed or paired | 420 | 8 | 96 | 400 | 200 |
| 7B 28 | 840 | 12 | 144 | 600 | 300 |
| 7B 26–27 | 980 | 12 | 196 | 700 | 350 |

Every certified \(k/N\) covers the strip below it. The checker uses \(\pi_- = 3141592653589793238/10^{18}<\pi<\pi_-+10^{-18}\), verified by alternating arctangents in Machin's formula. Closed sine bounds use endpoint reduction into a quarter period with the intervening multiples of \(\pi/2\) included. At the lower argument the degree-19 and degree-21 alternating polynomials bracket sine, with the angular width added on the upper side. Lower quantities round down, upper ones up, and \(T,T_c,A\) use scale \(P^2\).

In `signed` I sort the actual enclosed \(Y\)'s for each angular cell and sweep heights in order. A previous successful height stays valid for larger \(Y\), since either \(T_c<0\) or the forward product improves as \(D\) increases. For \(m=6\) I compare \(216X^5D>T^3\) directly with \(D>0\) and \(T\ge0\). This avoids inverse root thresholds and their integer boundary conventions. The inverse permutation restores the original phase index **before** summing over angles. The minimum is taken only after each fixed phase cell has its sum. For \(t\) angular intervals and total integer count \(b\), the area is at least \(\pi b/(tN)\).

## Strongest attack and quantitative results

The smallest excess over a quoted fallback bound occurs in 7B 26. Counting both signs whenever just one is justified would inflate the estimate. I challenged both this issue and the exclusion of the immediately adjacent scale interval. All radius rows for the quartic \(G=4!F^{(3)}/7!\) at scales at or above \(92\%\) fail the monomial lower bounds as shown above. The last surviving scales of rows 26 and 27 both use \(S_i=367/1310\), \(s/S_i\in[22/25,23/25]\). Their minimizing quarters are \([3M_2/4,M_2]\) with \(M_2=3939/10000\) before the third pass. That pass retained \(1,47,27,9\) radius rows for 26 and \(1,46,24,9\) for 27. Both gave
\[
P(M_2,M_3,M_4,M_5)=(39382557357011,25464324707796,59930000000000,84663232917402).
\]
The signed product uses the safe earlier upper \(b_1=8467/10000\). The lower \(b_0=7(9i/128)(22 S_i/25)^2\) differs by bin. With \(u=177/512\), the variance bound lies in \([1.9988782,1.9988783)\). The next \(1/1024\) step fails the variance test.

The minimizing phase cells have \(\phi/\pi\in[4/84,5/84]\), \(\gamma/\pi\in[75/196,76/196]\). I repeated all 980 angular intervals there in `tight_phase`, rebuilding trigonometric bounds by distance to a cosine maximum with a degree-28 upper Taylor polynomial. This second check uses unscaled rationals, the original sixth power comparison and separate binary height searches. It gives exactly the same counts as the sweep.

| 7B bin | Sum for both-sign height | Sum for at-least-one height | Combined | Area strictly above |
|---|---:|---:|---:|---:|
| 26 | 73875 | 89528 | 163403 | 0.74831729 |
| 27 | 74138 | 89889 | 164027 | 0.75117495 |

For example \(163403\pi_-/686000>7483/10000\). Counting only the both-sign height twice would give \(147750\pi/686000<367/500\) for this cell. Thus the additional range is material. The independent count supports it with exactly the single copy allowed there.

Here are all fallback minima, in units of \(\pi/(tN)\), after minimizing over the retained boxes and all phases. Each entry corresponds in order to the bins in the first column.

| Bins | \(tN\) | Minimum counts |
|---|---:|---|
| 6B 24–29 | 168000 | 45842, 45078, 43446, 42654, 40952, 40104 |
| 7A 29–31 | 168000 | 48536, 48343, 48116 |
| 7B 22–25 | 168000 | 43541, 42371, 40633, 41243 |
| 7B 26–27 | 686000 | 163403, 164027 |
| 7B 28 | 504000 | 120859 |
| 7B 29–31 | 168000 | 42342, 42482, 42625 |

The following minima include **all** bins. The phase index here is the zero-based unsigned \(\gamma\)-index. The table gives lower bounds in the deficit units of (3.2). The last two columns use strict lower thresholds.

| Chart | Retained boxes | Bin, phase | Count over 221184 | Independent | Printed |
|---|---:|---|---:|---:|---:|
| 6A | 32 | 14, 7 | 51552 | 0.73222016 | 0.7309 |
| 6B | 74 | 7, 7 | 51480 | 0.73119750 | 0.7302 |
| 7A | 53 | 14, 6 | 52008 | 0.73869697 | 0.7377 |
| 7B | 110 | 8, 7 | 51844 | 0.73636759 | 0.7352 |

Every retained box passed at \(d=1\), including every fallback box. The proof thus needs no numerical success at \(d=2\). The tighter recomputed unsigned bounds use different sine enclosures from the primary program. The inequalities certify the paper's stated minima as lower bounds. They are not assertions of sharpness. Each exceeds the assumed upper \(L_n\), giving the contradiction.

## Premises, audit verdicts and limits

No native L-claim, graded dependency, formalization or batch acceptance order enters this conditional implication. The source is the frozen arXiv version above. I checked the statement interfaces of (3.2) for centered monic polynomials, the marked-root and energy bounds used in (9.1)–(9.4) and (10.4), Lemma 9.3 on the coefficient polydisk, Lemma 10.1 with \(2\le k\le n-2\), and Lemma 12.1 on the two closed charts. I take these reductions as premises. I checked the arithmetic of their uses, including (10.5)–(10.6), and rederived the real-root tests. I did not verify the cubic tree, reconstruct the analytic proofs upstream, or verify the circle and equality arguments downstream. There is no further unresolved numerical step in the assigned implication.

- **Quantifiers and scope — pass.** Both degrees, both axes, coincidences, zeros of the leading sine and all shared cell faces are accounted for. No almost-everywhere conclusion is used pointwise on an exceptional set.
- **Circularity and termination — pass.** The assumption \(\Delta\le L_n\) is used for contradiction only. The envelope recursion reduces the degree and the searches use certified values on finite grids.
- **Model and convention changes — pass.** Rotation and target translation preserve the truncated lengths. Coefficient polydisks and independent phases enlarge the possible set. The bounds apply to every original polynomial. No classification claim is involved.
- **Finite or statistical overreach — pass.** The grids bound whole cells, with no sampling, density or convergence inference.
- **Uniformity — pass.** Bounds depend only on the stated degrees, charts, bins and cells. All free phases and heights in the credited strips are covered.
- **Extremal conclusions — pass.** The inequalities are in area units via (3.2), with a strict gap. No optimum or attainment is asserted for the finite lower bounds.
- **Consequences and composition — pass conditionally.** The proved implication matches the hypothesis of Proposition 3.18. Its upstream hypotheses remain explicit.
- **Computation and reproduction — pass for the independent check.** The rerun completed with exit zero. The exact next variance step fails on the tight boxes. A contour with \(T=1\), a missing radius row or a requested 7B 26 threshold of \(0.7484\) would fail its respective check. No cached results provide evidence. Reproduction of the supplied programs themselves was outside the commission.
- **Source and verdict fidelity — pass within scope.** The six stated numerical thresholds, use of signs and conclusion were checked directly against §12.2. No prior verdict or verifier quotation was used. This assessment warrants no whole-claim promotion.
