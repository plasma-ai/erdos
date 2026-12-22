---
name: problems/polynomials/E0114/claims/evidence/verify/terminal/report
title: Problem 114, Lemma 12.1 in degrees six and seven
desc: |
  Focused check of all 128 bounds in Lemma 12.1 under the stated line formula.
created: 2026-12-22T06:04:13Z
updated: 2026-12-22T06:04:13Z
---

# Problem 114, Lemma 12.1 in degrees six and seven

***

## Subject and independence

This is a focused adversarial review by an independent reviewer (GPT-6). The frozen subject of 2026-12-22 04:37:39 UTC is the use of Lemma 12.1 in the claim at `wiki/problems/polynomials/E0114/claims/2026_11_09_zhang.md` for the question at `wiki/problems/polynomials/E0114/_index.md`. Examination and the two full runs were on 2026-12-22 UTC, with the compact-input rerun completed by 05:31 UTC. The exact scope is the 128 bounds in Table 7, the parameter cover in Table 8, and the arithmetic certifying the bounds, including their use to constrain the scale at the start of Proposition 12.2. Other reductions are premises. This report carries no tier and no grade.

I had a fresh context and no role in the construction, earlier use or grading of the argument. I used the unchanged supplied extracts, the review contract and the allowed source material only. There was no external search, excluded communication or exposure to other reviews. I treated supplied programs as text. I ran only independent code. The proposed evidence directory is `wiki/problems/polynomials/E0114/claims/evidence/assets/terminal/`. The derivation is here, with `check.py`, `count.cpp`, `lattice.h` and `cover.txt` beside this report. Rerun instructions are below.

The allowed reading set comprised the assignment and review rules, the paper and the accompanying source extracts and supplement. I used the problem and claim extracts, the verification contract and the following parts of the external sources.

