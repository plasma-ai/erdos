# A Proof of the Brocard–Ramanujan Conjecture

Alex Berish

Azerite Labs

15 December 2026

**Abstract**

We prove that $n!+1$ is a square exactly when $n=4,5,7$. For $n!+1=m^2$ with $m$ odd, put $U=(m+1)/2$ and $V=(m-1)/2$. A cyclic height estimate treats the prime divisors of $X$ and $X-1$ differently. Taking $X=U$ and $X=-V$ exchanges their roles. A weight of period twelve bounds the resulting loss at small exponents and gives $n<49\,152$. We give a modular certificate for the remaining range.

## 1 The two signs

Which factorials are one less than a square? This is the question of Brocard and Ramanujan, listed as Erdős problem 398 [4]. Overholt [8] deduced finiteness from a weak form of the $abc$ conjecture. Berndt and Galway [3] found no further examples below $10^9$.

**Theorem 1.** *For nonnegative integers $n$ and $m$,*

$$n!+1=m^2 \quad\Longleftrightarrow\quad (n,m)\in\{(4,5),(5,11),(7,71)\}.$$

Suppose $n\ge2$ and $n!+1=m^2$. Then $m$ is odd and $m>1$. The two consecutive integers

$$U=\frac{m+1}{2},\qquad V=\frac{m-1}{2}$$

satisfy $U=V+1$ and $4UV=n!$. The point of the minus sign is the identity

$$(|X|,|X-1|)=\begin{cases}(U,V)&\text{if }X=U,\\(V,U)&\text{if }X=-V.\end{cases}$$

Since $U$ and $V$ are coprime, adding the two estimates makes the contribution at $p$ depend only on $v_p(UV)$. We may thus use the multiplicities in $n!$ without determining how its prime factors split between $U$ and $V$.

The height comparison we use is a theorem in OpenAI’s work on Beal’s conjecture [6, 7]. We use the cyclic comparison itself, not the conclusion of Beal’s conjecture. This gives a different proof from the dihedral argument in [1]. All logarithms are natural and all terminating decimals are exact.

## 2 A height estimate for signed integers

For nonnegative integers $x,t$ put

$$g(x,t)=\begin{cases}\min(0,x/6-1), & x>0,\\ 0, & x=0,\quad t<3,\\ 0.40t, & x=0,\quad 3\le t<5,\\ 0.44t, & x=0,\quad 5\le t<12,\\ 0.46t, & x=0,\quad 12\le t.\end{cases}$$

Normalize $v_p$ by $v_p(p)=1$. For $X\in\mathbb Z\setminus\{0,1\}$ put

$$G(X)=\sum_p g\bigl(v_p(X),v_p(X-1)\bigr)\log p .$$

Only the prime divisors of $X(X-1)$ can contribute.

**Proposition 2.** *For every integer $X$ with $\log|X|\ge27$,*

$$G(X)\le\tfrac13\log|X|+5 . \tag{1}$$

### 2.1 The cyclic comparison

We give the specialization we need of *Cyclic.Global* in [7]. Its proof is *Cyclic.global_of_spectral* applied to *Spectral.inequality* and *Cyclic.localBridge*. Use the hexagonal case, of degree $3$, with $q=31/8$ and a root $\omega$ of $\omega^2+\omega+1=0$. Take $z^2=X$ in $\overline{\mathbb Q}$ and form the two rows $(z,1),(-z,1)$. Their ratios lie in

$$R=\{z,-z,z^{-1},-z^{-1}\}.$$

This set avoids $0,1,-1$ and is stable under inversion and every automorphism over $\mathbb Q$. In particular it satisfies the required stability whether or not the automorphism fixes $\omega$.

At each finite place the normalized minimum valuation of either row is $\tfrac23\min\{v_p(X)/2,0\}=0$, so the upper bound on these minima can be taken to be zero. At each complex embedding the required bound is

$$\log\bigl(|X|^{1/3}+1\bigr)\le A:=\tfrac13\log|X|+1,\qquad A\ge9.$$

