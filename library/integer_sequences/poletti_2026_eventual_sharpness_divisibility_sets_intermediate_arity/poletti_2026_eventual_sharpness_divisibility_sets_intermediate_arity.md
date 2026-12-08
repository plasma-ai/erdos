# Eventual sharpness for divisibility sets of intermediate arity

BSc Pablo Poletti

Independent researcher, Argentina

`lic.poletti@gmail.com`

**Abstract**

A finite set of positive integers has property $\mathcal P_r$ if none of its members divides a sum of exactly $r$ strictly larger members, repetitions being allowed. We extend the effective sharpness argument for large arity to $r=13,14,15$. For each such arity and all sufficiently large $N$, the largest cardinality of a $\mathcal P_r$ subset of $[1,N]\cap\mathbb Z$ is $\lceil N/(r+1)\rceil$. We establish upper-half containment of near-extremal sets at fixed actual maximum, and hence equality classification and a quantitative hole bound. The new local exclusions use rational certificates on exhaustive partitions of continuous parameter ranges and analytic small-anchor estimates. Together with the companion large-arity result, this gives eventual exact sharpness for every fixed $r\ge13$. A sublinear-error induction on complete-visit shells yields an effective global transfer without assuming the unrestricted additive-error theorem. The resulting sufficient ambient thresholds have 42–43 decimal digits. The computational part is finite and uses exact arithmetic.

**2020 Mathematics Subject Classification:** 11B75, 11P70.

**Keywords:** divisibility, extremal sets, sumsets, effective stability, rational certificates.

## 1 Introduction

The divisibility problem studied by Erdős and Sárközy [1] has a repeated-summand version, recorded as Problem 13 in the Erdős Problems catalogue [2] and settled for two summands by Bedert [4, Theorem 2]. Erdős discussed the general-arity question in [3, Section 4, p. 42]. Jordan’s reported formal result [5] establishes an additive-error bound for the general repeated-summand version. An additive error bounded in terms of the arity is not the same as the eventual exact ceiling. Our earlier upper-half paper [6] proves sharpness, equality and stability in that region; the density-descent paper [7] obtains the unrestricted eventual exact bound for $r\ge16$. Here we use those tools to treat $r=13,14,15$. We do not claim the original two-summand problem or the general additive-error problem as a new solution. Recent preprints of Yu [9, 10] announce additive estimates for restricted supports (a union of bands and a continuous interval, respectively). Our conclusion is an eventual exact bound without those restrictions for the three specified arities. This comparison concerns their announced statements, not their full proofs or priority.

Intervals below are intersected with $\mathbb Z$ when used for integer sets. A finite set $A\subseteq\mathbb Z_{>0}$ has property $\mathcal P_r$ if $a\nmid b_1+\cdots+b_r$ for every $a,b_1,\ldots,b_r\in A$ with $b_i>a$ for all $i$; repetitions are permitted. This property is inherited by subsets. For nonempty $A$ its actual maximum is $M=\max A$.

**Theorem 1.** *Fix $r\in\{13,14,15\}$. There are explicit positive $\varepsilon_r$ and integer $M_\star(r)$ specified in Section 6 (the listed ambient threshold divided by $r+1$), such that if a $\mathcal P_r$ set $A$ has actual maximum $M\ge M_\star(r)$ and*

$$|A|\ge (1/(r+1)-\varepsilon_r)M,$$

*then $A\subseteq(M/2,M]$. In particular, every $\mathcal P_r$ set of actual maximum $M\ge M_\star(r)$ has $|A|\le\lceil M/(r+1)\rceil$, since smaller densities already satisfy this bound. At fixed maximum $M\ge M_\star(r)$ the equality cases are $[f+1,M]$ for every $M$, and additionally $[f,M]\setminus\{M-1\}$ when $M\equiv r\pmod{r+1}$, where $f=\lfloor rM/(r+1)\rfloor$. In the displayed density range, with $d=\lceil M/(r+1)\rceil-|A|$, the interval $[\min A,M]$ has at most $2d+1$ holes. For every $N\ge(r+1)M_\star(r)$, the largest size of a $\mathcal P_r$ subset of $[1,N]$ is $\lceil N/(r+1)\rceil$.*

| $r$ | $\varepsilon_r$ | decimal digits of $M_\star(r)$ |
|:---:|:---:|:---:|
| 13 | $16907/311886120000$ | 41 |
| 14 | $7843/193616640000$ | 41 |
| 15 | $5627/182250000000$ | 42 |

The constants below are sufficient, not optimal. The proof separates the arity-specific local exclusion from the already established mechanism of descent.

## 2 Notation and upper-half input

Throughout $r\in\{13,14,15\}$ unless otherwise specified. Put

$$c=\frac1{r+1},\quad \delta=\frac1{2r^2(r+1)},\quad T=128r^2(r+1),\quad E=200r^3,\quad s=\frac1r+\frac1E,$$

$$\rho=1-c-\frac1{200r^2},\qquad \theta=\rho s,\qquad \eta=c-\theta,\qquad \tau=10^{-6},\qquad n_{\rm loc}=10^6rE.$$

