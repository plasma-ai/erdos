---
name: problems/distance_problems/E0132/claims/evidence/verify/second_reader_theorem_repairs/report
title: "Second reader's report on three steps of Mansfield and Passant's proof"
desc: |
  The report of 2026-12-05 of a second reader on three counting steps in the
  printed proof of Theorem 1.6 of Mansfield and Passant and on their repairs:
  verdict FAILS for each printed step and STANDS for each repair.
created: 2026-12-05T05:08:43Z
updated: 2026-12-05T05:08:43Z
---

***

VERDICT: FAILS STANDS FAILS STANDS FAILS STANDS

### Text and conventions

In Mansfield and Passant, *A Structural Theorem for Sets With Few Triangles* (arXiv:2206.09740v2), the quotations at A and B match p. 8, and the quotation at C matches p. 13, including its use of $\theta T(z)$. Lemma 3.1 is quoted accurately on p. 7. The summaries of Theorem 1.6 and Proposition 5.2 agree with pp. 4 and 13. The proposition imposes its richness hypothesis on every member of $S$.

Write $N=|P|>0$. Pages 3 and 5 define $k$-rich by equality. The group energy on p. 3, equation (1) on p. 5, and the six-tuple definition and $\binom{k}{3}$ count on p. 5 are as reported. The indicator on p. 7 and the quotient multiplicity on p. 8 have the stated meanings. Equation (4) is on p. 6 and starts at $k=3$. Page 5 defines $S_{\ge k}(P)$ as the full set. In proving Lemma 2.1, p. 6 explicitly restricts to $2\le k\le N$ to ensure finiteness. Lemma 3.1 says “a set” and gives no lower cutoff in its statement. Even if one carries the p. 6 restriction forward, it concerns the factors in $S$. Their quotients can have just one overlap.

### A. Change of variables

The printed change of variables drops a condition, so its equality fails.