Let $h_p$ have finite support. Suppose that for every $p$ and every embedding into $\overline{\mathbb Q_p}$ the two images $r,-r$ of $z,-z$ admit local gains with mean at least $h_p$. Then

$$\sum_p h_p\log p\le A+\tfrac12\log3+\max\{0,\log(3|R|/2)+B(q)\}, \tag{2}$$

where $B(q)=2\log q+2\bigl(\frac{q}{q-1}\log q-\log(q-1)\bigr)-4.83$. The gains may be chosen separately at each prime. We describe the two local tests used here.

### 2.2 The local tests

We recall the relevant parts of *Shape.Local* in [7]. Write $x=v_p(X)$, $t=v_p(X-1)$, and set

$$u=\mathbf 1_{p=2},\qquad v=\tfrac12\mathbf 1_{p=3},\qquad \ell_p=u+v.$$

Our aim is to take $h_p=g(x,t)-\ell_p$ in (2).

A jet is a map $D:\overline{\mathbb Q_p}\to\mathbb C_p$ satisfying

$$\begin{aligned}|D(a+b)-D(a)-D(b)|_p &\le \max\{|a|_p,|b|_p\},\\ |D(ab)-aD(b)-bD(a)|_p &\le |a|_p|b|_p.\end{aligned}$$

Write $\mathcal J(y;c,d)$ if $v_p(y)=c$ and $v_p(D(y))\ge d$ for every jet, with $v_p(0)=+\infty$. For each nonzero integer $a$, writing $b=v_p(a)$, one has

$$\mathcal J(a;b,\max\{0,b-1\}). \tag{3}$$

Indeed $|D(1)|_p\le1$ by multiplication, and the addition law gives the same bound on all integers. Factoring $a=p^b a_0$ and applying the product law repeatedly gives the second bound $b-1$; see *JBound.intCast* and *JExact.intCast* in [7].

**The case $t<3$.** By the inactive test, if $\mathcal J(r;m,m-E)$ and $E\ge0$, any gain at most

$$\min\{-v,\ v-2v-E+|m|/3\}$$

is admissible. Put $e=\mathbf 1_{x>0}$. By (3) we have $v_p(D(X))\ge x-e$. Since $r^2=X$, the product law gives $v_p(2rD(r))\ge x-e$, and consequently

$$\mathcal J(r;x/2,x/2-e-u).$$

The same holds for $-r$. Thus we may take $m=x/2$ and $E=e+u$. The definition of $g$ gives $g(x,t)\le0$ and $g(x,t)\le x/6-e$. Subtracting $\ell_p$ proves both bounds in the minimum, for each of the two roots.

**The case $t\ge3$.** Here $x=0$. We use the paired test *Fiber.Input.gain* of [7] for the six-sheeted cover, with inputs $X,1$ and zero extra loss. Both inputs are units satisfying $\mathcal J(\,\cdot\,;0,0)$, and $\mathcal J(X-1;t,t-1)$ holds by (3).

These are the local hypotheses of the paired test. Its numerical criterion, *Fiber.Valid*, is as follows. Write

$$\begin{aligned}\sigma_+&=\tfrac14\log(4/3),\quad \sigma_-=\tfrac14\log12,\qquad c=\sqrt q\,(e^{-\sigma_+/2}+e^{-\sigma_-/2}),\\ J(M)&=\frac{c\sqrt{1-1/M^2}-2}{q-1}.\end{aligned}$$

For real numbers $M$ and $j$ satisfying

$$3\le M\le t,\qquad j\le\tfrac23\,\frac{M-1}{M},\qquad j\le J(M), \tag{4}$$

there are admissible gains at $r,-r$ with *mean* at least $jt-\ell_p$. Here $J(M)$ averages the two unit gains; the radicand is $(1-1/M)(1+1/M)$. The subtraction $\ell_p$ in this test already accounts for the primes $2$ and $3$.

We choose the pair $(M,j)$ after fixing $p$:

| $t$ | $[3,5)$ | $[5,12)$ | $[12,\infty)$ |
|---|---|---|---|
| $M$ | $3$ | $5$ | $12$ |
| $j$ | $0.40026$ | $0.44$ | $0.46$ |

