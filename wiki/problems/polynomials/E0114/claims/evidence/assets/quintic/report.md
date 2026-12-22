# Quintic line deficit, Lemma 13.2

## Subject and independence

**Focused verdict — refutation-failed.** Both closed parameter domains give the required strict area bounds. I recovered all five rows of Table 9 and verified the transfer from these areas to (13.3) assuming the line integral formula (3.2). No claim tier or whole-paper verdict follows.

I reviewed this in an isolated fresh context as a mathematical reviewer (GPT-6). I did not develop the argument or build on it in prior work. The input was the frozen extraction of 2026-12-22 04:37:39 UTC. I examined the mathematics and ran the independent checks on 2026-12-22, 05:18–05:25 UTC. I left the supplied files unchanged. No other research context, reviewer findings, excluded communication, repository search or network material entered the review.

The local subjects are the Statement of `wiki/problems/polynomials/E0114/_index.md` and the Claim of `wiki/problems/polynomials/E0114/claims/2026_11_09_zhang.md`, only as they concern this step. The source is arXiv:2611.12830v1, Lemma 13.2 on pp. 55–56. I used the assigned text in `subject.md`, the review rules in `verification.md` and the supplied `zhang.pdf`. My reading covered the paper's statement and line-deficit convention, the interface at Lemma 3.1, Lemma 3.19 and (3.50)–(3.52), §13 including Table 9, §14, the statement and use of Proposition 3.18, the equality interface in §16, and the relevant material of Appendix A including Table 11. The remaining background and other degree proofs were outside this focus.

For Table 11's quintic line entry I inspected the following files under `prior/quintic/` of the supplied [external supplement](https://github.com/zhangteng2000/ehp-lemniscate-verification-20261108/tree/ca8c451bfbc7312b9c57acc5e672c0b69cd601ae/prior/quintic). The extraction adds `.txt` to each filename.

- `replay_general_quintic.py`, `quintic_universal_certificate.py`, `audit_quintic_phase_tree.py`, `QuinticPhaseGrid.cs`, `QuinticPhaseAudit.cs`, `audit_phase_roundoff.py`, `audit_quintic_identities.py` and `audit_quintic_rational.py`, for their roles in the phase estimate.
- `quintic_sine_dyadic.txt`, `quintic_sine_independent.txt` and `quintic_universal_phase_certificate/`, specifically the two tables, all counts, audits, child and leaf inputs for A0, A1, B0, B1 and B2, and the independent phase audit summary. I compared the two sine tables and all 18 parameter and count files entry by entry against my own computations. I did not execute supplied code.

The independent proof and code belong together under `wiki/problems/polynomials/E0114/claims/evidence/verify/114q/`. The reproduction section gives the exact commands for `check.py` and `area.cpp`.

## Restatement and premises

For every centered monic \(F(z)=z^5+Az^3+Bz^2+Cz+D_0\) over \(\mathbb C\), put \(f=3|A|/10,\ g=|B|/10\). Assume \(f+g>0\). For **every** affine target line \(L=w_0+e^{i\psi}\mathbb R\), the limit
\[
 \Delta(F,L)=\lim_{R\to\infty}\left[10R-
 \ell\big(F^{-1}(w_0+e^{i\psi}[-R^5,R^5])\big)\right]
\]
exceeds \(\max\{7\sqrt f/4,\,5g^{1/3}/2\}\). No collinearity assumption on critical values is used.

I take Lemma 3.1 at statement depth. For these monic polynomials and lines, the limit exists and equals the integral of \((5-N)/2\) over \([0,\pi)\times\mathbb R\) in \(d\theta\,dh\), where \(N\) counts distinct real roots of
\(S(t)=\Im(e^{-i\psi}(F(e^{i\theta}(t+ih))-w_0))\).
This leaves the upstream integral geometry, including the Crofton input, as an assumption. I do not claim independent coverage of those sources. No native L-claim, formal verification or batch dependency enters.

