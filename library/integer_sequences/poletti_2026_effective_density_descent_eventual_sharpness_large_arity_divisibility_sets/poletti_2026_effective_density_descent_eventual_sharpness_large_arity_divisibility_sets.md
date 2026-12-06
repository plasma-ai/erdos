# Effective density descent and eventual sharpness for large-arity divisibility sets

BSc Pablo Poletti

Independent researcher, Argentina

`lic.poletti@gmail.com`

**Abstract**

For a fixed integer $r\ge16$, consider finite sets of positive integers in which no member divides a sum of exactly $r$ strictly larger members, repetitions permitted. Building on the upper-half stability theorem, we derive an eventual sharp bound $\lceil N/(r+1)\rceil$ for subsets of $[1,N]$, a positive stability gap at fixed maximum, and the corresponding equality classification. The proof combines a finite rational local exclusion with a density-increasing descent through repeated residue visits. In contrast to a transfer based on the unrestricted additive-error estimate, the sufficient threshold obtained here is independent of its unknown constant. The local exclusion uses a frozen bank of 177 rational certificates and an exact verifier. The threshold is effective, with logarithm $O(r^2(\log r)^2)$, and is not claimed optimal.

**2020 Mathematics Subject Classification:** 11B75, 11P70.

**Keywords:** divisibility, extremal sets, stability, density descent, rational certificates.

## 1 Introduction

The two-summand problem of Erdős and Sárközy [1] was settled in its eventual exact form by Bedert [3, Theorem 2]. His proof uses an induction through a stability-type bound [3, Theorem 5]. Erdős discussed the general-arity question in [4, Section 4, p. 42].

In the modern exact-$r$ formulation [2], Jordan’s reported formal result [5] states that, for each fixed arity, there exists a constant $C_r$ such that every admissible subset of $[1,N]$ has cardinality at most $N/(r+1)+C_r$. This statement supplies an additive-error estimate rather than an explicit threshold for an exact ceiling. The residue trimming, translation exits and repeated cores used below come from Jordan’s work. We cite the relevant declarations of the accompanying formal source [6] at the points where these tools enter the argument. The proofs are included here to make their use and the quantitative adaptations explicit.

For sets confined to the upper half, the earlier work [8] gives the exact ceiling, stability and equality classification. Here the objective is to pass from that restricted theorem to a global bound for $r\ge16$. The proof first excludes small retained divisors in a set whose suffixes have sufficiently high density. Jordan’s analytic exclusion for $r\ge20$ applies at a suffix density above $1/(r+1)$ under the hypotheses of the declaration `pr_dense_many_good_rows` [6]. For our descent we require a cutoff valid for $r\ge16$ and a suffix density strictly below $1/(r+1)$. We obtain it by combining an analytic estimate for small normalized pivots with a finite rational certificate calculation on the remaining interval. The remaining obstacle is the population of repeated visits to a residue class. A repeated-visit core contains smaller sets satisfying the same divisibility condition. If the original density exceeds a suitable threshold, one of those smaller sets has still larger density. Iterating this implication would force density greater than one.

The local exclusion uses a single normalized bank of 177 rational certificates, applicable throughout the range $r\ge16$. The repeated-core decomposition and slope arithmetic have precedents in Jordan’s proof. Here an explicit capacity envelope and a finite iteration with a multiplicative density increment yield a coarse global bound. The final transfer gives upper-half containment, a sharp ceiling and the equality classification at fixed maximum.

Alternatively, the stated additive-error estimate of Jordan, together with the upper-half input, the local exclusion and the final transfer argument of this paper, gives eventual sharpness with a threshold depending on $C_r$. Our descent replaces that dependence by an explicit construction: the sufficient threshold has logarithm $O(r^2(\log r)^2)$. We do not assume the unrestricted additive-error theorem or Jordan’s arity-specific certificate banks. The inputs are Kneser’s theorem, the upper-half results and the finite calculation presented below. We make no claim for smaller arities.

## 2 Definitions and assumptions

Fix an integer $r\ge16$. A nonempty finite set $A\subseteq\mathbb Z_{>0}$ has property $\mathcal P_r$ if

$$a\nmid b_1+\cdots+b_r \quad(a,b_1,\ldots,b_r\in A,\ b_i>a\text{ for all }i).$$

We call the divisor $a$ in this condition a *pivot*. Repetitions are permitted; the number of summands is exactly $r$. The property passes to subsets. Integer intervals are intersected with $\mathbb Z$. Write $B(u,v]=B\cap(u,v]$ and $R_a(B)$ for the image of $B$ in $\mathbb Z/a\mathbb Z$. For a subset $C$ of an additive group, $rC$ denotes its $r$-fold sumset. Define

