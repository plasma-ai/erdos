# A Proof of the Brocard–Ramanujan Conjecture from a Dihedral Height Estimate

Alex Berish

Azerite

15 December 2026

**Abstract**

Assuming the dihedral height comparison and local estimates in OpenAI’s preprint on Beal’s conjecture, we prove that $n!+1$ is a square exactly when $n=4,5,7$. If $n!+1=m^2$, each odd prime up to $n$ divides exactly one of $m-1$ and $m+1$. Applying the comparison in both orders removes the need to determine which one. A weighted form of Chebyshev’s argument gives $n<10^7$. We include a reproducible check of the remaining range.

## 1 The equation

Brocard and Ramanujan asked which factorials are one less than a square. The three examples are

$$4!+1=5^2,\qquad 5!+1=11^2,\qquad 7!+1=71^2.$$

Overholt [3] deduced finiteness from a weak form of the $abc$ conjecture. Berndt and Galway [1] searched up to $10^9$. The purpose of this note is to give an upper bound that falls *inside* that search.

**Theorem 1.** *Assume the dihedral comparison and local estimates of [2] specified in Section 2. For nonnegative integers $n,m$, the equation $n!+1=m^2$ holds if and only if*

$$(n,m)\in\{(4,5),(5,11),(7,71)\}.$$

The input is an intermediate estimate of [2], not the statement of Beal’s conjecture. Its two local rates are unequal. We use symmetry to get a single rate and keep track of the loss at small exponents. All logarithms are natural. Decimals in the inequalities are exact rationals.

Suppose $n\ge 10^7$ and $n!+1=m^2$. Then $m$ is odd and

$$U=\frac{m+1}2,\quad V=\frac{m-1}2,\qquad U-V=1,\quad UV=\frac{n!}4 .$$

Put $H=\log U$. Since $U\le 2V$, we have $H\le\frac12\log(n!)$.

## 2 The contribution of a prime

For $k\ge1$ define two rates by the table

| $k$ | $g_0(k)$ | $g_1(k)$ |
|---|---|---|
| $1$ | $-5/26$ | $-5/26$ |
| $2$ | $0$ | $0$ |
| $3$ | $3(.09989)$ | $3(.04202)$ |
| $k\ge4$ | $4(.12199)+(k-4)\dfrac{.29349}{2}$ | $4(.05112)+(k-4)\dfrac{.107545}{2}$ |

Let $U=V+1$, $V\ge1$, and suppose $v_2(UV),v_3(UV)\ge4$. For each ordering $(B,C)$ of $U,-V$, let $j(p)=0$ if $p\mid B$ and $j(p)=1$ if $p\mid C$, for $p\mid UV$. There is no ambiguity since $(U,V)=1$. Write $H=\log U$. We use the following consequence of [2]:

$$\sum_{p\mid UV}g_{j(p)}(v_p(UV))\log p <\frac{H}{6}+1. \tag{1}$$

**The comparison.** We spell out the deduction since the first row of the table is needed for *both* orders. Set $A=1=B+C$. This is a primitive integral sum, $ABC\ne0$, with $|A|\le\min(|B|,|C|)$, as required on the cover $D$ of [2, §3]. No lower bound on the multiplicities of all prime factors is required in the comparison. The six points have source coordinates given by

$$r^2=-B/C,\qquad W^3=\frac{1+r}{1-r}.$$

With $\zeta$ a primitive cube root of unity, define the mark $P_W=[1-W:\zeta-\zeta^2W]$. The six flags are $P_\omega$ with $\omega^6=1$. The marks are nonrational by Lemma 3.1 of [2]. In the height comparison of [2, §4], use the constant $f_D=-.256040$ and subtract the local losses from the target rates. The difference at a prime $p$ is the corrected local gain, averaged over the six points of the fibre and then over the places above $p$ with normalized local degrees. Writing this mean as $G_p$ gives

$$\sum_p G_p\log p<\frac H6+R_D+\tfrac14\log3-.256040 .$$

Here $R_D=\frac12\log Z$ with $Z$ the positive root of $Z^3=3U^{-2/3}Z+2(U+V)/U$. Thus $Z^3\le3Z+4$, so $Z<3$ and $R_D<.55$.

