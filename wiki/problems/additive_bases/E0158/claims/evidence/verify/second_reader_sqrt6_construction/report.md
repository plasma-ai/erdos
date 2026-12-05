---
name: problems/additive_bases/E0158/claims/evidence/verify/second_reader_sqrt6_construction/report
title: "Second reader's report on the root-six-minus-two construction (Problem 158)"
desc: |
  The report of 2026-12-05 of a second reader on the proof that one infinite
  set with at most two representations of each integer has counting function
  at least x^(sqrt6-2) exp(-C sqrt(ln x ln ln x)): verdict stands, with every
  step of the proof marked correct.
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

***

VERDICT: STANDS

### 1. Statement for filing — proof lines 13–31 and 664–668

Put \(\gamma=\sqrt6-2\), the positive root of \(\gamma^2+4\gamma-2=0\). **There exist one infinite set \(A\subseteq\mathbb Z_{>0}\) and real constants \(C>0,\ x_0>e\)** such that, writing \(A(x)=|A\cap[1,x]|\),
\[
\begin{aligned}
r_A(n):=|\{(a,b)\in A^2\mid a\le b,\ a+b=n\}|&\le2 &&\text{for every }n\in\mathbb Z,\\
A(x)&\ge x^\gamma\exp\{-C\sqrt{\ln x\,\ln\ln x}\}
&&\text{for every real }x\ge x_0 .
\end{aligned}
\]
A diagonal counts once. The same \(A\) has \(\liminf_{x\to\infty}\ln A(x)/\ln x\ge\gamma\). For every real \(\alpha<\gamma\) there exists \(x_\alpha\ge x_0\) such that \(A(x)\ge x^\alpha\) for every real \(x\ge x_\alpha\). Only this last threshold needs to vary with \(\alpha\). The proof gives the statement as submitted, with existential constants and a probabilistically chosen auxiliary sequence. In the estimates below, unmarked logarithms have base two. The implied constants are uniform in the shell indices, auxiliary choices and real cutoff for the fixed \(\gamma\). Proof examined: `wiki/research/leads/balanced_auxiliary_prime_density/loss_refinement.md`, line 13

### 2. External premises — lines 78–85, 118–137, 152–179, 570–578 and 670–684. Correct

The corpus gives the following theorem interfaces and locators. The task supplies the standard results as known.

- **Erdős, §5, pp. 197–198.** For every integer \(m\ge1\) there is a prime \(m<q\le2m\). Here \(m=2^{w_j}\) is an integer at least 2.
- **Zagier, p. 705.** For real \(t\to\infty\), \(\pi(t)\sim t/\ln t\). Both \(2^{w_j}\) and the source endpoints \(X_k\) tend to infinity. The two subtractions needed for prime counts are justified in finding 3.
- **Conrad, Theorem 2.6, p. 3.** For every prime \(q\), the multiplicative group of nonzero residues modulo \(q\) is cyclic. Each \(q_j\) is prime, the group has order \(q_j-1\), and every source residue used for a digit is nonzero.
- **Durrett, version 5 of 11 January 2019.** Theorem 2.1.21, p. 53, extends consistent finite-dimensional Borel probability laws on \(\mathbb R^n\) to the countable real product. The finite products of the uniform prime laws are consistent. Their extension gives full measure to the product of the prime sets, since its complement is a countable union of null coordinate exceptions. Theorem 1.6.1(a), p. 29, gives linearity for the finite sums of integrable variables used here. Theorem 1.6.4, pp. 29–30, gives \(\inf_{y\in E}\phi(y)\,\mathbb P(V\in E)\le\mathbb E\phi(V)\) for nonnegative measurable \(\phi\) and measurable \(E\). Take \(\phi(y)=\max(y,0)\), \(E=[a,\infty)\), \(a>0\), and \(V=T_K\), a nonnegative bounded function of finitely many coordinates. Theorem 2.3.1, p. 68, gives measure zero to infinitely many occurrences when the sum of the event measures is finite. Finding 12 checks that hypothesis.

