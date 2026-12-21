# Resolving Brocard–Ramanujan and Erdős 393: factorials near squares and products of nearby integers

Jonathan S. Hartley

December 17, 2026

2020 *Mathematics Subject Classification*. Primary 11D85; Secondary 11N25, 11Y50, 05A10, 03B35.

*Key words and phrases*. Brocard–Ramanujan equation, factorial Diophantine equations, Erdős problems, Beal’s conjecture, height inequalities, formal verification, Lean.

School of Civic Leadership, University of Texas at Austin, and Hoover Institution, Stanford University. Email: `hartleyj@stanford.edu`.

Lean 4 proofs, certificate generators and computation code: https://github.com/jon-hartley/brocard-ramanujan-erdos393.

**Abstract**

We apply a height inequality from OpenAI’s Lean formalization of Beal’s conjecture to factorials that lie close to squares or are products of nearby integers. We give a proof of the Brocard–Ramanujan theorem, that $n!+1$ is a square only for $n=4,5,7$, and show that $n!=x(x+1)$ only for $n=2,3$ and $n!=x(x+1)(x+2)$ only for $n=3,4,5,6$; hence $6!\,7!=10!$ is the only nontrivial solution of $a!\,b!=c!$ with $c-b\le4$. For Erdős Problem #393, let $f(n)$ be the least $m$ such that $n!=a_1\cdots a_t$ with $a_1<\cdots<a_t=a_1+m$. We determine every $n$ with $f(n)\le5$, and we prove that $n-f(n)\le(2+o(1))\log_2n$, so that $f(n)/n\to1$, while $n-f(n)\ge(1+o(1))\log n/\log\log n$ for infinitely many $n$. We also show that every solution of $n!+a^2=y^2$ has $n<\max(8040,6a)$, and that the largest prime factor of $n!\pm1$ is at least $(0.159-o(1))\,n\log n$, which settles the factorial case of Erdős Problem #977. As a corollary, $a!\,b!=c!$ has only finitely many solutions with $2\le a\le b\le c-2$, the two-factorial case of Erdős Problem #373, and the largest prime factor of $n(n+1)$ is effectively at least $0.159\log n-6.4$ (Problem #368). The main qualitative results are verified in Lean.

## 1 Introduction

In 1876 Brocard asked, and in 1913 Ramanujan asked again, whether $n!+1$ is a square for any $n$ other than $4$, $5$ and $7$ [10, 29]. Overholt showed that a weak form of Szpiro’s conjecture implies finiteness [27], and computations have excluded further solutions far beyond $10^9$ [4].

On 14 December 2026 OpenAI released a Lean formalization of Beal’s conjecture [26]. An intermediate theorem in that development, `Cyclic.Global`, is a height inequality for a single algebraic point that still gives information at primes of low multiplicity. Within a day, three independent proofs of the Brocard–Ramanujan theorem appeared that specialize it: Berish [3], Hotta [19] and Tariolle [33], the last with a complete Lean proof. All three apply the inequality to both orderings of the consecutive pair $(m-1)/2,\ (m+1)/2$, so that only the multiplicities of the primes in $n!$ matter, not how they split between the two factors.

This paper makes four contributions.

- (1) *An exact form of the loss.* At large primes the multiplicity of $p$ in $n!$ is exactly $\lfloor n/p\rfloor$. Lemma 4.1 uses this to write the loss in the height inequality as a fixed combination of eleven Chebyshev sums. With Berish’s weights this gives the cutoff $7{,}981$ for Brocard–Ramanujan, against $49{,}152$ in [3], $8{,}000$ in [19] and $10^6$ in [33].
- (2) *Two neighbouring equations.* The same argument classifies $n! = x(x+1)$ and $n! = x(x+1)(x+2)$. The first is a question Erdős raised at a Western Number Theory Conference [1] and that Erdős and Graham repeat as the case $f(n)=1$ of Problem #393 [5]. Before this month only density zero [2], the bound $N^{33/34}$ for the counting function [11], and finiteness under the $abc$ conjecture [22] were known; OpenAI’s development now also contains a Lean proof of the $abc$ conjecture, which makes Luca’s result unconditional (Section 1.2). The second equation is handled by a substitution, $X=(x+1)^2$, that turns a product of three consecutive integers into a product of two.
- (3) *Erdős Problem #393.* Together with Brocard–Ramanujan, these determine all $n$ with $f(n)\le 2$ (Theorem D), and, since Lemma 3.1 charges nothing for factors left out of a pair, also show that $f(n)\ne3$ and $f(n)\ne5$ for every $n$ and that $f(n)=4$ only for $n=8$ (Theorem G). Extending the height bound for consecutive pairs $X+1=Y$ to an arbitrary coprime triple $u+d=v$ (Proposition 8.1) and applying it to the two ends of a window, we show $f(n)\to\infty$ (Theorem F); Luca had deduced this from the $abc$ conjecture [22], which is now a Lean theorem [26]. Applying it instead to every pair of neighbouring factors gives $f(n)\ge(0.089-o(1))\,n$ (Theorem H), so $f(n)$ grows linearly. Combining this with a $2$-adic count, which forces any window that is not very high to have width nearly $n$, gives $f(n)=n-O(n^{0.911}\log n)$, so $f(n)/n\to1$ (Theorem I); the limit is machine-checked. A divisibility argument with $\binom{b}{n}$ then sharpens this to $n-f(n)\le2\log_2n+\log_2\log_2n+1$ for large $n$. The gap is not bounded, however: an explicit construction gives $f(k!-1)\le k!-1-k$ (Theorem J). Exact values for $n\le200$ have $2\le n-f(n)\le7$ for $18\le n\le200$ (Figure 1). At powers of $2$ the gap returns to its minimum: $f(2^r)=2^r-2$ for $6\le r\le14$ (Proposition 8.10).
- (4) *Dąbrowski’s equation and large prime factors.* Dąbrowski showed that $n!+A=y^2$ has finitely many solutions for each non-square $A$, and only conditionally for square $A$ [13]. An elementary reduction turns $n!+a^2=y^2$ into a consecutive pair, $u(u+1)=n!/(4a^2)$, for every $a$, and Lemma 3.1 then gives $n<\max(8040,6a)$ (Theorem K). Hotta proves $n!<a^{38}$ for $n\ge10^5$ [19]. Applying the pair inequality directly to $n!=(y-a)(y+a)$ improves the exponent to $17.32+o(1)$ for large $n$, though only from a much larger threshold. Applied to the pair $n!,\ n!\pm1$, the same lemma bounds the largest prime factor of $n!\pm1$ from below (Theorem L).

### 1.1 Main results

**Theorem A** (Brocard–Ramanujan). *$n!+1=m^2$ with $n,m\ge 0$ holds only for $(n,m)=(4,5),(5,11),(7,71)$.*

**Theorem B.** *$n! = x(x+1)$ with $n,x\ge 1$ holds only for $2! = 1\cdot 2$ and $3! = 2\cdot 3$.*

**Theorem C.** *$n! = x(x+1)(x+2)$ with $n,x\ge 1$ holds only for $3! = 1\cdot2\cdot3$, $4! = 2\cdot3\cdot4$, $5!=4\cdot5\cdot6$ and $6!=8\cdot9\cdot10$.*

For $n\ge 1$ let $f(n)$ be the least $m\ge 1$ such that $n! = a_1\cdots a_t$ with integers $a_1<\cdots<a_t=a_1+m$ [5].