**The local inputs.** At $p>3$ the height correction is zero. We may use zero gain for $p\nmid UV$. For $k=v_p(UV)\ge3$, the last two rows of the table give lower bounds for $G_p$ by Lemma 5.3 of [2], with the rates and increments there. At $2$ and $3$, by hypothesis $k\ge4$. At $2$ discard the positive saving in Lemma 6.1. At $3$ subtract $7/78$ from the last row by Lemma 6.4.

**Orders one and two.** At $p>3$ the low-order clause of Lemma 5.3 is stated only for $C$. We give the argument for both terms. Normalize the valuation by $v(p)=1$. If $p\mid B$, then $v(r)=k/2$ and $W^3-1=2r/(1-r)$. If $p\mid C$, then $v(1/r)=k/2$ and $W^3+1=2/(1-r)$. In each case the displayed difference has valuation $k/2$. The cube roots of the relevant sign are distinct on reduction. Thus $W$ has contact $k/2$ with a unique such root. The flag coordinate $s$ has the same valuation.

The extensions are tame: over unramified constants containing the requisite roots of unity, the successive degrees divide two and three. By Lemma 4.1 of [2], the first-order coefficient has valuation $v(\partial s)\ge k/2-1$. The zero-weight bound of Lemma 5.2 gives gain at least $-(5/13)(1-k/2)$ for either type of flag, proving the first two rows.

The comparison permits these choices separately at every mark and finite place, with the same flag and weight at all frequencies there. Only finitely many places need nonzero weights. Collecting the bounds gives (1), since

$$.55+\left(\tfrac14+\tfrac7{78}\right)\log3-.256040<1 .$$

## 3 Averaging the two orders

For $k\ge1$ put

$$\ell(1)=.293,\quad\ell(2)=.200,\quad\ell(3)=.090,\quad \ell(k)=.055\quad(k\ge4).$$

Then

$$\frac{g_0(k)+g_1(k)}2 \ge .1 k-\ell(k).$$

Indeed the first four averages are $-5/26$, $0$, $.212865$ and $.34622$. From the fourth onwards the increment is $.10025875$.

Return now to $4UV=n!$, $n\ge10^7$. Both exceptional primes have order at least four in $UV$. Even at $2$, where the order has dropped by two, $\ell(v_2(UV))=\ell(v_2(n!))$. Every prime dividing $UV$ occurs once in each column of the table as we exchange $B$ and $C$. Averaging (1) and using $\log U\le\tfrac12\log(n!)$ yields

$$.1\log(n!)-.2\log2-\sum_{p\le n}\ell(v_p(n!))\log p<\tfrac1{12}\log(n!)+1 .$$

In particular

$$\frac{\log(n!)}{60}<2+\sum_{p\le n}\ell(v_p(n!))\log p . \tag{2}$$

This is the point of using both orders: the prime factorization of $n!$ determines the right side, without any knowledge of $m$.

## 4 An elementary prime-power estimate

Write $\Lambda(p^a)=\log p$ for primes $p$ and integers $a\ge1$, with $\Lambda(d)=0$ otherwise, and put $\psi(x)=\sum_{1\le d\le x}\Lambda(d)$.

**Lemma 2.** *For $x\ge2\,500\,000$ one has $.90x\le\psi(x)\le1.11x$.*

*Proof.* Set $F(x)=\log(\lfloor x\rfloor!)$ and

$$A(x)=F(x)-F(x/2)-F(x/3)-F(x/5)+F(x/30).$$

Prime factorization gives $F(x)=\sum_{d\le x}\Lambda(d)\lfloor x/d\rfloor$. The coefficient of $\Lambda(d)$ in $A(x)$ is therefore $w(x/d)$, where

$$w(t)=\lfloor t\rfloor-\lfloor t/2\rfloor-\lfloor t/3\rfloor-\lfloor t/5\rfloor+\lfloor t/30\rfloor .$$

This function is $30$-periodic. It is one when $\lfloor t\rfloor$ is congruent to $1$, $2$, $3$, $4$, $5$, $7$, $8$, $9$, $11$, $13$, $14$, $17$, $19$, $23$, $29$ modulo $30$ and zero otherwise. In particular

$$\psi(x)-\psi(x/6)\le A(x)\le\psi(x).$$

