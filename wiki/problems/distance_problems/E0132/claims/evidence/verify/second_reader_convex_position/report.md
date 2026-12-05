---
name: problems/distance_problems/E0132/claims/evidence/verify/second_reader_convex_position/report
title: "Second reader's report on rare distances in convex position"
desc: |
  The report of 2026-12-05 of a second reader on Plasma AI's two results on
  Problem 132 in convex position: Result 1 repaired, with repairs to the proof
  of Theorem 1.6 of Mansfield and Passant that it uses, and Result 2 stands.
created: 2026-12-05T05:08:43Z
updated: 2026-12-05T05:08:43Z
---

***

VERDICT: REPAIRED STANDS

### 1. Mansfield–Passant, Theorem 1.6, pp. 3–5. Statement and the interpretation of richness

For finite \(P\subset\mathbb R^2\), put \(N=|P|\) and \(\nu(g)=|P\cap gP|\). The printed hypothesis is a set of \(C_1N\) actions in \(SE_2(\mathbb R)\), each \(C_2N\)-rich, for positive constants \(C_1,C_2\). The alternatives are

- \(E_+(P)\ge C_3N^3\). A line contains \(\Omega(N^\sigma)\) points for some \(0<\sigma\le1\), and parallel lines each containing \(\Omega(N^\sigma)\) points cover a positive proportion of \(P\).
- For some \(t\in\mathbb R^2\), \(E_\times(P-t)\ge C_4N^3\), and a circle contains \(\Omega(N)\) points of \(P\).

These energies count ordered equal sums and ordered equal complex products, respectively. The paper defines “\(k\)-rich” by equality. Lemma 3.1, Corollary 3.2 and the proof of Proposition 4.3 use \(\nu(g)\ge k\). The proof supports **at least** \(C_1N\) distinct motions with **at least** \(C_2N\) overlaps, with constants depending only on \(C_1,C_2\). Direct motions are \(z\mapsto az+b\), \(|a|=1\), including translations and the identity. Result 1 needs repairs to the proof of this implication. Result 2 uses two estimates from the paper directly and does not need Theorem 1.6. Markdown line references below are to the corpus directory `wiki/research/erdos_132/` unless otherwise specified. Mansfield–Passant v2 (the paper supplied with the entry; no file of it is held)

### 2. Mansfield–Passant, Lemma 3.1 and Corollary 3.2, pp. 7–8. Two counting steps need repair

The three properties printed in Corollary 3.2 are \(|S|\ge N/(3M)\), overlap at least \(N/(3GM)\) throughout \(S\), and \(E(S)\ge |S|^3/(3GM)^7\), where \(M\) is the triangle constant and \(G\) the Guth–Katz constant. Only size, richness and normalized energy are used afterwards.