The first two inequalities in (4) are immediate. For the third, *Fiber.valid_six* in [7] gives $J(3)\ge0.40026$. Hence

$$c\ge\frac{2+(q-1)\cdot0.40026}{\sqrt{8/9}}\ge\frac{2+(q-1)\cdot0.40026}{0.94281}>3.3418.$$

Since $\sqrt{24/25}\ge0.97979$ and $\sqrt{143/144}\ge0.995$, substitution gives $J(5)\ge0.44$ and $J(12)\ge0.46$. In each range $jt\ge g(0,t)$, as required.

*Conclusion of the proof of Proposition 2.* The function $h_p$ is supported on the primes dividing $6X(X-1)$. Apply (2) and restore $\sum_p\ell_p\log p$. Since $3|R|/2\le6$, the resulting constant in addition to $A$ is at most

$$\tfrac12\log3+\max\{0,\log6+B(q)\}+\log2+\tfrac12\log3\le3.002$$

by *Fiber.expense_six* in [7]. We get $G(X)\le\tfrac13\log|X|+4.002$, which implies (1). $\square$

## 3 A weight of period twelve

Return to $4UV=n!$, with $U=V+1$ and $V\ge1$. If $k=v_p(UV)$, the coefficient of $\log p$ in $G(U)+G(-V)$ is

$$F(k)=g(k,0)+g(0,k).$$

For $k\ge12$ we have $F(k)=0.46k$. The difference $\Delta(k)=0.46k-F(k)$ for smaller $k$ is what we must bound.

We seek a nonnegative majorant built from the functions $\lfloor k/a\rfloor$ for $a\mid12$. This choice allows the sum over prime powers to be expressed in terms of six factorials. Take

$$\begin{aligned}W(k)&=1.30k-\left\lfloor k/2\right\rfloor-2.21\left\lfloor k/3\right\rfloor-0.40\left\lfloor k/4\right\rfloor\\ &\qquad +0.16\left\lfloor k/6\right\rfloor+0.12\left\lfloor k/12\right\rfloor.\end{aligned}$$

The increment $W(k+12)-W(k)$ is $15.60-6-8.84-1.20+0.32+0.12=0$. A single period gives

| $k$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $300\Delta(k)$ | 0 | 388 | 476 | 204 | 172 | 80 | 36 | 42 | 48 | 54 | 60 | 66 |
| $300W(k)$ | 0 | 390 | 480 | 207 | 177 | 567 | 42 | 432 | 402 | 129 | 219 | 609 |

Thus $W(k)\ge0$ and $F(k)+W(k)\ge0.46k$ for all $k\ge0$.

**Lemma 3.** *Let $\Lambda(p^a)=\log p$ for primes $p$ and $a\ge1$, and $\Lambda(d)=0$ otherwise. If $n\ge49\,152$ and $4UV=n!$ with $U=V+1$, $V\ge1$, then*

$$\frac{19}{150}\log(UV)\le C(n)+16,\qquad C(n):=\sum_{d=1}^n W\bigl(\left\lfloor n/d\right\rfloor\bigr)\Lambda(d). \tag{5}$$

*Proof.* At every prime $p\le n$ we claim

$$0.46k\le F(k)+W\bigl(\left\lfloor n/p\right\rfloor\bigr),\qquad k=v_p(UV).$$

In fact, if $\lfloor n/p\rfloor\ge14$, then $k\ge\lfloor n/p\rfloor-v_p(4)\ge12$, so even at $p=2$ the nonnegativity of $W$ suffices. Otherwise $n<14p$, which implies $p>14$ and $p^2>n$. Then $k=v_p(n!)=\lfloor n/p\rfloor$, as required.

Multiply by $\log p$ and sum. Extending the nonnegative weight sum from primes to all prime powers gives

$$0.46\log(UV)\le G(U)+G(-V)+C(n).$$

