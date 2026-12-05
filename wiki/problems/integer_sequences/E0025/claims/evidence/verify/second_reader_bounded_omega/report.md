---
name: problems/integer_sequences/E0025/claims/evidence/verify/second_reader_bounded_omega/report
title: "Second reader's report on the bounded exponent-one rank theorem (Problem 25)"
desc: |
  The report of 2026-12-05 of a second reader on Plasma AI's theorem that the
  sifted set of Problem 25 has natural density when a bounded number of primes
  divide each modulus exactly once: verdict stands, with one definition of
  logarithmic density to correct before filing.
created: 2026-12-05T03:53:20Z
updated: 2026-12-05T03:53:20Z
---

***

VERDICT: STANDS

### 1. Statement the corpus may file — kernel note, lines 15–36

For every integer $r\ge0$, every finite or infinite set $Q$ of distinct positive integers, and every choice of one integer $a_q$ for each $q\in Q$, assume that $\lambda(q)=\#\{p\text{ prime}\mid v_p(q)=1\}\le r$ for all $q\in Q$, where $v_p(q)$ is the exponent of $p$ in $q$. Let $[a]_q$ be the residue class in $\widehat{\mathbb Z}$, with Haar probability $\mu([a]_q)=1/q$. Put

$$
U=\bigcup_{q\in Q}[a_q]_q,\qquad
B=\{n\in\mathbb N_{>0}\mid \exists q\in Q,\ q\le n,\ n\equiv a_q\pmod q\},
\qquad A=\mathbb N_{>0}\setminus B.
$$

Then the natural densities $d(E)=\lim_{X\to\infty}|E\cap[1,X]|/X$ exist for both sets, with $d(B)=\mu(U)$, $d(A)=1-\mu(U)$, and

$$
\lim_{X\to\infty}\frac{1}{\log X}\sum_{\substack{1\le n\le X\\n\in A}}\frac1n
=1-\mu(U).
$$

Here $\mu(U)$ is the supremum of the periodic densities of the full unions over finite $F\subseteq Q$. For $1\le n_1<n_2<\cdots$, negating the problem's condition “for every $i$, $n<n_i$ or $n\not\equiv a_i\bmod n_i$” gives exactly $B$. Since $\lambda(q)\le\omega(q)=\#\{p:p\mid q\}\le\Omega(q)=\sum_p v_p(q)$, the statement includes bounded distinct-prime count, with arbitrary exponents and residues. It also allows unbounded $\omega$, as witnessed by the squares of successive primorials, all with $\lambda=0$. The theorem and its proof in the research note stand. Kernel note: `wiki/research/erdos_25/squarefull_kernel_truncation.md`, line 15 · Problem 25: `wiki/problems/integer_sequences/E0025/_index.md`, line 23

### 2. Wording to correct before filing — the entry put to the reader, lines 56–59

The literal equivalence $H_A(X)\sim\delta\log X$, where $H_A(X)=\sum_{n\le X,\,n\in A}1/n$, is undefined at $\delta=0$. Use $H_A(X)=\delta\log X+o(\log X)$ for all $\delta\in[0,1]$. For example, take the residues $0\bmod2,\ 0\bmod3,\ 1\bmod4,\ 1\bmod6,\ 11\bmod12$. Their full classes cover every residue modulo 12. With activation, $A=\{1,11\}$, so $H_A(X)=12/11$ for every $X\ge11$, while $1-\mu(U)=0$. Thus the submission's gloss cannot be quoted literally. The normalized limit in finding 1 is the definition already used in the corpus. Submission: the entry put to the reader, line 56 · Corpus definition: `wiki/research/erdos_25/basic_reductions.md`, line 22

### 3. Finite counting input — rank note, lines 39–70, correct