**Theorem D** (Erdős Problem #393, first two levels). *$f(n)=1$ if and only if $n\in\{2,3\}$, and $f(n)=2$ if and only if $n\in\{4,5,6,7\}$. Hence $f(n)\ge 3$ for every $n\ge 8$.*

**Corollary E.** *Let $a!\,b! = c!$ with $1\le a\le b\le c-2$. If $c-b\le 4$, then $(a,b,c)=(6,7,10)$.*

**Theorem F** (Erdős Problem #393: growth). *For every $K$ there is $N$ such that for all $n\ge N$, $n!$ is not a product of two or more distinct integers lying in an interval of length $K$. Hence $f(n)\to\infty$; more precisely $f(n)\ge(1/23-o(1))\log n$.*

**Theorem G** (Erdős Problem #393, levels three to five). *$f(n)\ne3$ and $f(n)\ne5$ for every $n$, and $f(n)=4$ if and only if $n=8$. Hence $f(n)\ge6$ for every $n\ge9$.*

**Theorem H** (Erdős Problem #393: linear growth). *$f(n)\ge(c_0-o(1))\,n$ with $c_0=0.13067/1.464>0.0892$, and $f(n)>n/100$ for every $n\ge10^{13}$. Since $n!=2\cdot3\cdots n$, also $f(n)\le n-2$ for $n\ge3$. Hence $f(n)$ grows linearly in $n$.*

**Theorem I** (Erdős Problem #393: asymptotics). *Let $c_1=0.13067/1.464>0.0892$. Then $f(n)=n-O(n^{1-c_1}\log n)$; in particular $f(n)/n\to1$. Explicitly, $f(n)\ge0.98\,n$ for $n\ge10^{100}$.*

**Theorem J** (Erdős Problem #393: the gap $n-f(n)$).

- (a) *Let $k\ge3$. If $k!$ divides $n+1$ and $(n+1)/k!$ is either $1$ or at least $k+1$, then $f(n)\le n-k$. In particular $f(k!-1)\le k!-1-k$. Hence $n-f(n)$ is unbounded, $n-f(n)\ge(1+o(1))\log n/\log\log n$ for infinitely many $n$, and for each $k$ the set of $n$ with $n-f(n)\ge k$ has lower density at least $1/k!$.*
- (b) *For all sufficiently large $n$, every way of writing $n!$ as a product of distinct integers in an interval $[a,b]$ with $b-a\le n-2$ has $b<n^2/7$, and*

  $$n-f(n)\ \le\ 2\log_2 n+\log_2\log_2 n+1 .$$

*In particular $f(n)=n-O(\log n)$.*

**Theorem K** (Dąbrowski’s equation, square case). *Let $a\ge1$. Every solution of $n!+a^2=y^2$ in positive integers has $n<\max(8040,\,6a)$. For $1\le a\le10^4$ there are exactly $310$ solutions, all with $n\le16$; the largest is $16!+1856^2=y^2$. Moreover every solution with $n\ge e^{2000}$ has $n!\le a^{18}$, and in general $n!\le a^{17.32+o(1)}$.*

**Theorem L** (Erdős Problem #977, factorial case). *Let $P(m)$ denote the largest prime factor of $m$. For either sign, $P(n!\pm1)\ge(0.159-o(1))\,n\log n$; in particular $P(n!\pm1)/n\to\infty$. Explicitly, $P(n!\pm1)>2n$ for every $n\ge 80{,}599$.*

### 1.2 Related work

Theorem B also follows from Hotta’s Proposition 4.2 [19] exactly as his classification of triangular factorials does, with the product $2\cdot n!$ replaced by $n!$; Hotta does not state it. His Theorem 1.6 classifies $n!+a^2=y^2$ for $a\le 10^4$, which covers the two-factor case $n!=a(a+2k)$ for $k\le 10^4$; he reports exactly $310$ solutions in that range, and our finite check in Theorem K, an independent computation, also finds $310$. Hotta also proves a uniform bound: for every $a\ge1$, a solution with $n\ge10^5$ has $n!<a^{38}$. For large $n$ the last part of Theorem K improves the exponent $38$ to $17.32+o(1)$, but only from the much larger threshold $e^{2000}$; the bound $n<\max(8040,6a)$ has the smaller threshold and a two-line reduction. Goel [16] classifies $n!+A=y^2$ for $1\le|A|\le10$. OpenAI’s development at the same revision also contains a Lean proof of the $abc$ conjecture, in the form $c<K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$ with $K_\varepsilon$ given only existentially (`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`); we have not rebuilt it. From it, Kosters [20] has derived $f(n)\to\infty$ and $P(n!+1)/n\to\infty$ in Lean, and Prizmic [28] and max-otc [23] have derived all of Erdős Problem #373. Theorems F and L reach the same conclusions about $f$ and $P(n!\pm1)$ from the Beal height inequality alone, with explicit constants, and Corollary 8.7 recovers the two-factorial case of #373 in the same way. The two-orientation device is common to [3, 19, 33], and our one deep input, Proposition 2.1, is Berish’s Proposition 2.

### 1.3 Organization

Section 2 recalls the height inequality, and Sections 3 and 4 turn it into an explicit bound for consecutive pairs. Section 5 treats the finite ranges, and Section 6 proves Theorems A–D and Corollary E. Section 7 proves Theorem G, and Section 8 proves Theorems F and H–J and deduces Corollary 8.7 on $a!\,b!=c!$. Section 9 treats Dąbrowski’s equation, Problem #977 and Problem #368. Appendix A describes the Lean verification.

## 2 The input

All logarithms are natural, $v_p$ is the $p$-adic valuation, and $\theta(x)=\sum_{p\le x}\log p$. For integers $x,t\ge 0$ put

$$g(x,t)=\begin{cases} \min(0,\,x/6-1), & x>0,\\ 0, & x=0,\ t<3,\\ 0.40\,t, & x=0,\ 3\le t<5,\\ 0.44\,t, & x=0,\ 5\le t<12,\\ 0.46\,t, & x=0,\ t\ge 12, \end{cases}$$

and

$$G(X)=\sum_p g\bigl(v_p(X),v_p(X-1)\bigr)\log p .$$

**Proposition 2.1** (Berish [3, Prop. 2]). *For every integer $X\notin\{0,1\}$ with $\log|X|\ge 27$,*

$$G(X)\le \tfrac13\log|X| + 5.$$

It comes from `Cyclic.Global` with the hexagonal shape of degree $3$, spectral parameter $q=31/8$, and rows $(z,1)$ and $(-z,1)$ with $z^2=X$. Primes with $v_p(X-1)\ge 3$ use the six-sheeted paired test and the others use the inactive test. At commit `d8a83e95` of [26] we checked the following against the source.

- The budget function in `Cyclic/Global.lean` is $2\log q + 2\bigl(\tfrac{q}{q-1}\log q-\log(q-1)\bigr)-4.83$, which equals $-0.5816$ at $q=31/8$.
- `Cyclic/FiberNumbers.lean` proves `valid_six : six.Valid 3 0.40026` and `expense_six : six.expense 1 <= 3.002`.
- Berish’s criterion for the paired test gives $J(3)=0.40026$, $J(5)=0.44326$ and $J(12)=0.46270$. Each exceeds the weight $0.40$, $0.44$ or $0.46$ used in $g$.
- The constant is $\tfrac12\log3+\max(0,\log6+B(q))+\log2+\tfrac12\log3 = 3.0019$, plus $1$ from the archimedean term, so $4.002\le 5$.

## 3 The two-orientation lemma

For $k\ge 0$ put $F(k)=g(k,0)+g(0,k)$ and $\Delta(k)=0.46k-F(k)$. Then $\Delta(0)=0$, and $\Delta(k)=0$ for $k\ge 12$. The remaining values are, in units of $1/300$:

| $k$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $300\,\Delta(k)$ | 388 | 476 | 204 | 172 | 80 | 36 | 42 | 48 | 54 | 60 | 66 |

In particular $0\le\Delta(k)\le 476/300<1.587$ for every $k$.

**Lemma 3.1.** *Let $X$ be an integer with $\log|X|\ge 27$ and $\log|X-1|\ge 27$, and put $k_p=v_p\bigl(X(X-1)\bigr)$. Then*

$$\tfrac{19}{150}\log\bigl|X(X-1)\bigr| \le 10 + \sum_p \Delta(k_p)\log p .$$

*Proof.* Apply Proposition 2.1 to $X$ and to $X'=1-X$. Since $|X'|=|X-1|$ and $|X'-1|=|X|$, the term of $p$ in $G(X)+G(X')$ is $g(v_p(X),v_p(X-1))+g(v_p(X-1),v_p(X))$. As $X$ and $X-1$ are coprime, one of the two valuations is $0$, so the term is $F(k_p)\log p=(0.46k_p-\Delta(k_p))\log p$. Summing over $p$,

$$\begin{aligned}0.46\log|X(X-1)| - \sum_p\Delta(k_p)\log p&=G(X)+G(1-X)\\ &\le \tfrac13\log|X(X-1)|+10,\end{aligned}$$

and $0.46-\tfrac13=\tfrac{19}{150}$. $\square$

How the primes split between $X$ and $X-1$ never enters; only the multiset of multiplicities of $X(X-1)$ matters, and only multiplicities below $12$ cost anything.

## 4 The loss as Chebyshev sums

**Lemma 4.1.** *Let $a>144$ and let $h(j)\ge 0$ be weights with $h(j)=0$ for $j\ge 12$. Then*

$$\sum_{p\le a} h\bigl(v_p(a!)\bigr)\log p = \sum_{j=1}^{11} h(j)\Bigl(\theta\bigl(\tfrac aj\bigr)-\theta\bigl(\tfrac a{j+1}\bigr)\Bigr).$$

*Proof.* If $p\le a/12$ then $v_p(a!)\ge\lfloor a/p\rfloor\ge 12$ and the term vanishes. If $p>a/12$ then $p>\sqrt a$ because $a>144$, so $v_p(a!)=\lfloor a/p\rfloor$ by Legendre’s formula. This equals $j$ exactly when $a/(j+1)<p\le a/j$. $\square$

Write $S(a)$ for this sum with $h=\Delta$, and $S_3(a)$ for it with $h=\Delta_3$, where $\Delta_3(j)=\max(\Delta(j),\Delta(2j))$. In units of $1/300$, $\Delta_3$ takes the values $476, 476, 204, 172, 80, 36, 42, 48, 54, 60, 66$ for $j=1,\dots,11$. By the prime number theorem $S(a)\approx 1.018a$ and $S_3(a)\approx1.165a$, while $\log a!$ grows like $a\log a$; that gap is the whole proof.

**Proposition 4.2.**

- (1) *For every $a\ge 7{,}982$: $\tfrac{19}{150}(\log a!-\log 4) > 10+S(a)$.*
- (2) *For every $a\ge 7{,}982$: $\tfrac{19}{150}\log a! > 10+S(a)$.*
- (3) *For every $a\ge 26{,}054$: $\tfrac{19}{150}\log a! > 10+S_3(a)$.*

*Each threshold is sharp: the inequality fails at $a=7{,}981$, $7{,}981$ and $26{,}053$ respectively.*

*Proof.* *For $a\ge10^6$.* Both sums are at most $1.587\,\theta(a)$, and $\theta(a)\le(1+2\cdot10^{-8})a$ for all $a$ [9]. With $\log a!\ge a\log a-a+1$ it suffices that $\tfrac{19}{150}(\log a-1)-1.5871>10.18/a$. At $a=10^6$ the left side is $0.036$ and the right side is $1.02\cdot10^{-5}$; the left side increases and the right side decreases.

*For $a<10^6$.* We computed $\theta$ exactly by a sieve to $10^6$ and evaluated both sides at every $a$. The smallest margins are $0.745$, $0.921$ and $0.694$, attained at the thresholds. The computation is in double precision; each side is a sum of at most $10^6$ logarithms of size below $14$, so the rounding error is below $10^{-6}$. $\square$

*Remark 4.3* (Sharper local gains). The flat weights in $g$ and the constant $5$ are convenient but not sharp. Inside `Cyclic.Global` at the same $q$ one can (i) use the archimedean term $\log(|X|^{1/3}+1)$ and `expense_six` to replace $5$ by $3.003$; (ii) choose the paired-test threshold equal to the multiplicity, giving the gain $tJ(t)$, which rises from $0.40026\,t$ at $t=3$ towards $0.4667\,t$; and (iii) at $p\ge5$ with $v_p(X-1)=2$, apply the active clause of `Shape.Local` directly, with $c=2$, $d=1$, for the gain $2J(2)=0.622$. With these, the inequality of Lemma 3.1 fails only for $n\le 2{,}477$ in all three theorems, with smallest margins $0.361$ (Theorem A) and $0.546$ (Theorems B, C) at $n=2{,}478$. Step (iii) uses the local clause outside OpenAI’s fiber lemma, whose hypothesis $t\ge3$ it bypasses, and has not been machine-checked; without it the cutoff is $5{,}131$. Nothing in the proofs below depends on this remark.

## 5 The finite ranges

Each finite range is cleared by local obstructions at primes larger than the range, where $a!$ is a nonzero residue.

*Theorems A and B.* $n!+1=m^2$ and $4\cdot n!+1=(2x+1)^2$ each say that a fixed residue is a square. For each $n$ we look for a prime $p>n$ at which it is a quadratic non-residue, by Euler’s criterion. For Theorem A the primes $p\equiv3\pmod4$ in $(49{,}152,\,60{,}000)$ cover all $n\le 49{,}151$, and only $n=4,5,7$ survive. For Theorem B the first $1{,}500$ primes above $8{,}000$ cover all $n\le 7{,}981$, and only $n=2,3$ survive.

*Theorem C.* Here $n!=z^3-z$ with $z=x+1$. For each of the first $300$ primes $p>26{,}100$ we tabulated the values of $z^3-z \bmod p$, which miss about a third of the residues. Every $n\le26{,}053$ is excluded except $n=3,4,5,6$; no $n$ needs more than the first $29$ of these primes.

Every true solution survives every prime, so an empty survivor list is a proof. Each range was checked by two independently written programs.

## 6 Proofs of Theorems A–C and D

*Proof of Theorem A.* For $n\le1$, $n!+1=2$ is not a square. Let $n\ge2$ and $n!+1=m^2$. Then $m$ is odd; put $X=(m+1)/2$, so $X-1=(m-1)/2$ and $X(X-1)=n!/4$. Suppose $n\ge7{,}982$. Then $|X|$ and $|X-1|$ exceed $e^{27}$ by far. For odd $p$, $k_p=v_p(n!)$; for $p=2$, $k_2=v_2(n!)-2\ge12$, and $\Delta$ vanishes at $2$ either way because $2\le n/12$. So the loss in Lemma 3.1 equals $S(n)$ by Lemma 4.1, and Lemma 3.1 gives $\tfrac{19}{150}(\log n!-\log4)\le 10+S(n)$, contradicting Proposition 4.2(1). Hence $n\le7{,}981$, and Section 5 leaves $n=4,5,7$. $\square$

*Proof of Theorem B.* Let $n!=x(x+1)$ and suppose $n\ge7{,}982$. Put $X=x+1$, so $X(X-1)=n!$ and $k_p=v_p(n!)$ for every $p$. Lemmas 3.1 and 4.1 give $\tfrac{19}{150}\log n!\le10+S(n)$, contradicting Proposition 4.2(2). Section 5 leaves $n=2,3$. $\square$

*Proof of Theorem C.* Let $n!=x(x+1)(x+2)$ and suppose $n\ge26{,}054$. Put $X=(x+1)^2$, so $X-1=x(x+2)$ and

$$X(X-1)=n!\,(x+1).$$

Each of $x,x+1,x+2$ divides $n!$, so every prime factor of $X(X-1)$ is at most $n$. Since $x+1$ is coprime to $x(x+2)$, a prime $p\mid x+1$ has $v_p(x+1)=v_p(n!)$ and $k_p=2v_p(n!)$; every other $p\le n$ has $k_p=v_p(n!)$. Hence $\Delta(k_p)\le\Delta_3(v_p(n!))$ for every $p$, and $\log|X(X-1)|\ge\log n!$. Lemmas 3.1 and 4.1 give $\tfrac{19}{150}\log n!\le10+S_3(n)$, contradicting Proposition 4.2(3). Section 5 leaves $n=3,4,5,6$. $\square$

*Proof of Theorem D.* $f(n)=1$ means $n!=a(a+1)$, so Theorem B gives exactly $n=2,3$. If $f(n)=2$, the factors are $\{a,a+2\}$ or $\{a,a+1,a+2\}$. The first case is $n!+1=(a+1)^2$, so $n\in\{4,5,7\}$ by Theorem A. The second gives $n\in\{3,4,5,6\}$ by Theorem C. Removing $n=3$, which has $f(3)=1$, leaves $\{4,5,6,7\}$, and each of these has $f(n)=2$: $4!=4\cdot6$, $5!=10\cdot12$, $6!=8\cdot9\cdot10$, $7!=70\cdot72$. Finally $f(1)$ is not $1$ or $2$ because $1$ has no such factorization. $\square$

*Proof of Corollary E.* A solution with $c-b=k$ says $a!=(b+1)(b+2)\cdots(b+k)$ with $b\ge a$. For fixed $a$ and $k$ the right side increases with $b$, so $b$ is determined.

- $k=2$: by Theorem B, $a\in\{2,3\}$ with $b+1\in\{1,2\}$, so $b<a$.
- $k=3$: by Theorem C, $(a,b+1)\in\{(3,1),(4,2),(5,4),(6,8)\}$. Only the last has $b\ge a$, giving $6!\,7!=10!$.
- $k=4$: since $(b+1)(b+2)(b+3)(b+4)+1=(b^2+5b+5)^2$, Theorem A gives $a\in\{4,5,7\}$, with $4!=1\cdot2\cdot3\cdot4$, $5!=2\cdot3\cdot4\cdot5$ and $7!=7\cdot8\cdot9\cdot10$. In each case $b<a$. $\square$

For comparison, Erdős showed $c-b\le5\log\log c$ for large $c$ [15]; Hajdu, Papp and Szakács showed that every nontrivial solution other than $6!\,7!=10!$ has $b-a\ge10^6$ [18]; Habsieger verified the conjecture for $b\le10^{3000}$ [17]; and Cooper and Preuss bound $a$ in terms of the class $c-b$ [12]. Corollary E settles the classes $c-b=2,3,4$ for every $b$.

## 7 Levels three to five of Problem #393

Direct computation gives the following values of $f$.

| $n$ | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| $f(n)$ | 1 | 1 | 2 | 2 | 2 | 2 | 4 | 6 | 7 | 6 | 9 | 9 | 9 | 12 | 14 | 12 |

For example $8!=32\cdot35\cdot36=12\cdot14\cdot15\cdot16$ and $9!=6\cdot7\cdot8\cdot9\cdot10\cdot12$. No $n\le17$ has $f(n)=3$ or $f(n)=5$, and Theorem G shows that neither value ever occurs.

Lemma 3.1 charges only for primes that divide $X(X-1)$. So if two of the factors are consecutive, the lemma applies to that pair alone; the other factors cost nothing, and only the gain shrinks, in proportion to the pair’s share of $\log n!$. Disjoint pairs can be added.

**Lemma 7.1.** *Let $n!=\prod_{x\in S}x$ with $S\subseteq[a,a+m]$. Let $X_1,\dots,X_r$ be integers with $\log|X_i-1|\ge27$, where each $X_i(X_i-1)$ is either a product $x(x+1)$ of two elements of $S$, or $y^2\cdot(y-1)(y+1)$ with $y-1,y,y+1\in S$, and no element of $S$ is used twice. Put $L=\sum_i\log|X_i(X_i-1)|$. Then*

$$\tfrac{19}{150}L\ \le\ 10r+S_3(n)+r\cdot\tfrac{476}{300}\,\theta(m),$$

*and $S_3$ may be replaced by $S$ if no $X_i$ is a square.*

*Proof.* Add Lemma 3.1 over $i$. A prime $p>m$ divides at most one element of $S$, so it occurs in at most one $X_i(X_i-1)$, with multiplicity $v_p(n!)$, or $2v_p(n!)$ if it divides a squared $y$; its total cost is at most $\Delta_3(v_p(n!))\log p$. A prime $p\le m$ costs at most $\tfrac{476}{300}\log p$ in each of the $r$ terms. $\square$

*Proof of Theorem G.* Write a window by its offsets, so that $\{0,1,3\}$ means $n!=a(a+1)(a+3)$. Width $3$ and width $4$ give the following shapes. Each reduces to Lemma 7.1 with $m\le4$, so $\theta(m)\le\log6$.

- $\{0,1,2,3\}$: $n!+1=(a^2+3a+1)^2$, so $n\in\{4,5,7\}$ by Theorem A, where $f(n)=2$.
- $\{0,3\}$: $3\mid a(a+3)$ forces $3\mid a$, so $b(b+1)=n!/9$ with $a=3b$; one pair, $L\ge\log n!-\log9$.
- $\{0,4\}$: $a$ and $a+4$ are both even. If $\gcd(a,a+4)=2$, then $a/2$ and $a/2+2$ are odd, so $n!/4$ would be odd; hence $\gcd=4$ and $b(b+1)=n!/16$; one pair, $L\ge\log n!-\log16$.
- $\{0,1,3\}$, $\{0,2,3\}$, $\{0,1,4\}$, $\{0,3,4\}$: one consecutive pair, $L\ge\tfrac23\log n!-1$.
- $\{0,2,4\}$: $a$ is even, so $b(b+1)(b+2)=n!/8$ with $a=2b$; one pair, $L\ge\tfrac23(\log n!-\log8)-1$.
- $\{0,1,2,4\}$, $\{0,2,3,4\}$: $X=(a+1)^2$, respectively $(a+3)^2$, with $X-1$ the product of its two neighbours; $L\ge\log n!-1$, loss $S_3$.
- $\{0,1,3,4\}$: two pairs, $L\ge\log n!-2$.
- $\{0,1,2,3,4\}$: two pairs $(a,a+1)$ and $(a+2,a+3)$, $L\ge\tfrac45\log n!-2$.

With exact values of $\theta$ and Lemma 4.1, Lemma 7.1 is contradicted for every $n$ above the following cutoffs: $7{,}984$ for $\{0,3\}$ and $\{0,4\}$; $8{,}026$ for $\{0,1,3,4\}$; $26{,}055$ for the two square shapes; $62{,}238$ for $\{0,1,2,3,4\}$; and $460{,}310$ for the five one-pair shapes. We evaluated every $n<3\cdot10^6$ exactly, and the worst case, one pair, up to $5\cdot10^7$. Beyond that, $\theta(x)\le(1+2\cdot10^{-8})x$ [9] and $\theta(x)\ge x(1-0.2/\log^2x)$ for $x\ge3{,}594{,}641$ [14] give $S(n)\le1.0196\,n$ for $n\ge5\cdot10^7$, and the margin divided by $n$ increases from there.

Below the cutoffs we used the residue method of Section 5. For each shape and each $n\le470{,}000$ we compared $n!\bmod p$ with the image of the shape’s polynomial at primes $p>470{,}000$, until the survivor list was stable for $40$ consecutive primes. Each survivor was checked in exact arithmetic. The only solutions in positive integers are $8!=32\cdot35\cdot36$ (shape $\{0,3,4\}$), $8!=12\cdot14\cdot15\cdot16$ (shape $\{0,2,3,4\}$), and $5!=1\cdots5$, $6!=2\cdots6$ (shape $\{0,1,2,3,4\}$), where $f\le2$. The other survivors, such as $3!=a(a+1)(a+4)$ with $a=-3$, have only negative solutions. Hence no $n$ has $f(n)=3$, and $f(n)=4$ only for $n=8$.

*Width $5$.* There are $16$ shapes. For each shape and each residue class of $a$ modulo $60$, we chose disjoint consecutive pairs, square configurations, and pairs $\{a+i,a+j\}$ with $(j-i)\mid(a+i)$, which become consecutive after division by $j-i$. Fourteen shapes reduce in every class to Lemma 7.1. Their cutoffs are at most $26{,}089{,}718$; the worst case, a single pair among four factors, has its smallest margin $58{,}391$ on $[2.7\cdot10^7,6\cdot10^7]$, and the bounds of [9, 14] take over beyond $6\cdot10^7$. A residue sieve of each of these shapes up to its cutoff leaves only $n\le7$, where $f(n)\le2$. For example $7!=3\cdot5\cdot6\cdot7\cdot8$ and $6!=3\cdot5\cdot6\cdot8$.

The shapes $\{0,2,5\}$ and $\{0,3,5\}$, mirror images under $a\mapsto-a-5$, reduce in the same way except in one class each. For $\{0,2,5\}$ it is $a\equiv3\pmod{30}$: since $3$ and $5$ must divide some factor, $a$ is odd, $3\mid a$ and $5\mid a+2$. Then $3a$, $2(a+5)$ and $5(a+2)$ are pairwise coprime, and $3a+2(a+5)=5(a+2)$. Proposition 8.1, applied in both orientations with $d=2(a+5)$, gives the cutoff $1{,}869{,}618{,}073$, exactly as for a three-factor window. We sieved $n!=a(a+2)(a+5)$ and $-n!=a(a+2)(a+5)$, the second being the mirror shape, for $8\le n\le2\cdot10^9$ at the primes above $2\cdot10^9$. After $52$ primes no $n$ survives. Hence $f(n)\ne5$ for every $n$. $\square$

*Remark 7.2* (What the method reaches). The same procedure applies to each fixed width: reduce every shape and residue class to consecutive pairs, square configurations or gcd reductions where possible, and to Proposition 8.1 otherwise, then sieve below the cutoffs. The number of shapes doubles with each step in width, and more classes need the slow three-term route, so this settles small levels one at a time. The growth of $f$ is settled differently, in Theorems H and I.

## 8 The growth of $f$

### 8.1 A three-term height bound and $f(n)\to\infty$

For a coprime pair $X+1=Y$, `Cyclic.Global` with the hexagonal shape at $q=4$ and the row $(\sqrt Y+\sqrt X,\ \sqrt Y-\sqrt X)$ gives a height bound; this is the input to the proofs of Brocard–Ramanujan in [3, 19, 33]. OpenAI’s own `degreeSix_of_global` treats a general coprime triple $X+C=Y$, but only when all three terms are powerful. We need both at once: a general third term and no multiplicity hypothesis.

For $k\ge0$ let $\gamma_\pm(0)=0$, $\gamma_\pm(1)=-\tfrac12$, and for $k\ge2$ let $\gamma_+(k)=0.309(k-2)$ and $\gamma_-(k)=0.155(k-2)$; let $\kappa(0)=0$ and $\kappa(k)=\min(0,k/3-1)$ for $k\ge1$.

**Proposition 8.1.** *Let $u,v,d$ be pairwise coprime positive integers with $u+d=v$. For a prime $p$ put $c(p)=-3$ if $p\in\{2,3\}$ and $c(p)=\gamma_+(v_p(u))+\gamma_-(v_p(v))+\kappa(v_p(d))$ otherwise. Then*

$$\sum_p c(p)\log p \;\le\; \max\bigl(\tfrac13\log v,\,10\bigr)+2.333 .$$

*The same holds with the roles of $u$ and $v$ exchanged.*

*Proof outline.* The complete proof is formalized as `height3` in the supplement; we outline it. Apply `Cyclic.Global` to the row $(y+x,\,y-x)$ with $x^2=\pm u$, $y^2=\pm v$ and $y^2-x^2=d$, as for consecutive pairs. The archimedean bound and the conjugation envelope are OpenAI’s and hold for any $d$. At a prime $p\nmid d$ the product $(y+x)(y-x)=d$ is a $p$-adic unit, so both factors are units and the local analysis for consecutive pairs applies unchanged. It gives $\gamma_+$ at primes of $u$, $\gamma_-$ at primes of $v$, $0$ elsewhere for $p\ge5$, and at least $-3$ at $p=2,3$. At $p\mid d$ with $p$ odd, or $p=2$ and $4\mid d$, OpenAI’s peeling lemma gives exact jets for $y\pm x$, and the inactive clause costs $\kappa(v_p(d))$, or at least $-3$ at $p=2,3$. At $p=2$ with $v_2(d)=1$ an ultrametric argument shows that both $y\pm x$ have valuation $\tfrac12$, and the inactive clause again costs at least $-3$. The conjugate correction is at most $\tfrac23\log 2$, which the constant absorbs. $\square$

*Proof of Theorem F.* Let $n!=\prod_{x\in S}x$ with $|S|\ge2$ and $S\subseteq[a,a+K]$, and let $u<v$ be the least and greatest elements of $S$. Both divide $n!$, so every prime factor of $uv$ is at most $n$. Divide $u$, $v$ and $v-u$ by $g=\gcd(u,v)\le K$ to get a coprime triple $u'+d'=v'$ with $d'\le K$. Add Proposition 8.1 for both orientations. At $p\ge5$ the sum of the two values of $c(p)$ is at least $0.464\,v_p(u'v')-3$ when $p\mid u'v'd'$, and every such $p$ is at most $n$. At $p=2,3$ the multiplicity is at most $v_p(n!)\le n$. Hence

$$0.464\log(u'v') - 0.464\,n\log 6 - 3\log\bigl(\textstyle\prod_{p\le n}p\bigr) - 6\log 6 \;\le\; \tfrac23\log v' + 24.67 .$$

Using $\log u'\ge\log v'-\log(K+1)$ and $\prod_{p\le n}p\le4^n$, this gives $\log v'\le 23n+O(\log K+1)$. Since $n!\le v^{|S|}\le v^{K+1}$ and $\log v\le\log K+\log v'$, we get $n\log n-n\le(K+1)(23n+O(\log K+1))$. This fails once $\log n$ exceeds $23(K+1)$ plus a lower-order term. $\square$

### 8.2 Linear growth

The constant $23$ comes from Mathlib’s crude bound $\prod_{p\le n}p\le4^n$ and from the flat cost at $2$ and $3$. The proof uses only the two ends of the window; pairing up all of its elements gives a linear bound.

*Proof of Theorem H.* Let $n!=\prod_{x\in S}x$ with $S=\{s_1<\cdots<s_t\}\subseteq[a,a+K]$, $t\ge2$ and $K\le cn$ with $c<c_0$. Write $M=\log n!$. Since $t\le K+1$, if $a<K$ then $n!\le(2K)^{K+1}$, which is false for $K\le n/11$; so $a\ge K$, and $\log a\ge M/t-\log2$ is far above $30+\log K$.

*Pairing.* Take the pairs $(s_1,s_2),(s_3,s_4),\dots$, and if $t$ is odd also $(s_{t-1},s_t)$. There are $P=\lceil t/2\rceil\le K/2+1$ pairs $(x_i,y_i)$, and their gaps $e_i=y_i-x_i$ satisfy $\sum e_i\le K$. Let $g_i=\gcd(x_i,y_i)$, which divides $e_i$, and put $u_i=x_i/g_i$, $v_i=y_i/g_i$, $d_i=e_i/g_i$, a pairwise coprime triple with $u_i+d_i=v_i$ and $\log v_i\ge30$.

*One pair.* Apply Proposition 8.1 in both orientations and add. At a prime $p\ge5$ dividing $u_iv_i$ with multiplicity $k$, the two values of $c(p)$ sum to $0.464k-L(k)$, where $L(1)=1.464$ and $L(k)=0.928$ for $k\ge2$. At $p\mid d_i$ they sum to at least $-\tfrac43$, at $p\in\{2,3\}$ to $-6$, and elsewhere to $0$. Since $\log v_i\le\tfrac12\log(u_iv_i)+K/u_i$,

$$0.13067\log(u_iv_i)\ \le\ 0.464\,\ell_i+\sum_{p\ge5,\ p\mid u_iv_i}L(v_p(u_iv_i))\log p+\tfrac43\log d_i+15.43,$$

where $\ell_i$ is the logarithm of the $\{2,3\}$-part of $u_iv_i$, and $0.13067=0.464-\tfrac13$.

*Summing.* We have $\sum_i\log(u_iv_i)\ge M-2\sum_i\log g_i$ and $\sum_i\ell_i\le v_2(n!)\log2+v_3(n!)\log3\le1.2431\,n$. By the AM–GM inequality, $\sum_i\log(g_id_i)=\sum_i\log e_i\le P\log(K/P)\le K/e$. A prime $p>K$ divides at most one element of $S$, so it occurs in at most two pairs (two only for the shared element when $t$ is odd), with $k=v_p(n!)$ in the unshared one. Its total cost is at most $0.928\,\theta(n)+0.536\,(\theta(n)-\theta(n/2))+1.464\,\theta(n)$. A prime $5\le p\le K$ divides at most $K/p+1$ elements of $S$, hence occurs in at most $K/p+2$ pairs, and $\sum_{p\le K}(\log p)/p<\log K$ [30]; so these primes cost at most $1.464\,(K\log K+2\theta(K))$. With $\theta(x)\le(1+2\cdot10^{-8})x$ [9],

$$0.13067\,(n\log n-n)\ \le\ 3.25\,n+1.464\,K\log K+11.2\,K+16 .$$

For $K=cn$ with $c<c_0$ this fails for all large $n$, and for $c=1/100$ it fails for every $n\ge e^{29.5}$, so for every $n\ge10^{13}$. Since the right-hand side increases with $K$, it fails for every $K\le cn$ as well. $\square$

*Remark 8.2.* With $abc$, which OpenAI’s development also proves, in place of Proposition 8.1, the same pairing gives $\liminf f(n)/n\ge\tfrac12$, since $abc$ charges each prime once and gives the full saving; the threshold for $n$ is not explicit. Theorem I in Section 8.3 shows that $f(n)/n\to1$ already follows from Proposition 8.1.

### 8.3 Exact values, a $2$-adic bound, and $f(n)/n\to1$

Computation. We computed $f(n)$ exactly for every $n\le200$, and separately for $n=256$. The values for $n\le79$ agree with OEIS A388302 [25]. Suppose a window $[a,a+m]$ holds $t$ factors of $n!$. Then $a\le(n!)^{1/t}\le a+m$, so for each $t$ only $m+1$ starting points need checking. For each $a$ with $a\mid n!$ and $(a+m)\mid n!$, we search for a set of intermediate integers whose product is $n!/(a(a+m))$, pruning by the available exponent of each prime. The program reproduces the table of Section 7 and is included in the supplement, together with the best window for each $n$.

For $18\le n\le200$ we find $2\le n-f(n)\le7$ (Figure 1). The value $7$ occurs at $n=79$, $89$, $103$, $124$ and $127$, and then seven times among $159\le n\le200$, consistent with the slow growth that Theorem J(a) forces along special sequences. The optimal windows are long runs that start low and end a little above $n$. For $n\ge18$ every optimal window our search returns starts at $a\le124$ and ends at $b\le 2.19\,n$; for example $119!$ is a product of distinct integers in $[6,120]$, and $156!$ of distinct integers in $[10,162]$.

[Figure 1: The gap $n-f(n)$ for $2\le n\le200$. The dashed line is the trivial bound $f(n)\le n-2$, attained for $n=3,4,16,36,64,66,128,130$.]

A $2$-adic bound. The powers of $2$ in $n!$ already force a window to be nearly $n$ wide, unless it lies very high.

**Proposition 8.3.** *Let $n!=\prod_{x\in S}x$ with $S$ a set of integers in $[a,b]$, and let $s_2(n)$ be the binary digit sum of $n$. Then*

$$b-a\ \ge\ n-s_2(n)-\log_2 b .$$

*Proof.* For each $k\ge1$, the interval $[a,b]$ contains at most $(b-a)/2^k+1$ multiples of $2^k$, and none once $2^k>b$. Since the elements of $S$ are distinct elements of $[a,b]$,

$$n-s_2(n)=v_2(n!)=\sum_{x\in S}v_2(x)\le\sum_{1\le k\le\log_2b}\Bigl(\frac{b-a}{2^k}+1\Bigr)<(b-a)+\log_2 b.$$

$\square$

All the optimal windows of Figure 1 end below $2.19n$, so Proposition 8.3 explains them: it gives $n-f(n)\le s_2(n)+\log_2(2.19n)$, which is $O(\log n)$, and the computed gaps are smaller still. A window much narrower than $n$ must therefore lie far above $n$. There it has few factors, and the pairing argument of Theorem H becomes much stronger.

*Proof of Theorem I.* Let $n!=\prod_{x\in S}x$ with $S=\{s_1<\dots<s_t\}\subseteq[a,b]$ and $m=b-a\le n-2$. Write $M=\log n!$, and fix $\Lambda$ with $\Lambda\ge 2\log n$.

*Low windows.* If $\log b\le\Lambda$, Proposition 8.3 gives $m\ge n-s_2(n)-\Lambda/\log2$.

*High windows.* If $\log b>\Lambda$, then $a=b-m\ge b/2$, so $t\le M/\log a\le M/(\Lambda-\log2)$. Pair the elements as in the proof of Theorem H; there are $P=\lceil t/2\rceil\le M/(2\Lambda-2)+1$ pairs. Repeat that proof with $K=m\le n$, changing one estimate. A prime $p\le K$ is charged in at most $\min(P,\,K/p+2)$ pairs, rather than $K/p+2$. So these primes cost at most

$$1.464\Bigl(P\,\theta(K/P)+K\!\!\sum_{K/P<p\le K}\!\!\frac{\log p}{p}+2\theta(K)\Bigr)\ \le\ 1.464\,K\,(\log P+8.81),$$

by $\theta(x)\le(1+2\cdot10^{-8})x$ and the bounds of [30] for $\sum_{p\le x}(\log p)/p$. The common factors and gaps now cost at most $1.6\,P\log n$, and the constants $15.5\,P$. With $K\le n$ the inequality of Theorem H becomes

$$0.13067\,(n\log n-n)\ \le\ 3.25\,n+1.464\,n(\log P+8.81)+1.6\,P\log n+15.5\,P+16,$$

which fails as soon as $\log P<c_1\log n-11.12$ and $P\le n^{c_1}$ (for large $n$). Take $\Lambda=e^{11.2}\,n^{1-c_1}\log n$; then $P\le M/(2\Lambda-2)+1<e^{-11.12}n^{c_1}$ for large $n$, so high windows are impossible.

Hence $m\ge n-s_2(n)-\Lambda/\log2=n-O(n^{1-c_1}\log n)$. Evaluating the explicit constants gives $f(n)\ge0.98\,n$ for $n\ge10^{100}$. $\square$

The exponent $1-c_1$ comes only from the constants of Proposition 8.1: the gain $0.464-\tfrac13$ per unit of multiplicity against the loss $1.464$ at a prime of multiplicity one. Sharper local weights would lower it. Theorem J(b) below removes the exponent altogether: once high windows are excluded, an elementary argument reduces the error term to $O(\log n)$.

### 8.4 The gap $n-f(n)$

Windows near $k!$. The optimal windows for $n=23=4!-1$ and $n=119=5!-1$ are $[5,24]$ and $[6,120]$. Both are instances of a general identity: if $n+1=k!$, then

$$\prod_{x=k+1}^{n+1}x=\frac{(n+1)!}{k!}=\frac{(n+1)!}{n+1}=n! .$$

*Proof of Theorem J(a).* Write $n+1=k!\,r$. If $r=1$, the identity above writes $n!$ as the product of the $n+1-k\ge2$ integers in $[k+1,n+1]$, a window of width $n-k$. If $r\ge k+1$, then $r\in[k+1,n+1]$, and $r\ne n+1$ because $k!>1$. Removing $r$ gives

$$\prod_{\substack{k+1\le x\le n+1\\ x\ne r}}x=\frac{(n+1)!}{k!\,r}=\frac{(n+1)!}{n+1}=n!,$$

again with at least two factors in a window of width at most $n-k$. So $f(n)\le n-k$ in both cases. For $n=k!-1$ we have $\log n=k\log k-k+O(\log k)$ and $\log\log n=\log k+O(\log\log k)$, so $k=(1+o(1))\log n/\log\log n$. Finally, every $n\equiv-1\pmod{k!}$ with $n\ge(k+1)!-1$ qualifies, which gives the density bound. $\square$

So $n-f(n)$ is unbounded, and $f(n)=n-O(1)$ is false. For $n=k!-1$ and the window $[k+1,k!]$, the divisibility in Proposition 8.4 below is an equality: $j=1$, $d=k-1$, and $(j+1)\cdots(j+d)=k!=\binom{k!}{k!-1}$.

An upper bound. The construction is limited by a divisibility condition that every window must satisfy. If $S\subseteq[a,b]$, then $\prod_{x\in S}x$ divides $\prod_{x=a}^bx=b!/(a-1)!$, so $n!\,(a-1)!$ divides $b!$.

**Proposition 8.4.** *Let $n!=\prod_{x\in S}x$ with $S$ a set of integers in $[a,b]$, $a\ge1$. Put $d=n-1-(b-a)$ and $j=b-n$. Then $j\ge0$, and if $d\ge1$, then $(j+1)(j+2)\cdots(j+d)$ divides $\binom{b}{n}$. Consequently $d-s_p(d)\le(p-1)\lfloor\log_pb\rfloor$ for every prime $p$, where $s_p$ is the base-$p$ digit sum. For $p=2$,*

$$n-(b-a)\ \le\ \log_2b+s_2(d)+1 .$$

*Proof.* If $b<n$, then $\prod_{x\in S}x\le b!<n!$, so $j\ge0$. Put $k=a-1=j+d$. Since $n!\,k!$ divides $b!$,

$$\frac{b!}{n!\,k!}=\binom{b}{n}\frac{j!}{(j+d)!}$$

is an integer, which is the first claim. A product of $d$ consecutive integers is divisible by $d!$, and $v_p(d!)=(d-s_p(d))/(p-1)$ by Legendre’s formula. By Kummer’s theorem, $v_p\binom{b}{n}$ is the number of carries when $n$ and $j$ are added in base $p$. There are at most $\lfloor\log_pb\rfloor$ carries, since no carry leaves the leading digit of $b$. For $p=2$ this reads $d-s_2(d)\le\log_2b$, that is, $n-(b-a)=d+1\le\log_2b+s_2(d)+1$. $\square$

Proposition 8.4 sharpens Proposition 8.3, replacing $s_2(n)$ by $s_2(d)\le\log_2(d+1)$. To use it we must show that windows end below a power of $n$. For this we count the even factors separately.

**Lemma 8.5.** *Let $n!=\prod_{x\in S}x$ with $S$ a set of $t$ integers in $[a,b]$, and let $m=b-a$. Then*

$$n-s_2(n)\ \le\ \min\bigl(t,\ m/2+1\bigr)+m/2+\log_2b-1 .$$

*Proof.* As in Proposition 8.3, $n-s_2(n)=\sum_{e\ge1}\#\{x\in S:2^e\mid x\}$. The term $e=1$ is at most $\min(t,m/2+1)$. The terms $2\le e\le\log_2b$ are at most $m/2^e+1$ each, and sum to less than $m/2+\log_2b-1$. $\square$

*Proof of Theorem J(b).* Let $n$ be large, and let $S\subseteq[a,b]$ be a set of $t\ge2$ integers with product $n!$ and $m=b-a\le n-2$. The proof of Theorem I shows that $\log b\le\Lambda=e^{11.2}n^{1-c_1}\log n$. If $t\le m/2+1$, Lemma 8.5 gives

$$t\ \ge\ n-s_2(n)-m/2-\log_2b+1\ \ge\ n/2-\log_2(n+1)-\Lambda/\log2 .$$

Otherwise $t>m/2\ge f(n)/2$, and $f(n)=n-O(\Lambda)$ by Theorem I. Either way $t\ge n/2-O(\Lambda)$. Every element of $S$ is at least $a$, so $a^t\le n!$ and

$$\log a\ \le\ \frac{n\log n-n+O(\log n)}{n/2-O(\Lambda)}\ =\ 2\log n-2+O\bigl(n^{-c_1}\log^2n\bigr).$$

Hence $a\le(1+o(1))\,n^2/e^2$, and $b\le a+n<n^2/7$ for large $n$, since $e^2>7.38$.

Now apply this to an optimal window, so that $m=f(n)$, and put $d=n-1-f(n)$; we may assume $d\ge1$. By Proposition 8.4, $d-s_2(d)\le\log_2b<2\log_2n-2.8$. Since $s_2(d)\le\log_2(d+1)$, this gives $d\le4\log_2n$ and then $s_2(d)\le\log_2(4\log_2n+1)<\log_2\log_2n+2.01$. Therefore

$$n-f(n)=d+1\ \le\ \log_2b+s_2(d)+1\ <\ 2\log_2n+\log_2\log_2n+1 .$$

$\square$

The only deep input to Theorem J(b) is the exclusion of high windows in Theorem I, which comes from Proposition 8.1. The rest is elementary. Replacing Proposition 8.1 by $abc$ would not improve the constant $2$, because high windows are already excluded. The constant comes from the bound $a\le(1+o(1))n^2/e^2$, while the optimal windows we computed all start at $a\le124$. A proof that optimal windows end below $n^{1+o(1)}$ would halve it.

*Remark 8.6* (Primes in short intervals). Suppose that for every $\varepsilon>0$, $\pi(X+Y)-\pi(X)\ge(1-o(1))\,Y/\log X$ uniformly for $X^\varepsilon\le Y\le X$. This is far beyond what is known. Then optimal windows end below $n^{1+o(1)}$, and so $n-f(n)\le(1+o(1))\log_2n$. Indeed, let a window $[a,b]$ of width $m\le n$ have $b=n^u$ with $1+\delta\le u\le3$. Every factor is $n$-smooth, and $t\ge\log n!/\log b=(1/u-o(1))\,n$. An integer of $[a,b]$ that is not $n$-smooth has exactly one prime factor $p>n$, because $b<n^2/7$. Counting multiples $kp$ with $p\in[a/k,b/k]$, the hypothesis shows that at least $(\log u-o(1))\,m$ integers of $[a,b]$ are not $n$-smooth. So $t\le(1-\log u+o(1))\,n$, while $1-\log u<1/u$ for $u>1$. Unconditionally, Huxley’s theorem on primes in intervals of length $X^{7/12+\varepsilon}$ gives this only for $u\le17/12$, which does not close the gap.

Factorials that are products of factorials. Theorem J(b) settles the two-factorial case of Erdős Problem #373.

**Corollary 8.7.** *The equation $a!\,b!=c!$ has only finitely many solutions in integers $2\le a\le b\le c-2$.*

*Proof.* Put $k=c-b\ge2$. Then $a!=(b+1)(b+2)\cdots(b+k)$ is a product of $k$ distinct integers in a window of width $k-1$, so $f(a)\le k-1$. Each factor is at least $2$ more than its index, so $a!\ge(k+1)!$ and $k<a$. Since $b\ge a>k$, we have $b+i\ge2i$ for $i\le k$, so

$$2^k\,k!\ \le\ a!\ =\ k!\,(k+1)\cdots a\ \le\ k!\,a^{a-k},$$

that is, $k\le(a-k)\log_2a$. For large $a$, Theorem J(b) gives $a-k\le a-f(a)-1<3\log_2a$, so $a<3(\log_2a)^2+3\log_2a$, which bounds $a$. Finally $b+1\le a!$ and $c<b+a$. $\square$

Erdős showed that $c-b\le5\log\log c$ for every solution of $a!\,b!=c!$ with $a\le b\le c-2$ [15], and Surányi conjectured that $6!\,7!=10!$ is the only one; computations of Caldwell and Habsieger exclude any other with $c\le10^{3000}$ [7, 17]. Luca proved finiteness, for all of Problem #373, under the $abc$ conjecture [22], and Prizmic [28] and max-otc [23] have now formalized that deduction from OpenAI’s Lean proof of $abc$. Corollary 8.7 uses the Beal height inequality instead, through Theorem J(b), and is machine-checked as `FactProd.finite`. Like the $abc$ route, it gives no usable explicit bound, since Theorem J(b) is stated for sufficiently large $n$. Problem #373 with three or more factorials on the right does not reduce to a single window in this way.

The true size of the gap. Theorem J leaves $n-f(n)$ between $2$ and $2\log_2n+\log_2\log_2n+1$, with limit superior at least $(1+o(1))\log n/\log\log n$. Proposition 8.4 suggests that the lower bound is close to the truth. A gap $d$ requires, for every prime $p\le d$, at least $(d-s_p(d))/(p-1)$ carries when $n$ and $b-n$ are added in base $p$, for some $b<n^2/7$. If these events were independent, a given $b$ would succeed with probability about $\prod_{p\le d}p^{-d/(p-1)}=\exp\bigl(-(1+o(1))\,d\log d\bigr)$, and there are fewer than $n^2$ choices of $b$.

**Conjecture 8.8.** *$n-f(n)=O(\log n/\log\log n)$.*

Theorem J(a) shows that the conjectured order would be sharp. The gap is also not monotone. The trivial value $n-f(n)=2$ recurs at $n=16,36,64,66,128,130$, near powers of $2$, where $s_2(n)$ is small. Meanwhile the construction of Theorem J(a) gives a gap of at least $k$ along $n\equiv-1\pmod{k!}$.

Powers of two. For $n=2^r$, Proposition 8.4 pins down where a narrower window could lie.

**Proposition 8.9.** *Let $n=2^r$, and let $n!=\prod_{x\in S}x$ with $S$ a set of integers in $[a,b]$, $a\ge1$, and $b-a\le n-3$. Then $b\ge2n$ and $a\ge n+3$.*

*Proof.* Here $d=n-1-(b-a)\ge2$, so $2\mid d!$, and $d!\mid\binom bn$ by Proposition 8.4; hence $\binom bn$ is even. Put $j=b-n\ge0$. By Kummer’s theorem, $\binom{2^r+j}{2^r}$ is even only if adding $2^r$ and $j$ in binary produces a carry, which requires bit $r$ of $j$ to be set. So $j\ge2^r$, that is, $b\ge2n$, and then $a\ge b-(n-3)\ge n+3$. $\square$

So for $n=2^r$ a window of width at most $n-3$ consists of integers above $n$. This makes $f(2^r)$ easy to decide exactly. Lemma 8.5, applied with the exact counts $\min(t,\lfloor m/2^e\rfloor+1)$ for every $e$, together with $a\le(n!)^{1/t}\le b$, leaves two kinds of window. Very high windows have $t\le12$ factors, all of them divisors of $n!$ within $n$ of $(n!)^{1/t}$; there are none. Low windows end below $4\cdot10^7$. For these, requiring that the $n$-smooth integers in $[a,b]$ carry enough of every prime leaves at most $25$ candidate window tops for each $n$, and an exhaustive search for the complementary factors rules each of them out. The procedure correctly finds the window $[35,64]$ for $n=32$, where $f(32)=29$, and for $r=6,7,8$ it agrees with the exact search of Section 8.3, which uses neither Proposition 8.9 nor Lemma 8.5. A second, independently written program, which uses a $0$–$1$ integer program for the exact step, confirms the result for every $r\le14$. The search code is in the supplement. It gives:

**Proposition 8.10.** *$f(2^r)=2^r-2$ for $r=4$ and for $6\le r\le14$. In particular $f(512)=510$, $f(1024)=1022$ and $f(16384)=16382$.*

**Conjecture 8.11.** *$f(2^r)=2^r-2$ for every $r\ge6$. In particular $\liminf_n(n-f(n))=2$.*

Proposition 8.9 reduces Conjecture 8.11 to showing that $n!$ is not a product of roughly $n/2$ or more distinct $n$-smooth integers in a short interval above $n$. This is a question about smooth numbers in short intervals, which the methods of this paper do not reach.

## 9 Dąbrowski’s equation and large prime factors of $n!\pm1$

Dąbrowski’s equation. Dąbrowski [13] showed that $n!+A=y^2$ has only finitely many solutions for every fixed non-square $A$, and that a weak form of Szpiro’s conjecture gives the same for square $A$. The non-square case is elementary and effective: if $A$ is not a perfect square, which includes every negative $A$, some prime $p$ has $\bigl(\tfrac Ap\bigr)=-1$, and $y^2\equiv A\pmod p$ is impossible once $n\ge p$. The square case contains Theorem A ($a=1$) and is the substantive one.

*Proof of Theorem K.* *Reduction.* Let $n!+a^2=y^2$ with $n\ge 8040$ and $n\ge6a$. Put $g=\gcd(y-a,y+a)$, which divides $2a$, and write $y-a=gu$, $y+a=gw$ with $\gcd(u,w)=1$, $w-u=2a/g=:d$ and $uw=n!/g^2$.

First, $v_q(n!)>2v_q(2a)$ for every prime $q\mid 2a$. Indeed, if $e=v_q(2a)$ then $q^e\le 2a\le n/3$, so $v_q(n!)\ge\lfloor n/q\rfloor\ge 3q^{e-1}\ge 2e+1$.

Suppose $d>1$ and let $q$ be a prime dividing $d$. Since $\gcd(u,d)=\gcd(u,w)=1$, and likewise for $w$, $q\nmid uw$. But $q\mid 2a$, so $v_q(uw)=v_q(n!)-2v_q(g)\ge v_q(n!)-2v_q(2a)>0$, a contradiction. Hence $d=1$, $g=2a$, and

$$u(u+1)=\frac{n!}{4a^2}.$$

*Height inequality.* Apply Lemma 3.1 to $X=u+1$; $\log u\ge27$ because $n\ge8040$ and $2a\le n/3$. The multiplicities of $X(X-1)=n!/(4a^2)$ agree with those of $n!$ except at primes $q\mid2a$, where the $\Delta$-term changes by at most $\tfrac{476}{300}\log q$. With Lemma 4.1,

$$\tfrac{19}{150}\bigl(\log n!-2\log 2a\bigr)\le 10+S(n)+\tfrac{476}{300}\log 2a .$$

Since $\log 2a\le\log(n/3)$, it suffices to show the reverse strict inequality with $\log 2a$ replaced by $\log(n/3)$. For $8040\le n<10^6$ we checked this at every $n$ as in Proposition 4.2; the smallest margin is $12.39$, and the last failure is at $n=8022$. For $n\ge10^6$ the argument of Proposition 4.2 applies with $10.18/a$ replaced by $(10.18+1.84\log(n/3))/n$, which is below $4\cdot10^{-5}$. Hence $n<\max(8040,6a)$.

*A uniform exponent.* Write $n!=xz$ with $x=y-a$ and $z=y+a$, so $z-x=2a$. If $z>2x$, then $z<4a$ and $n!<16a^2$. Otherwise apply Proposition 8.1 in both orientations to $x/g+(z-x)/g=z/g$ with $g=\gcd(x,z)$, exactly as for one pair in the proof of Theorem H. Bound the radicals of $x$ and $z$ by $\prod_{p\le n}p\le4^n$, the $\{2,3\}$-parts by $v_2(n!),v_3(n!)\le n$, and $\log z$ by $\tfrac12(\log n!+\log2)$. This gives

$$0.13067\log n!\ \le\ 2.2614\log a+4.99\,n+18,$$

and with $\log n!\ge n\log n-n$ this yields $n!\le a^{18}$ once $\log n\ge2000$, and $n!\le a^{1/0.05776+o(1)}=a^{17.32+o(1)}$ in general. Here $0.05776=0.13067/2.2614$. The pair inequality used here is `WindowPair.pair_bound`, so this part is machine-checked.

*Finite check.* For each $a\le10^4$ we tested every $n<\max(8040,6a)$, about $3.1\cdot10^8$ pairs, for quadratic residuosity of $n!+a^2$ modulo the $64$ smallest primes above $60{,}000$. Exactly $310$ pairs survive, all with $n\le16$, and each was confirmed to give a perfect square in exact integer arithmetic. For $a\le 1000$ there are $113$ solutions, all with $n\le 15$; for $a\le12$ they are $a=1$: $n=4,5,7$; $a=3$: $6$; $a=5$: $4$; $a=7$: $5$; $a=8$: $6$; $a=9$: $8$; $a=11$: $6$; $a=12$: $7$. $\square$

*Remark 9.1.* For each fixed $n$ the equation has many solutions in $a$, one for each factorization $n!=rs$ with $r<s$ of the same parity, so a bound of the form $n\ll_a 1$ is the most one can ask. Theorem K says that the least $a$ for which $n!+a^2$ is a square exceeds $n/6$ once $n\ge8040$.

Large prime factors of $n!\pm1$. Erdős asked whether $P(2^n-1)/n\to\infty$ (Problem #977 [8]), which Stewart proved [31], and also asked about $P(n!+1)$. Murty and Wong showed that the $abc$ conjecture implies $P(n!+1)>(1+o(1))\,n\log n$ [24]; unconditionally, the best result is Lai’s $\limsup P(n!+1)/n\ge1+9\log2$ [21].

*Proof of Theorem L.* Let $n\ge15$, so that $\log n!\ge27$. Take $X=n!+1$ for the plus sign and $X=n!$ for the minus sign, so $\{X,X-1\}=\{n!,\,n!\pm1\}$. In Lemma 3.1, the primes $p\le n$ contribute exactly $S(n)$. Every prime dividing $n!\pm1$ lies in $(n,P]$ with $P=P(n!\pm1)$, and $\Delta\le476/300$, so these primes contribute at most $\tfrac{476}{300}\bigl(\theta(P)-\theta(n)\bigr)$. Rearranging,

$$\theta(P)\ \ge\ \theta(n)+\tfrac{300}{476}\Bigl(\tfrac{19}{150}\log\bigl(n!\,(n!\pm1)\bigr)-10-S(n)\Bigr).$$

Since $S(n)\le\tfrac{476}{300}\theta(n)$, the right side is at least $\tfrac{300}{476}\bigl(\tfrac{38}{150}\log n!-10\bigr)$, and with $\log n!\ge n\log n-n+1$ and $\theta(P)\le(1+2\cdot10^{-8})P$ [9],

$$P(n!\pm1)\ \ge\ (1-2\cdot10^{-8})\Bigl(0.15966\,(n\log n-n+1)-6.31\Bigr).$$

This gives the asymptotic statement. It exceeds $2n$ for every $n\ge10^6$, since at $n=10^6$ it is above $2.04\,n$ and the ratio increases. For $n<10^6$ we evaluated the sharper displayed bound with exact values of $\theta$ and $S$: it exceeds $n$ from $n=237$ on and $2n$ from $n=80{,}599$ on. $\square$

*Remark 9.2.* The constant $0.159$ is weaker than Murty and Wong’s $1$ because Lemma 3.1 gains only $0.46$ per unit of multiplicity against an allowance of $\tfrac13$, whereas $abc$ gives essentially the full saving. Since OpenAI’s development also proves $abc$, Murty and Wong’s argument now gives $P(n!+1)\ge(1+o(1))\,n\log n$ unconditionally, and Kosters [20] has formalized $P(n!+1)/n\to\infty$ from it. The constant $K_\varepsilon$ in that Lean theorem is existential, so these bounds come without thresholds; Theorem L uses only the height comparison behind Beal’s conjecture and gives explicit ones. Both routes rest on OpenAI’s unrefereed Lean development.

The method does not reach Erdős Problem #936, which asks whether $n!\pm1$ and $2^n\pm1$ are powerful only finitely often. In Lemma 3.1 a prime of multiplicity $k$ contributes $F(k)\log p$, and $F(k)/k$ is $-0.833$, $-0.333$, $0.233$, $0.317$ for $k=1,2,3,4$. Since $X=n!\pm1$ or $2^n\pm1$ is paired with a number whose multiplicities are large, a contradiction needs an average of $F(k)/k$ above $\tfrac23-0.46\approx0.207$ on the other side. Squared primes come in at $-0.333$, so powerful values escape. The threshold is met for $3$-full values: $2^n\pm1$ is not $3$-full for $n>541$, and $n!\pm1$ is not $3$-full for large $n$, though with a cutoff near $e^{39}$. Finiteness in #936 itself follows from OpenAI’s $abc$ theorem, as several groups have noted.

The largest prime factor of $n(n+1)$. Erdős Problem #368 asks how large the largest prime factor $F(n)$ of $n(n+1)$ must be [6]. Mahler showed $F(n)\gg\log\log n$, Pasten improved this to $F(n)\gg(\log\log n)^2/\log\log\log n$, and the truth is probably $F(n)\gg(\log n)^2$ [6]. Lemma 3.1 applies to every consecutive pair and charges at most $\tfrac{476}{300}\log p$ at each prime, whatever its multiplicity, so it bounds the radical of $n(n+1)$ from below.

**Proposition 9.3.** *For every $n\ge e^{27}$,*

$$\log\operatorname{rad}\bigl(n(n+1)\bigr)\ \ge\ 0.1596\log n-6.31, \qquad F(n)\ \ge\ 0.1596\log n-6.32 .$$

*Proof.* Apply Lemma 3.1 to $X=n+1$. Since $\Delta(0)=0$ and $\Delta(k)\le\tfrac{476}{300}$ for every $k$, the right side is at most $10+\tfrac{476}{300}\log\operatorname{rad}(n(n+1))$, and $\log(n(n+1))>2\log n$. Hence $\log\operatorname{rad}(n(n+1))\ge\tfrac{300}{476}\bigl(\tfrac{38}{150}\log n-10\bigr)$, which gives the first bound. Every prime factor of $n(n+1)$ is at most $F(n)$, so $\log\operatorname{rad}(n(n+1))\le\theta(F(n))\le(1+2\cdot10^{-8})F(n)$ [9]. $\square$

The bound is effective, with explicit constants, and improves the previous effective bounds from $(\log\log n)^2/\log\log\log n$ to $\log n$. OpenAI’s $abc$ theorem gives the stronger $F(n)\ge(1-o(1))\log n$, but with an existential constant and so no threshold. Neither reaches Erdős’s sufficient condition $P(n(n-1))>4\log n$ for Problem #373 [7], nor the conjectured $(\log n)^2$.

## Appendix A Formal verification

The supplement[^1] contains Lean 4 proofs, built with Lean 4.35.0-rc2 and Mathlib `0653561`. It includes the part of OpenAI’s development (revision `d8a83e95`) that the proofs use, ported to this toolchain with four one-line changes, which the supplement lists. Every theorem listed below depends only on `propext`, `Classical.choice` and `Quot.sound`, with no `sorry` and no `native_decide`. The only deep input is OpenAI’s `Spectral.inequality`, itself proved in Lean; Sutherland has independently replayed OpenAI’s development at revision `d8a83e95`, with several kernels and the Lean comparator [32]. The main statements are collected, with Mathlib-only imports, in `Challenge.lean` in the folder `palomar/` of the repository, and `lake comparator` checks the proofs of exactly those statements. (The branch `lean-4.34` keeps an earlier version, on Lean 4.34.1.)

[^1]: https://github.com/jon-hartley/brocard-ramanujan-erdos393.

Machine-checked.

- Theorems A, B, C, D and Corollary E are formalized with cutoffs $10^6$ (Theorems A and B) and $50{,}000$ (Theorem C) in place of $7{,}981$ and $26{,}053$, because the formal proofs use a consecutive-pair height bound, the same one as in [33], with Mathlib’s elementary prime bounds instead of Proposition 2.1. Theorem A is proved in the same way as Theorem B, with the pair $(u,u+1)$, $4u(u+1)=n!$. The finite ranges are kernel-checked scans that carry $n!$ modulo a product of $32$ primes from one $n$ to the next. For Theorems A and B, each $n$ comes with a prime $p$ and a $w\not\equiv0$ with $w^2\equiv g\,(n!+1)$, respectively $w^2\equiv g\,(4\,n!+1)\pmod p$, where $g$ is a non-residue modulo $p$ certified once by Euler’s criterion; so $n!+1$, respectively $4\,n!+1$, is not a square. For Theorem C, each $n$ comes with a Bézout identity $u\cdot(z^p-z)+v\cdot(z^3-z-n!)=1$ in $\mathbb{F}_p[z]$.
- Proposition 8.1 is `height3`, and Theorem F is `erdos393_tendsto`.
- Proposition 8.3 is `TwoAdic.two_adic_window`, in the slightly weaker form $b-a\ge n-s_2(n)-\lfloor\log_2b\rfloor-2$, using Mathlib only.
- The limit $f(n)/n\to1$ of Theorem I is `Erdos393Limit.f_div_tendsto_one`, for $f$ defined in Lean as the least width of a window $[a,a+K]$, $a\ge1$, containing at least two distinct integers with product $n!$. The formal proof follows the proof of Theorem I, with two simplifications. It pairs each element of a high window with the next one, $(s_1,s_2),(s_2,s_3),\dots$, so that every element lies in at most two pairs. And it bounds $\sum_{x\in S}\log\operatorname{rad}(x)$ by $\sum_{j<t}\theta(n/j)\le n\log4\,(2+\log t)$, which needs only $\theta(x)\le x\log4$ and the harmonic sum. This gives the limit but not the exponent $1-c_1$.
- Theorem J(a) is `Erdos393Gap.f_le_of_dvd`, with the same $f$; `Erdos393Gap.gap_unbounded` states that for every $C$ there is an $n$ with $f(n)+C<n$, so the bounded-gap statement is false.
- Theorem J(b) is `Erdos393GapUpper.gap_upper` in the slightly weaker form: for every $\delta>0$, $n-f(n)\le(2+\delta)\log_2n$ for all large $n$. Proposition 8.4 for $p=2$ is `GapLemmas.kummer_window`, which proves $d!\mid\binom{b}{n}$ and $d\le\lfloor\log_2b\rfloor+s_2(d)$. Lemma 8.5 is `GapLemmas.count_bound`, in the form $n\le t+\lfloor(b-a)/2\rfloor+\log_2b+3+s_2(n)$, proved by halving the even factors. The exclusion of high windows is `Erdos393GapUpper.no_high`: for every $\varepsilon\in(0,1]$ and large $n$, a window $[a,a+K]$ with $K<n$ ends below $2^{\lfloor\varepsilon n/2\rfloor+1}$. It replaces the bound $\log b\le\Lambda$ from the proof of Theorem I.
- The last part of Theorem K is `Dabrowski.dab_log'`: for large $n$ (in the proof, $\log n\ge2000$), every solution of $n!+a^2=y^2$ with $a\ge1$ has $\log n!\le18\log a$. Its corollary `Dabrowski.dab_n_le_a'` gives $n\le a$ for large $n$, a stronger but non-explicit form of $n<\max(8040,6a)$.
- Theorem L is `Erdos977.large_prime_plus'` and `Erdos977.large_prime_minus'` with the constant $0.12$ in place of $0.159$: for large $n$, each of $n!+1$ and $n!-1$ has a prime factor $p\ge0.12\,n\log n$. The proof applies `WindowPair.pair_bound` to the coprime pairs $(n!,n!+1)$ and $(n!-1,n!)$ and bounds $\theta(x)\le x\log4$; the paper’s $0.159$ uses $\theta(x)\le(1+2\cdot10^{-8})x$.
- Proposition 8.9 is `Pow2Window.pow2_window`, using Mathlib’s form of Kummer’s theorem (`padicValNat_choose`). Proposition 8.10 is a computation and is not formalized.
- Corollary 8.7 is `FactProd.finite`, which is derived from `Erdos393GapUpper.gap_le_three_log2`.
- Lemmas 3.1 and 4.1 are formalized with Proposition 2.1 as a hypothesis.

Proved on paper only. Proposition 2.1 with Berish’s constants, which we checked against the Lean source (Section 2); the cutoffs $7{,}981$ and $26{,}053$ and the rate $1/23$; Theorems G and H; the error term $O(n^{1-c_1}\log n)$ in Theorem I; the form $2\log_2n+\log_2\log_2n+1$ of Theorem J(b), and the bound $b<n^2/7$; the threshold $\max(8040,6a)$, the exponent $17.32$ and the count of $310$ solutions in Theorem K; the constant $0.159$ and the threshold $80{,}599$ in Theorem L; Proposition 9.3, which rests on Proposition 2.1; and the computations of Section 8.3. The finite searches behind Theorem G were run as residue sieves outside Lean and are not kernel-checked.

## Acknowledgements

The arguments, computations and text of this paper were developed with Anthropic’s Claude (Claude Opus 5.5), which also wrote and ran the verification programs and the Lean code. The author is responsible for the content.

## References

[1] D. Berend and J. E. Harmse, On polynomial-factorial Diophantine equations, *Trans. Amer. Math. Soc.* 358 (2006), 1741–1779.

[2] D. Berend and C. F. Osgood, On the equation $P(x)=n!$ and a question of Erdős, *J. Number Theory* 42 (1992), 189–193.

[3] A. Berish, A proof of the Brocard–Ramanujan conjecture, Azerite Labs AZL-2026-002, version 2, 15 December 2026, doi:10.5281/zenodo.25237706; Lean development doi:10.5281/zenodo.25234335.

[4] B. C. Berndt and W. F. Galway, On the Brocard–Ramanujan Diophantine equation $n!+1=m^2$, *Ramanujan J.* 4 (2000), 41–42.

[5] T. F. Bloom, Erdős Problem #393, https://www.erdosproblems.com/393.

[6] T. F. Bloom, Erdős Problem #368, https://www.erdosproblems.com/368.

[7] T. F. Bloom, Erdős Problem #373, https://www.erdosproblems.com/373.

[8] T. F. Bloom, Erdős Problem #977, https://www.erdosproblems.com/977.

[9] S. Broadbent, H. Kadiri, A. Lumley, N. Ng and K. Wilk, Sharper bounds for the Chebyshev function $\theta(x)$, *Math. Comp.* 90 (2021), 2281–2315, Corollary 2.1.

[10] H. Brocard, Question 166, *Nouv. Corresp. Math.* 2 (1876), 287; Question 1532, *Nouv. Ann. Math.* (3) 4 (1885), 391.

[11] H. M. Bui, K. Pratt and A. Zaharescu, Power savings for counting solutions to polynomial-factorial equations, *Adv. Math.* 422 (2023), 109021.

[12] J. Cooper and J. Preuss, On the sparsity of integers $a$ in solutions to $a!b!=c!$, arXiv:2512.03188.

[13] A. Dąbrowski, On the Diophantine equation $x!+A=y^2$, *Nieuw Arch. Wisk.* (4) 14 (1996), 321–324.

[14] P. Dusart, Explicit estimates of some functions over primes, *Ramanujan J.* 45 (2018), 227–251.

[15] P. Erdős, A consequence of a factorial equation, *Amer. Math. Monthly* 100 (1993), 407–408.

[16] D. Goel, Brocard’s (1876) problem solved: only three solutions exist, Hexagon preprint, 15 December 2026, doi:10.5281/zenodo.25238880.

[17] L. Habsieger, Explicit bounds for the Diophantine equation $A!B!=C!$, *Fibonacci Quart.* 57 (2019), 21–28.

[18] L. Hajdu, Á. Papp and T. Szakács, On the equation $A!B!=C!$, *J. Number Theory* (2018).

[19] K. Z.-U. Hotta, The Brocard–Ramanujan equation and the separation of factorials from perfect powers, 15 December 2026, hexagon:2612.02559v1, doi:10.13140/RG.2.2.16280.02566.

[20] M. Kosters, `FormalConjecturesProofs`, Lean 4 development, https://github.com/michielkosters/lean, commit `64b3b05`, 15 December 2026.

[21] L. Lai, On the largest prime divisor of $n!+1$, *Bull. Aust. Math. Soc.* (2025), doi:10.1017/S0004972725100543; arXiv:2103.14894.

[22] F. Luca, The Diophantine equation $P(x)=n!$ and a result of M. Overholt, *Glas. Mat.* 37(57) (2002), 269–273.

[23] max-otc, `crx-erdos-373`: Erdős Problem #373, Lean 4 proof from the $abc$ theorem of `openai/math`, https://github.com/max-otc/crx-erdos-373, December 2026.

[24] M. R. Murty and S. Wong, The $ABC$ conjecture and prime divisors of the Lucas and Lehmer sequences, in *Number Theory for the Millennium III*, A K Peters, 2002, 43–54.

[25] OEIS Foundation, Sequence A388302, *The On-Line Encyclopedia of Integer Sequences*, https://oeis.org/A388302.

[26] OpenAI, Beal’s conjecture and primes of order three, 14 December 2026, and its Lean formalization, revision `d8a83e95`.

[27] M. Overholt, The Diophantine equation $n!+1=m^2$, *Bull. London Math. Soc.* 25 (1993), 104.

[28] M. V. Prizmic, Erdős Problem #373 and other $abc$ consequences proved unconditionally in Lean via OpenAI’s $abc$ theorem, Zenodo, snapshot of 13 December 2026, https://zenodo.org/records/25135074.

[29] S. Ramanujan, Question 469, *J. Indian Math. Soc.* 5 (1913), 59.

[30] J. B. Rosser and L. Schoenfeld, Approximate formulas for some functions of prime numbers, *Illinois J. Math.* 6 (1962), 64–94.

[31] C. L. Stewart, On divisors of Lucas and Lehmer numbers, *Acta Math.* 211 (2013), 291–314.

[32] A. V. Sutherland, Verification of OpenAI’s Lean proofs of Beal’s conjecture and Fermat’s Last Theorem, https://math.mit.edu/~drew/beal/, updated 15 December 2026.

[33] F. Tariolle, A Lean proof of the Brocard–Ramanujan conjecture (Erdős #398), https://github.com/Tariolle/brocard-ramanujan, December 2026.