$$c=\frac1{r+1},\quad \delta=\frac1{2r^2(r+1)},\quad T=128r^2(r+1),\quad E=200r^3,\quad s=\frac1r+\frac1E.$$

Here $s$ is a residue capacity, not the density of the physical set. Put

$$D'=\frac{2943}{50000},\quad \rho''=1-D',\quad \theta''=\rho''s,\quad \eta''=c-\theta'',\quad \tau'=10^{-6}.$$

For all $r\ge16$,

$$r\eta''\ge\frac{16}{17}-\frac{47057}{50000} \left(1+\frac1{200\cdot16^2}\right)=\frac{787231}{43520000000}>0,$$

because $r/(r+1)$ increases and $1+1/(200r^2)$ decreases. Thus $0<\theta''<c$.

**Upper-half input.** We use [8, Theorems 1, 2 and 4]. For a $\mathcal P_r$ set $B$ of actual maximum $n\ge T$ contained in $(n/2,n]$, the cardinality is at most $Q=\lceil cn\rceil$. Assume in addition that $|B|\ge(c-\delta)n$, and write $f=\lfloor(1-c)n\rfloor$ and $\Delta=Q-|B|$. By Theorem 2(3), the interval $[\min B,n]$ has at most $2\Delta+1$ holes. Consequently

$$n-\min B+1-(2\Delta+1)\le Q-\Delta, \qquad\text{so}\qquad \min B\ge f-\Delta.$$

For any $\mathcal P_r$ set of maximum $n\ge T$, an upper-half population of at least $(c-\delta)n$ elements implies that the entire set is in the upper half. The equality families at maximum $n$ are $[f+1,n]$, and $[f,n]\setminus\{n-1\}$ when $n\equiv r\pmod{r+1}$.

## 3 Residue trimming and local exclusion

We first bound the residue support of most pivots, then turn this information into a contradiction for small pivots in a suffix-dense set. We use Kneser’s theorem in finite abelian groups [7]; iterating its aperiodic form gives $|rY|\ge r|Y|-(r-1)$ when $rY$ is nonempty and aperiodic, since any period of an intermediate sumset is also a period of $rY$.

**Lemma 1** (Flexible residue trimming). *Let $r\ge3$ and let $B$ be a finite set with property $\mathcal P_r$. For any positive integer $E$, there is a subset $G\subseteq B$ with $|B\setminus G|\le E$ such that*

$$|R_a(B(a,n])|\le (1/r+1/E)a\qquad(a\in G),$$

*where $n=\max B$ (the empty case is trivial).*

*Proof.* For each $a\in B$ with a nonempty later suffix, let $C_a=R_a(B(a,n])$, let $H_a$ be the stabilizer of $rC_a$, and put $e_a=a/|H_a|$. The projected $r$-fold sumset in the quotient of order $e_a$ is aperiodic and avoids zero. If its projected support has cardinality $\kappa_a$, iterated Kneser’s theorem [7] gives

$$r\kappa_a-(r-1)\le e_a-1,\qquad |C_a|\le (a/e_a)\kappa_a.$$

No later element is divisible by $e_a$, since its projected residue would be zero. At the last element put $e_a=a$, with no later restriction to check. Each $e_a$ divides $a$, so the values $e_a$ are distinct: if $a<b$ had $e_a=e_b$, the later element $b$ would be divisible by $e_a$. Discard those $a$ with $e_a<E$. At most $E$ are discarded, and the displayed bounds give

$$|C_a|\le a/r+\frac{(r-2)a}{r e_a}\le (1/r+1/E)a.$$

This is an adjustable-cutoff form of Jordan’s good-residue lemma `pr_good_residues` [6].

The next lemma gives the exit estimate underlying Jordan’s `shift_row_success_cap` [6]. We include an elementary graph proof in the form used for our local exclusion.

**Lemma 2** (Translation exits). *Let $C$ be a nonempty subset of a finite abelian group, with $0\notin rC$. For each $x\in C$ set $Z_x=\{y\in C:x+y\notin C\}$. For every nonempty $X\subseteq C$, some $x\in X$ satisfies $|Z_x|\ge |X|/2$. Moreover*

$$\sum_{x\in C}|Z_x|\ge |C|^2/2.$$

**