Take any finite list of classes $C_i=[a_i]_{q_i}$, including repeated moduli, and any real $T\ge1$. Normalize $0\le a_i<q_i$. Write $D_i=\{n\ge q_i\mid n\equiv a_i\bmod q_i\}$, $\beta=\mu(\bigcup_i C_i)$, and $\kappa(q)=\sum_{d\mid q}\varphi(d)/d$. Then $|[1,T]\cap\bigcup_i D_i|\le T\beta\max_i\kappa(q_i)$, hence the count is at most $2^rT\beta$ if every $\Omega(q_i)\le r$. The empty list has count zero.

Assign each deleted point to its first covering $D_i$. The resulting $E_i$ are disjoint. Set $c_i=|E_i\cap[1,T]|/T$ and $\alpha=\sum_i c_i$. For $0\le b<d$, the delayed points of residue $b$ are exactly $b+dj$ with $1\le j\le\lfloor(T-b)/d\rfloor$. Their count is $\max(0,\lfloor(T-b)/d\rfloor)\le T/d$. Every point contributing to $S_{d,b}=\sum_{i:\,d\mid q_i,\ a_i\equiv b\bmod d}c_i$ has that residue and is at least $q_i\ge d$. Disjointness gives $S_{d,b}\le1/d$, including $b=0$. Rank note: `wiki/research/erdos_25/bounded_prime_rank.md`, line 37

### 4. Second moment and constant — rank note, lines 47–59 and 72–105, correct

For $Z=\sum_i q_i c_i\mathbf1_{C_i}$, the class measures $1/q_i$ give $\mathbb EZ=\alpha$. For each ordered pair $i,j$, put $g=\gcd(q_i,q_j)$ and $\ell=\operatorname{lcm}(q_i,q_j)$. The Chinese remainder theorem (CRT) gives one class modulo $\ell$ exactly when $a_i\equiv a_j\bmod g$, and an empty intersection otherwise. Its measure in the compatible case is $1/\ell$, with $q_iq_j/\ell=g$. Thus

$$
\mathbb EZ^2
=\sum_{i,j\ {\rm compatible}}c_ic_j g
\le\sum_d\varphi(d)\sum_{b=0}^{d-1}S_{d,b}^2
\le\sum_i c_i\kappa(q_i).
$$

Grouping $j/g$ for $1\le j\le g$ by reduced denominator gives $g=\sum_{d\mid g}\varphi(d)$. The face sums run over positive divisors of the listed moduli. Each compatible ordered pair contributes for **every** $d\mid g$ at the unique $b=a_i\bmod d$. Additional terms are nonnegative. For $0,1\bmod2$ at $T=4$, the second moment is $5/8$ and the first upper bound is $7/8$. The next inequality uses $S_{d,b}^2\le S_{d,b}/d$, then sums once for each $d\mid q_i$. Prime-power factors give $\kappa(q)=\prod_{p^e\parallel q}(1+e(1-1/p))\le\prod_{p^e\parallel q}(e+1)\le2^{\Omega(q)}$, including $q=1$. Cauchy–Schwarz on the union gives $\alpha^2\le\beta\mathbb EZ^2\le\beta\alpha\max_i\kappa(q_i)$. Divide when $\alpha>0$. At $\alpha=0$ the count is zero. This proves exactly the kernel note's (1), lines 38–52. The unused harmonic version follows by weighting the disjoint points by $1/n$ and using $\sum_{1\le j\le(T-b)/d}1/(b+dj)\le H_{\lfloor T/d\rfloor}/d\le H_{\lfloor T\rfloor}/d$, where $H_k=\sum_{j=1}^k1/j$.

### 5. Powerful moduli — kernel note, lines 54–81, (2)–(4), correct