If $\log(UV)>60$ then $U\le2V$ implies $\log U\ge\log V>27$. By Proposition 2 the two $G$ terms sum to at most $\tfrac13\log(UV)+10$. Since $0.46-\tfrac13=\tfrac{19}{150}$, this gives (5) with $10$ in place of $16$. If $\log(UV)\le60$, (5) follows from $C(n)\ge0$. $\square$

## 4 The cutoff

The same identity that makes $W$ periodic removes the main term from $C(n)$. Write $L(x)=\log(\lfloor x\rfloor!)$ and denote the six coefficients defining $W$ by

$$(c_1,c_2,c_3,c_4,c_6,c_{12})=(1.30,-1,-2.21,-0.40,0.16,0.12).$$

Since $\sum_{d\mid r}\Lambda(d)=\log r$, summing over $r\le x$ gives $L(x)=\sum_{d\le x}\lfloor x/d\rfloor\Lambda(d)$. Now $\left\lfloor\left\lfloor n/d\right\rfloor/a\right\rfloor=\lfloor n/(ad)\rfloor$, whence

$$C(n)=\sum_{a\mid12}c_a L(n/a),\qquad \sum_{a\mid12}\frac{c_a}{a}=0. \tag{6}$$

The last sum is precisely $\bigl(W(12)-W(0)\bigr)/12$.

For $x\ge1$, comparison with the integral of $\log t$ gives

$$x\log x-x-\log x\le L(x)\le x\log x-x+1+\log x. \tag{7}$$

Indeed for $b=\lfloor x\rfloor$ the sum lies between $\int_1^b\log t\,dt$ and this integral plus $\log b$. The omitted integral from $b$ to $x$ is at most $\log x$.

**Proposition 4.** *Every solution in nonnegative integers satisfies $n<49\,152$.*

*Proof.* Suppose $n\ge49\,152$. In (6) the terms in $n\log n-n$ cancel. Since $\sum_{a\mid12}|c_a|<6$, (7) gives

$$\begin{aligned}C(n)&\le -n\sum_{a\mid12}\frac{c_a\log a}{a}+6(1+\log n)\\ &= n\left(\tfrac{49}{75}\log2+\tfrac7{10}\log3\right)+6(1+\log n)\\ &\le 1.23n+6(1+\log n).\end{aligned}$$

For clarity, all logarithm bounds here follow from

$$0.69314<\log2<0.69315,\qquad 1.0986<\log3<1.0987 .$$

To check these, take $z=1/3,1/2$ respectively in

$$\log\frac{1+z}{1-z}=2\sum_{i=0}^{9}\frac{z^{2i+1}}{2i+1}+R,\qquad 0<R\le\frac{2z^{21}}{21(1-z^2)}.$$

Since $49\,152=3\cdot2^{14}$, we have $\log n>10.79$. Applying $\log y\le y-1$ to $y=n/1024$ gives $\log n\le n/1024+6$. On the other hand, the integral up to the integer $n$ gives

$$\log(UV)=\log(n!)-\log4\ge n\log n-n+1-\log4>9.79n-0.4.$$

Combining these bounds with (5) yields

$$\left(\tfrac{19}{150}\cdot9.79-1.23-\tfrac6{1024}\right)n<58+\tfrac{19}{150}\cdot0.4.$$

The coefficient on the left exceeds $0.004$, whereas the right side is less than $59$. This contradicts $n\ge49\,152$. $\square$

## 5 The finite certificate

For each remaining index $i$, apart from $4,5,7$, it is enough to exhibit positive integers $d,t$ such that

$$d\equiv3\pmod4,\qquad (i!+1)t^2+1\equiv0\pmod d . \tag{8}$$

Indeed, a solution would give $d\mid (mt)^2+1$. To see that this is impossible, choose the least positive $d\equiv3\bmod4$ dividing some $a^2+1$. Of the nonzero residue of $a$ and its reflection modulo $d$, take the even one, $b$. Then $d'=(b^2+1)/d$ is a positive integer smaller than $d$. As $dd'\equiv1\bmod4$, we have $d'\equiv3\bmod4$, a contradiction.