## Weakest steps

### 1. Slice, phases and normalization

Write \(X+iY=e^{i(5\theta-\psi)}\), \(R_1+ib=(3A/10)e^{i(3\theta-\psi)}\), \(c=\Im((B/10)e^{i(2\theta-\psi)})\). Direct differentiation gives the coefficients of \(S''/20\) as
\[
 a=Y,\quad p=3hX,\quad d=b-3h^2Y,\quad e=c+hR_1-h^3X.
\]
This eliminates both lower coefficients and the target offset. Put \(P=p^2-3ad,\ M=pd-9ae,\ T=d^2-3pe\). Expansion gives \(4PT-M^2=3\operatorname{disc}(S''/20)\). Using \(X^2+Y^2=1\) gives \(P=9h^2-3Yb\), \(M=3hXb-9Y(c+hR_1)\) and
\(T=b^2-6h^2Yb-9hXc-9h^2XR_1+9h^4\). Hence
\[
 D=(M^2-4PT)/81=(h(YR_1-Xb)+Yc)^2+
 (4/27)Yb^3+4h^3Xc-(4/3)h^2b^2+4h^4(XR_1+Yb)-4h^6.
\]
This checks the conjugation in \(Z=(X+iY)(R_1-ib)\) and the sign of the discriminant. For \(Y\ne0\), \(D>0\) leaves exactly one real root of the cubic and at most three distinct real roots of \(S\) by Rolle twice. Thus the integrand is at least one here and nonnegative elsewhere off finitely many angular fibers. These fibers have area zero.

Replace the old \(\theta\) by \(\theta+\arg A/2\), choosing any missing phases. Then \(X+iY=e^{i(5\theta+\alpha)}\), \(R_1+ib=f e^{i(3\theta+\alpha)}\), \(Z=f e^{2i\theta}\) and \(c=g\sin(2\theta+\alpha+\beta)\), with \(\alpha=5\arg A/2-\psi,\ \beta=\arg B-3\arg A/2\). Shifting \(\theta\) by \(\pi\) negates both complex factors and leaves \(c\) fixed, which preserves \(D\) after reflecting \(h\). Hence any interval of angular length \(\pi\) gives the same area on a symmetric height interval. Shifting \(\alpha\) by \(\pi\) also negates \(c\) and preserves \(D\) without reflection. Shifting \(\beta\) by \(\pi\) negates just \(c\) and requires reflecting \(h\). Negating \((\alpha,\beta,\theta,h)\) preserves \(D\). Reduce both phases modulo \(\pi\), then use this last symmetry if necessary and reduce again. This covers \([0,\pi/2]\times[0,\pi]\) including edges.

Under \((f,g,h)\mapsto(s^2f,s^3g,sh)\), every term scales by \(s^6\) and area by \(s>0\). If the first target dominates, including a tie, \(s=\sqrt f>0\) gives \((1,q)\) with \(q\le343/1000<11/32\). Otherwise \(s=g^{1/3}>0\) gives \((q,1)\) with \(q<100/49<33/16\). The zero endpoints include either vanishing coefficient.

### 2. Uniform interpolation

Let \(F_*,G_*\) bound \(f,g\) above, \(v\le |h|\le r\), and \(W=G_*^2+4F_*^3/27\). Suppressing stars on the bounds, I obtained the following sufficient upper bounds for the pure second derivatives.
\[
\begin{aligned}
 U_\theta&=196W+162fgr+64f^2r^2+196gr^3+16fr^4,\\
 U_\alpha&=16W+8fgr+(16/3)f^2r^2+16gr^3,\\
 U_\beta&=4g^2+2fgr+4gr^3,\\
 U_q&=2\quad(\mathrm A),\qquad U_q=2r^2+8f/9\quad(\mathrm B),\\
 U_h&=\max(0,48fr^2+24gr+2f^2-120v^4).
\end{aligned}
\]
For a product of trigonometric factors use the squared sum of absolute frequencies. The constant-in-height terms have total \(\theta\)-frequency at most 14. The linear, cubic and quartic terms have respective totals 9, 7 and 2. The \(h^2\) coefficient is \(f^2(\sin^2(2\theta)-(4/3)\sin^2(3\theta+\alpha))\), giving \(8+24=32\le64\) in \(\theta\) and \(8/3\le16/3\) in \(\alpha\). The phase sums for the constant terms are at most 4 in \(\alpha\) and 2 in \(\beta\), and for the odd terms at most 2 and 1. Direct differentiation gives the shape and height bounds, retaining the negative sixth-power contribution.