For $x\ge1$ and $0<y\le x$ we have $|F(y)-(y\log y-y)|\le1+\log x$. This is immediate for $y<1$. Otherwise put $r=\lfloor y\rfloor$. Integrating $\log t$ between $1$ and $r$ places $F(y)$ between $r\log r-r+1$ and this quantity plus $\log r$. Moving the endpoint from $r$ to $y$ increases the integral by at most $\log x$. Thus

$$|A(x)-ax|\le5(1+\log x),\qquad a=\frac{\log2}2+\frac{\log3}3+\frac{\log5}5-\frac{\log30}{30}.$$

Here $.921<a<.922$, which gives the lower estimate. Iterate $\psi(x)\le A(x)+\psi(x/6)$ while $x\ge1$. Since $\log6>1$, there are at most $1+\log x$ terms and hence

$$\psi(x)\le\tfrac65(.922)x+5(1+\log x)^2 .$$

The last term divided by $x$ decreases for $x>e$ and is less than $.001$ at $2\,500\,000$. $\square$

For clarity, all numerical logarithm bounds here follow by taking $b=2,3,5$, $t=(b-1)/(b+1)$ and using

$$0<\log b-2\sum_{j=0}^{99}\frac{t^{2j+1}}{2j+1}\le\frac{2t^{201}}{201(1-t^2)} .$$

## 5 Closing the range

By $v_p(n!)\ge\lfloor n/p\rfloor$ and monotonicity of $\ell$ on the positive integers, adding the nonnegative contributions from higher prime powers gives

$$\begin{aligned}\sum_{p\le n}\ell(v_p(n!))\log p&\le\sum_{d\le n}\ell(\lfloor n/d\rfloor)\Lambda(d)\\ &=.293\psi(n)-.093\psi(n/2)\\ &\qquad-.110\psi(n/3)-.035\psi(n/4)\\ &\le .242505n .\end{aligned}$$

Indeed each argument is at least $2\,500\,000$, and the coefficient from Lemma 2 is

$$.293(1.11)-.90(.093/2+.110/3+.035/4)=.242505 .$$

On the other hand $\log(n!)\ge n\log n-n+1>15n$, since $\log(10^7)>16$. By (2) we obtain

$$.25n<2+.242505n,$$

impossible for $n\ge10^7$.

**Finite verification.** It remains to exclude other solutions below $10^7$. We include the endpoint in the check. Put $N=10^7$ and start with $S=\{0,1,\ldots,N\}$. Take $q=N+d$ for the following offsets in order:

$$\begin{array}{rrrrrrrrr}19&79&103&121&139&141&169&189&223\\ 229&247&253&261&271&303&339&349&357\\ 363&379&439&451&453&457&481&&\end{array}$$

For each $q$ perform the following pass:

$$\begin{array}{l}T\gets\{j^2\bmod q:0\le j\le\lfloor q/2\rfloor\};\quad f\gets1\\ \textbf{for}\ i=0,\ldots,N\ \textbf{do}\\ \quad\textbf{if}\ (f+1)\bmod q\notin T\ \textbf{then}\ S\gets S\setminus\{i\}\\ \quad f\gets (i+1)f\bmod q\end{array}$$

The table $T$ contains every square residue by negation, and $f\equiv i!\pmod q$ at the test. Thus no pass can remove a solution. Primality is unnecessary. All products are smaller than $(10^7+10^4)^2<2^{47}$.

The numbers of indices left after every fifth pass are $313\,027$, $9\,736$, $317$, $12$ and $3$, respectively. The final set is $\{4,5,7\}$. The three identities in Section 1 complete the proof of Theorem 1. $\square$

**Verification.** The supplement provides an independent C implementation and a Lean 4 proof of the classification conditional on (1). The latter uses *native_decide* for the closed sieve computation. The deduction of (1) from [2] is given in Section 2, outside that formalization. The supplement does not verify the results of [2].

**Acknowledgement.** OpenAI’s Codex assisted with the mathematical argument, the formalization and the preparation of this note.

## References

[1] B. C. Berndt and W. F. Galway, On the Brocard–Ramanujan Diophantine equation $n!+1=m^2$, *Ramanujan J.* **4** (2000), 41–42.

[2] OpenAI, *Beal’s conjecture and primes of order three*, preprint, 14 December 2026, Sections 3–6. Links in Section 2 refer to the source at revision d8a83e95f278 of *openai/math*.

[3] M. Overholt, The Diophantine equation $n!+1=m^2$, *Bull. London Math. Soc.* **25** (1993), 104.