Write \(a_0=\min(C_1,1)\), take \(s=\lfloor a_0N\rfloor\) of the motions, and put \(k=\lceil C_2N\rceil\). For \(N\ge2/a_0\), \(a_0N/2\le s\le N\). The case \(C_2>1\) is vacuous. Put \(r(u)=\#\{(g,h)\in S^2:hg^{-1}=u\}\), so \(\sum r=s^2\), \(\sum r^2=E(S)\). Cauchy–Schwarz on the common source gives
\[
 k^2s^2\le N\sum_{p\in P}\sum_{g,h\in S}1_P(gp)1_P(hp)
             \le N\sum_u r(u)\nu(u).
\]
The change of variables on p. 8 prints equality between the common-source sum and the quotient sum. It drops \(g^{-1}p'\in P\). For \(P=\{0,\ldots,40\}\) and \(S=\{z\mapsto z+1\}\), the two sums are 40 and 41.

The identification of the Hölder factor \(\sum_{u\in SS^{-1}}\nu(u)^3\) with triangle energy on p. 8 is wrong. The sum includes repeated points, and a quotient can have just one overlap. The paper's equation (1), Guth–Katz Proposition 2.5, says that for **every** planar \(N\)-point set and integer \(2\le v\le N\), the number of positively oriented rigid motions with \(\nu\ge v\) is at most \(GN^3/v^2\), with \(G\) absolute. At \(v=1\) there can be infinitely many, as the rotations about 0 acting on \(\{0,1\}\) illustrate. Every nonidentity rotation in this family has overlap exactly one. On the finite quotient set the layer sum gives
\[
 \sum\nolimits_u\nu(u)^3
 \le s^2+\sum_{v=2}^N [v^3-(v-1)^3]GN^3/v^2
 \le s^2+3GN^4 .
\]
Hölder and \((\sum r^{3/2})^2\le s^2E(S)\) now give
\[
 E(S)\ge \frac{k^6s^4}{N^3(s^2+3GN^4)}
       \ge \eta s^3,\qquad \eta=\frac{a_0 C_2^6}{2(1+3G)} .
\]
This replaces the invocation of Lemma 3.1 in the required linear-size range. Corollary 3.2's few-triangle premise has supplied no other information. Guth–Katz, Proposition 2.5 (the published paper; no file of it is held)

### 3. Mansfield–Passant, §§4–5, pp. 9–16. Cosets and the center exception

The printed Theorem 4.1 of Petridis–Roche-Newton–Rudnev–Warren applies to finite \(S\subset\mathrm{Aff}(\mathbb C)\). If vertical complex lines contain at most \(V\) elements and nonvertical ones at most \(H\), then
\[
 \max(E(S),E^*(S))\le D\bigl(\sqrt V\,s^{5/2}+Hs^2\bigr)
\]
for absolute \(D\). The two energies count \(g_1g_2^{-1}=g_3g_4^{-1}\) and \(g_1g_2=g_3g_4\), respectively. Our direct motions form such a set. Taking the actual maxima gives \(V\ge(\eta/(2D))^2s\) or \(H\ge\eta s/(2D)\).

On a vertical line \(a\) is fixed. Each of the \(V\) intercepts has at least \(k\) representations in \(P-aP\). The mixed additive energy is at least \(Vk^2\) and at most \(E_+(P)\) by Cauchy–Schwarz on difference multiplicities. Proposition 4.3 prints richness fraction cubed in its first conclusion and proves the stronger square, consistent since the fraction is at most one.

A nonvertical line has equation \(b=y-ax\), so all its motions send \(x\) to \(y\). Each multiplier is distinct. Delete the possible match \(x\mapsto y\) once per motion. Each remaining ratio \((q-y)/(p-x)=a\) is nonzero and has at least \(k-1\) representations for that motion. On the nonzero shifted sets, equality of two such ratios rearranges to equality of a ratio within each set. Cauchy–Schwarz gives \(\max(E_\times(P-x),E_\times(P-y))\ge H(k-1)^2\). This restriction also fixes the zero-numerator issue in the ratio calculation on pp. 11–12.

**Proposition 5.2's directed-edge count is wrong as an exact lower bound.** Take the \(d\) vertices of a regular polygon and its center, and the \(d\) rotations. There are \(d(d+1)\) action incidences but only \(d^2+1\) distinct directed edges. The orbit of the center in Lemma 5.3 is a singleton. After deleting that root there are at least \(H(k-1)\) incidences. For fixed \(p\ne x\), the images \(y+a(p-x)\) are distinct and lie on the positive-radius circle of radius \(|p-x|\) about \(y\). Some such circle contains at least \(H(k-1)/N\) points. Lemma 5.1's coset identity follows by taking any member of its nonempty intersection. For \(N\ge\max(2/a_0,2/C_2)\) one may use \(C_3=(\eta/(2D))^2a_0 C_2^2/2\) in the vertical case, \(C_4=\eta a_0 C_2^2/(16D)\) and circular fraction \(\eta a_0 C_2/(8D)\) in the nonvertical case. Bounded smaller orders can be absorbed by reducing the constants, using \(E_+(P)\ge N^2\) and a line through a point.

The unused line conclusion in §5.2 also requires only cubic additive energy. For finite subsets of an abelian group, the printed Balog–Szemerédi–Gowers theorem gives \(|P'|\ge cN,\ |P'+P'|\le C N\) from \(E_+(P)\ge\alpha N^3\), with \(c,C\) depending only on \(\alpha\). The printed Green–Ruzsa theorem for doubling \(K\) gives a coset progression of rank at most \(C_5K^4\log(K+2)\) and size at most \(\exp(C_5K^4\log^2(K+2))|P'|\). Here \(K=C/c\) works, and the finite subgroup of \((\mathbb R^2,+)\) is trivial. On p. 15 the lower bound for the longest progression side follows from \(\Lambda\ge |P'|\), where \(\Lambda\) is its size. The upper bound \(\Lambda\le C_6N\) alone gives no such lower bound. With rank \(d\ge1\), at most \(O_\alpha(N^{1-1/d})\) parallel slices suffice. Merge slices on the same geometric line before (19). For example, \(\{0,1,2,3\}+\{0,4,8\}\) is proper and its three slices are collinear. The largest actual line has occupancy \(w\gg_\alpha N^{1/d}\). Its sum with each occupied parallel line lies on a distinct line and contributes at least \(w\) sums. Lines of occupancy below \(w/(2K)\) thus contain at most \(|P'+P'|/(2K)\le |P'|/2\) points altogether. Take the entire initial segment above the cutoff, fixing the printed “minimal” index. Rank zero only allows bounded \(N\). This verifies the dependency through §5.3.

### 4. `motion_incidence.md` 102–136. The convex exclusion is correct

For nonzero \(v\), rotate it to \((a,0)\), \(a>0\). Both vertices of a representing segment are extreme points, hence the endpoints \(\ell(y),u(y)\) of that horizontal section. This includes supporting horizontal sides. A height supplies at most one ordered pair. The functions \(u,-\ell\) are concave. At three representing heights \(y_1<y_2<y_3\), their sum equals \(a\) at both endpoints and at the interior height. Equality on the chord of a concave function at an interior point forces affinity on the whole interval. Both summands must attain equality with their own chords, so the middle endpoints lie inside boundary segments. This contradicts extremality. Thus \(r(v)\le2\) for \(v\ne0\), \(r(0)=m\), and \(E_+(C)\le m^2+2m(m-1)=3m^2-2m\). This excludes \(C_3m^3\) for \(m>3/C_3\). For every \(\alpha,\beta>0\), \(\alpha m\) distinct direct motions of overlap at least \(\beta m\) therefore force a circle with \(c_{\alpha,\beta}m\) vertices for \(m\ge m_0(\alpha,\beta)\).

### 5. `short_incident_inverse.md` 61–158. Pinned intervals and deletion are correct

The chain lemma fixes \(B,\alpha>0\) and integer \(s\ge1\). Its hypotheses are a strictly convex ordered \(m\)-vertex chain \(C\subset A\) with edge directions in one sector of width at most \(\pi/3\), \(q(A)\le Bm\), at most \(s-1\) positive distances **of \(C\)** below \(r>0\), and \(E\ge\alpha m\) distinct ordered length-\(r\) anchors in \(C\times A\). Its conclusion is \(c m\) vertices of \(C\) on one circle for \(m\ge m_0\), with \(c,m_0\) depending only on \(B,\alpha,s\).

A forward chord is a sum in the same convex cone as the edges. Projection on its unit direction bounds the next norm increment below by half the next edge length. Thus for \(0\le i<j<k\le m-1\),
\[
 |p_k-p_i|-|p_j-p_i|\ge\tfrac12\sum_{t=j}^{k-1}|p_{t+1}-p_t|.
\]
Reversing the chain negates the sector and proves the backward version. The first and last pinned lengths in a half-open interval of width \(r\) differ by strictly less than \(r\). Each side therefore spans arc length \(<2r\). Starting at its first occupied parameter, four half-open intervals of width \(r/2\) suffice.

Altman's theorem on printed p. 149 gives at least \(\lfloor d/2\rfloor\) distinct intervertex distances for every plane convex \(d\)-gon. Each selected subset of \(d\ge3\) vertices is such a polygon and has diameter \(<r\). Hence \(d\le2s-1\). A singleton satisfies this directly. Two vertices give one smaller distance and require \(s\ge2\). Together the two sides give \(M=8(2s-1)\le16s\), also allowing \(20s\). Altman, p. 149 (no file of the paper is held)

Take \(T=\lceil12MB\rceil+1\). There are at most \(q/(T+1)\le q/T\) bins containing more than \(T\) distances and at most \(3q/T\) enlarged indices. Count \(x=p\) under the collinearity rule, since the pinned bound counts positive lengths. The loss is at most \(3Mq/T+2\le m/4+2\), leaving \(m/2\) apices for \(m\ge8\). If \(|p-q_0|=r\), the two apex lengths differ by at most \(r\), so their floors after division by \(r\) differ by at most one, even at bin endpoints. The argument works for every \(q_0\in A\).

### 6. `short_incident_inverse.md` 160–272. From types to a circle, with the constants

There are at most \(q\cdot3T\cdot2\le6BTm\) ordered types. Cauchy–Schwarz on at least \(Em/2\) triangles gives at least \(\kappa E^2m\) ordered matches, \(\kappa=1/(24BT)\). An ordered pair of equal-length directed bases determines one direct motion. The two apex lengths and the determinant sign specify the image apex uniquely, including when the lengths agree. A base pair thus contributes at most \(\nu_C(g)\le m\). Pairs below \(\kappa m/2\) contribute at most \(\kappa E^2m/2\), leaving at least \(\kappa E^2/2\) qualifying pairs. A motion has at most \(E\) source anchors and hence at most \(E\) base pairs. The criterion applies with \(a=\kappa\alpha/2,\ b=\kappa/2\). Keeping the identity is valid. Dropping it allows \(a=\kappa\alpha/4\) once \(m\ge4/(\kappa\alpha)\).

For the degree bound, split the radius-\(r\) circle into six half-open arcs of width \(\pi/3\). Chords from the first point to successive points in one arc are distinct and \(<r\), giving at most \(s\) points per arc when \(A\) has at most \(s-1\) smaller distances. The bound \(6s\) uses no convexity. In a convex polygon the directed boundary edges turn in cyclic order. Group vertices by the half-open sector of their outgoing edge, starting at a sector boundary in the cyclic list. Twelve sectors of width \(\pi/6\) give disjoint consecutive chains, and each internal edge belongs to its chain's sector. One or two vertices use one chain.

Consequently for every fixed \(B,\alpha>0,\ s\ge1\) integral, if \(q(A)\le Bn\) and a strictly convex subset touches at least \(\alpha n\) unordered edges of a distance of rank at most \(s\), a circle contains \(cn\) points for \(n\ge n_0(B,\alpha,s)\). Indeed, orient from the subset, using both orientations for an internal edge. With \(J=12\), one chain has \(E\ge\alpha n/J\), \(m\ge\alpha n/(6sJ)\), \(B'=6sJB/\alpha\) and \(\alpha'=\alpha/J\). Its circular fraction multiplied by \(\alpha/(6sJ)\) is a fraction of the full set. These steps are correct.

### 7. `short_incident_inverse.md` 274–307. Uniformity in the exceptional set

The pair budget gives \(R+(n+1)(q-R)\le\binom n2\), so \(q-R\le\lfloor n(n-1)/(2(n+1))\rfloor<n/2\). Under \(R\le K\), \(q\le n/2+K\le n\) for \(n\ge2K\). Put \(s=K+1\) and take \(\delta=1/(12s)\). If \(b\le\delta n\), some covering set has at least \((n-b)/L\) vertices. Once this is at least \(2s\), Altman's bound (or the two-point case) ensures that the first \(s\) distances exist. One is rich. At most \(6sb\le n/2\) of its more than \(n\) edges touch omitted points, so one covering set touches at least \(n/(2L)\) edges. Overlaps in the cover preserve this lower bound. Apply finding 6 with \(B=1,\alpha=1/(2L)\). In the strictly convex case one can take \(\alpha=1\), and in the full-cover case \(1/L\). Writing \(c_*\) for the resulting circular fraction, the contradiction is \((c_*n-1)/2-C_{c_*}n^{2/3}>K\) by finding 10. The last inequality holds, for example, once \(n\ge(4C_{c_*}/c_*)^3\) and \(n>(4K+2)/c_*\). All thresholds depend only on \(K,L\). The uniform claim and all three sequence claims follow independently of Result 2.

### 8. `circle_incidence.md` 54–140. Irreducibility, coincidence and its exceptions

On \(\mathbb T=\mathbb R/(2\pi\mathbb Z)\), for \(\cos(y-v)=a\cos(x-u)+b\) take \(a>0,\ (a,b)\ne(1,0)\). The base curve is empty for \(|b|>1+a\), a singleton for equality, and otherwise contains a real arc. Empty curves contribute zero. The assertion about coincidence multiplicity concerns nonempty curves. For example \(a=1/4,b=15/8\) gives the same empty real set for every translate. These parameters actually arise from radii 1 and 4 and anchor radius 1. Singleton translates have distinct locations.

With \(X=e^{ix},Y=e^{iy}\), the unshifted Laurent equation times \(2XY\) is \(F=XY^2-(aX^2+2bX+a)Y+X\). Its discriminant is the product of \(aX^2+2(b-1)X+a\) and \(aX^2+2(b+1)X+a\). Their difference is \(4X\) and their nonzero constant terms exclude a common root. A square in \(\mathbb C(X)\) thus requires both discriminants to vanish, giving \((b-1)^2=a^2=(b+1)^2\), hence \(b=0,a=1\). At that excluded value \(F=(Y-X)(XY-1)\). In all allowed cases the quadratic is irreducible over \(\mathbb C(X)\) and primitive over \(\mathbb C[X]\). Rescaling \(X,Y\) preserves this.

Bézout's inequality bounds the number of intersections of two complex projective plane curves without a common component by the product of their degrees. The distinct irreducible cubics here give at most nine, also on the real torus. A common real arc forces the same cubic. Comparing opposite Laurent coefficients gives a common scalar \(\pm1\). The constant coefficient fixes \(+1\) if \(b\ne0\). The only extra coincidence for \(b=0\) is \((u,v)\mapsto(u+\pi,v+\pi)\). The equation in the parameter torus through \((x,y)\) is the same translated cosine equation. Thus at most nine parameter pairs pass through two distinct points except for simultaneous antipodes when \(b=0\). This exception is real. With \(a=2,b=0\), infinitely many parameters satisfying \(\cos v=2\cos u\) give curves through both \((0,0)\) and \((\pi,\pi)\).

### 9. `circle_incidence.md` 142–253. The incidence and overlap bounds are correct

Cut both angular coordinates away from the finite point set. Each curve meets a cut in at most two points. For an explicit arc count, also split at \(x=u,u+\pi\) and \(y=v,v+\pi\) for that curve. This discards at most eight incidences per curve. In each of at most nine open rectangles both cosines are strictly monotone and the solution is one simple graph over an interval, if present. This also handles singular and turning points. For \(p\) points and \(d\) distinct curves, joining consecutive points gives at least \(I-17d\) edges. With the antipodal exception removed, each pair of vertices has multiplicity at most nine. A simple subgraph keeps at least \((I-17d)/9\) edges. Different curves meet at most nine times and arcs on one curve have disjoint interiors. Separating multiple intersections inside small disks gives crossing number at most \(9\binom d2\).

For a simple graph with \(e\ge4p>0\), use a crossing-minimal drawing without adjacent-edge crossings. Deleting at most one edge per crossing gives \(e\le3p+\mathrm{cr}\). Independent vertex sampling with \(z=4p/e\) gives \(z^2e\le3zp+z^4\mathrm{cr}\), hence \(\mathrm{cr}\ge e^3/(64p^2)\). The \(e<4p\) case contributes the linear term. If \(b=0\), keeping one present member of each antipodal pair preserves at least half the incidences. These estimates give (7), for example with \(128(p^{2/3}d^{2/3}+p+d)\). The citation at lines 192–198 is dispensable. The version correction in the entry put to the reader, lines 217–219 identifies Pach–de Zeeuw v4 Theorem 2.3 as the incidence theorem and 2.1 as Bézout.

For finite nonempty \(U,V\subset\mathbb T\), put \(u=|U|,v=|V|,d_U=|U-U|,d_V=|V-V|\). Each of the \(E\) cosine solutions and each \((s,t)\in U\times V\) gives a point \((x-s,y-t)\) on the translate indexed by \((-s,-t)\). Given the incidence and the parameter pair the original solution is unique. Each incidence has at most two parameter pairs, so \(I\ge Euv/2\). Apply (7) with \(p=d_Ud_V,\ d\le uv\). This gives (8) with constant 256 multiplying
\[
 (d_Ud_V)^{2/3}(uv)^{-1/3}+d_Ud_V/(uv)+1 .
\]
For translates of an \(m\)-element \(B\) with \(|B-B|\le Km\), the expression is at most \(K^{4/3}m^{2/3}+K^2+1\). Both the signs of the shifts and the factor \(1/2\) are accounted for.

### 10. `circle_incidence.md` 255–476. Positive circular fraction theorem, including the center

Fix \(0<c\le1\) and use all \(m\ge cn\) points of the anchor circle, centered at 0 with radius \(R_0>0\) and angular set \(B\). For \(q\le n\), the squared-distance set with zero has \(Q=q+1\le n+1\) elements. The chord formula gives \(|B-B|\le2Q\le(4/c)m\). Each noncentral point \(\rho e^{i\phi}\) sees at least \(m/2\) squared distances on the anchor. Equality with a pin at \(\sigma e^{i\psi}\), \(\rho\ne\sigma>0\), gives (11) with \(a=\rho/\sigma,\ b=(\sigma^2-\rho^2)/(2R_0\sigma)\). Finding 9 bounds the common values by \(O_c(m^{2/3}+1)\). If \(J_c=\lceil4/c\rceil\) positive radii occurred, the union of one spectrum per radius would have size at least
\[
 J_cm/2-\binom{J_c}{2}O_c(m^{2/3}+1)\ge2n-O_c(n^{2/3})>n+1
\]
for large \(n\). Thus the number \(k\) of positive radii is \(<J_c\). All constants here depend only on \(c\).

For each angular set \(B_i\), \(|B_i-B|\le2Q\le Km\) with \(K=4/c\), by the distance formula with two positive radii. A maximal disjoint family of \(x-B\), \(x\in B_i\), has at most \(K\) members. Intersection with a chosen translate gives \(B_i\subset X_i+B-B\). Set \(X=\bigcup X_i\), \(T=X-X+2B-2B\). Every \(B_i-B_j\subset T\).

Petridis v3, Theorem 1.2 (Ruzsa), p. 2, states for finite sets \(U,V\) in an abelian group that \(|U+V|\le K|U|\) implies \(|rV-sV|\le K^{r+s}|U|\) for integers \(r,s\ge0,\ r+s>1\). The proof requires \(U\ne\varnothing\), which holds here. If empty sets were admitted literally, \(U=\varnothing,V=\{0\}\) would refute that wording. On p. 8 the same nonempty minimizing set \(Y\subset U\) from Theorem 3.1 has \(|Y+hV|\le K^h|Y|\) for every \(h\). Indeed, for \(K_0=|Y+V|/|Y|\le K\), adding a translate of \(Y\) with old part \(Y_0\) contributes at most \(|Y+V|-|Y_0+V|\le K_0|Y\setminus Y_0|\) new elements after adding \(V\) (Proposition 2.1). Taking the preceding translates from \((h-1)V\) gives the induction. Ruzsa's triangle inequality gives \(|Y||rV-sV|\le |Y+rV||Y+sV|\). Here \(U=B,V=-B\) in the abelian angle group, and \((r,s)=(2,2),(4,4)\). Hence \(|2B-2B|\le K^4m,\ |4B-4B|\le K^8m\), \(m\le|T|\le|X|^2K^4m\) and \(|T-T|\le|X|^4K^8m\). The lower bound uses \(B-B\subset T\), and \(|X|\le kK\). Torsion is allowed. Petridis v3 (the paper supplied with the entry; no file of it is held)

There are \(k(k+1)/2\) unordered radius types \(1\le i\le j\le k\). For \(u=R_i^2+R_j^2,v=2R_iR_j\), \(u\pm v=(R_i\pm R_j)^2\) recovers the unordered pair of positive radii. Two different types thus give a nonexcluded relation (19) with coefficients \(v_\tau/v_\upsilon,(u_\upsilon-u_\tau)/v_\upsilon\). Finding 9 on \(T\times T\) bounds their common squared values by \(O_c(n^{2/3})\). Sum over pairs of types and discard also at most \(k\) center-incident values. A remaining positive distance has at most \(|B_i|\) unordered realizations on one circle, or at most \(2\min(|B_i|,|B_j|)\le n\) across two. Both follow from degree at most two. Thus \(R(A)\ge q-C_cn^{2/3}\) when \(q\le n\). Pinning on the anchor gives \(q\ge(m-1)/2\). When \(q>n\) the pair budget gives \(R>q-n/2>n/2\). Enlarging \(C_c\) for the bounded initial range proves, for every \(n\ge1\),
\[
 R(A)\ge (m-1)/2-C_cn^{2/3}.
\]

### 11. `weighted_circle_energy.md` 14–164. The \(7/8\) threshold and (9) are correct

Choose a largest circle, of size \(m\), and write \(n_i=|B_i|\) on the \(k\) occupied positive radii about its center. Write \(a_r\) for unordered anchor pairs and \(e_r=m_A(r)-a_r\). For ordered \(1\le i,j\le k\) with \((i,j)\ne(1,1)\), equality of squared chords gives the cosine coefficients \(R_0^2/(R_iR_j)\) and \((R_i^2+R_j^2-2R_0^2)/(2R_iR_j)\). The excluded pair would force \(R_i=R_j=R_0\). Empty relations contribute zero. Use \(mn_i\) points and \(mn_j\) curve parameters in (7), including the possible coincidence factor two. Then
\[
 E_{ij}\le256\bigl[m^{4/3}(n_in_j)^{2/3}+m(n_i+n_j)\bigr].
\]
The ordered sum counts each positive noncentral coincidence four times and can include zero-length pairs. Center pairs contribute at most \(mn\) since \(a_r\le m\). With \(\sum n_i^{2/3}\le k^{1/3}n^{2/3}\), (2) and (3) follow in the explicit forms
\[
 (n+1-m)\bigl[\tbinom m2-mR(A)\bigr]
 \le \sum_r a_re_r
 \le 64m^{4/3}k^{2/3}n^{4/3}+128mkn+mn .
\]
Indeed every rich anchor length has \(e_r\ge n+1-m\). For \(m\le n/2\), division gives (4) with \(C_0=256\) multiplying \(m^{1/3}k^{2/3}n^{1/3}+k+1\).

Here \(Q=q+1,\ H=2Q/m\ge1\). The pinned intersection bound is \(C_1(H^{4/3}m^{2/3}+H^2)\), for example \(C_1=512\). With \(J=\lceil2H\rceil\le3H\), the leading union term \(Jm/2\ge2Q\). The pairwise loss divided by \(Q\) is at most \(9C_1(H^{7/3}m^{-1/3}+H^3/m)\). It is strictly below one for \(m\ge C_2H^7\), for example \(C_2=[36(C_1+1)]^3\). This size condition is exactly \(m^8\ge2^7C_2Q^7\). Hence \(k<J,\ k<2H\), and maximality gives \(n\le km+1\le4Q+1\). In (4) the error becomes \(O(Q/m^{1/3}+Q/m+1)\). Under \(m\ge C Q^{7/8}\), the leading error divided by \(m\) is \(O(Q/m^{4/3})=O(C^{-4/3}Q^{-1/6})\). Increasing absolute \(C\) makes the entire error at most \(m/4-1/2\). For \(m>n/2\), finding 10 with the **fixed** fraction \(1/2\) gives the same conclusion for large \(n\), and increasing \(C\) excludes the finite remaining orders. Thus a circle meeting the threshold forces \(R(A)\ge m/4\), including for an originally specified smaller anchor. For \(q\le n\), the largest circle has size at most \(C(q+1)^{7/8}+4R(A)\ll n^{7/8}+R(A)\), as used in (9).

### 12. `moving_frames.md` 31–97 and `quantitative_short_incidence.md` 42–71. Unrestricted family size in (3)

Let \(C\) be strictly convex with \(m\) vertices, at most \(h\) on any circle. Let \(S\) be a finite **set** of \(s\) distinct direct motions, each with \(\nu_C(g)\ge t\ge2\). For fixed unit multiplier \(a\), the squared representation counts in \(C-aC\) sum to at most \(E_+(C)\le3m^2\), so \(V\le3m^2/t^2\). On a line of maps \(g(x)=y\), deletion of \(x\) leaves at least \(t-1\) matches per map. For each other source the distinct images lie on one positive-radius circle. Thus \(H(t-1)\le mh\), giving \(H\le2mh/t\). Theorem 4.1 gives \(E(S)\ll(m/t)s^2(\sqrt s+h)\).

The common-source inequality in finding 2 followed by Cauchy–Schwarz gives \(t^4s^4/m^2\le E(S)\sum_{u\in SS^{-1}}\nu_C(u)^2\). At overlap one the sum costs at most \(s^2\). On \(2^i\le\nu<2^{i+1}\), \(1\le i\le\lfloor\log_2 m\rfloor\), it costs at most \(4Gm^3\) per level by Guth–Katz. Combining and canceling yields
\[
 t^5s^2\ll m^3\bigl(m^3\log(2m)+s^2\bigr)(\sqrt s+h).
\]
For \(s=O(m)\) this gives the earlier \(t^5s^2\ll m^6\log(2m)(\sqrt s+h)\), with the fixed size constant understood. An absolute upper constant for the unrestricted display is \(D_0=2D\max(1,4G/\log 2)\). The calculation is correct for nonintegral thresholds as well, by taking ceilings in the richness condition.

### 13. `quantitative_short_incidence.md` 73–158. Anchor multiplicity and the three exponents in (4)

Assume \(q(A)\le n\), \(r\) has rank \(j\ge1\), and \(E\le n\) distinct ordered anchors start on a narrow \(m\)-vertex chain as in finding 5. Write \(h\) for its largest circular subset. Then \(E\le6jm\). For \(m\ge8\), use \(M=20j,\ T=\lceil240jn/m\rceil+1\le242jn/m\). Deletion leaves at least \(m/2\) apices and \(6qT\le1452jn^2/m\) types. The resulting match count is at least \(E^2m^3/(5808jn^2)\), so \(P_0=E^2m^3/(6000jn^2)\) is valid. For \(m\le7\), \(E\le42j\) suffices.

For \(E>0\) put \(k=P_0/(2E^2)=m^3/(12000jn^2)\). The multiplicity \(f(g)\) of ordered anchor pairs satisfies \(\sum f=E^2,\ f(g)\le6j\nu_C(g)\), including at the identity. Indeed, there are \(\nu_C(g)\) possible source roots in \(C\cap g^{-1}C\), at most \(6j\) neighbors each, and one image per anchor. Motions below \(k\) cost at most \(P_0/2\) matches. If \(k<2\), \(m^3<24000jn^2\), so \(E\ll j^{4/3}n^{2/3}\). Otherwise take \(t=2^i k\), \(0\le i\le\lfloor\log_2(m/k)\rfloor\), with \(s_t\) generated motions in \([t,2t)\). Since \(f(g)\nu_C(g)\le6j(2t)^2\), (7) reads \(P_0/2\le24j\sum_t t^2s_t\).

With \(D_0\) from finding 12, if \(k^5\le4D_0m^3n\), then \(m^{12}\le4D_0\,12000^5j^5n^{11}\). This gives \(E\ll j^{17/12}n^{11/12}\), which also covers \(k<2\). Otherwise \(s_t\le E^2\le n^2,\ h\le n\), and the term \(D_0m^3s_t^2(\sqrt{s_t}+h)\) is at most \(t^5s_t^2/2\). Put \(\lambda=\log(2n)\). From \(t^5s_t^2\ll m^6\lambda(\sqrt{s_t}+h)\), taking the larger summand gives
\[
 s_t\ll m^4\lambda^{2/3}t^{-10/3}
           +m^3(h\lambda)^{1/2}t^{-5/2}.
\]
After multiplication by \(t^2\), the geometric ratios are \(2^{-4/3}\) and \(2^{-1/2}\), giving factors at most \((1-2^{-4/3})^{-1}\) and \((1-2^{-1/2})^{-1}\). Thus \(P_0\ll jm^4\lambda^{2/3}k^{-4/3}+jm^3(h\lambda)^{1/2}k^{-1/2}\). Substitution gives either \(E^6m^9\ll j^{10}n^{14}\lambda^2\) or \(E^4m^3\ll j^5n^6h\lambda\). Using \(m\ge E/(6j)\) proves the full estimate
\[
 E\ll j^{17/12}n^{11/12}
       +j^{19/15}n^{14/15}\lambda^{2/15}
       +j^{8/7}n^{6/7}(h\lambda)^{1/7}.
\]
All constants are absolute. Empty levels contribute zero, the half-open intervals handle equality at a dyadic endpoint, and \(E=0\) is immediate. No extra logarithm is needed.

### 14. `quantitative_short_incidence.md` 160–205 and `layers_and_obstructions.md` 74–77. Final bounds and small orders

For bounded \(R\le K\) and fixed \(j\), finding 11 gives \(h\ll_K n^{7/8}\) when \(q\le n\). In the third term of (4) the exponent is \(6/7+1/8=55/56\). All three terms are \(o(n)\). Truncating to \(n\) anchors on any chain would contradict (4) for sufficiently large \(n\). Summing over at most twelve chains gives the stated \(O_{K,j}(n^{55/56}\lambda^{1/7})\).

For the uniform result, \(R\ge\min(n/4,n^{7/8})\) suffices directly after reducing the constant. If all distances are rare, \(R=q\). For \(n\ge2\) use two distinct anchors. For each ordered pair of positive distances from them there are at most two circle intersections, so \(n\le2q^2+2\), and \(R+1\ge\sqrt{n/2}\). In the remaining case \(R<n/4,\ R<n^{7/8}\), the pair budget gives \(q\le n\). The first rich distance has rank \(j\le R+1\). Select exactly \(n\) of its unordered edges. Assign each once to a covered endpoint, one covering set containing it and one chain there. For a full cover some chain has \(n/(12L)\) or more anchors. Inserting this in the three terms of (4), with \(h\ll n^{7/8}\), gives respectively
\[
 n\ll L^{12}j^{17},\qquad n\ll L^{15}j^{19}\lambda^2,\qquad
 n\ll L^{56}j^{64}\lambda^8 .
\]
At least one holds. The last right side dominates for \(n\ge2\), since \(L,j,\lambda\ge1\). Taking the 64th root gives the claimed powers of \(L\) and \(\lambda\).

With \(b\) exceptions, \(6jb>n/2\) gives \(R+1\ge j>n/[12(b+1)]\). Otherwise at least \(n/2\) selected edges have a covered endpoint, giving \(E\ge n/(24L)\) on a chain. For instance, let \(A_4,A_9\ge1\) be upper constants in (4) and (9) and put \(P_*=72A_4(2A_9)^{1/7}\). Comparing \(n/(24L)\) with three terms costs at most the factor \(P_*L\), giving \(n\le(P_*L)^{56}j^{64}\lambda^8\) in the chain case. A common filing constant is \(\min(P_*^{-7/8},1/12,(\log2)^{1/8})\). At \(n=1\), \(q=R=0,\ \lambda=\log2\). Both numbered inequalities hold if the common constant is also at most \((\log2)^{1/8}\). The singleton \(A=\{(0,0)\}\) disproves a uniform positive lower bound on **\(R\)** alone at \(n=1\). For a strictly convex \(n\)-point set with \(n\ge2\), Altman's bound and the pair budget give \(R\ge1\) (directly for two points), so \(R+1\le2R\). This is the precise scope of the unshifted specialization in the entry put to the reader, lines 63–64. The `STANDS` verdict is for displays (2) and (10).

### 15. Independent computations for the preceding findings

I wrote the three programs below. Squared lengths, motions, difference sets, counts and exponent manipulations use integers or rational arithmetic. For regular polygons the cosine computations reduce \(X^i+X^{-i}\) modulo the cyclotomic polynomial. The large structured examples use exact counts by displacement.

| Source steps tested | Instances and results |
|---|---|
| Convex energy, Altman, degrees, pinned (1) | Integer circles through 12, 36, 108 and 324 lattice points. At 324 vertices the energy was 313,956 and \(q=R=1250\). On a 257-vertex chain with integer edge lengths, all 5,592,320 forward and backward three-index inequalities held after exact squaring. Four choices of \(r\) also tested the four-part occupancy bound. |
| Bin deletion, triangle types, (5)–(7) | A 640-vertex chain in a 1,320-point set, 40 off-chain anchors, \(q=869721,T=130460\). Bin 0 was overloaded. At least 637 apices per anchor survived. On a regular 1,260-gon a 211-vertex chain with 422 rank-three anchors gave 838 types, 12,349,812 ordered matches and 46,199 distinct motions. |
| Motion estimates and the exceptional root | All motions of overlap at least two numbered 10,356 for the 36-point integer circle and 905 for a 25-point parabola. For 625 motions on the latter, \(V=300,H=9,E(S)=2202609\), with **30,099** distinct one-overlap quotients. The common-source inequalities and both mixed-energy counts were checked directly. The regular 1,009-gon with center gave 1,018,082 distinct edges from 1,019,090 action incidences. |
| Cosine curves, crossing and additive estimates | 10,648 substitutions checked the polynomial identities, and all 1,225 unordered positive integer radius pairs up to 49 had distinct parameters. On the \(84\times84\) angle grid I tested ordinary, antipodal, singleton and empty relations, counted incidences and graph-edge multiplicities, and checked the factor two. Exact vertex-sampling sums were checked on complete graphs of orders 25 and 73. There were 2,688 two-set Plünnecke–Ruzsa tests in finite cyclic groups through order 512. |
| Pair spectra, radius unions and weighted (1)–(4) | With 252 angular positions, the tested \((n,m,k,q,R)\) included \((505,252,2,376,373)\), \((756,252,3,752,751)\) and \((554,252,5,1419,1418)\). For the first, including its center, \(\sum a_re_r=317520\) and the ordered noncentral count was 889056, exactly four times the noncentral part. The tests compared direct spectra with (19), checked additive covering and counted the discarded distances. |
| Quantitative powers, dyadic ranges and covers | Rational exponent vectors checked both eliminations and all three final powers. For a regular \(6m\)-gon with anchors \((i,i+1)\), \(0\le i<m\), each signed displacement \(\lvert d\rvert<m\) has \(f=\nu=m-\lvert d\rvert\). Exact level sums at \(m=2^{12},2^{30},2^{128},2^{256}\) exercised low overlap and both sides of absorption with a fixed test constant. A \(41\times41\) grid gave \(q=686,R=363\) and 3,280 first-rank edges. Convex-layer covers with \(b=0,1,693,1677\) tested endpoint assignment and both exceptional-set branches. |

The programs can be rerun independently with Python 3. [Geometry and motions](util/check_geometry.py) · [Circles and additive counts](util/check_circles.py) · [Algebra and covers](util/check_bounds.py)

## Statements the corpus may file

Let \(A\subset\mathbb R^2\) be finite, \(n=|A|\ge1\), and let \(m_A(r)\) count unordered pairs at distance \(r>0\). Let \(q(A)=\#\{r:m_A(r)>0\}\), \(R(A)=\#\{r:1\le m_A(r)\le n\}\), and \(\lambda=\log(2n)\) with the natural logarithm. A strictly convex subset consists of vertices of its convex hull, with no point in the convex hull of the others. Covers may overlap.

**Result 1.** For every integer \(K\ge0\) and integer \(L\ge1\) there are \(\delta>0\) and an integer \(n_0\) such that for every \(n\ge n_0\) and every \(n\)-point \(A\), if at most \(L\) strictly convex subsets of \(A\) cover all but at most \(\delta n\) points, then \(R(A)>K\). One may take \(\delta=1/[12(K+1)]\). Real \(K\ge0\) is handled by its integer part. Consequently for every sequence \(|A_k|\to\infty\), \(R(A_k)\to\infty\) if (a) each \(A_k\) is strictly convex, (b) each is covered by at most a fixed \(L\) strictly convex subsets, or (c) such subsets cover all but \(o(|A_k|)\) points. The proof uses the repaired rich-motion implication, Altman's theorem, the short-anchor argument and the positive-circle theorem. Qualitative proof: `wiki/research/erdos_132/short_incident_inverse.md`, line 274

**Result 2.** There is an absolute \(c>0\) such that for every integer \(n\ge1\), every integer \(L\ge1\) and every \(n\)-point \(A\) covered by at most \(L\) strictly convex subsets,
\[
 R(A)+1\ge c\,\frac{n^{1/64}}{L^{7/8}\lambda^{1/8}} .
\]
For every \(n\ge1,L\ge1\) as above, every \(n\)-point \(A\), and every family of at most \(L\) strictly convex subsets of \(A\), let \(b\) count the points outside their union. The same absolute \(c\) can be chosen so that
\[
 R(A)+1\ge c\min\!\left\{\frac n{b+1},
                     \frac{n^{1/64}}{L^{7/8}\lambda^{1/8}}\right\}.
\]
For every sequence with \(n\to\infty,\ b=o(n),\ L=o(n^{1/56}/\lambda^{1/7})\), both terms in the minimum tend to infinity, so \(R(A)\to\infty\). For one strictly convex set, \(R(A)\ge c' n^{1/64}\lambda^{-1/8}\) for every \(n\ge2\), with absolute \(c'>0\). The rate rests on the two motion estimates, the anchor multiplicity bound and the weighted circle theorem, including its positive-fraction case. The cited motion theorems leave their absolute constants unspecified. Quantitative proof: `wiki/research/erdos_132/quantitative_short_incidence.md`, line 178

These are partial answers to the second question of Problem 132. The proofs give no rate for unrestricted planar sets and no matching upper bound on convex sets. With exceptions, the guaranteed minimum can grow more slowly than every positive power of \(n\), for instance when \(b=\lfloor n/\log n\rfloor\). Clemen–Dumitrescu–Liu's accepted convex theorem gives two rare distances for \(n\ge5\) and concerns the first question. Jones's manuscript claim for convex sets with \(w\) points off one circle is \(R\ge(n-3w+1)/4\) when \(n\ge3w,\ n+w\ge91\). Result 1 includes its divergence conclusion for \(w=o(n)\). The existing Plasma AI claim concerns classes split by a quadratic form. A novelty or priority claim would require separate evidence.

## What I did not check

I used Guth–Katz Proposition 2.5, the affine-group energy theorem and Altman's theorem as published inputs. I did not reprove them, Bézout's theorem, or the two additive structure theorems used only in Mansfield–Passant's line alternative. I did not compare the journal version of Mansfield–Passant with the supplied v2, independently inspect Pach–de Zeeuw v4, audit the patch-radius claim at lines 207–215, or perform a literature search or formal verification. The finite tests do not determine optimal constants. Working copy of this report: not held