If \(D''\le U\) on a coordinate segment, \(D-Ux^2/2\) is concave. Its chord gives interpolant minus function at most \(Uw^2/8\). Successive one-coordinate interpolation preserves inequalities and constants, so the errors add. A strict lower bound on the 32 vertices above this sum suffices. For a vertex of height \(h\) and shape \(q\), the checker uses \(r=\min(H_0,|h|+w_h)\), \(v=\max(0,|h|-w_h)\) and the lesser of the shape cap and \(q+w_q\). This bounds every incident cell, including cells touching zero. The widths are \(\pi/K,\pi/(2A_n),\pi/B_n,q_{\max}/Q,2H_0/M_n\) in the displayed derivative order, where \(A_n,B_n,Q,M_n\) are subdivision counts. If each of the 32 vertices beats its own allowance, each beats the common cell bound.

### 3. Arithmetic and counting

`check.py` encloses \(\pi\) by Machin's formula, taking 24 terms of each alternating arctangent and bracketing with the next term. It checks \(333/106<\pi<355/113\) and \(\pi^2<79/8<10\). On the first quadrant it bounds each sine by the degree 31 and 33 alternating polynomials, with the positive monomial magnitudes propagated by outward integer rounding at scale \(2^{108}\). The magnitudes decrease since \(x\le\pi/2\). The endpoints are exact. Reflection and sign give all 8192 entries. At scales \(2^{24}\) and \(2^{46}\) each enclosure has width at most one lattice unit. This replaces the source's repeated half-angle construction.

`area.cpp` sweeps all active parameter vertices at successive \(\theta\) slices. It stores height **vertices** as bits. For each box it intersects the two angular slices and all eight parameter corners **before** counting adjacent set bits. The carried top bit connects consecutive words. Starting the carry at zero prevents wraparound, and the final word includes the height endpoint with zero padding. Thus each successful rectangle contributes once. The source instead assembles height intervals within individual parameter vertices before combining the corners.

I evaluated three tests on this traversal.

- **Grid.** The \(2^{-24}\) interval calculation reproduces Table 9. Signed right shift in C++20 floors division by a power of two. Upper products add the grid denominator minus one before shifting. Squares crossing zero have lower bound zero. Horner evaluation uses \(|h|\), negating the upper endpoints of the odd coefficients for negative heights. The interpolation cost rounds up and uses 10 for \(\pi^2\). Signed overflow traps were enabled. For scale \(S=2^{24}\), a signed 64-bit product can accommodate magnitudes below \(32768 S^2\). Even bounding the Horner stages in real units by 18, 32, 59, 94 and 145, the products are far smaller. The large derivative constants multiply single-scale integers. The cost products involve shape and height bounds below 900 and steps below one.
- **Audit.** The binary64 calculation uses the square in (3.50), \(79/8\) and a \(2^{-25}\) guard. I regenerated its counts, including all accepted leaves.
- **Cubic.** An additional check computes \((M^2-4PT)/81\) directly from the differentiated slice, without the sextic expansion or \(Z\). It uses the integer upper cost and a \(2^{-23}\) guard. This checks the signs and coefficients independently while sharing the traversal and interpolation proof.