These uses require only the stated forms. The note proves its divisor, lattice and independent-set bounds. The other arithmetic inputs are unique factorization, Bézout and elementary divisibility. Corpus source record: `wiki/theory/additive_bases/L4_random_modulus_exponent/_proof.md`, line 898

### 3. Auxiliary primes and source shells — lines 65–165, (2)–(7). Correct

For \(j\ge1\) set \(w_j=\lceil j\log_2(j+1)\rceil\), \(S_k=\sum_{j=1}^k w_j\), \(S_0=0\), \(R_k=k\log_2(k+1)\). The unrounded increment exceeds \(\log_2(j+2)>1\). Thus the intervals \((2^{w_j},2^{w_j+1}]\) are disjoint. For \(k\ge1\), multiplication gives
\[
2^{S_k}<Q_k=\prod_{j\le k}q_j\le2^{S_k+k},\qquad
2^{S_k+2k}<B_k=4^kQ_k\le2^{S_k+3k}.
\]
At \(k=0\) both products equal 1. The upper bound \(S_k\le k w_k\) and the last \(\lfloor k/2\rfloor\) summands, each at least \((k/2)\log_2(k/2+1)\), give \(S_k\asymp k^2\log_2(k+1)\). Hence \(w_k=O(R_k)\), \(R_k=o(S_k)\) and \(R_k^2\ll S_k\log_2(S_k+2)\).

For \(v=2^{w_j}\), PNT gives \(\pi(2v)-\pi(v)\sim v/\ln v\). Bertrand covers the finite initial indices. Disjoint prime intervals recover an entire tuple from its product. Each allowed \(Q_L\) therefore has mass exactly \(\prod_{j\le L}|\mathcal Q_j|^{-1}\), bounded by \(2^{-S_L}\prod_{j\le L}C(w_j+1)=2^{-S_L+O(R_L)}\), since the log of that product of correction factors is \(O(L\log_2(L+1))\). Prescribing \(q_{L+1},\ldots,q_K\) leaves the same masses by coordinate independence.

Take one deterministic \(k_0\) large enough that \(\gamma S_{k-1}>w_k+1\) for every \(k\ge k_0\) and the later uniform inequalities hold. The source primes are exactly those in \((X_{k-1},X_k]\), \(X_k=2^{\gamma S_k}\), in each retained shell. They exceed every \(q_j\) with \(j\le k\). The loss from subtracting \(\pi(X_{k-1})\) is at most \(X_{k-1}\), and \(X_{k-1}\ln X_k/X_k=\gamma S_k\ln2\,2^{-\gamma w_k}\to0\). Thus \(n_k\sim X_k/\ln X_k\) and \(\log_2 n_k=\gamma S_k-\log_2(\gamma S_k\ln2)+o(1)\).

Exact prime counts gave \(1,5,13,137,872,10749,140336\) auxiliary choices for \(j=1,\ldots,7\). All 8,905 products through \(j=4\) were distinct. Each fixed fourth prime gave the same 65 prefix products. Integer bounds on iterated square roots certified \(\lfloor X_7\rfloor=5,524,747,869\). The full sixth and seventh source shells contain 532,947 and 257,860,484 primes respectively. Prime and digit checks: the reader's program `check_digits.py`, which this repository does not hold

### 4. Labels and diagonals — lines 167–202, (8)–(9). Correct

The inclusive interval \([q_j+1,2q_j-1]\) has \(q_j-1\) consecutive integers, hence contains exactly one exponent for each nonzero residue. Set higher digits to zero. Successive reduction and division by \(4q_j\) decode \(a_p=\sum_{j\le k}x_j(p)B_{j-1}\) uniquely and give \(1\le a_p<B_k\). The last nonzero digit gives \(k\). Equal labels in that shell give \(Q_k\mid p-p'\), and \(|p-p'|<X_k<Q_k\).