**Reproduction.** The following Python 3 calculation generates and checks the witnesses. Write $T$ for the product of the entries of $P$. At the start of step $i$ we have $f=i!\bmod T$. For each $d$ we try $t=(f+1)^{(d-3)/4}\bmod d$. This is suggested by Euler’s criterion, but the only test needed is (8). There is no primality assumption.

```
P = (49171,49199,49207,49211,49223,49279,
     49307,49331,49339,49363,49367,49391,
     49411,49451,49459,49463,49499,49523)
T = 1
for d in P:
    T *= d
f, left = 1, []
counts = [0] * len(P)
for i in range(49152):
    for j, d in enumerate(P):
        t = pow(f+1, (d-3)//4, d)
        if d%4 == 3 and T%d == 0 and ((f+1)*t*t+1)%d == 0:
            counts[j] += 1
            break
    else:
        left.append(i)
    f = (i+1)*f % T
print(left, counts)
```

The surviving indices are $4,5,7$. The numbers of indices first excluded by each modulus, read across the rows, are

$$\begin{array}{rrrrrr}24540&12297&6156&3157&1518&717\\ 401&182&77&44&30&18\\ 3&6&1&1&0&1\end{array}$$

Thus $17$ of the $18$ factors of $T$ are used. The last one excludes $i=40545$ with $t=24918$.

*Proof of Theorem 1.* Proposition 4 and the certificate leave only $4,5,7$. Now $4!+1=5^2$, $5!+1=11^2$ and $7!+1=71^2$. Uniqueness of the nonnegative square root gives the asserted pairs. $\square$

## 6 Formal verification

The Lean 4.34.1 development [2] proves Theorem 1 as *Brocard.pairs*. It also proves *Brocard.indices* in the form of the question in [5]:

$$\{n\in\mathbb N:\exists m\in\mathbb N,\ n!+1=m^2\}=\{4,5,7\}.$$

Here $\mathbb N$ includes zero. In [2], *signed_of_global* gives Proposition 2 with the sum restricted to $p\le n$ when $|X|$ and $|X-1|$ both divide $n!$. This is equivalent to the stated form: take $n\ge\max\{|X|,|X-1|\}$ for the converse. The proof of the spectral inequality from [7] supplies the input to the cyclic comparison in *Solution.lean*.

In *Windows.lean* the witnesses are grouped into $64$ blocks of $768$ indices. For each block the kernel checks every exclusion and computes the outgoing factorial residue. The composition lemma *Brocard.Cert.join* identifies this residue with the input to the next block, starting from $0!=1$. The proof uses the checked witnesses, not the program that produced them. To check both results, use `lake build Solution` with the toolchain and manifest of [2].

**Acknowledgement.** OpenAI Codex assisted with the mathematical argument, the Lean formalization and the preparation of this paper.

## References

[1] A. Berish, *A proof of the Brocard–Ramanujan conjecture from a dihedral height estimate*, preprint, 15 December 2026. doi:10.5281/zenodo.25230146.

[2] A. Berish, *A Lean 4 proof of the Brocard–Ramanujan problem (Erdős 398)*, software, version 1.0.0, 15 December 2026. doi:10.5281/zenodo.25234335.

[3] B. C. Berndt and W. F. Galway, On the Brocard–Ramanujan Diophantine equation $n!+1=m^2$, *Ramanujan J.* **4** (2000), 41–42.

[4] T. F. Bloom, Erdős Problem #398, *Erdős Problems*, accessed 15 December 2026.

[5] Google DeepMind, *Formal Conjectures*, *Erdos398.erdos_398*, revision `91804c04e56b` (statement).

[6] OpenAI, *Beal’s conjecture and primes of order three*, preprint, 14 December 2026.

[7] OpenAI, *Lean formalization of Beal’s conjecture*, `openai/math`, revision `d8a83e95f278`, 14 December 2026. The links in Section 2 point to declarations under *OAI.NumberTheory.Beal*.

[8] M. Overholt, The Diophantine equation $n!+1=m^2$, *Bull. London Math. Soc.* **25** (1993), 104.

Alex Berish, Azerite Labs

ORCID: 0009-0000-5039-8668