For each of these arities $\eta>0$ and $n_{\rm loc}\ge2T$. We use three theorems of [6], with their actual-maximum hypotheses: Theorem 1 gives $\min X>(r-1)m/r$ when $X\subseteq(m/2,m]$ has maximum $m\ge T$ and density at least $c-\delta$; Theorem 2 gives the ceiling, equality classification and dense-case hole bound in that region; Theorem 4 asserts that a $\mathcal P_r$ set of maximum $m\ge T$ whose upper-half population has size at least $(c-\delta)m$ is entirely in its upper half.

## 3 Residues, exits and physical visits

The trimming, exit and repeated-core mechanisms used here are adapted from Jordan’s proof [5] and [7]. The trim is a cutoff variant of `pr_good_residues`; the exit and visit counts build on `shift_row_success_cap` and `failed_shifts_budget`. Jordan’s analytic local exclusion `pr_dense_many_good_rows` requires $r\ge20$ and suffix density above $c=1/(r+1)$; all three arities here at density $\theta<c$ are outside its hypotheses. For a modulus $a$ write $R_a(X)$ for the residue support of $X$. The original later support at a pivot $a$ of a set $B$ is $C_a=R_a(B\cap(a,n])$, where $n=\max B$.

**Lemma 2** (Flexible trimming). *Let $B$ be a nonempty finite $\mathcal P_r$ set of positive integers. One can remove at most $E$ elements of $B$ to obtain $G$ such that $|C_a|\le sa$ for all $a\in G$. At any nonlast retained pivot, $a\ge E$, and $|C_a|/(sa)\le(E+r-2)/(E+r)$.*

*Proof.* For a nonlast pivot let $H$ be the stabilizer of $rC_a$, $e=a/|H|$, and $P$ the image of $C_a$ in the quotient. Then $rP$ is aperiodic and omits zero. Iterated Kneser [11, 12] gives $r|P|-(r-1)\le e-1$; hence $|C_a|\le a/r+(r-2)a/(re)$. No later member is divisible by $e$, since its projected residue would be zero. Assign $e=a$ to the last member. The assigned indices are distinct: if $e_a=e_b=e$ with $a<b$, then $e\mid b$ and $b$ is a later member divisible by $e_a$, which is impossible. Discarding indices $e<E$ therefore costs at most $E$. At retained nonlast pivots the stated bounds follow from $e\ge E$.

**Lemma 3** (Exit inequalities). *If $0\notin rC$ in a finite abelian group, put $Z_x=\{y\in C:x+y\notin C\}$. In the difference digraph on $Y\subseteq C$ with an edge $x\to y$ when $y-x\in C$, each vertex $x$ has at most $|Z_x|$ missing outgoing targets in $Y$. Moreover $\sum_{x\in Y}|Z_x|\ge |Y|^2/2$, so for nonempty $Y$ some $x\in Y$ satisfies $|Z_x|\ge |Y|/2$. With normalization $A_0=sa$, $t=|C|/A_0$ and $z_x=|Z_x|/A_0$,*

$$\sum_{x\in C}z_x/A_0\ge t^2/2,\qquad \sum_{x\in C}\left(g-z_x\right)_+/A_0\le g^2/2\quad(g\ge0).$$

*Proof.* Draw a directed edge $x\to y$ on $Y$ if $y-x\in C$. There are no loops. If $C$ has no opposite pair there are no digons. If $r$ is even, an opposite pair itself gives a zero $r$-sum by repetition. If $r$ is odd and an opposite pair exists, a directed triangle gives a zero triple that can be padded by $(r-3)/2$ opposite pairs to a zero $r$-sum. A loopless digraph without a directed triangle has at most $|Y|^2/2$ edges: removing a digon removes at most two edges to each other vertex and its two internal edges, and induction applies; the no-digon case is immediate. Missing outgoing targets for $x$ number at most $|C\setminus(x+C)|=|Z_x|$. This proves the subset estimate. Apply it to $C$ and to $Y=\{x:z_x<g\}$; for the latter, $g|Y|/A_0-(|Y|/A_0)^2/2\le g^2/2$.

Suppose now that $n\ge n_{\rm loc}$ and every suffix $B\cap(u,n]$ has size at least $\theta(n-u)$. Integer cuts imply real cuts, so we may use either. Assume a retained pivot $a\le n/r$, and set $p=n/a$, $C=C_a$, $A_0=sa$, $t=|C|/A_0$. For a residue $x$ its phase is $u=(p-x/a)\bmod1$ in $[0,1)$. Write $v=j+u$ for the visit $b=n-va$.

If a retained visit satisfies $a<b<n/2$, the exit $z_x$ obeys

$$z_x\le \min(1,1+[p-(1+\rho)v+\kappa]/k), \tag{1}$$

where $k=\lceil p-v\rceil$, $\kappa=\lceil3v-2p\rceil$ if $v\ge2p/3$, and $k=\lceil2v-p\rceil$, $\kappa=0$ otherwise. For ineligible visits use the upper bound 1. Indeed, when $b\le n/3$, reduction modulo $b$ is injective on each of $(b,2b]$ and $(2b,3b]$, their union of images has size at most $sb$, and duplicate pairs have first residue modulo $a$ in $C\setminus Z_x$. Counting visits and the remaining tail yields