*Proof.* Form a directed graph on $X$, putting an edge $u\to v$ when $v-u\in C$. It has no loops. If $C$ contains no opposite pair, the graph has no digons and at most $|X|^2/2$ edges. Otherwise $r$ is odd, since an opposite pair would yield a zero $r$-sum for even $r$. A directed triangle would give a zero triple, which could be padded with $(r-3)/2$ opposite pairs, also impossible. A loopless directed graph with no directed triangle on $t$ vertices has at most $t^2/2$ edges: if a digon exists, remove its endpoints. Each other vertex has at most two incident directed edges to these two endpoints, since three such edges would form a directed triangle. The number of removed edges is at most $2(t-2)+2$; induction completes the bound. The no-digon case and the cases $t\le1$ start the induction.

The number of missing outgoing targets from $x$ in $X$ is at most $|C\setminus(x+C)|=|Z_x|$. Hence some $x$ has at least $|X|/2$ exits. Taking $X=C$ and summing gives the second assertion.

We now adapt the exit-budget argument of `failed_shifts_budget` and `pr_dense_many_good_rows` in [6]. The purpose is to exclude small retained pivots uniformly down to the suffix-density level $\theta''<c$.

**Lemma 3.** *Let $B\subseteq[1,n]$ have property $\mathcal P_r$ and satisfy $|B(u,n]|\ge\theta''(n-u)$ at every integer cut $0\le u\le n$. Suppose $n\ge10^6rE$. If $G$ is the flexible trim of Lemma 1, then $G$ has no element at most $n/r$.*

*Proof.* The cut $u=n-1$ ensures that $n\in B$, since $\theta''>0$. Suppose $a\in G$ and $a\le n/r$. Write $\alpha=a/n$, $C_a=R_a(B(a,n])$ and $A_0=sa$. Thus $|C_a|\le A_0$, $0\notin rC_a$ and $E\le\tau'sn$. For a residue $x\in C_a$, put $Z_x=\{y\in C_a:x+y\notin C_a\}$.

**Step 1: Exact period counts.**

For a retained pivot $a<b<n/2$, put $\beta=b/n$ and $z_b=|Z_{b\bmod a}|/A_0$. For $\beta\le1/3$, define $k_1=\lceil\beta/\alpha\rceil$ and $k_2=\lceil(1-3\beta)/\alpha\rceil$. Reduction modulo $b$ is injective on each of the sets $B(b,2b]$ and $B(2b,3b]$. The union of their images is contained in $R_b(B(b,n])$ and hence has size at most $sb$. A pair of members of these two sets with equal image has first residue modulo $a$ in $C_a\setminus Z_{b\bmod a}$. Each such residue occurs at most $k_1$ times in the first interval; each residue occurs at most $k_2$ times in the remaining tail. Hence

$$\theta''(n-b)\le sb+k_1(A_0-|Z_{b\bmod a}|)+k_2 A_0.$$

For $1/3\le\beta<1/2$, there are at most two visits per residue modulo $b$ in the suffix. Repeated visits have first member in $B(b,n-b]$, so the same bound holds with $k_1=\lceil(1-2\beta)/\alpha\rceil$ and $k_2=0$. Rearranging gives the respective upper bounds

$$z_b\le1+\frac{\beta+k_2\alpha-\rho''(1-\beta)}{k_1\alpha}, \tag{1}$$

$$z_b\le1+\frac{\beta-\rho''(1-\beta)}{k_1\alpha}. \tag{2}$$

Both are valid at $\beta=1/3$ and agree there. The rounding boundaries and singleton cuts are retained in the verification.

**Step 2: Sum the exit restrictions.**

Apply Lemma 2 to the whole support $C_a$. The number of exits of a vertex $x$ is $|Z_x|$. Consequently

$$\sum_{x\in C_a}|Z_x|\ge |C_a|^2/2.$$

Choose an integer $m$ with $a<L=n-ma$, and distinct indices $j_1,\ldots,j_q$ in $\{1,\ldots,m-1\}$ such that every period $I_j=(n-(j+1)a,n-ja]$ selected lies strictly above $a$ and below $n/2$. Write $t=|C_a|/A_0$. The density on $(L,n]$ implies $\rho''\le t\le1$. Every class has one possible integer representative in each of the $m$ periods in that suffix. If $d_x$ counts the selected periods where class $x$ has no member of $G$, then