For each prime exponent $e$ of a powerful $m$, an even $e$ contributes $p^{e/2}$ to $a$. An odd $e\ge3$ contributes $p$ to $b$ and $p^{(e-3)/2}$ to $a$. This gives the unique $m=a^2b^3$ with $b$ squarefree, including $1$. For $T\ge1$ the count is the sum of $\lfloor\sqrt{T/b^3}\rfloor$ over squarefree $b\le T^{1/3}$, at most $3\sqrt T$ since $\sum_{b\ge1}b^{-3/2}\le3$. On $2^jM<m\le2^{j+1}M$, $j\ge0$, the reciprocal sum is at most $3\sqrt2\,2^{-j/2}/\sqrt M$. An alternative explicit tail bound is $6/\sqrt M$, by integrating $3\sqrt v/v^2$ from $M\ge1$ to infinity. The full sum $S=\sum_{m\ {\rm powerful}}1/m$ is at most $(\sum a^{-2})(\sum b^{-3})\le3$. Finally the lcm $L_0(M)$ divides the product of the powerful integers through $M$, so $\log L_0(M)\le3\sqrt M\log(2M)$.

### 6. Squarefree reciprocal sums — kernel note, lines 83–124, (5)–(7), correct

Put $h(T)=\log\log(3T)$, $P(T)=\sum_{p\le T}1/p$ and $V(T)=1+P(T)$. The cited standard inputs are Chebyshev's $\vartheta(y)=\sum_{p\le y}\log p\ll y$ for $y\ge1$ and Mertens' upper bound $P(T)\ll h(T)$ for $T\ge1$, both with absolute constants. Explicit choices here are $\vartheta(y)\le3y$ and $V(T)\le64h(T)$. For the first, the primes in $(2^{j-1},2^j]$ divide $\binom{2^j}{2^{j-1}}$ for $j\ge1$. Summing their log bounds gives $\vartheta(y)\le4y\log2$. Splitting primes at $\sqrt y$ gives $\pi(y)\le7y/\log y$ for $y>1$. Partial summation gives $V(T)\le1+7/\log T+7\log(\log T/\log2)\le64h(T)$ for $T\ge16$. Below 16 use $V(16)<4<64h(1)$.

Let $\mathcal T_r$ consist of the squarefree positive integers with at most $r$ prime factors. For (5), the ordered prime tuples give $R_r(T)=\sum_{t\le T,\,t\in\mathcal T_r}1/t\le\sum_{j=0}^rP(T)^j/j!\le V(T)^r$. For (6), expand $\log t=\sum_{p\mid t}\log p$. Removing $p$ gives $m=t/p\in\mathcal T_{r-1}$, $p\le T/m$ and $p\nmid m$. Dropping the last restriction gives the upper bound $\sum_{m\le T,\,m\in\mathcal T_{r-1}}\vartheta(T/m)\le3TR_{r-1}(T)$, always with $T/m\ge1$. Counting $t\le\sqrt T$ separately and using $\log t>\tfrac12\log T$ above it yields, for $r\ge1$ and $T>1$,

$$
A_r(T)=|\mathcal T_r\cap[1,T]|\le\sqrt T+6TR_{r-1}(T)/\log T
\le 7TV(T)^{r-1}/\log T.
$$

For (7), when $\sqrt X\le Y<X$ and $X>1$, the exact sum over $Y<t\le X$ is $A_r(X)/X-A_r(Y)/Y+\int_Y^X A_r(v)v^{-2}\,dv$. Dropping the negative endpoint and using $\log v\ge\log Y$ gives

$$
\sum_{\substack{Y<t\le X\\t\in\mathcal T_r}}\frac1t
\le7V(X)^{r-1}\left(\frac1{\log X}+\frac{\log(X/Y)}{\log Y}\right).
$$

Thus $7\cdot64^{r-1}$ works with the printed factor $h(X)^{r-1}$. At $r=1$, $h(X)^0=1$ and the constant is 7. At $r=0$, $\mathcal T_0=\{1\}$, $R_0(T)=1$ for $T\ge1$, and the interval sum is zero for $Y\ge1$.

### 7. Moving cutoff and large kernels — kernel note, lines 126–179, (8)–(12), correct