$$\theta(n-b)\le sb+\left\lceil b/a\right\rceil A_0(1-z_x)+\left\lceil (n-3b)/a\right\rceil A_0.$$

For $n/3\le b<n/2$ duplicate pairs have first member in $(b,n-b]$, so the corresponding bound is $\theta(n-b)\le sb+\lceil(n-2b)/a\rceil A_0(1-z_x)$. Rearrange to get (1).

For $m+1\le p$, the $m$ full periods in $(n-ma,n]$ lie above $a$. Every class has one possible site in each period. In particular $t\ge\rho$. Let $d_x^{(m)}$ count missing retained sites among all $m$ periods (indices $0,\ldots,m-1$). Then

$$\sum_{x\in C}d_x^{(m)}/A_0\le m(t-\rho)+\tau p. \tag{2}$$

The same bound holds for any subcollection of these indices, since dropping sites only decreases the missing count. The count of all missing retained sites in these $m$ periods is at most $m|C|-\theta ma+E$, and $E/A_0\le\tau p$. The same inequality with $k+1$ periods applies to indices $1,\ldots,k$. It is important that $C$ is the original support.

## 4 Complete local exclusion at intermediate arities

**Lemma 4.** *Let $B$ be a finite $\mathcal P_r$ set of positive integers with maximum $n\ge n_{\rm loc}$ and $|B\cap(u,n]|\ge\theta(n-u)$ for every $0\le u\le n$. Let $G$ be the trim from Lemma 2, obtained by deleting pivots of quotient index $e<E$. Then no retained pivot is at most $n/r$. In particular, at most $E$ members of $B$ are at most $n/r$.*

*Proof.* We describe the finite verification in detail and the analytic tail. All data in the companion verification are fixed rational numbers. The contradiction is by exact inequalities, not numerical sampling or an optimizer’s status.

### Phase partition and aggregate certificates

The eligibility and ceiling changes in (1) lie on

$$u=0,\ 1,\qquad u=p+i,\quad u=(2p+i)/3,\quad u=(p+i)/2 \quad(i\in\mathbb Z).$$

Equating two lines from distinct slope families gives an integer $p$: the three possibilities reduce to $p=i'-3i$, $p=i'-2i$, or $p=3i'-2i$. Crossings with the strip endpoints require integer or half-integer $p$. Thus between consecutive half-integers the ordering is fixed. We use open parameter cells and singleton endpoints, except for the three closed cells for $r=13$ specified below. In each parameter cell partition the phase strip into open bands and singleton cuts (exclude the phase 1). On a fixed band and fixed ceiling regime, the upper bound in (1) decreases with phase. Bound it at the lower affine phase line and maximize the resulting affine function at the two parameter endpoints before clipping at 1. For a singleton parameter evaluate its ceilings separately. Let $H_{lj}$ be these upper bounds. For the $r=13$ banks, the zero-based stratum numbering lists the singleton phase cuts in increasing order first (excluding 1), followed by the open phase bands in increasing order. The aggregate banks for $r=14,15$ are invariant under stratum permutation. The normalized mass in band $l$ is at most

$$q_l=\frac{\max(\text{width at either parameter endpoint})}{s}+10^{-8}.$$

Indeed phases have spacing $1/a$, and $1/(sa)\le85/(10^6E)<10^{-8}$. This also covers singleton cuts.

For the aggregate banks on $[16,85]$ at $r=13$ and on $[r,68]$ at $r=14,15$, use the stored integer $m$, with $2\le m$ and $m+1\le p_{\rm lo}$. For $r=13$ the choice is $m=\lfloor p_{\rm lo}\rfloor-1$. Sort each row of $H_{lj}$ for $1\le j<m$, and append 1, giving entries $H_{l,i}^{\uparrow}$ for $0\le i<m$. If a residue has $d_x$ missing visits among these $m-1$ indices, then $z_x\le H_{l,d_x}^{\uparrow}$: one of the first $d_x+1$ visits is retained unless all are missing, when the appended 1 applies. For fixed $\lambda\ge0$, put $h_l=\max_i(H_{l,i}^{\uparrow}-i\lambda)$. For any $h_0$, set $R=\sum_l q_l\left(h_l-h_0\right)_+$. Summing the bound $z_x\le h_l+\lambda d_x$ and using (2) and Lemma 3 gives

$$t^2/2-(h_0+m\lambda)t+m\lambda\rho-\lambda\tau p_{\rm hi}-R\le0. \tag{3}$$

The minimum on $[\rho,1]$ is at the projection of $h_0+m\lambda$ onto this interval. For $r=15$ the stored $h_0$ dominates every $h_l$, so $R=0$; for $r=13,14$ the correction $R$ is computed exactly. The frozen banks provide positive minima on all open cells and singleton endpoints. All 434 original $r=14,15$ rows are preserved unchanged, and their exact minimizers, margins and ($r=14$) excesses were independently reproduced.

### Additional finite rows for $r=13$

In this subsection $r=13$. Use $m=\lfloor p_{\rm lo}\rfloor-1$ and the suffix constraints on $k+1$ periods for $1\le k<m$.