For shell indices \(K\ge L\), the sum digits lie in \([2q_j+2,4q_j-2]\) for \(1\le j\le L\), in \([q_j+1,2q_j-1]\) for \(L<j\le K\), and equal zero for \(j>K\). These ranges are disjoint at each position and lie below its radix. They recover both indices, including \(K=L\). Equal sums within a common shell give congruent prime products modulo \(Q_K\). Both are at most \(2^{2\gamma S_K}<Q_K\), so factorization recovers the unordered pair even for a prime square. I decoded all 41,616 unordered sums of 96 actual source-prime labels from each of shells 7, 8 and 9, including all 288 diagonals. All ranges and recovered pairs of indices agreed.

### 5. Unequal shells and the strict band — lines 204–248, (10)–(12). Correct

For \(k_0\le L<K\), write \(M=Q_L,\ N=Q_K/Q_L,\ X=X_K,\ Y=X_L,\ \lambda=S_L/S_K\). For primes \(P,R\) from shells \(K,L\), respectively, set \(\Phi_{K,L}(P,R)=(P\bmod N,PR\bmod M)\). Upper digits of equal sums give equality in the first coordinate, and lower digits give equality in the second. Only this implication is used. Fixing \(P\) in a fiber determines \(R\bmod M\), hence \(R\) since \(Y<M\). Fixing \(R\) determines \(P\bmod M\), and \(P\bmod N\) is already fixed. Now \((M,N)=1\) and \(X<MN\). The lower prime is cancelled only modulo \(M\).