Fix a periodic $W$ of integer period $K\ge1$ before taking the limit in $X$. Factor each $q=mt$ uniquely by putting its full prime powers of exponent at least two in $m$, and its exponent-one primes in $t$. Then $m$ is powerful, $t\in\mathcal T_r$, and $(m,t)=1$. Take $M=\lfloor\log X\rfloor$, $L=\operatorname{lcm}(K,L_0(M))$, $\eta=1/\log X$. For large $X$, $\log L\le\log K+3\sqrt M\log(2M)=o_K(\log X)$.

A delayed class contributes at most $X/q$ points by finding 3. Every active $q$ satisfies $t\le q\le X$. Extending the sum over distinct pairs $(m,t)$ to the full product gives at most $6X V(X)^r/\sqrt M$ points from $m>M$. This is $o_r(X)$ since $M\ge\tfrac12\log X$ eventually. This is the first use of one residue per distinct original modulus.

### 8. Refinement on a fibre — kernel note, lines 181–225, (13)–(15), correct

If $m\le M$ then $m\mid L$. With $g=\gcd(q,L)=m\gcd(t,L)$, set $u=q/g=t/\gcd(t,L)$. Thus $D=\operatorname{lcm}(L,q)=Lu$, $q\mid D$, $D\le Lt$, and $u$ is squarefree with $\Omega(u)\le r$. On $n=b+Lk$, $0\le b<L$, the intersection exists exactly when $g\mid a_q-b$. In that case $(L/g)k\equiv(a_q-b)/g\bmod u$ is one class modulo $u$ since $(L/g,u)=1$. This is one class modulo $D$ in $n$.

Activating at $D$ gives a subset of the original deletion. Since $b+L(u-1)<Lu\le b+Lu$, the exact lower bound is $k\ge u$, including $k\ge1$ when $u=1$. The upper bound is $\lfloor(X-b)/L\rfloor\le X/L$. Only classes with $q\le D\le X$ can contribute, so the active list is finite. Repeated quotient moduli really occur. At $X=100$, $K=1$, $L=4$, the classes $0\bmod5$ and $4\bmod20$ on $b=0$ give respectively $k\equiv0$ and $k\equiv1\bmod5$.

Write $U_{\le M}$ for the full small-kernel union and $\beta_b=L\mu(U_{\le M}\cap[b]_L)$. On the fibre, each full quotient class mod $v$ has conditional measure $1/v$, by counting its lift mod $Lv$. This also identifies finite union measures by counting one common period, and increasing unions by continuity. The active quotient union has measure at most $\beta_b$. Apply (1) on each fibre with rank $\Omega(u)\le r$ and real cutoff $T=X/L\ge1$ eventually, since $\log L=o_K(\log X)$. Since $K\mid L$, $W$ contains whole fibres. The refined union $B_X^*$ therefore satisfies

$$
|B_X^*\cap W\cap[1,X]|
\le 2^r(X/L)\sum_{\substack{0\le b<L\\{}[b]_L\subseteq W}}\beta_b
=2^rX\mu(U_{\le M}\cap W)\le2^rX\mu(U\cap W).
$$

### 9. Cost of changing the activation — kernel note, lines 227–267, (16)–(19), correct

Every lost small-kernel point has a witness with $q\le n<D\le Lt$. At most $\lfloor\eta X\rfloor$ positive integers satisfy $n\le\eta X$. For the others, $Y=\eta X/L<t\le q\le X$. Summing the single-class bound gives (18), at most $\eta X+XS\sum_{Y<t\le X,\,t\in\mathcal T_r}1/t$. This is the second use of singleton distinctness. The finite counting lemma allows every finite list of residues at a quotient modulus.

Exactly $\log(X/Y)=\log L+\log\log X=O_K(\sqrt{\log X}\log\log X)$. Hence $\log Y\sim\log X$ and $\sqrt X\le Y<X$ eventually. For $r\ge1$, (18) divided by $X$ is bounded by