Fix $\theta,\phi\in S$. After substituting $p'=\theta p$, the contribution of this pair is
\[
\sum_{p'\in P}\mathbf 1_P(\theta^{-1}p')\,\mathbf 1_P(\phi\theta^{-1}p').
\]
Dropping the first indicator gives the printed right side after summing over the pair. Equivalently, the proposed map on triples is injective because the image triple recovers $p=\theta^{-1}p'$. For $P=\{0,\ldots,40\}$ and $S=\{\tau\}$ with $\tau(w)=w+1$, exactly $p=0,\ldots,39$ contribute on the left. On the right $\tau\tau^{-1}$ is the identity and all 41 points contribute. The strict inequality persists for the full $S_{\ge40}(P)$ because the pair $(\tau,\tau)$ still gives a strict excess and every other pair gives a nonnegative excess.

Write $s=|S|$, $U=SS^{-1}$ and $r(u)=r_{SS^{-1}}(u)$. Cauchy–Schwarz followed by the injection gives $k^2s^2\le N\sum_{u\in U}r(u)\nu(u)$. This is the inequality used in the next line of the proof.

### B. The Hölder factor

The printed proof misidentifies the sum after Hölder and gives a bound that can fail.

The three point variables range independently over $P$, so the sum before the cube root is $B=\sum_{u\in U}\nu(u)^3$. The binomial weight on p. 5 selects three distinct points without order. Here the triples are ordered, points may repeat, and a six-tuple is counted once for each realizing $u\in U$. Take $P=\{0,1\}$, $k=1$, and let $S$ be the cyclic group of $m$ rotations about $0$. Then $U=S$. The identity has two overlaps and every other rotation has one. The all-zero six-tuple is counted $m$ times, and $B=8+(m-1)=m+7$ with $N=2$ fixed. Also $r(u)=m$ throughout $U$, so $E(S)=m^3$. Lemma 3.1 at $k=1$ would require $m\le 2^7 C$ for every $m$.

The uniform bound on $B$ can fail even at $k=2$. Let $V$ consist of $m$ numbers of modulus one in $\mathbb Q(i)$, for instance $(1+ij)/(1-ij)$ for $0\le j<m$, which are distinct and include $1$. Take a common denominator $D$ and let $Q=\{(a+ib)/D:1\le a,b\le D,\ a,b\in\mathbb Z\}$, of size $n=D^2$. Choose a set $X$ of $n$ points on the unit circle algebraically independent over $\mathbb Q(i)$, possible by avoiding a countable set at each choice. Put
\[
P=\{0\}\cup X\cup Q\cup(Q+V),\qquad
S=\{g_{q,v,x}(w)=q+(v/x)w:q\in Q,\ v\in V,\ x\in X\}.
\]
Here $N=O(n)$ with an absolute constant because $Q+V$ lies in the grid of mesh $1/D$ in $[-1,2]^2$. Every motion sends $0,x$ to $q,q+v$, so take $k=2$. For $x\ne y$, the product $g_{q',v,y}g_{q,1,x}^{-1}$ sends $q$ to $q'$ with multiplier $\alpha=vx/y$. Algebraic independence gives $mn(n-1)$ distinct such multipliers, all outside $\mathbb Q(i)$. For fixed $\alpha$, the $n^2$ offsets $q'-\alpha q$ are distinct, since a collision with different $q$ would express $\alpha$ as a ratio of grid differences. Each resulting product has an overlap. Thus $B\ge mn(n-1)n^2$, and $B/N^4$ is unbounded as $m$ increases.

**The repair.** Put $U_v=\{u\in U:\nu(u)\ge v\}$. The quotient map from $S^2$ onto $U$ gives $|U_1|\le |U|\le s^2$. For $2\le v\le N$, (1) gives $|U_v|\le GN^3/v^2$. Telescoping each cube yields
\[
B=\sum_{v=1}^N\bigl(v^3-(v-1)^3\bigr)|U_v|
 \le s^2+\sum_{v=2}^N 3v^2\,GN^3/v^2
 \le s^2+3GN^4.
\]
Only the first layer uses the cardinality of $U$. In particular, if $s\le bN$ for fixed $b$, then $B\le b^2N^2+3GN^4$. The order-$N^4$ bound holds in Theorem 1.6's linear range, although the identification with triangle energy still fails there. For a regular even $N$-gon, its rotation group and its index-two subgroup give cubic sums $N^4$ and $N^4/2$ for the same $P$, since every rotation has $N$ overlaps.

Hölder with exponents $3/2$ and $3$, followed by cubing, gives $k^6s^6\le N^3(\sum_U r^{3/2})^2B$. Cauchy–Schwarz gives
\[
\left(\sum_U \sqrt r\,r\right)^2\le
\left(\sum_U r\right)\left(\sum_U r^2\right)=s^2E(S).
\]
The two sums count ordered pairs and pairs of equal quotients respectively. Dividing for $s>0$ gives exactly
\[
E(S)\ge\frac{k^6s^4}{N^3(s^2+3GN^4)}.
\]
The empty set satisfies the bound trivially.

**Range of Lemma 3.1.** Its stated energy inequality holds with an absolute constant for every $2\le k\le N$. Indeed, (1) gives $s\le GN^3/k^2$, and $E(S)\ge r(\mathrm{id})^2=s^2$. If $k^2\le N$, then $k^6s^4/N^7\le G^2(k^2/N)s^2\le G^2E(S)$. If $k^2\ge N$, then $s\le GN^2$ and the repaired inequality gives $k^6s^4/N^7\le(G^2+3G)E(S)$. Thus $G^2+3G$ works throughout. The cyclic example disproves the extension to $k=1$. For $k>N$ only the empty set qualifies.

### C. Distinct edges in the rotation coset

The printed proof can count the center edge once per motion, so its claimed lower bound on distinct edges fails.

Take the $d\ge3$ vertices of a regular polygon and its center $z=0$, with $\theta$ the identity and $S$ the $d$ rotations preserving the polygon about $0$. Each rotation sends all $d+1$ points into $P$. Each vertex reaches all $d$ vertices, and the center reaches only itself. Including loops, this gives $d(d+1)$ incidences and $d^2+1$ edges. For instance, $d=3$, $C_1=1$, $C_2=3/4$ gives ten edges where the printed count requires twelve.

For $\theta(w)=e^{i\alpha}w+t$, the p. 14 formula gives the image of $p$ as
\[
\theta(z)+e^{i(\alpha+\vartheta)}(p-z),\qquad 0\le\vartheta<2\pi.
\]
At $p=z$ the orbit is the singleton $\{\theta(z)\}$. For each $p\ne z$ this parametrizes the circle of center $\theta(z)$ and positive radius $|p-z|$ exactly once. This calculation uses $\theta(T(z)\cap SE_2(\mathbb R))$ as specified in Proposition 5.2. The literal affine coset $\theta T(z)$ in the graph sentence also allows dilations, so one should take the edges witnessed by the rigid motions.

Each of the $H$ chosen motions has at least $k-1$ incidences with source different from $z$. For each such source the targets are distinct across motions, and different sources give different directed edges. Averaging gives a noncentral source with at least $H(k-1)/N$ targets whenever $H(k-1)>0$. In the proposition's notation,
\[
\frac{H(k-1)}N\ge C_2(C_1N-1)\ge \tfrac12 C_1C_2N
\qquad (N\ge 2/C_1).
\]
Thus the circle conclusion stands as stated for large $N$. Once a linear out-degree exceeds one, its vertex automatically differs from $z$. That observation justifies the last use of Lemma 5.3 once the degree bound has been established. It does not establish the degree bound from the printed edge count. For $1\le N<2/C_1$, a circle through one point also suffices if $C_3$ is reduced to $C_1\min(C_2,1)/2$.

### Hypotheses and constants for Theorem 1.6

The literal p. 4 hypotheses give exactly $C_1N$ motions and exactly $C_2N$ overlaps each, with the corresponding integrality requirements. The later discussion on p. 4 already uses “at least” for the number of motions. The repaired argument supports **at least $\lceil C_1N\rceil$ motions, each with at least $\lceil C_2N\rceil$ overlaps**.

In the theorem's notation take $a_0=\min(C_1,1)$, retain $s=\lfloor a_0N\rfloor$ motions, and set $k=\lceil C_2N\rceil$. Feasibility gives $C_2\le1$ for nonempty $P$. For $N\ge2/a_0$, the retained size satisfies $a_0N/2\le s\le N$. Using $k\ge C_2N$ and $s^2\le N^4$ in the repaired bound gives
\[
\frac{E(S)}{s^3}\ge\frac{C_2^6}{1+3G}\frac{s}{N}
 \ge \frac{a_0 C_2^6}{2(1+3G)}=\eta .
\]
If $V,H$ are the largest vertical and nonvertical coset intersections, Theorem 4.1 on p. 9 now gives $\eta\le K(\sqrt{V/s}+H/s)$ with $K$ absolute. Hence $V/s\ge(\eta/(2K))^2$ or $H/s\ge\eta/(2K)$. Either intersection is a fixed fraction of $N$ when its alternative occurs. Equations (10) and (13) on pp. 10–11 both use lower bounds on richness. In the rotation-coset case with $H\ge bN$, the subsequent estimates use $H(k-1)^2$ for multiplicative energy and $H(k-1)/N$ for circle points. A common sufficient threshold for the checked estimates is
\[
N\ge N_0=\left\lceil\max\{2/a_0,\,2/C_2\}\right\rceil ,
\]
which gives $k-1\ge C_2N/2$. Here $G$ is absolute, and $\eta$, the coset fraction and the resulting bounds depend only on $C_1,C_2$ and absolute constants. Bounded nonempty sizes below $N_0$ can also be included by reducing the theorem's constants, since a circle through one point and the diagonal bound $E_\times(P-t)\ge N^2$ suffice there.

**Scope.** I took the Guth–Katz bound and Theorem 4.1 as given. I checked Section 2 only for the cited definitions, displays and range of $k$. I did not check its few-triangles argument or Lemma 2.1, the Section 5.2 line alternative and its Balog–Szemerédi–Gowers and Green–Ruzsa steps, or the result on Problem 132.