For two distinct points, \(N\le|P-P'|<X\) and \(M\le|PR-P'R'|<XY\). The products are distinct by factorization and disjoint source shells. Multiplication over \(L<j\le K\) gives \(N>2^{S_K-S_L}\). Together with \(M>2^{S_L}\) this gives the strict necessary inequalities
\[
1-\gamma<\lambda<\gamma/(1-\gamma)=\sqrt6/3.
\]
The word “exact” in the task cannot mean that membership guarantees a collision. At \((L,K)=(84,92)\), the ratio \(S_L/S_K=20430/25024\) is inside the band, and exact squaring gives \(0<\gamma S_K-(1-\gamma)S_L<3/2\). Since \(q_1=3\), \(2M\ge3\cdot2^{S_L}>XY\). Two distinct source products in the same fiber would be odd and differ by a nonzero multiple of the odd number \(M\), hence by at least \(2M\) in magnitude. Every fiber at these indices has at most one point for every auxiliary choice.

Let \(T_{K,L}=\sum_f\binom{|f|}{3}\), summed over the fibers of \(\Phi_{K,L}\). Sorting the three distinct uppers \(P_1<P_2<P_3\) fixes the matching distinct lowers \(R_i\). With \(P_2-P_1=Na,\ P_3-P_1=Nb,\ P_2R_2-P_1R_1=Ms,\ P_3R_3-P_1R_1=Mt\), the gaps satisfy \(0<a<b\) and the signed offsets satisfy \(st(s-t)\ne0\).

### 6. Fixed-modulus elimination — lines 250–294, (13)–(15). Correct

Here \(U=X/N,\ Z=XY/M,\ W=2XY^2/(MN)\). Then \(b<U\) and \(|s|,|t|<Z\). Substitute \(Ms=P_1(R_2-R_1)+NaR_2\) and its \(t,b,R_3\) counterpart. Cross multiplication gives \(M E_2=N E_1\), where
\[
E_1=aR_2(R_3-R_1)-bR_3(R_2-R_1),\qquad
E_2=s(R_3-R_1)-t(R_2-R_1).
\]
Coprimality gives \(E_1=dM,\ E_2=dN\) for one integer \(d\). Since \(|E_1|<2UY^2\), \(|d|<W\).

Write \(S=S_K,\ z=S_L,\ G=S-z\). The base-two log upper bounds for \(U/R_i,\ U/P_i,\ 2XY/(P_2P_3),\ WU^3/M\) are, in order,
\[
-(1-\gamma)G+\gamma w_L,\quad -G+\gamma w_K,\quad
1-\gamma G+2\gamma w_K,\quad 1+(4\gamma-4)S+(2\gamma+2)z .
\]
Here \(R_i>Y2^{-\gamma w_L}\), \(P_i>X2^{-\gamma w_K}\). For \(\lambda\le2/3\), \(G\ge S/3\) and the last expression is at most \(1+(16\gamma-8)S/3\). All four are eventually negative uniformly. If \(d=0\), reducing \(E_1=0\) modulo \(R_2\) gives \(R_2\mid bR_3R_1\), hence \(R_2\mid b\), impossible since \(0<b<U<R_2\).

### 7. Factorization, both branches and the divisor count — lines 295–360, (16)–(18). Correct

Put \(\Delta=at-bs,\ \rho=R_2-R_3,\ \sigma=atR_2-bsR_3\). Substituting for \(R_1\) in (13) gives \(\rho\sigma=d[M(s-t)-NaR_2+NbR_3]\). When \(\Delta\ne0\), substitute \(\Delta R_2=\sigma-bs\rho,\ \Delta R_3=\sigma-at\rho\). The expansion is \(\Delta\rho\sigma=d\Delta M(s-t)+dN[(b-a)\sigma+ab(s-t)\rho]\). Multiplying by \(\Delta\) and completing the product gives
\[
(\Delta\rho-dN(b-a))(\Delta\sigma-dNab(s-t))
=d(s-t)[\Delta^2M+dN^2ab(b-a)]=F .
\]
If \(F=0\), coprimality of \(M,N\) gives \(M\mid dab(b-a)\), whereas \(0<|dab(b-a)|<WU^3<M\). An ordered signed factor pair determines \(\rho,\sigma\) by adding back the shifts and dividing by \(\Delta\). It then gives \(R_2,R_3\) as above,
\(R_1=(dN-sR_3+tR_2)/(t-s)\) and \(P_1=(Ms-NaR_2)/(R_2-R_1)\). Adding \(Na,Nb\) recovers the other uppers. Every denominator is nonzero for a triple.

If \(\Delta=0\), write \((a,b)=e(a',b')\) with \((a',b')=1\). Then \((s,t)=f(a',b')\) with signed \(f\ne0\). For \(C_0=fM-NeR_1\), subtraction gives \(a'C_0=P_2(R_2-R_1)\), \(b'C_0=P_3(R_3-R_1)\). Since \(a'<P_2,\ b'<P_3\), both primes divide \(C_0\). But \(|f|M<XY,\ NeR_1<XY\), so \(|C_0|<2XY<P_2P_3\). This forces \(R_2=R_1\), a contradiction.

There are \(2\tau(|F|)\) ordered signed factor pairs. The bounds \(X,Y\le2^{S/2}\), \(M,N\le2^{2S}\), \(a,b<X,\ |s|,|t|<XY,\ |d|<2XY^2\) give, for example, \(|F|\le2^{16S}\). For \(n\le H=2^{16S}\) set \(u=\ln H\). Primes \(\le\sqrt u\) contribute at most \(\sqrt u\ln(1+u/\ln2)\) to \(\ln\tau(n)\). The remaining exponents total at most \(2u/\ln u\), and \(\ln(e+1)\le e\ln2\) for each exponent \(e\). This proves (17). A triple forces \(U,Z,W>1\). The counts \(U^2,4Z^2,2W\) cover gaps, offsets of both signs, and nonzero \(d\). Since \(U^2Z^2W=2X^5Y^4/(MN)^3\), (18) has exponent \((5\gamma-3+4\gamma\lambda)S+O(S/\log_2(S+2))\).

As a nonzero test of the factorization, take \(M=49929,\ N=10000019\), uppers \((17283193,37283231,77283307)\), lowers \((151,311,313)\), and their maxima for \(X,Y\). All of (14) hold. The tuple \((a,b,s,t,d,\Delta)=(2,6,179962,432212,-4,-215348)\) gives the signed factors \(160431000\) and \(-106192625867344\). Exactly one of all 4,096 signed factor pairs reconstructs an admissible prime triple in those boxes. I also tested the identities on 118,800 further prime configurations. For all \(1\le n\le2^{20}\), the largest \(2\tau(n)\) was 480, first attained at 720720. Collision and reconstruction checks: the reader's program `check_collisions.py`, which this repository does not hold

### 8. Lattice points and the line term — lines 362–432, (19)–(21). Correct

For primitive \(c\in\mathbb Z^3\setminus\{0\}\), the axis case \(c_1=c_2=0\) gives \(c_3=\pm1\). Otherwise take \(d_0=(c_1,c_2)>0,\ c_1u+c_2v=d_0,\ d_0 A+c_3 B=1\). The cross product of \((c_2/d_0,-c_1/d_0,0)\) and \((uc_3,vc_3,-d_0)\) is \(c\). Its dot product with \((uA,vA,B)\) is 1. This proves the asserted kernel basis and covolume \(D=\|c\|_2\). A shortest vector of length \(\ell\) is primitive in that basis. Reduce a complementary basis vector to parallel component at most \(\ell/2\) in magnitude. Its length is at least \(\ell\), so its perpendicular height is \(h_0\ge\sqrt3\,\ell/2\) and \(D=\ell h_0\). The radius-\(\sqrt3Y\) ball meets at most \(1+2\sqrt3Y/h_0\) lines with at most \(1+2\sqrt3Y/\ell\) points per line. Their product is at most \(12(1+Y/\ell+Y^2/D)\) for \(Y\ge0\).

Eliminating \(M\) gives \((t-s)P_1R_1-tP_2R_2+sP_3R_3=0\). Set \(g=(a,b)\), divide \(s,t\) by their positive gcd, and let \(h=\max(|s|,|t|,|s-t|)\) after division. Under the stated small-coefficient hypothesis the normal is primitive. A common prime outside the \(P_i\) would divide both reduced offsets. A prime equal to \(P_i\) cannot divide either of the other prime factors or their nonzero offset factors of smaller magnitude. The normal has norm at least \(P_-h\), \(P_-=X2^{-\gamma w_K}\).

The kernel equation is \(P_1[(t-s)v_1-tv_2+sv_3]+N[-ta v_2+sb v_3]=0\). If \(\|v\|_\infty<N/(3h)\), the first bracket is a multiple of \(N\) with magnitude \(<N\), since \((P_1,N)=1\). Both brackets vanish. The entries of \((u,v',w)=((t-s)v_1,-tv_2,sv_3)\) satisfy \(u+v'+w=av'+bw=0\), so this triple is an integral multiple of \(((b-a)/g,-b/g,a/g)\). A nonzero multiple forces \(h\|v\|_\infty\ge b/g\). Thus \(\ell\ge\min(N/(3h),b/(gh))\), proving (21) with, for example, constant 36 multiplying \(1+Yh(1/N+g/b)+Y^2/(P_-h)\).

I checked all 1,730 primitive normals in \([-6,6]^3\) at box radii 2, 8 and 23. The line term is necessary. For \(c=(1,-1,Y^3+1)\) and integer \(Y\ge2\), the symmetric box contains exactly \(2Y+1\) points \((i,i,0)\) while \(Y^2/D<1/Y\). At \(Y=4096\) this gives 8,193 points. Lattice and finite-bound checks: the reader's program `check_finite_bounds.py`, which this repository does not hold

### 9. Conditional average — lines 434–499, (22)–(25). Correct

Fix \(q_{L+1},\ldots,q_K\), so \(N\) is fixed. Now \(M_0=2^{S_L},\ U=X/N,\ Z=XY/M_0\). If \(U\le1\) or \(Z\le1\) there is no triple. Otherwise enumerate actual upper-prime triples, \(0<a<b<U\), distinct signed nonzero \(s,t\) of magnitude \(<Z\), and integer lower points in the plane box. Each configuration prescribes at most one \(M=(P_2R_2-P_1R_1)/s\). An invalid value contributes zero. An allowed value contributes at most \(M_0^{-1}2^{O(R_L)}\). Summing indicators counts multiplicity even when configurations prescribe the same \(M\). Primality is retained for the uppers in applying (21). Enlarging the lower-point count to all integer points is valid.

Across the entire band, \(\log_2(2Z/P_-)=1-(1-\gamma)S_L+\gamma w_K<1-(1-\gamma)^2 S_K+\gamma w_K<0\) eventually. This verifies the hypothesis on all three offsets, including \(s-t\). For (24),
\(\sum_{a<b}(a,b)\le\sum_{d\mid b}d\lfloor(b-1)/d\rfloor\le b\tau(b)\), summing over positive \(a\). Then \(\sum_{b\le U}\tau(b)=\sum_{d\le U}\lfloor U/d\rfloor\le U(1+\ln U)\). Over the signed pairs, the sums of \(1,h,1/h\) are at most \(4Z^2,8Z^3,4Z^2\).

There are at most \(X\) first primes and \(U^2\) gap pairs. The constant, \(g/b\), \(1/N\), and area terms of (21) therefore give the four terms of (25), in order,
\[
\frac{2^{O(R_K)}}{M_0}
\left(XU^2Z^2+XYUZ^3+XYU^2Z^3/N+U^2Y^2Z^2\right).
\]
The absorbed factors are \(1+\ln U=O(S_K)\) and \(X/P_-=2^{\gamma w_K}\). Also \(R_L\le R_K\). All constants survive conditioning.

For a finite check with repeated moduli, I used full prime ranges \(600<P\le1200,\ 23\le R\le79\), and \(M=3ij\) for \(i\in\{7,11\},j\in\{17,19\}\). In increasing \(M\) order the fiber triple counts were \((10,4,2,1)\) for \(N=23\) and \((1,3,2,2)\) for \(N=29\). Independently summing indicators over upper triples and ordered distinct lowers gave the same four entries in each case. Both signs of both offsets occurred. This and the factorization example are finite arithmetic models. Finding 4 used the actual balanced schedule.

### 10. Exponent arithmetic — lines 500–560, (26)–(28). Correct

After the factor \(M_0^{-1}\), the powers of \((X,Y,M_0,N)\) and the upper exponents per \(S_K\), using \(N>2^{S_K-S_L}\), are

| Term | Powers | Exponent |
|---|---|---|
| 1 | \((5,2,-3,-2)\) | \(5\gamma-2+(2\gamma-1)\lambda\) |
| 2 | \((5,4,-4,-1)\) | \(H=5\gamma-1+(4\gamma-3)\lambda\) |
| 3 | \((6,4,-4,-3)\) | \(6\gamma-3+(4\gamma-1)\lambda\) |
| 4 | \((4,4,-3,-2)\) | \(D=4\gamma-2+(4\gamma-1)\lambda\) |

First minus fourth is \(\gamma(1-2\lambda)<0\), since \(\lambda>1-\gamma>1/2\). Third minus fourth is \(2\gamma-1<0\). Averaging the uniform conditional bound gives (27) with terms \(2^{HS_K}\) and \(2^{DS_K}\).

At \(\lambda=2/3\), both the fixed-modulus exponent and \(H\) equal \((23\gamma-9)/3=\gamma-\eta\), where
\[
\eta=3-20\gamma/3=(49-20\sqrt6)/3=1/[3(49+20\sqrt6)]>0.
\]
The fixed-modulus exponent increases with \(\lambda\), so for \(\lambda\le2/3\) its uniform \(O(S_K/\log_2(S_K+2))\) error costs at most \(\eta S_K/2\) eventually. Bounding that error by \(O(R_K)\) would be unjustified. The fixed saving is what permits its use.

For \(\lambda\ge2/3\), \(H\) decreases and \(D\) increases. At the upper endpoint,
\[
D\bigl(\gamma/(1-\gamma)\bigr)
=(5\gamma-2)/(1-\gamma)=\gamma
\]
by \(\gamma^2+4\gamma-2=0\). Hence the upper-band bound is \(2^{\gamma S_K+O(R_K)}\) even with zero endpoint saving. No minimum distance of a shell ratio from the endpoint enters the proof.

### 11. Independent checks at the endpoint — lines 103–116, 276–293, 459–470 and 532–560

I computed \(w_j\) as the bit length of \((j+1)^j-1\). I tested band membership by \((3S_K-S_L)^2<6S_K^2\) and \(3S_L^2<2S_K^2\), and signs in \(\mathbb Q(\sqrt6)\) by integer comparisons. For every \(64\le K\le4096\) and \(1\le L<K\), this gave 593,602 in-band pairs with \(\lambda\le2/3\) and 689,852 above. The four log ratios in (15) were negative throughout the first range, \(2Z<P_-\) held throughout both, and the exponent comparisons held including the closest tested ratio \(61098776/74830457\) at \((L,K)=(3335,3668)\). The endpoint equality was also checked symbolically. At \(K=4096\), \(S_K=94644686,\ w_K=49154\). Exact scale and exponent checks: the reader's program `check_scales.py`, which this repository does not hold

### 12. One outcome and simultaneous deletion — lines 562–635, (29)–(33). Correct

Put \(T_K=\sum_{k_0\le L<K}T_{K,L}\). There are \(K-k_0<K\) lower indices for \(K\ge k_0\), and \(T_{K,L}=0\) outside the band. The sum and the two terms of (27) cost only \(O(1+\log_2 K)\) in the exponent. Thus for one deterministic \(C_1\) and every sufficiently large \(K\),
\(\mathbb ET_K\le2^{\gamma S_K+C_1R_K}\). Markov at \(2^{\gamma S_K+C_1R_K+K}\) bounds the failure measure by \(2^{-K}\). The tail from \(J\) is at most \(2^{1-J}\). Fix one outcome with finitely many failures. Since \(K\le R_K\), (30) holds with error at most \((C_1+1)R_K\) eventually. Event independence plays no role.

On the full upper shell form an edge from each distinct upper three-set witnessed against any **full** lower shell. Then \(m_K\le T_K\). For any finite simple three-uniform hypergraph with \(n>0\) vertices, keep everything if \(m=0\). Otherwise retain vertices independently with \(p=\min(1,\sqrt{n/(3m)})\). Expected vertices minus complete edges is \(pn-p^3m\), achieved or exceeded in some outcome. Deleting at most one vertex per retained edge leaves at least \(2n/3\) if \(m\le n/3\), and at least \((2n/3)\sqrt{n/(3m)}\) otherwise. Thus \(2/(3\sqrt3)\) works as the implicit lower constant in (31). I checked both cases against exact independence numbers for all \(2^{20}=1,048,576\) simple three-uniform hypergraphs on six labeled vertices.

By (7), \(n_K\ge2^{\gamma S_K-cR_K}\) eventually for a fixed \(c\). Hence \(m_K/n_K\le2^{(C_1+1+c)R_K}\), and (31) gives \(|I_K|\ge2^{\gamma S_K-C_2R_K}\) for one fixed \(C_2\). Take a maximum independent set in every sufficiently large shell, breaking ties lexicographically, and empty sets in the finite initial exceptions. Put \(A=\{a_p\mid p\in I_K\text{ for some }K\ge k_0\}\). Three distinct unordered representations of one integer in \(A\) would have the same shell pair by (9). In a single shell there is at most one. In unequal shells there would be three distinct uppers from one fiber, an edge inside \(I_K\). The use of full lower shells makes the contradiction valid for every simultaneous choice. This covers every integer and every diagonal.

### 13. Every real cutoff — lines 637–668, (34)–(35). Correct

The integers \(B_K\) strictly increase to infinity. For every sufficiently large real \(x\) take the unique \(K\) with \(B_K\le x<B_{K+1}\) and put \(t=\log_2 x\). Every selected label \(a_p\) with \(p\in I_K\) lies below \(B_K\). Thus \(\log_2 A(x)\ge\gamma S_K-C_2R_K\), and (3) gives
\[
S_K+2K<t<S_{K+1}+3(K+1)=S_K+w_{K+1}+3K+3 .
\]
The left inequality is strict even at \(x=B_K\). Hence \(t-S_K=O(R_{K+1})=O(R_K)\). By (4), \(R_K\ll\sqrt{t\log_2(t+2)}\), giving \(\log_2 A(x)\ge\gamma t-C_3\sqrt{t\log_2 t}\) eventually. The exact conversion is
\[
(\ln2)\sqrt{t\log_2t}=\sqrt{\ln x\,(\ln\ln x-\ln\ln2)}.
\]
For \(x\ge e^e\) this is at most \(\sqrt{2\ln x\,\ln\ln x}\), so \(C=\sqrt2\,C_3\) suffices after enlarging \(x_0\). The chosen outcome can be accounted for in that threshold. Shell sizes tend to infinity since \(R_K=o(S_K)\). Dividing by \(\ln x\) gives the liminf, and \(C\sqrt{\ln\ln x/\ln x}\le\gamma-\alpha\) eventually for each \(\alpha<\gamma\). The finite cutoff tests included \(B_K,\ B_K+1/2,\ B_{K+1}-1/2\).

### 14. Filing limits and unchecked matters — proof lines 31–58 and 670–700, task lines 194–226

The corpus may attribute finding 1 to Plasma AI as a partial result on the growth of infinite \(B_2[2]\) sets. The problem page currently records L4 at tier 0 and the balanced schedule as a research lead. Finding 1 implies L4's bound with loss \(\exp\{-C\sqrt{\ln x}\,\ln\ln x\}\), since \(\sqrt{\ln\ln x}\le\ln\ln x\) for \(x\ge e^e\). The shifted digits appear in Cilleruelo's construction. The balanced-schedule proof supplies its own collision counts and selection argument. L4 statement and schedule: `wiki/theory/additive_bases/L4_random_modulus_exponent/_index.md`, line 47 · Cilleruelo's construction, (2.2): line 93 of a transcription of the paper of the library card `library/additive_bases/cilleruelo_2014_infinite_sidon_sequences/`, which this repository does not hold

Problem 158 asks whether **every** infinite \(B_2[2]\) set has \(\liminf_{N\to\infty}A(N)/\sqrt N=0\). That question remains open. Indeed, every label of a shell later than \(K\) exceeds \(B_K\), so this witness has \(A(B_K)\le X_K\) and \(A(B_K)/B_K^\gamma<4^{-\gamma K}\). Claims of an eventual positive constant times \(x^\gamma\), positive square-root lower density, an explicit infinite example, optimality, or publication priority would exceed this result. Problem 158, formulation and recorded scope: `wiki/problems/additive_bases/E0158/_index.md`, line 24

I compared the frozen copy with the proof. The mathematical argument agrees. I checked the external theorem interfaces recorded in the corpus and did not audit the original external proofs, the separate L4 proof as a whole, the earlier review or its grade. The programs are finite checks written for this report. The arguments above establish the infinite and uniform conclusions. I did not verify an infinite auxiliary sequence computationally, perform formal verification, or establish a literature priority. I identified no printed source for this exponent for infinite \(B_2[2]\) sets in the materials examined. The corpus lists Riblet's forthcoming work without a theorem statement. Report file: this report