$$
\frac1{\log X}+21V(X)^{r-1}
\left(\frac1{\log X}+\frac{\log(X/Y)}{\log Y}\right).
$$

The two terms inside the parentheses, after multiplication by $V(X)^{r-1}$, are $O_r(h(X)^{r-1}/\log X)$ and $O_{r,K}(h(X)^r/\sqrt{\log X})$. Both tend to zero for fixed $r,K$. For $r=0$ the interval sum eventually vanishes. At each $X$, the original count in $W$ is bounded by the sum of the large-kernel count, the refined count in $W$, and this loss. The two errors divided by $X$ tend to zero independently of the family, while $\mu(U_{\le M}\cap W)\le\mu(U\cap W)$ at every $X$. This proves $\overline d(B\cap W)\le2^r\mu(U\cap W)$ with the moving split and fixed $W$.

### 10. Finite approximation, density and endpoints — kernel note, lines 269–293, (20), correct

Fix a finite $F\subseteq Q$. Let $U_F$ and $B_F$ be its full and delayed unions. On positive integers $B_F\subseteq U_F$, and all exceptions lie among the positive normalized residues $a_q$ for $q\in F$. Thus $B\setminus B_F$ and $B\cap(\widehat{\mathbb Z}\setminus U_F)$ differ on finitely many integers. The difference can be nonempty. With $0\bmod2,\ 2\bmod5$ and $F=\{5\}$, it is exactly $\{2\}$. Apply (8) with the fixed periodic complement of $U_F$ to get

$$
\overline d(B\setminus B_F)\le2^r\mu(U\setminus U_F),\qquad
\mu(U_F)\le\underline d(B)\le\overline d(B)
\le\mu(U_F)+2^r\mu(U\setminus U_F).
$$

The squeeze uses $B_F\subseteq B$ and $d(B_F)=\mu(U_F)$ by periodicity up to finitely many points. Along any increasing finite exhaustion, $\mu(U_F)\uparrow\mu(U)$. In particular for every $\varepsilon>0$ a finite $F$ gives $\overline d(B\mathbin{\triangle}(U_F\cap\mathbb N_{>0}))<\varepsilon$, and the squeeze gives $d(B)=\mu(U)$. Complementation gives the survivor count $N_A(X)=(1-\mu(U))X+o(X)$. Partial summation gives $H_A(X)=N_A(X)/X+\int_1^X N_A(v)v^{-2}\,dv=(1-\mu(U))\log X+o(\log X)$, including a zero leading coefficient. For each $\varepsilon>0$ the counting error is at most $\varepsilon v$ in absolute value for sufficiently large $v$, so its integrated contribution is bounded by $O_\varepsilon(1)+\varepsilon\log X$.

For finite $Q$ take $F=Q$. Empty $Q$ gives $A=\mathbb N_{>0}$, and $1\in Q$ gives $A=\varnothing$. Reduction of any integer $a_q$ modulo $q$ preserves both the congruence and the activation threshold. At $r=0$ all moduli are powerful, so the summable reciprocal tail in (3) also gives the approximation directly.

### 11. Independent computation — rank note (1)–(2), kernel note (1)–(20)

I wrote and ran `python3 -I -S -B verify.py`. The program uses integer counts, rational arithmetic, and outward rational bounds for logarithms and long reciprocal sums. All checks passed. [Verification program](util/verify.py)