For the shorter intermediate windows, assign a residue in band $l$ to the smallest level $h\ge z_x$ in $\{0,1\}\cup\{H_{lj}:H_{lj}\ge0\}$. Let $w_{lh}$ be the normalized mass assigned to that column, so $w_{lh}\ge0$ and $\rho\le\sum w_{lh}\le1$. Whenever $H_{lj}<h$, the visit is necessarily missing: if instead $z_x\le H_{lj}<h$, then the nonnegative cap $H_{lj}$ would itself be an allowed level, contradicting the minimal choice of $h$. The band constraints, mass constraints, suffix constraints (2) and stop-loss constraints $\sum w_{lh}\left(g-h\right)_+\le g^2/2$ give linear rational rows. The tangent row with coefficient $g-h$ is also valid. For a row matrix $A$ and RHS $b$, a nonnegative row-weight vector $y$ excludes all such masses if

$$\min(0,\min_i(y^TA)_i)-y^Tb>0. \tag{4}$$

This follows directly from nonnegative masses of total at most 1. The B153 bank uses these rows on $[1685/128,1941/128]\cup[973/64,16]$.

For $[105/8,1685/128]$ the B155 bank adds extreme-arc rows. If $Y$ is the subset in a lifted physical arc of width $Wa<a$ whose rounded exits are at most $h$, the minimum member of $Y$ has at least $|Y|-hA_0$ outgoing labels in $C\cap(0,Wa]$; the maximum gives the reflected negative-label version. Thus $|Y|/A_0$ is at most $h$ plus the normalized mass in the corresponding label arc. Phase is reflected physical position: positive labels have phases in $[p-W,p)\bmod1$; negative labels have phases in $(p,p+W]\bmod1$. Include only source bands wholly contained in the lifted arc, and overcount every target band possibly intersecting the label arc over the closed parameter cell. Singleton membership and open-band intersection are checked with exact strict or weak affine inequalities. This yields valid linear rows and the frozen B155 weights satisfy (4). No directed-girth theorem is needed.

For the remaining interval $[1941/128,973/64]$, divide into three equal closed cells $[l,u]$. In physical coordinates, band 9 lies in $(0,a(p-15)/3)$ and band 13 in $(a(p-15),a(p-14)/3)$. Put $w=(p-15)/3$, $d_X=\lfloor aw\rfloor$, $X=C\cap[0,d_X]$ and $H_X=d_X+1-|X|$. Let

$$w_-=(l-15)/3,\quad w_+=(u-15)/3,\quad y_-=l-15,\quad y_+=(u-14)/3,\quad R_0=u/(10^6rE).$$

The positive rational $q$ in the bank equals $\min(12/1000,w_--(1-3y_-)/10-1/10000)$. It satisfies the exact inequalities

$$\begin{gathered} 20q\le9(w_--R_0),\quad10q\le1/4,\quad 1-3y_-\le10(w_--q-R_0),\\ 11q\le1-2y_+,\qquad1/2\le11(w_--q-R_0). \end{gathered}$$

If $H_X\le aq$, then $20H_X\le9d_X$. Counting ordered pair representations gives $[2H_X,2d_X-2H_X]\subseteq2X$. Consequently $[10H_X,10(d_X-H_X)]\subseteq10X$ has diameter at least $d_X$. Here the interval in $2X$ follows because each integer in it has at least $2H_X+1$ ordered candidate representations, of which at most $2H_X$ meet a hole. The five-fold sum of this interval gives the interval in $10X$. Since $\min X\le H_X$ and $\max X\ge d_X-H_X$, its translates by $X$ overlap (all gaps between consecutive members are at most $d_X$) and cover $[11H_X,11(d_X-H_X)]\subseteq11X$. For any $y$ in physical band 13, the displayed inequalities imply $a-3y\in10X$ if $y\le a/4$, and $a-2y\in11X$ otherwise. Each would be a forbidden zero 13-sum modulo $a$. Thus band 13 is empty or $H_X>aq$. In the latter case band 9 is a subset of $X$ and has cardinality less than $d_X+1-aq\le a(w_+-q)+1$. After division by $sa$ its normalized mass is at most $(w_+-q)/s+10^{-7}$, using the lattice error already proved. For both alternatives on every closed cell, one extra mass-cap row together with the B153 rows has a positive certificate (4). The physical band identities, rounding inequality $1/a\le R_0$, and the rational margins are checked explicitly.

### Continuous envelope for $r=13$, $13\le p\le105/8$

For this window use the first ten visits and the suffix budget on 11 periods. Put

$$\begin{gathered} (\alpha,\beta,\gamma,\zeta)=10^{-12} (454214438767,64887776967,357538358933,123359425333),\\ g_1=862061/946400,\qquad g_2=23/25 . \end{gathered}$$

These positive weights sum to 1. Use the full count $d_x^{(11)}$ from (2). By Lemmas 2 and 3, and the suffix budget,

$$\sum_{x\in C} [\alpha+\beta(d_x^{(11)}-11)+\gamma\left(g_1-z_x\right)_+ +\zeta\left(g_2-z_x\right)_+]/A_0 \le R(p),$$

where $R(p)=\alpha(E+11)/(E+13)+\beta(\tau p-11\rho)+\gamma g_1^2/2+\zeta g_2^2/2$. For uniform upper bounds $U_j$ for the ten visits, define the per-residue lower cost