$$\frac1{A_0}\sum_x d_x\le (t-\rho'')m+\frac{\tau'}{\alpha}.$$

Indeed the total number of missing representatives, even over all $m$ periods, is at most $m|C_a|-\theta''ma+E$.

**Step 3: An affine upper envelope.**

Suppose the upper bounds for pivots in $I_{j_i}$ are at most $h_0+(i-1)\mu$, with $\mu\ge0$ and $h_0+q\mu\ge1$. A residue that first occurs in period $j_i$ has $d_x\ge i-1$. A residue absent from all selected periods has $d_x=q$ and $|Z_x|/A_0\le1$. In both cases $|Z_x|/A_0\le h_0+\mu d_x$. Summing and comparing with Step 2 yields

$$\frac{t^2}{2}\le t h_0+\mu\left((t-\rho'')m+\frac{\tau'}{\alpha}\right). \tag{3}$$

The difference of the two sides is a convex quadratic in $t$. Its minimum on $[\rho'',1]$ is attained at the projection of $h_0+m\mu$ onto that interval. A strictly positive minimum is a finite exclusion certificate.

**Step 4: Cover the full anchor range.**

For $0<\alpha\le1/60$, put $m=\lfloor3/(4\alpha)\rfloor$ and $j=\lceil9/(16\alpha)\rceil$. Define $L=n-ma$, $U=n-ja$, $l=L/n$, $u=U/n$ and $w=u-l$. Then $l\ge1/4$, $u\le7/16$ and $w\ge3/16-2\alpha>0$, so $a<L<U<n/2$. Every residue has exactly $j$ possible representatives in $(U,n]$ and $m-j$ in $(L,U]$. The suffix density and trim bound give

$$|G(L,U]|\ge sn\{w-D'(1-l)-\tau'\}.$$

The right side is positive, as follows already from $w\ge3/16-2/60$ and $1-l\le3/4$. Lemma 2 applied to $R_a(G(L,U])$ supplies a retained pivot $b$ in this window with

$$z_b\ge\frac12\left(1-\frac{D'(1-l)+\tau'}{w}\right) \ge \frac12\left(1-\frac{3D'/4+\tau'}{3/16-2\alpha}\right).$$

On the other hand, replacing the ceilings of the two physical period counts by their arguments plus one gives, according as $\beta\le1/3$ or $\beta\ge1/3$,

$$z_b\le\frac{D'(1-\beta)+2\alpha}{\beta+\alpha}, \qquad z_b\le\frac{D'(1-\beta)+\alpha}{1-2\beta+\alpha}.$$

These bounds follow directly by inserting $k_1\le\beta/\alpha+1$, $k_2\le(1-3\beta)/\alpha+1$ in the first population inequality, or $k_1\le(1-2\beta)/\alpha+1$ in the second; use $1-z_b\ge0$. The first bound decreases in $\beta$, the second increases. Their maximum in the chosen window is at most

$$\max\left\{\frac{3D'/4+2\alpha}{1/4+\alpha}, \frac{9D'/16+\alpha}{1/8+\alpha}\right\}.$$

The lower bound decreases with $\alpha$, and both upper bounds increase (since $3D'/4<1/2$ and $9D'/16<1/8$). At $\alpha=1/60$ the lower bound exceeds this maximum by

$$\frac{343931}{62900000}>0.$$

This rules out all small anchors.

For $1/60\le\alpha\le1/16$, the ceiling boundaries of (1)–(2) and the period endpoints are the affine lines

$$\beta=1/3,\quad i\alpha,\quad(1-i\alpha)/3,\quad (1-i\alpha)/2,\quad 1-i\alpha\qquad(0\le i\le60).$$

Intersect these lines pairwise in the strip $\alpha\le\beta\le1/2$, including the two bounding lines. Their intersection abscissas and the two endpoints partition the $\alpha$ range into 88 open intervals and 89 singleton cuts. On an open interval the relevant line order is fixed. For fixed ceilings, each upper bound increases with $\beta$; it suffices to check the right-hand endpoint limit of each subinterval, and the exact value at each breakpoint. On a line $\beta=p+q'\alpha$ with fixed ceilings the value has form $A+B/\alpha$, so its supremum is at an endpoint of the $\alpha$ interval. At singleton cuts, evaluate the exact ceilings separately. This gives a uniform bound for every admissible period, with closed endpoints allowed as an overestimate.

The frozen certificate file `certificates149.json` supplies the period indices, $m,h_0,\mu$ and quadratic minimizer for each of these cells. The companion verifier `verify-frozen149.mjs` checks them using exact rational arithmetic. For an open cell $(u,v)$ the verifier uses $\tau'/u$ in place of $\tau'/\alpha$, a safe overestimate. It verifies both the affine period bounds and the strictly positive minimum of the difference in (3). The minimum margins are

$$\frac{161883367}{360000000000}\quad\text{(open cells)},\qquad \frac{555389827}{35156250000}\quad\text{(singleton cuts)}.$$

All computations are finite and rational. The breakpoint argument, rather than numerical sampling, ensures coverage of the continuum. Thus (3) is impossible for every remaining $\alpha$, proving the lemma.

## 4 A capacity bound for complete residue visits

The complete-visit core and its lifting property are Jordan’s tools: compare `levelCore`, `pr_block_core_count` and `levelCore_pr_general` in [6]. We restate the corresponding counting bound and shell property in our notation, with the adjustable residue capacity from Lemma 1.

**Lemma 4** (Repeated core and shell lifting). *Let $B$ be a $\mathcal P_r$ set with maximum $n$. Let $G$ be obtained by flexible trimming of $B(n/r,n]$. Assume $G$ is nonempty and $a=\min G\le n/2$. Write $n=ka+u$, where $2\le k\le r-1$ and $0\le u<a$. Define*

$$D_k=\{z\in[1,u]:ja+z\in G\text{ for all }1\le j\le k\}.$$

*Then*

$$|G|\le1+\min\{ksa,(k-1)sa+|D_k|\}.$$

*For every integer $1\le t\le u$, the shell $D_k(\lfloor t/k\rfloor,t]$ has property $\mathcal P_r$.*

*Proof.* There are at most $sa$ later residue classes modulo $a$, by flexible trimming. No zero class can occur, since repeating a later multiple of $a$ would violate $\mathcal P_r$. Each other class has at most $k$ later visits. A class has $k$ visits only if it is represented by an offset $z\in D_k$. This gives both capacity bounds.

For the shell statement, suppose $z<e_i$ are members of that shell and $\sum_{i=1}^r e_i=qz$ for an integer $q$. Since $z>t/k$ and $e_i\le t$, we have $r<q\le rk$. Choose integers $j_i\in[1,k]$ with sum $q$ by distributing $q-r$ increments among $r$ slots. The members $j_i a+e_i$ of $G$ are strictly larger than $a+z$ and sum to $q(a+z)$. This contradicts $\mathcal P_r$ at $a+z$.

## 5 Density-increasing descent

The local exclusion bounds the number of elements at most $n/r$. Jordan’s `pr_few_blocks_absolute`, `pr_levelCore_absolute_count` and `pr_core_slope_step` [6] use related core-count and slope arguments to obtain additive estimates. Instead of assuming an additive-error bound, we quantify the capacity loss and use it to force a finite sequence of density increments. To do so, set

$$\begin{aligned} g&=\frac{r-3}{(r+1)(r^3-r^2-2)},& h&=g-\frac1E,& n_{\rm loc}&=10^6rE,\\ \theta_0&=\theta'',&\eta_0&=c-\theta_0,\\ v&=\xi=h/8,&\sigma&=1+h/(2c). \end{aligned}$$

Since $g\ge1/(5r^3)$ and $g<c$, we have $0<h<c$; also $0<\eta_0<c$ and $\sigma>1$. The local exclusion implies that a $\mathcal P_r$ set with maximum $n\ge n_{\rm loc}$ and every integer suffix of density at least $\theta_0$ has at most $E$ elements at most $n/r$. Otherwise a flexible trim would retain one such pivot.

**Lemma 5** (Capacity envelope). *For $p\ge c$, $2\le k\le r-1$ and $0\le x<1$, one has*

$$\frac{\min\{ks,(k-1)s+pkx/(k-1)\}}{k+x} \le \frac{p}{c}(c-h).$$

**

*Proof.* At $p=c$ and $s=1/r$ the two branches meet at $x_0=(r+1)(k-1)/(rk)\in(0,1)$. The first branch divided by $k+x$ decreases, and the second increases: its derivative has the sign of $ck^2/(k-1)-(k-1)/r>0$, using $ck/(k-1)>1/r$. The maximum is therefore

$$v_k=\frac{k^2}{rk^2+(k-1)(r+1)}.$$

The difference is

$$c-v_k=\frac{(k-1)(r+1)-k^2}{(r+1)(rk^2+(k-1)(r+1))}\ge g.$$

The numerator is concave in $k$ and equals $r-3$ at both endpoints; the denominator increases and at $k=r-1$ equals $(r+1)(r^3-r^2-2)$. Increasing $s$ by $1/E$ increases the left side by at most $1/E$, since $k/(k+x)\le1$. Finally multiplying both branches at $p=c$ by $p/c\ge1$ dominates the branches at $p$. This proves the bound.

**Lemma 6** (Density-increasing descent). *Set*

$$n_0'=\left\lceil\max\left\{ n_{\rm loc},T,(E+1)/\eta_0,(2E+2)/v,8(2E+1)/h \right\}\right\rceil.$$

*Assume that $A$ is a nonempty finite set of positive integers with property $\mathcal P_r$ and actual maximum $M\ge n_0'/\eta_0$ and density $\lambda=|A|/M\ge c+v$. Then there is a set $A'$ with property $\mathcal P_r$, of actual maximum $M'<M$, satisfying*

$$|A'|/M'>\sigma\lambda,\qquad M'\ge c\xi\eta_0 M .$$

**

*Proof.* **Step 1: Select a dense record prefix.**

Choose the first maximizer $n$ of $|A\cap[1,x]|-\theta_0x$ over integers $0\le x\le M$, and set $B=A\cap[1,n]$. Its record value is positive, so $n\in A$. The record comparison gives

$$|B|\ge \lambda n+(\lambda-\theta_0)(M-n)\ge \lambda n, \qquad n\ge \frac{\lambda-\theta_0}{1-\theta_0}M\ge\eta_0M .$$

Every suffix of $B$ has density at least $\theta_0$. Thus $n\ge n_0'$ and the local exclusion leaves at most $E$ elements at most $n/r$. Trim $B(n/r,n]$ separately by Lemma 1, obtaining $G$; then $|B|\le|G|+2E$. If $G$ is empty or contained in $(n/2,n]$, the upper-half input gives $|G|\le\lceil cn\rceil$ (if nonempty, its actual maximum is greater than $n/2\ge T$, since $n_{\rm loc}\ge2T$). This contradicts $|B|\ge(c+v)n$ and the definition of $n_0'$.

**Step 2: Decompose the repeated-visit core.**

Otherwise let $a=\min G$, $n=ka+u$, $2\le k\le r-1$, $0\le u<a$. Let $D_k$ be the offsets with all $k$ visits in $G$, as in Lemma 4. We have

$$|G|\le1+\min\{ksa,(k-1)sa+|D_k|\}.$$

Split $D_k$ successively into shells $(\lfloor t/k\rfloor,t]$, beginning at $t=u$ and replacing $t$ by $\lfloor t/k\rfloor$ while $t\ge\xi n$. Each shell has property $\mathcal P_r$ by Lemma 4. Suppose that every examined shell has cardinality at most $\sigma\lambda t$ at its ambient endpoint $t$. The sum of their ambient endpoints is at most $ku/(k-1)$. The unexamined remainder contains at most $\xi n$ integers. Hence

$$|D_k|\le \sigma\lambda ku/(k-1)+\xi n.$$

**Step 3: Extract a denser set.**

The capacity envelope (with $p=\sigma\lambda$) then yields

$$|B|\le \big[\sigma\lambda(1-h/c)+\xi\big]n+2E+1 \le (\lambda-h/2+\xi)n+2E+1 < \lambda n,$$

using $\lambda\ge c$, $\sigma(1-h/c)=1-h/(2c)-h^2/(2c^2)$ and $n\ge 8(2E+1)/h$. This is impossible. Thus at least one examined shell has cardinality greater than $\sigma\lambda t$ at its endpoint $t$. Take $A'=D_k(\lfloor t/k\rfloor,t]$, the actual set of offsets in this shell, rather than the whole ambient interval. Its actual maximum satisfies $M'\le t\le u<a<n$, $|A'|/M'>\sigma\lambda$, and $M'\ge |A'|>ct\ge c\xi n\ge c\xi\eta_0 M$.

**Theorem 7** (Effective sharpness without the unrestricted additive theorem). *Fix an integer $r\ge16$ and let $A$ be a nonempty finite set of positive integers with property $\mathcal P_r$ and maximum $M$. With the upper-half results stated in Section 2 and the finite exclusion proved in Lemma 3, the following explicit thresholds give eventual stability and sharpness. No unrestricted additive-error hypothesis is needed. One sufficient actual-maximum threshold is constructed as follows:*

$$\begin{aligned} H_0&=\lceil n_0'/\eta_0\rceil,& K_0&=\lceil1/(c\xi\eta_0)\rceil,& p_0&=\lceil2c/h\rceil,\\ J_0&=p_0\ell,& B_0&=H_0K_0^{J_0},& B_1&=\lceil B_0/c\rceil , \end{aligned}$$

*where $\ell$ is the least positive integer with $2^\ell>r+1$. Put*

$$\varepsilon_0=\min\{\eta_0/3,\delta/2,h/8\},\qquad n_1'=\left\lceil\max\left\{ n_{\rm loc},T,\frac{3(E+1)}{2\eta_0}, \frac{4(2E+1)}{\delta},\frac{4(B_1+2E+1)}{h} \right\}\right\rceil$$

*and*

$$M_0=\left\lceil\max\left\{\frac{3n_1'}{2\eta_0}, 60(1/\eta_0+2)\right\}\right\rceil.$$

*If $M\ge M_0$ and $|A|\ge(c-\varepsilon_0)M$, then $A\subseteq(M/2,M]$. For every integer $N\ge(r+1)M_0$, every $\mathcal P_r$ subset of $[1,N]$ has size at most $\lceil N/(r+1)\rceil$, and this bound is attained. At fixed maximum $M\ge M_0$, equality holds precisely for the families in the upper-half input.*

*Proof.* **Step 1: Establish a coarse global bound.**

Bernoulli’s inequality gives

$$\sigma^{p_0}\ge1+\frac{p_0h}{2c}\ge2, \qquad\text{hence}\qquad c\sigma^{J_0}>1.$$

Write $\lambda=|A|/M$. If $M\ge B_0$ and $\lambda\ge c+v$, Lemma 6 can be applied $J_0$ times, since each step decreases the actual maximum by at most a factor $K_0$ and every intermediate actual maximum before the final step is at least $H_0$. The final density would exceed one, a contradiction. Thus actual-maximum density is less than $c+v$ for maximum at least $B_0$. Every $\mathcal P_r$ subset of $[1,t]$ for $t\ge B_1$ has size at most $(c+v)t$: otherwise its actual maximum is at least its cardinality, greater than $ct\ge B_0$.

**Step 2: Exclude lower-half members of the record prefix.**

Now suppose $M\ge M_0$ and $|A|\ge(c-\varepsilon_0)M$. Repeat the record construction at $\theta_0$, obtaining $B$ of maximum $n\ge(\eta_0-\varepsilon_0)M\ge 2\eta_0M/3\ge n_1'$ and density at least $c-\varepsilon_0$. Local exclusion again removes at most $E$ lower members and flexible trimming costs at most another $E$. Suppose $B$ has a lower-half member. If the retained $G$ is empty or entirely above $n/2$, the upper-half isolation theorem at maximum $n$ implies $|B|<(c-\delta)n+2E<(c-\varepsilon_0)n$. Otherwise split the complete-visit core into shells down to the cutoff $B_1$, use the coarse bound at every examined endpoint, and bound the remaining population by $B_1$. The capacity envelope now gives

$$|B|\le (c+v-h)n+B_1+2E+1 <(c-\varepsilon_0)n$$

by $v=h/8$, $\varepsilon_0\le h/8$, and $n\ge4(B_1+2E+1)/h$. Both cases contradict the record density. Hence $B$ lies in the upper half.

**Step 3: Transfer stability to the original maximum.**

Write $d_0=M-n$. The record comparison gives the deficit $\Delta_B=\lceil cn\rceil-|B|\le\varepsilon_0M-\eta_0d_0+1$, whence $d_0\le(\varepsilon_0M+1)/\eta_0$. The upper-half input yields

$$\begin{aligned} \min A=\min B &\ge (1-c)M-\varepsilon_0M-(1-c-\eta_0)d_0-2\\ &\ge (1-c)(1-\varepsilon_0/\eta_0)M-1/\eta_0-2\\ &\ge 8M/15-1/\eta_0-2>M/2. \end{aligned}$$

Here we used $r\ge16$, $0<1-c-\eta_0<1$, $\varepsilon_0\le\eta_0/3$, and $M\ge60(1/\eta_0+2)$.

**Step 4: Deduce the sharp bound and equality.**

For an actual maximum $M\ge M_0$, if $|A|\ge\lceil cM\rceil$, the stability conclusion and the upper-half input give $|A|\le\lceil cM\rceil$ and the asserted equality cases. Otherwise the bound is immediate. For an ambient interval $[1,N]$ with $N\ge(r+1)M_0$, any exceeding set has maximum $M\ge |A|>cN\ge M_0$, so the bound at $M\le N$ is a contradiction. The top interval $[\lfloor(1-c)N\rfloor+1,N]$ attains the ceiling: each sum of $r$ later members at a pivot $a$ lies strictly between $ra$ and $(r+1)a$.

For $r\ge16$ the parameter estimates $h\ge(1/5-1/200)r^{-3}$ and $r\eta_0\ge787231/43520000000$ show that $H_0,K_0$ and the remaining factors outside $K_0^{J_0}$ grow at most polynomially in $r$, while $p_0=O(r^2)$ and $\ell=O(\log r)$. Consequently $\log M_0=O(r^2(\log r)^2)$. These are sufficient theoretical thresholds, not optimal ones. The argument depends on the stated upper-half results and the explicitly verified local finite exclusion. Its effective threshold is independent of the external additive-error constant. Extension to smaller arities requires an appropriate local exclusion and is not inferred from this argument.

**Alternative transfer using an additive bound.** Suppose instead that the estimate $|X|\le ct+C_r$ holds for every $\mathcal P_r$ subset $X$ of $[1,t]$, with some $C_r\ge0$, as in the result reported in [5]. Put

$$B_1^{(C)}=\max\{1,\lceil C_r/v\rceil\}.$$

For every integer $t\ge B_1^{(C)}$ the estimate implies $|X|\le(c+v)t$. Replace $B_1$ by $B_1^{(C)}$ in the definitions of $n_1'$ and $M_0$ in Theorem 7. Steps 2–4 of its proof then apply without change: the local exclusion and the upper-half input do not depend on $C_r$, and the only use of Step 1 is the coarse density bound on the examined shells. This alternative gives the same eventual conclusions, including the stability gap, but with a sufficient threshold depending on $C_r$. The stated additive-error result does not specify a numerical value of that constant. The descent above establishes the requisite coarse bound and an explicit threshold without using it.

## 6 Verification scope and further questions

The local finite calculation is over the normalized anchor interval, not over physical sets of unbounded maximum. The accompanying frozen JSON has 88 open cells and 89 singleton cuts. The exact files are identified by the following SHA-256 digests (each digest is printed on two lines):

> `certificates149.json`\
> `b67e18df45ba9c1a51973c94f02e46df`\
> `18ba467ef4df397eec4e1092028fb54d`\
> `verify-frozen149.mjs`\
> `4632ac3c0ff991b4c9819c846bc38d2c`\
> `eaac945f0595000b905cb1ceb8021d74`

To verify the certificates, run the following command with both files in the same directory:

> `node verify-frozen149.mjs certificates149.json`

The archived execution with Node.js v22.23.5 verified all 177 records. The independent verifier checks the stored rows, exact breakpoint order and rational endpoint inequalities; no optimizer is needed to verify them. The density descent and the subsequent global transfer are mathematical arguments, not a search over maxima. The proof uses the upper-half theorem of [8] and does not assert a new Lean kernel verification. Improving the sufficient threshold and extending the local exclusion to smaller arities are separate questions.

## Use of AI tools

Generative AI tools (ChatGPT, Codex and Claude) were used in developing the mathematical arguments, checking calculations, auditing proofs and drafting and revising the manuscript.

## References

[1] P. Erdős and A. Sárközy, On the divisibility properties of sequences of integers, *Proc. London Math. Soc.* (3) 21 (1970), 97–101. doi:10.1112/plms/s3-21.1.97.

[2] Erdős Problems, Problem 13, erdosproblems.com/13. The catalogue distinguishes the two-summand problem from the later general-arity question.

[3] B. Bedert, On a problem of Erdős and Sárközy about sequences with no term dividing the sum of two larger terms, arXiv:2301.07065, Theorems 2 and 5.

[4] P. Erdős, Some of my forgotten problems in number theory, *Hardy–Ramanujan J.* 15 (1992), 34–50, Section 4. doi:10.46298/hrj.1992.125.

[5] Jordan, Reported formal solution of the generalized Erdős divisibility problem, Conjectures.io, reported result record dated 30 November 2026. `https://conjectures.io/results/508d0713-66a9-4569-9161-a347994d2807`.

[6] Jordan, *Main.lean*, formal source accompanying [5], version identified by SHA-256 `f51723e5e7b12778201f821eda74b2f97` `a8378f11009fa8098fad8ecfd5184aa`. `https://conjectures.io/results/508d0713-66a9-4569-9161-a347994d2807/solution`.

[7] M. B. Nathanson, *Additive Number Theory: Inverse Problems and the Geometry of Sumsets*, Graduate Texts in Mathematics 165, Springer, 1996.

[8] P. Poletti, Sharp bounds and extremal configurations for divisible-sum-free sets in the upper half, preprint (2026). `https://www.alphaxiv.org/abs/2612.divisible-sum-free-extremal-configurations`.