- [arXiv:2611.12830v1](https://arxiv.org/pdf/2611.12830v1), the reading copy labelled `zhang.pdf`. I checked (3.1)–(3.2), §3.10, §12.1 on pp. 51–53, the scale deduction in §12.2 and the mapping in Appendix A, especially Table 11. I also saw adjacent text and search hits within this paper.
- [Versioned supplement](https://github.com/zhangteng2000/ehp-lemniscate-verification-20261108/tree/ca8c451bfbc7312b9c57acc5e672c0b69cd601ae), relative to `verification/`. I read `verify_terminal_cubic_tree.py`, and `primary.cs`, `alternate.cs`, `roundoff.py` in both `cubic_terminal_6/` and `cubic_terminal_7/`, including by differences. I checked both `quintic_sine_dyadic.txt` and `quintic_sine_independent.txt`, and in each degree folder both `A_goals.json` and `B_goals.json` and the seven lists `A0.txt`, `A1.txt`, `A2.txt`, `B0.txt`, `B1.txt`, `B2.txt`, `B3.txt`. The supplied copies have one extra `.txt` suffix. The other source papers, formalizations and other finite estimates play no part in this check.

## Restatement and premises

Let $n$ be 6 or 7. For every centered monic polynomial $F$ of degree $n$ whose finite critical values lie on an affine line $L$ and have diameter two, put $f=3|c_{n-2}|/\binom n2$ and $g=|c_{n-3}|/\binom n3$. For either representation

$$
 A:\quad (f,g)=(s^2,ys^3),\quad 0\le y\le 5/16,
 \qquad B:\quad (f,g)=(ys^2,s^3),\quad 0\le y\le 9/4
$$

with $s\ge0$, divide the indicated $y$ interval into 32 equal closed intervals. For every incident index $i=0,\ldots,31$, $\Delta(F,L)\ge s q_i$, where $100q_i$ is the Table 7 integer in that column (transcribed in `TABLE`). Here $\Delta$ is (3.1), the limiting deficit in length. In particular a shared endpoint owes both bounds.

I assume the line formula of Lemma 3.1 for any monic polynomial and affine target line, namely $\Delta=\frac12\int_0^\pi\int_{\mathbb R}(n-N)\,dh\,d\theta$ with $N$ the number of distinct real intersections on the source line $e^{i\theta}(\mathbb R+ih)$. I checked its statement and the use here, without re-verifying the underlying integral geometry. I rederived the relevant part of Lemma 3.19 and the interpolation test. No native ledger claim, status or acceptance order is consumed. Nothing here verifies the rest of Proposition 12.2, the circle comparison, equality classification or the whole theorem.

## Weakest steps

### From real slices to a bounded domain

For $s=0$ the integral is nonnegative, since the slice has degree $n$ outside finitely many directions. For $s>0$, $s^{-n}F(sz)$ with line $s^{-n}L$ preserves the slice counts under $h\mapsto h/s$. The original deficit is $s$ times the normalized one. The normalized pair is $(1,y)$ or $(y,1)$. When $f,g>0$, either $g/f^{3/2}\le5/16$ or $f/g^{2/3}<(16/5)^{2/3}<9/4$. The axes use $y=0$ in their respective charts. Zero coefficients may have arbitrary argument. The estimate on normalized slices uses no diameter assumption.

In the shifted coordinate of §3.10 put $x+iu=e^{i(n\theta+\alpha)}$, $a+ip=f e^{i((n-2)\theta+\alpha)}$, $c=g\sin((n-3)\theta+\alpha+\beta)$, $z=ua-xp=f\sin(2\theta)$ and $e=xa+up=f\cos(2\theta)$. Here $f,g$ now denote the normalized moduli. The shift subtracts half the phase of $c_{n-2}$ from the original angle. The residual phases are $\alpha=n\arg(c_{n-2})/2-\arg L$ and $\beta=\arg(c_{n-3})-3\arg(c_{n-2})/2$, with $\arg L$ a direction of $L$.

Differentiating the real slice $n-3$ times and multiplying by $6/n!$ gives cubic coefficients $u,3hx,p-3h^2u,c+ha-h^3x$. For $u\ne0$ depressing the cubic gives discriminant
$$
 -\frac{4(up-3h^2)^3+27\{u(hz+uc)+2h^3x\}^2}{u^2}=-27D,
$$
where expansion using $u^2+x^2=1$ gives
$$
 27D=27(hz+uc)^2+4up^3+108h^3xc-36h^2p^2+108h^4 e-108h^6.
$$
Thus $D>0$ gives exactly one real root there. Rolle's theorem gives at most $n-2$ distinct real intersections and an integrand at least one. The directions $u=0$ are null for every fixed parameter. No parameter is removed. For a sign check, at $\theta=\alpha=\beta=0$ this polynomial reduces to $D=4h^4(f-h^2)$, including both equalities at the height boundary.

Adding $\pi$ to $\alpha$ preserves $D$. Adding $\pi$ to $\beta$ reflects $h$. Negating both phases together with $\theta,h$ preserves $D$. Also $(\theta,h)\mapsto(\theta+\pi,-h)$ preserves it. Thus the height-integrated area on a symmetric strip has angular period $\pi$, and the phases reduce to $[0,\pi/2]\times[0,\pi]$. This justifies both the angular shift and reflection without halving the counted area.

### Uniform bounds on a closed cell

Write $r=\max|h|$, $v=\min|h|$, and use the upper endpoints for the nonnegative $f,g$ in derivative bounds. For a product of sines and cosines with frequencies $k_i$, the absolute second derivative is at most $(\sum|k_i|)^2$ by the product rule. In $D$, the terms in $g^2,f^3$ have total angular frequencies $4n-6$, the $hfg$ term $2n-1$, and the $4h^3g$ term $2n-3$. The $4h^4 f$ term costs $16r^4 f$. In the $h^2f^2$ term the two squared sines give $8+8(n-2)^2/3$, bounded by 64 and 96 respectively. For $\alpha$ the same terms give $16W+8fgr+(16/3)f^2r^2+16gr^3$ as an upper bound, $W=g^2+4f^3/27$. For $\beta$ only terms involving $c$ remain, giving $4g^2+2fgr+4gr^3$. Twice differentiating in $g$ costs at most 2, in $f$ at most $2r^2+8f/9$. Twice differentiating in $h$ gives the upper bound
$$
 \max(0,48fr^2+24gr+2f^2-120v^4).
$$
In particular using the large height in the negative term would be unsafe. At vertex height $h_0$ the checker uses $v=\max(0,|h_0|-\delta h)$ and $r=\min(R,|h_0|+\delta h)$, and the largest shape in an incident cell. Each vertex budget therefore bounds the common cell budget, even where the budgets differ among vertices.

For a function with second derivative bounded above by $U\ge0$, subtracting $Ut^2/2$ makes it concave. Linear interpolation exceeds the original by at most $U w^2/8$ on an interval of width $w$. Iterating with positive interpolation weights bounds the excess of the five-variable interpolant by $E=\sum U_j w_j^2/8$. Strictly exceeding this allowance at all 32 vertices suffices for strict positivity on the closed cell. No mixed derivative bound or sampling hypothesis is used.

### Cover, units and incidence

At depth $d$, put $Q=8\cdot2^d$. The parameter grid has sizes $(Q,2Q,4Q)$. Both phase widths are $\pi/(4Q)$. The four $(T,J)$ pairs are $(256,128),(512,256),(1024,256),(1024,512)$. A shape index $i$ meets the interior of Table 7 interval $m$ exactly when $mQ<32(i+1)$ and $(m+1)Q>32i$. The checker takes the largest such goal, including jumps down and back up in column 7B. Each table interval is the closure of its interior. For a point on any shared face, approach from its interior with the phases fixed. Some member of the finite family of closed terminal boxes occurs infinitely often and contains the point. Its goal includes that interval.

I checked that each listed triple occurs once among live boxes starting from all $8\cdot16\cdot32$ roots. Each nonterminal contributes all eight children and no live box remains after depth three. The retained `cover.txt` encodes the same decisions in lexicographic order, a one for a terminal box, left-padded to the number of live boxes at that level. At depth three every survivor must terminate. No successful area counts are stored. The regenerated level counts are the four Table 8 rows in `SIZES`.

The new enumeration indexes each parameter corner globally within a level, uses consecutive rows of angular vertices and intersects eight corner flags at each height, then two adjacent heights. This accounts for all 32 incidences without a word-boundary convention or a cache keyed by a moving phase. Distinct accepted rectangles have disjoint interiors. With $R=5/4$ in A and $7/4$ in B, $b$ rectangles certify area at least $(4R)333b/(212TJ)$ using $\pi>333/106$. All comparisons to hundredths use exact rational arithmetic.

## Computation and arithmetic

### Regenerating the sines

Machin's formula from Appendix A follows by taking the tangent of $4\arctan(1/5)-\arctan(1/239)$, obtaining 1 in the first quadrant. For each arctangent 30 alternating terms and the next term enclose the value. The resulting bounds prove $333/106<\pi$ and $\pi^2<79/8<10$. For $j=1,\ldots,2047$ the checker bounds $j\pi/4096$ between $a,b$ using an outward 84-bit dyadic enclosure for $\pi$. At $a$, the degree 27 and 29 sine sums bracket the true sine by alternating decrease. Expanding by $b-a$ on both sides covers the desired argument. Exact axis values and reflection complete a period. Each of the 8192 pairs at each of 24 and 46 fractional bits matched the supplied endpoints. A width greater than one unit would fail. The $2^{-24}$ lower endpoint is obtained by dropping 22 bits of the finer lower endpoint. Its upper endpoint is one unit higher except at the exact axes. The checker verifies this conversion at every index.

### Independent polynomial test and the binary64 comparison

For each angular vertex I used a dot product of integer coefficients with separately quantized powers of signed height. This differs from both the published factored binary64 circuit and the primary outward-rounded Horner calculation. The independent test (output prefix 50) uses $\pi^2<79/8$ and the same 64 and 96 coefficients as in the source. The coefficient vector for $P=27D+108h^6$ is
$$
 (27u^2c^2+4up^3,\ 54ucz,\ 27z^2-36p^2,\ 108xc,\ 108e).
$$
The tracked quantities $u,x,p,c,z,e$ use the lower 46-bit sine and nearest rounding after scaling by $1,f$ or $g$ to 29 fractional bits. Each absolute error is at most $2^{-30}+(9/4)2^{-46}<2^{-29}$. Using the segment between true and rounded inputs, $|u|,|x|,|c|\le2$ and $|z|,|p|,|e|\le3$. With $|h|\le2$, summing absolute first partials in these six variables bounds the change in $P$ by
$$
 (54\cdot10\cdot6+4(27+3\cdot2\cdot9)+108\cdot8\cdot4+72\cdot4\cdot3+108\cdot16)2^{-29}
 =9612\cdot2^{-29}.
$$
Rounding coefficients down to 24 fractional bits costs at most $31\cdot2^{-24}$. For overflow and the last truncation step use the tighter bounds $1,1,9/4,1,9/4,9/4$ on $|u|,|x|,|p|,|c|,|z|,|e|$ respectively. These endpoints are representable and the sine entries are in $[-1,1]$. Absolute coefficient bounds including rounding are $(74,123,321,109,244)$. Signed height powers are truncated toward zero to 26 fractional bits. The first two powers are exact since $h$ has at most 10 fractional bits. This costs at most $353\cdot2^{-26}$ in $P$. The combined error is below $27\cdot2^{-20}$. Thus a strict comparison in units of $2^{-50}$ against
$$
 \left\lceil 2^{50}\cdot27(E+4h^6+2^{-19})\right\rceil
$$
guarantees $D>E+2^{-20}$. Here $E$ denotes the corresponding real upper allowance with $79/8$ in place of $\pi^2$.

The largest unshifted quartic coefficient uses less than $74\cdot2^{116}$ in signed 128-bit arithmetic. Scaled sine products fit in 64 bits. The fourth height power uses 128 bits before division and the third uses at most $2^{26}1792^3<2^{63}$. The absolute sum in the dot product is bounded by $2^{50}\sum_{j=0}^4 C_j(7/4)^j$ for the coefficient bounds $C_j$ just given. The sum without the scale is $66319/16<8192$. Cutoffs use unbounded rational arithmetic and checked integer input. All shifted signed values use C++20 arithmetic shifts.

I also attacked the source's binary64 margin directly. Assume the stated binary64 operations with ordinary rounding, each elementary rounding error bounded relatively by $2^{-52}$. For a bound without cancellation replace every sine and cosine by magnitude one, each other input by its maximum and each subtraction by addition. The factored $D$ has absolute sum below 268 using $f\le9/4$, $g\le1$, $|h|\le7/4$. The corresponding angular, two phase, shape and height expressions have sums below $7052,243,34,9,1509$ respectively, including the absolute value of the subtracted height term. With widths in units of $\pi$ at most $1/256,1/32,1/32$ in the three angular variables and widths at most $9/32,7/256$ otherwise, the absolute budget including the pad is below 1.

For clarity, the forward error of a sum of products is bounded by the same positive expansion times $(1+\epsilon)^k-1$ when each leaf has absolute error at most $\epsilon$ times its magnitude bound, each operation has relative error at most $\epsilon$, and each expanded term encounters at most $k$ perturbations. Multiplication adds the two exponents and one, addition takes their maximum and adds one. Thus zero or near-zero sine values require no relative accuracy. Use $\epsilon=2^{-46}$, and $k=64$ suffices in both circuits. For example the product $uc$ uses at most four perturbations including the formation of $c$ and both sine leaves, squaring the sum $hz+uc$ uses at most 11, and the remaining factored sum needs fewer than 32. In the budget, each monomial of a derivative bound uses at most four variable factors, one rounded rational coefficient and fewer than 16 arithmetic operations counting the additions along its path. The widths, multipliers and final sums add fewer than 16 further operations. The maximum with zero is 1-Lipschitz. Grid endpoints, steps and neighboring extrema are exact dyadics. There is no underflow issue since inputs and rounded constants have at most 60 fractional bits and every expanded term has fewer than 16 factors. Binary rounding of a representable-range dyadic cannot increase that bound on its denominator. Overflow is excluded by the absolute sums.

Consequently the combined absolute error is below $269((1+2^{-46})^{64}-1)<2^{-28}$. Since $2^{-25}+2^{-28}<2^{-20}$, every vertex certified by the independent dot product also clears the alternate circuit's test under these assumptions. This proves a sufficient lower count for that scheme without claiming exact binary64 output counts.

### Directed lattice test

The second pass (prefix 24) reconstructs the primary calculation. It keeps the same angular and shape enumeration and uses the $2^{-24}$ lattice with $\pi^2<10$. Pair multiplication takes the extremes of four signed products and rounds outward. For squaring the lower absolute endpoint is zero on intervals meeting zero. Directed scaling uses positive divisors and accounts for truncation toward zero. The coefficients of $D+4h^6$ are computed as intervals. For negative $h$ the lower coefficient in each odd term is the negative of the upper endpoint. Horner evaluation in $|h|$, starting at $-4h^2$, rounds down after every multiplication. These signs matter for both $h$ and $h^3$.

I rebuilt the allowance in exact rationals by pushing only the required endpoint through each term. Moduli, steps, height extrema and their squares are exact on this grid. Products of two of these unrounded inputs are also exact. In particular $r^3,r^4$ round up and the fourth power of the smaller height rounds down before subtraction. The two terms in the final shape and height products round up before division by eight. Equivalently $-\lfloor 2^{24}v^4\rfloor$ is $\lceil-2^{24}v^4\rceil$. This is the reason for `up(-v**4)`. The largest coefficients in this Horner calculation have absolute value below 16. Even bounding each multiplication by 2 in magnitude growth and adding 16 per coefficient gives a bound below 1024 on the intermediates starting from 16. Unshifted lattice products are below $2048\cdot2^{48}$, within signed 64 bits. The allowance uses rational arithmetic in this check. In the supplied primary circuit the large angular sums undergo integer scaling and division, while the remaining pre-shift lattice products are also safely below $2^{63}$. The checked source's popcount intentionally uses modular unsigned multiplication.

The two supplied counting routines use packed intersections. Their height endpoints are paired continuously across each 64-bit boundary. The primary cache is local to a shape slab and retains only the shared face on advancing the first phase by one step. The alternate key separates both shape endpoints, both first phases and every second-phase value. Neither reuses a budget for the wrong shape. The independent counts avoid both caches and bit packing. I checked the driver's target selection against Table 7 and tested the exact membership and goal data. I did not use summary files, fallback results or the diagnostic printed by the primary program as evidence.

## Findings and strongest attack

Both arithmetic tests supply sufficient counts on each of the same 169,026 boxes. The complete run from the raw data and the self-contained rerun gave identical reported rows. Each entry below gives the least certified excess over the required $q_i$ for a chart in the test indicated. Coordinates are zero-based $(d,i,a,b)$ in depth, shape and two phases.

| Chart | Polynomial test, location and excess | Directed lattice, location and excess |
|---|---|---|
| 6A | $(1,13,22,32)$, $62439/69468160$ | $(1,13,22,32)$, $3/138936320$ |
| 6B | $(2,27,42,62)$, $13919/13893632$ | $(1,15,3,24)$, $303/173670400$ |
| 7A | $(1,11,19,37)$, $192271/138936320$ | $(1,11,17,26)$, $9121/138936320$ |
| 7B | $(2,25,38,68)$, $28643/34734080$ | $(1,10,11,17)$, $969/86835200$ |

The strongest attack was the apparent loss of a few rectangles under rounding. A trial with a uniform $2^{-15}$ allowance on top of the $\pi^2<10$ interpolation budget was inconclusive. For 6A at $(1,13,22,32)$ it counted only 35,025 rectangles. This extra allowance overestimates the rounding loss and cannot disprove the printed bound. Resolving the actual lattice rounding gives 35,047 rectangles. The required goal is $\max(209,210)/100$. The exact comparison is
$$
 \frac{1665\cdot35047}{212\cdot512\cdot256}-\frac{21}{10}
 =\frac{3}{138936320}.
$$
One fewer would give $-4161/69468160$. The separate polynomial test gets 35,062 there. In 7B at $(2,25,38,68)$ the polynomial test gets 69,160 against $290/100$. I specifically checked the lower goals at 26 and 27 did not get applied on the wrong side of this boundary.

As a rejection test, changing only `TABLE["6A"][11]` from 195 to 196 in memory for the compact-input run produced a nonzero exit at depth zero, $(2,7,8)$, with 8,171 rectangles and excess $-276109/173670400$. This attacks the test criterion and makes no assertion that the stronger mathematical inequality is false. Deleting a leaf at the last level, duplicating one in a supplied list, or changing a supplied sine endpoint would fail the corresponding equality checks. Both count paths fail if the required rational area is missed, and a truncated count stream fails before area comparison.

## Reproduction

The retained mathematical inputs are the transcribed tables in `check.py` and the compressed decision list `cover.txt`. With the shell in the directory containing this report, use Python 3.13 and a C++20 compiler providing `__int128`. I used Python 3.13.12 and Apple Clang 21.0.0. Choose a writable scratch directory for the executable. The following uses a new temporary directory. A failed compilation or nonzero checker exit invalidates the run.

```sh
set -e
base="$PWD"
scratch="$(mktemp -d)"
nice -n 19 clang++ -std=c++20 -O3 "$base/count.cpp" -o "$scratch/count"
nice -n 19 python3 -I "$base/check.py" "$scratch/count"
```

Each output row gives the test prefix, chart, depth, terminal count, three indices of a least-excess box, its rectangle count, integer goal and rational excess. The final line is `Certified all 169026 boxes`. Each invocation rebuilds the sine enclosures, live cover, thresholds and rectangle counts. There is no iteration cap or cached numeric success. For the additional data comparison pass the absolute directory of the supplied `verification/` reading copy as the final argument, with each original file carrying the extra `.txt` suffix. That run verifies the encoding against the raw triples, each rational goal and both sine tables before repeating the area check. The self-contained mathematical check requires no supplement or external package.

## Focused checklist and verdict

- **Quantifiers and scope, passed.** Both degrees, both charts, every closed interval and all phases are covered. Vanishing coefficients and zero scale are included. The exceptional directions are null in the integral for each parameter.
- **Circularity and termination, passed.** Only the assumed slice formula and explicit local inequalities are needed. The subdivision ends by exact exhaustion at depth three.
- **Model and conventions, passed.** Scaling, phase changes, signed height, counting distinct roots and the factor of two in the deficit were checked. No classification or relaxed model is used.
- **Finite overreach and uniformity, passed.** Interpolation transfers the finite tests to entire cells with bounds valid for that cell. There is no statistical inference.
- **Extremal conclusions, inapplicable beyond the lower bound.** The reported minima compare certified area directly with $q_i$. No optimality or equality case is inferred.
- **Consequences and composition, passed within scope.** All $q_i>0$, so $\Delta\le L_n$ implies $0\le s\le L_n/q_i$ as used in Proposition 12.2. The ensuing coefficient and moment tests need separate review.
- **Computation and reproduction, passed.** Exact inputs, arithmetic bounds, coverage, rejection behavior and reruns are described above. The two paths share the cover and enumeration. The dot product avoids dependence on both source arithmetic circuits.
- **Source and verdict fidelity, passed within scope.** This is a mathematical check of the estimates. It gives no execution receipt for any supplied program, no verdict on omitted dependencies and no assessment of another review.

**Verdict — refutation-failed** for Lemma 12.1 in both degrees, conditional on the stated surrounding reductions. There is no remaining numerical or coverage gap in this focus. The line formula is an explicit premise. A distinct grader would be needed for a graded result.