- The program tested all 1,024 subfamilies of the ten classes of moduli 1 through 4 at seven integer or half-integer cutoffs. It computed both moments over a full period, every divisor sum, and both inequalities independently. A 191-class test with duplicates and period 55,440 gave 911,112 delayed points at $T=2{,}000{,}007/2$ and Haar measure $50{,}513/55{,}440$. It checked $\kappa$ through 16,384 and CRT intersections for all residues of every pair of moduli through 24.
- Through $2^{20}$ it checked every $q=mt$, independently generated all 2,073 powerful integers as $a^2b^3$, and found 637,461 squarefree integers. For each of the 82,025 primes and ranks 1 through 7 it compared the coefficient of $\log p$ on both sides of the Chebyshev step. It checked the reciprocal inequalities at cutoffs through $2^{20}$ and the exact partial-summation identity with integral and nonintegral endpoints.
- Six fibre tests counted original, refined and lost points separately. At $X=65{,}537,\ K=77,\ r=3$, they gave $L=5{,}544$, 6,550 lost small-kernel points, and 1,724 of them above $\eta X$. The tests compared each conditional measure with a direct period count, including $r=0,1$, repeated quotient moduli and $u=1$. At the largest scale test, $X=2^{1{,}048{,}576}$ and $K=385$ gave $M=726{,}817$ and a 2,523-bit $L$, with $(L\log X)^2\le X$ checked by rational bounds.
- For the infinite family $q=2p$ with odd $p$ and $a_q=2$, the surviving even integers are exactly $2m$ with $m=1$ or $m-1$ a power of two. This follows by factoring $m-1$ and checking $2p\le2m$. Direct enumeration gave 1,048,555 deleted integers through $2^{21}$, in agreement with that characterization. Finite systems also gave exact period counts for (20) and exact harmonic partial sums for the zero-density example.

### 12. Filing scope and work outside the verdict — kernel note, lines 295–364, submission, lines 172–206

File this as a partial result of Plasma AI on Problem 25. The proof rests on the finite counting lemma, the elementary arithmetic estimates above, CRT, standard Haar measure for residue classes and continuity from below, Cauchy–Schwarz, and partial summation. Each is used with the hypotheses checked above. The corpus records the unrestricted problem as open. A convergence rate for $d(B)$, growing $r$, and an extension to several residues per original modulus are outside the filing. A fixed bound on the number of original residues would multiply the two vanishing errors in (12) and (18) by that bound.

The activation condition is essential. For $q_n=2^{n+2}$ and $a_{q_n}=n$ ($n\ge1$), the full classes contain every positive integer, although $\lambda(q_n)=0$ and $\mu(U)\le\sum_{n\ge1}2^{-n-2}=1/4$. Chojecki's two pending cases assume summable reciprocals or pairwise-coprime moduli. The submission's example $q=2p$ for odd primes $p$ has $\sum_{p>2}1/(2p)=\infty$ and the moduli share 2. It already has $\Omega(q)=2$. The new theorem includes the singleton part of the earlier bounded-$\Omega$ result. That earlier note also allows arbitrarily many residues per modulus. Recorded claims: `wiki/problems/integer_sequences/E0025/claims/_index.md`, line 14 · Earlier theorem: `wiki/research/erdos_25/bounded_prime_rank.md`, line 23

The problem page also records the all-zero case. For any sequence of distinct positive integers, Davenport and Erdős's Theorem 1 equates the logarithmic density and the lower natural density of its set of multiples to the limit of the finite-union densities. For $a_q=0$ every positive multiple is already at least $q$, so this gives the recorded logarithmic conclusion. Held Theorem 1: `library/integer_sequences/davenport_1936_sequences_positive_integers/davenport_1936_sequences_positive_integers.md`, line 140

I did not referee the separate product obstruction, growing-rank estimates (21)–(23), the bounded-$\Omega$ density proof using the zero–one law, or the prior-art proofs. The corpus copy of Araújo Part II assumes pairwise-coprime support in Definition 2.5. I did not verify the Part I search snippet or establish publication priority. The limiting assertions above follow from the proof, with the program checking finite instances. Araújo, Definition 2.5: `library/integer_sequences/araujo_2026_sarnaks_program_erdos_sieves_part_ii_measure_systems_applications/araujo_2026_sarnaks_program_erdos_sieves_part_ii_measure_systems_applications.md`, line 205 · Referee report: this report