Here is an independent error bound for the latter two tests. The inputs other than trigonometry are exact dyadics, with the small rational coefficients rounded in the calculations. Use rounding to nearest and allow \(u=2^{-52}\) per operation. All inputs, products and sums are far inside the normal range when nonzero. For instance the input trigonometric denominators divide \(2^{46}\), the shape and height denominators divide \(2^{10}\), and the rounded constants have denominators at most \(2^{55}\). Before final division by 81 the cubic monomials have four sine or cosine factors and at most six powers of shape or height. Even allowing \(2^{60}\) per dyadic factor and a rounded rational constant, the nonzero dyadics in these expressions are coarser than \(2^{-700}\). The cost uses only small rational coefficients and dyadic powers.

Expand the rounding model into monomials with one factor \(1+\delta\) per rounded operation. The absolute sums with signs removed bound cancellation error. Each term contains at most four trigonometric factors of magnitude at most one, each with error at most \(2^{-46}\). The product error from these factors is at most \(4\cdot2^{-46}\). Fewer than 128 rounding factors occur per monomial even duplicating reused results. In the cubic formula each coefficient has at most five along a monomial, each of \(P,M,T\) at most 13, and the final expression at most 31. The factored formula and cost use shorter products and sums. Hence the rounding contribution per unit of absolute sum is at most \((1+u)^{128}-1<2^{-44}\).

For \(|h|\le3/2,\ f\le33/16,\ g\le1\), the absolute sums of the cubic coefficients are at most \(1,4.5,9,8\), giving \(48,113,189\) for \(P,M,T\). Thus the absolute sum after division by 81 is below 610. The factored formula gives less than 140 by direct substitution. For the cost, the derivative envelopes with signs removed are below \(2500,180,24,7,900\). Using the coarsest widths gives a cost envelope below 1 including the guard. The maximum with zero cannot amplify errors. These bounds give combined error below \(610(4\cdot2^{-46}+2^{-44})+2^{-44}<2^{-32}\), adequate even for the stated \(2^{-28}\) error claim.

## Results and strongest attack

Case A uses \(H_0=5/4\), case B \(H_0=3/2\). For each leaf, multiplying its rectangle count by \(2H_0(333/106)/(KM_n)\) gives a strict lower area bound. Clearing denominators gives \(3330N>742KM_n\) and \(1998N>530KM_n\), respectively. All three tests passed on every grid-accepted leaf. The last three columns are the separate minima over those same leaves.

| Case | \(Q,A_n,B_n\) | \(K,M_n\) | Tested | Accepted | Grid | Audit | Cubic |
|---|---|---|---:|---:|---:|---:|---:|
| A0 | 8,16,32 | 256,128 | 4096 | 3766 | 7302 | 7315 | 7302 |
| A1 | 16,32,64 | 512,256 | 2640 | 2640 | 31959 | 31980 | 31959 |
| B0 | 8,16,32 | 256,128 | 4096 | 923 | 8693 | 8701 | 8693 |
| B1 | 16,32,64 | 512,256 | 25384 | 25356 | 34784 | 34801 | 34785 |
| B2 | 32,64,128 | 512,256 | 224 | 224 | 36625 | 36633 | 36625 |

Python checked every expected child of every unresolved parent and separately marked each of \(32\cdot64\cdot128\) finest parameter cells exactly once per case. The closed boxes include shared faces. The least grid area bounds across levels are \(6078915/3473408>7/4\) and \(8684307/3473408>5/2\). Since the bound on \(\pi\) is strict, the actual areas exceed the targets by more than \(451/3473408\) and \(787/3473408\).

I attacked the cutoff by searching for a one-rectangle change that would reverse the decision. On A0 the zero-based indices \((4,0,15)\) give 7302, while \((6,6,12)\) give 7301. On B0, \((0,7,6)\) give 8693 and \((0,0,4)\) give 8692. The respective first boxes pass by 1804 and 1574 in the cleared integer comparisons. The second boxes fail and are subdivided.