$$F(u)=\min\left(0,\inf_{z\le1} [\alpha+\beta(\#\{j:U_j(u)<z\}-11) +\gamma\left(g_1-z\right)_+ +\zeta\left(g_2-z\right)_+]\right).$$

Then the preceding left side is at least the sum of $F$ over all phase lattice sites divided by $A_0$, including sites not in $C$. The infimum is attained at a visit upper bound or 1. Equivalently one minimizes over sets of visits declared present: for $\mathcal V\subseteq[1,10]$ use the cost with missing count $10-|\mathcal V|$ and $z=\min(1,\min_{j\in\mathcal V}U_j)$ (empty minimum interpreted as 1). This equivalence proves continuity within each band. If all $U_j$ decrease with phase then $F$ is nondecreasing, and $-11\beta\le F\le0$.

The seven bands have endpoints

$$0,\ (p-13)/2,\ 2(p-13)/3,\ p-13,\ (2p-25)/3,\ (p-12)/2,\ (2p-24)/3,\ 1.$$

Split the parameter interval into 25 closed cells of width $1/200$. At fixed relative position in a band the unclipped visit expression is affine in $p$ with its fixed regime; the ceiling and eligibility ranges follow by checking the four vertices, with strict phase conditions inside positive-width bands. Take the maximum of its endpoint values, clipped at 1. This is an upper envelope, still nonincreasing in relative phase. On each relative-phase interval cut by crossings of the endpoint lines and the constants $1,g_1,g_2$, the lower cost is a minimum of affine functions and is concave. Hence exact trapezoid chords (64 subdivisions of each order interval) lower-bound the integral. Multiplying this nonpositive integral by the maximum band width over the parameter cell preserves its lower-bound direction.

For a phase band of width $w$, monotonicity and spacing $1/a$ give $\sum F\ge aw\int_0^1 F(\lambda)\,d\lambda-11\beta$: integrate the interval preceding each grid site, charge the first truncated interval by at most $11\beta/a$, and discard the nonpositive trailing integral. Zero-width bands contain no open-band sites. At most seven isolated boundary phases remain, each contributing at least $-11\beta$. The total normalized correction is at most $14\cdot11\beta/(sE)=1665452942153/5633500000000000$. Subtract it and $R(p_{\rm hi})$ from the exact lower integral bound. Each of the 25 margins is strictly positive. This excludes the first closed window, including $p=13$ where three bands collapse.

### Exact certificate coverage

The finite banks and closed cells exhaust the following ranges. The 38 B153 rows cover two components; the six B154 rows are two alternatives in each of three cells.

| $r$ | Bank | Parameter range | Records |
|---:|:---|:---|:---|
| 13 | B197 | $[13,105/8]$ | 25 |
| 13 | B155 | $[105/8,1685/128]$ | 81 |
| 13 | B153 | $[1685/128,1941/128]\cup[973/64,16]$ | 38 |
| 13 | B154 (reconstructed) | $[1941/128,973/64]$ | 6 |
| 13 | B152 (reconstructed) | $[16,85]$ | 277 |
| 14 | B152 (original) | $[14,68]$ | 221 |
| 15 | B152 (original) | $[15,68]$ | 213 |

For $r=13$, the B197 minimum equals

$$\frac{10203676512554210479965809136138041}{81404559665679650400000000000000000000}.$$

For B155, B153, B154 and reconstructed B152, respectively, the minima are

$$\frac{61821641069130847}{1135680000000000000000},\quad \frac{1949757360228421}{227136000000000000000},$$

$$\frac{3268350365710407363899911}{4798389960000000000000000000}, \quad\frac{28428986503}{2366000000000}.$$

The original aggregate banks give:

| $r$ | Open / point count | Open minimum | Point minimum |
|---:|:---:|:---:|:---:|
| 14 | 110 / 111 | $9058829/7056000000$ | $18118099/14112000000$ |
| 15 | 106 / 107 | $9551961133/3600000000000$ | $795279181681/24300000000000$ |

There are 861 verified records in total (including 25 closed cells using the same four weights). The independent implementations reconstruct the phase geometry and exact inequalities, checking coverage and singleton endpoints. The frozen data and verifiers are identified in Section 6.

### Analytic tails

Put $\alpha_a=a/n$, with $\alpha_a\le1/85$ for $r=13$ and $\alpha_a\le1/68$ for $r=14,15$. Set $\lambda_-=19/80$, $\lambda_+=49/120$ and $D_0=1-\rho$. Take $m=\lfloor(1-\lambda_-)/\alpha_a\rfloor$ and $j=\lceil(1-\lambda_+)/\alpha_a\rceil$ and the aligned window $(L,U]=(n-ma,n-ja]$. Its relative width $w$ is at least $\lambda_+-\lambda_--2\alpha_a>0$. It lies above $a$ and below $n/2$. The suffix density at $L$, capacity of the $j$ periods above $U$, and trim loss give $|G\cap(L,U]|\ge\theta ma-jsa-E$. Every residue has at most $m-j$ visits in this window. Since $w=(m-j)a/n$ and $ma\le(1-\lambda_-)n$, dividing by $(m-j)sa$ shows that its residue support has normalized mass at least $1-[D_0(1-\lambda_-)+\tau]/w$. Lemma 3 gives some retained visit with exit

$$z\ge \tfrac12\left(1-\frac{D_0(1-\lambda_-)+\tau}{\lambda_+-\lambda_--2\alpha_a}\right).$$

Replacing the ceilings by their arguments plus one in the physical counts (using $1-z\ge0$) gives bounds decreasing with $b/n$ on the low branch and increasing on the high branch. Thus $z$ is at most

$$\max\left\{\frac{D_0(1-\lambda_-)+2\alpha_a}{\lambda_-+\alpha_a}, \frac{D_0(1-\lambda_+)+\alpha_a}{1-2\lambda_++\alpha_a}\right\}.$$

The upper terms increase in $\alpha_a$, since $2\lambda_->D_0(1-\lambda_-)$ and $1-2\lambda_+>D_0(1-\lambda_+)$; the lower bound decreases. The differences at the respective maximal $\alpha_a$ are

$$\begin{array}{c|c|c} r&\alpha_a&\text{positive margin}\\ \hline 13&1/85&3553380943/1721594550000\\ 14&1/68&11374634107/5818583400000\\ 15&1/68&4596123167/178119900000 \end{array}$$

and the lower bounds are positive. This contradicts the visit bounds throughout the three tails. Together with the finite coverage it proves the lemma for all three arities.

## 5 A power-error induction and global sharpness

The complete-visit core and shell inheritance below are Jordan’s `levelCore`, `pr_block_core_count` and `levelCore_pr_general`. The capacity envelope is the one used in [7]. Instead of iterating density increments as in that paper, we use a sublinear error that is preserved under shell decomposition. Set

$$g=\frac{r-3}{(r+1)(r^3-r^2-2)},\qquad h=g-1/E.$$

Here $0<h<c$, $0<\theta<c$ and $n_{\rm loc}\ge2T$.

**Lemma 5** (Capacity envelope). *For $2\le k\le r-1$ and $0\le x<1$,*

$$\frac{\min(ks,(k-1)s+ckx/(k-1))}{k+x}\le c-h. \tag{5}$$

*Proof.* At $s=1/r$ the two branches meet at $x_0=(r+1)(k-1)/(rk)\in(0,1)$. The first ratio decreases and the second increases (the sign of its derivative is the sign of $ck^2/(k-1)-(k-1)/r>0$), so the maximum is $k^2/(rk^2+(k-1)(r+1))\le c-g$. For the last inequality, the numerator of the difference from $c$ is $(k-1)(r+1)-k^2\ge r-3$ and the denominator is at most $(r+1)(r^3-r^2-2)$. Increasing $s$ by $1/E$ increases the ratio by at most $1/E$. This proves (5).

For a $\mathcal P_r$ set $A\subseteq[1,N]$, take the first maximizer $n$ of $|A\cap[1,t]|-\theta t$ over integers $0\le t\le N$. If $n=0$ then $|A|\le\theta N$. Otherwise $n$ is an element of $A$, since the objective decreases at nonmembers. Put $B=A\cap[1,n]$. Record comparison gives the required suffix density and

$$|A|\le |B|+\theta(N-n). \tag{6}$$

In particular, when $N=M=\max A$ and $D=|A|/M>\theta$,

$$|B|\ge Dn+(D-\theta)(M-n),\qquad n\ge(D-\theta)M/(1-\theta). \tag{7}$$

If $n\ge n_{\rm loc}$, Lemma 4 removes at most $E$ members at most $n/r$. Trim the remaining set independently at cost at most $E$, obtaining $G$ with $|B|\le|G|+2E$. If $G$ is empty or entirely above $n/2$, Theorem 2 of [6] at its actual maximum (if nonempty) gives $|B|\le cn+2E+1$, since $n/2\ge T$.

Otherwise let $a=\min G\le n/2$. The first deletion ensures $a>n/r$. Write $n=ka+u$, where $2\le k\le r-1$ and $0\le u<a$. Put

$$D_k=\{z\in[1,u]:ia+z\in G,\ i=1,\ldots,k\}.$$

No later multiple of $a$ belongs to $G$, and there are at most $sa$ later residue classes. Counting full and incomplete visits gives

$$|G|\le1+\min(ksa,(k-1)sa+|D_k|). \tag{8}$$

For integer $1\le t\le u$ the shell $D_k\cap(\lfloor t/k\rfloor,t]$ has property $\mathcal P_r$. Indeed, a forbidden equality $\sum_{i=1}^r y_i=bz$ with all $y_i>z$ in this shell has $r<b\le rk$. Choose $r$ indices $i_j\in[1,k]$ summing to $b$; then $\sum_{j=1}^r(i_ja+y_j)=b(a+z)$ is forbidden in $G$. Thus every shell inherits the property, not necessarily the full core $D_k$.

**Lemma 6** (Power contraction). *Let $n=ka+u$, where $k\ge2$ and $0\le u<a$, and let $q=4/5$. Partition the offsets into shells with positive integer endpoints $t_i$, starting at $u$ and replacing each $t_i$ by $\lfloor t_i/k\rfloor$ until zero. Then*

$$\sum_i t_i\le \frac{ku}{k-1}, \qquad \sum_i t_i^q\le \frac{u^q}{1-k^{-q}}\le n^q.$$

*Proof.* The geometric series estimates follow from $t_{i+1}\le t_i/k$. Since $u<a$ we have $u<n/(k+1)$; if $u=0$ the sums are empty. For $k\ge2$,

$$(k+1)^q(1-k^{-q})\ge 3^q(1-2^{-q})>1.$$

The strict inequality follows without approximation from $(12/5)^5<81$ and $(7/12)^5>1/16$: $3^q>12/5$ and $1-2^{-q}>5/12$.

**Lemma 7** (Uniform sublinear error). *Put*

$$L=\max\left(n_{\rm loc},2T,2E+1,\left\lceil(2E+1)/h\right\rceil\right), \qquad C=\min\{j\in\mathbb Z_{>0}:j^5\ge L\}.$$

*For every positive integer $N$ and every $\mathcal P_r$ set $A\subseteq[1,N]$,*

$$|A|\le cN+C N^{4/5}. \tag{9}$$

*Proof.* **Induction setup.**

Use strong induction on the ambient integer $N$. The empty set is trivial. Choose the record prefix $B$ of maximum $n$ as above; the case $n=0$ is already settled. By (6), $n\le N$ and $\theta<c$, it suffices to prove $|B|\le cn+Cn^q$. If $n\le L$ then $Cn^q\ge n$ by $C^5\ge L$.

**Induction step.**

For $n>L$, trim twice as above. If $G$ is empty or entirely above $n/2$, use $|B|\le cn+2E+1$ and $Cn^q\ge CL^q\ge L\ge2E+1$ (since $n>L$ and $C^5\ge L$). Otherwise each core shell has ambient endpoint $t_i\le u<n\le N$, strictly smaller than the current induction parameter. Hence the induction hypothesis and Lemma 6 give

$$|D_k|\le c\sum_i t_i+C\sum_i t_i^q \le cku/(k-1)+Cn^q .$$

Using (8), (5) with $x=u/a$, and $\min(v,w+z)\le\min(v,w)+z$ for $z\ge0$, we obtain

$$|B|\le (c-h)n+Cn^q+2E+1 \le cn+Cn^q,$$

because $hn\ge2E+1$. This closes the induction.

*Proof of Theorem 1.* **Thresholds and record prefix.**

Define

$$\varepsilon=\min(\eta/3,\delta/2,h/8),\qquad n_1=\left\lceil\max\left(L,\frac{3(E+1)}{2\eta}, \frac{4(2E+1)}{\delta},\frac{4(2E+1)}h, \left(\frac{4C}h\right)^5\right)\right\rceil$$

and

$$M_\star=\left\lceil\max\left(\frac{3n_1}{2\eta},60(1/\eta+2)\right)\right\rceil .$$

Suppose $A$ has actual maximum $M\ge M_\star$ and density $D\ge c-\varepsilon$. Since $D>\theta$, its record prefix $B$ satisfies (7) and $n\ge2\eta M/3\ge n_1$. Trim twice as before.

**Excluding a lower-half member.**

If $B$ has a lower-half member while $G$ is empty or above $n/2$, there are at most $2E$ such members of $B$. The contrapositive of Paper 1’s isolation theorem (Theorem 4 of [6]) gives $|B|<(c-\delta)n+2E<(c-\varepsilon)n$, a contradiction.

If $G$ has a lower-half member, apply the now-proved (9) to all core shells. As in the proof of Lemma 7,

$$|B|\le(c-h)n+Cn^{4/5}+2E+1 \le(c-h/2)n<(c-\varepsilon)n,$$

since $n\ge(4C/h)^5$ gives $Cn^{4/5}\le hn/4$ and $n\ge4(2E+1)/h$ gives $2E+1\le hn/4$. This also contradicts the record density.

**Containment at the actual maximum.**

Thus $B\subseteq(n/2,n]$. Its density is at least $c-\varepsilon\ge c-\delta$, so Theorem 1 of [6] gives $\min B>(r-1)n/r$, and Theorem 2 gives $|B|\le cn+1$. Combining with (7) gives $(\eta-\varepsilon)(M-n)\le\varepsilon n+1$, or $\eta(M-n)\le\varepsilon M+1$, hence $n\ge2M/3-1/\eta$ and $\min A=\min B>(r-1)n/r>M/2$. The final strict inequality follows from $M>6(r-1)/((r-4)\eta)$, which is ensured by the chosen threshold. Apply Theorem 2 of [6] to obtain the bound, equality classification and hole count. Densities below $c-\varepsilon$ already satisfy the bound.

**Sharpness in the ambient interval.**

For $N\ge(r+1)M_\star$, a violating set would have actual maximum $M\ge|A|>cN\ge M_\star$ and density above $c$, so $|A|\le\lceil cM\rceil\le\lceil cN\rceil$, a contradiction. The top interval attains the ceiling because at a pivot $a>rN/(r+1)$ every sum of $r$ strictly larger members is strictly between $ra$ and $(r+1)a$. This proves the theorem.

## 6 Reproducibility and scope

For $r=13,14,15$, the constants $C$ in Lemma 7 are respectively 356, 378 and 400. The sufficient ambient thresholds $(r+1)M_\star(r)$ are the following integers (their decimal lengths are 42, 42 and 43):

| $r$ | Sufficient ambient threshold |
|---:|:---|
| 13 | `143376349125503504928225025952174722362532` |
| 14 | `761809445126295346175737956182669716407705` |
| 15 | `3651680612152895656239062113322578935845040` |

No optimality is claimed. The companion transfer checker verifies these integers and the stability constants using exact arithmetic. The accompanying reproduction supplement contains the four frozen $r=13$ JSON banks, the independent BigInt verifier, the fixed envelope weights and independent Python checker, and the two original $r=14,15$ JSON banks and independent Python checker. The 861 records have been checked in independent AI-assisted implementations. The frozen supplement is organized as `release-supplement/`. With Python 3.10 or later and Node.js 18 or later, run

> `python run_all.py`

from that directory, without Python optimization. The script checks the SHA-256 manifest `SHA256SUMS` and invokes the three local verifiers and the transfer checker; no optimizer is required. The SHA-256 of the manifest itself is (line break for readability):

> `5e9c91388b6b2979954c7144f68f95f5`\
> `49252cc2f3e4837c373f125023babd79`

The supplement is archived at the frozen public GitHub archive; the manifest digest above identifies the exact files. No complete Lean formalization or independent academic peer review is claimed. The principal differentiated step is the arity-specific local exclusion at $\theta<c$ for $r=13,14,15$. The power-error induction gives a simpler effective transfer using the inherited core and capacity mechanisms. We do not claim the original two-summand question or priority for these general techniques. Combining Theorem 1 with [7] gives the eventual exact ceiling for every fixed $r\ge13$. We make no priority claim. The finite certificate component of [7] has been independently reproduced by the Erdős Problems AI project (see its public evidence record). This check concerns the companion paper, not the present manuscript.

Theorem 1 also supplies the upper-half containment required for the global transfer in [8, Section 6] when $r=13,14,15$. For $M\ge M_\star(r)$ and integer $0\le d\le\varepsilon_r M$, the upper-half counts in [8] therefore count all $\mathcal P_r$ sets of actual maximum $M$ and cardinality $\lceil M/(r+1)\rceil-d$. Indeed $M_\star(r)\ge T$ and $\varepsilon_r\le\delta/2$, so the hypotheses of the counting formulas hold once Theorem 1 is applied. This observation is not an input to the proofs above.

## Use of AI tools

ChatGPT, Codex and Claude assisted in the mathematical investigation, proof development, computational verification, adversarial auditing and manuscript drafting. The manuscript has not undergone independent human peer review.

## References

[1] P. Erdős and A. Sárközy, On the divisibility properties of sequences of integers, *Proc. London Math. Soc.* (3) 21 (1970), 97–101. doi:10.1112/plms/s3-21.1.97.

[2] T. F. Bloom, Erdős Problems, Problem 13, `https://www.erdosproblems.com/13`.

[3] P. Erdős, Some of my forgotten problems in number theory, *Hardy–Ramanujan J.* 15 (1992), 34–50, Section 4. doi:10.46298/hrj.1992.125.

[4] B. Bedert, On a problem of Erdős and Sárközy about sequences with no term dividing the sum of two larger terms, arXiv:2301.07065 (2023), `https://arxiv.org/abs/2301.07065`.

[5] Jordan, Erdős 13—general, accepted formal result, Conjectures.io (2026). `https://conjectures.io/results/508d0713-66a9-4569-9161-a347994d2807`. Formal source `Main.lean`: `https://conjectures.io/results/508d0713-66a9-4569-9161-a347994d2807/solution`.

[6] P. Poletti, Sharp bounds and extremal configurations for divisible-sum-free sets in the upper half, preprint (2026). `https://doi.org/10.5281/zenodo.24760882`.

[7] P. Poletti, Effective density descent and eventual sharpness for large-arity divisibility sets, preprint (2026). `https://doi.org/10.5281/zenodo.24942002`.

[8] P. Poletti, Enumeration and analytic limits for near-extremal divisibility sets in the upper half, preprint (2026). `https://doi.org/10.5281/zenodo.24943248`.

[9] Y. Yu, Erdős Problem 13 Holds for $r\ge3$ Under the $U_r$ Support Restriction: Erdős Problem 13: A Sharp Band-Restricted Bound for the General Divisibility Conjecture, preprint (1 December 2026), `https://doi.org/10.5281/zenodo.24718218`.

[10] Y. Yu, Erdős Problem 13 for $r\ge3$: Constant Error Below the Interval Threshold, Logarithmic at It: Erdős Problem 13: A Sharp Bound on a Continuous Support Interval, preprint (2 December 2026), `https://doi.org/10.5281/zenodo.24752966`.

[11] M. Kneser, Abschätzung der asymptotischen Dichte von Summenmengen, *Math. Z.* 58 (1953), 459–484. `https://doi.org/10.1007/BF01174162`.

[12] M. B. Nathanson, *Additive Number Theory: Inverse Problems and the Geometry of Sumsets*, Springer, 1996.