For these four boxes I removed the bitsets, floating operations and angular cache entirely. With \(s=2^{46}\), multiply the four cubic coefficients by \(s,256s,256^2s,256^3s\) respectively using the lower sine endpoints. Each expanded discriminant term acquires \(256^6s^4\). The scalar Python calculation compares \(-3\) times that integer discriminant against \(81\cdot256^6s^4\) times the exact rational audit threshold. Plain adjacent Boolean vertices give 7315, 7313, 8707 and 8701 rectangles, matching the audit calculation even on the two grid failures. The larger audit counts use a different allowance. I also tested \(q=0,\alpha=\pi/2,\beta=\theta=0\), where \(D=4(1/3-h^2)^3\) in A and \(D=1-4h^6\) in B. The center passes and both height endpoints fail. With \(q=\theta=\alpha=0,\beta=\pi/2\) in B, \(D=4h^3(1-h^3)\) separates \(h=\pm3/4\). These tests challenge omitted signs and misplaced height endpoints.

## Checklist and application

- **Quantifiers and scope — pass.** Closed charts cover both zero cases, the tie, arbitrary phases, all lower coefficients and every line. The only discarded fibers are null for the area integral.
- **Circularity — pass.** The integral identity is the stated premise. No deficit bound or termination assumption enters the finite check.
- **Model and convention — pass.** The differentiated slice and the factor \(1/2\) in (3.2) give one unit per counted area. There is no probabilistic or averaged substitute.
- **Finite and statistical overreach — pass.** All unresolved boxes are split and covered. The checks use no inference from samples.
- **Uniformity — pass.** The one-sided interpolation bounds control every point in each closed cell with constants independent of the unbounded original coefficients after normalization.
- **Extremal conclusions — pass for the stated strict thresholds.** The table reports minimum certified counts over leaves, with area compared in the original units. Optimality of the constants is not asserted.
- **Consequences and composition — pass conditionally.** Multiplying the area by \(s\) gives (13.3). For Proposition 13.1, assume Lemma 13.3 and scaling (13.2). If the critical values lie on the target line and have diameter \(d>0\), the critical points have positive diameter \(\rho\). Centering and rescaling by \(\rho\) gives critical-point diameter one and value diameter \(d/\rho^5\). Lemma 13.3 forces \(f+g>0\) there. Applying (13.3) and scaling back gives the strict bound \((17/16)(d/2)^{1/5}\), in particular the \(d=2\) premise in §14. The shape proof, circle transfer and equality classification retain their separate obligations.
- **Computation — pass.** Exact integer enclosures suffice. The guarded checks confirm them. A missing box, duplicated cell, changed minimum, insufficient count, invalid mesh or unresolved last level gives a nonzero exit.
- **Reproduction — pass for the independent runs below.** No cached success is used. The supplement's own execution environment and replay command were not tested.
- **Source and verdict fidelity — pass within focus.** The formulas, table and numeric comparisons agree with the frozen materials. No prior verdict was used or graded.

## Reproduction and limits

Place the two sources beside this report. I ran both commands with Python 3.14.7 and Apple Clang 21.0.0 on arm64. Set `D` to their absolute directory. The first run needs only the two sources, the Python standard library and a C++20 compiler at `/usr/bin/clang++`. The second additionally compares the original inert data when `D` contains the supplied extraction with its extra filename suffixes.

```sh
/usr/bin/nice -n 19 /opt/homebrew/bin/python3 -I -B "$D/check.py"
/usr/bin/nice -n 19 /opt/homebrew/bin/python3 -I -B "$D/check.py" "$D/supplement/prior/quintic"
```

Both runs finished successfully with the table above. The optional comparison found no numeric discrepancies in the two sine tables or any of the 18 parameter and count files. No numerical gap remains in this focused estimate under the stated premises. This review does not certify the rest of Problem 114 or grade a report.
