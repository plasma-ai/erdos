---
name: theory/number_theory/L297_binomial_prime_factor_root_log_range/_proof
title: Proof that binom(n, k) has a prime factor in [n - k + 1, n] when 1 + (22/25) sqrt(n) log n <= k <= n/2
desc: |
  Carneiro, Milinovich and Soundararajan's prime in
  [x, x + (22/25) sqrt(x) log x], with the Riemann hypothesis a theorem, taken
  at x = n - k + 1 lies in the numerator block of binom(n, k), exceeds k, and
  so divides binom(n, k).
tags: []
sources:
- theory/number_theory/L297_binomial_prime_factor_root_log_range/_index
created: 2026-11-25T12:15:40Z
updated: 2026-11-25T13:16:28Z
---

***

This proves the statement of
[[theory/number_theory/L297_binomial_prime_factor_root_log_range/_index|L297]].

Throughout, $n$ and $k$ are integers, $p$ denotes a prime, logarithms are
natural, and $P(m)$ is the largest prime factor of an integer $m\ge2$. The
condition of the statement,

$$
1+\tfrac{22}{25}\sqrt n\,\log n\ \le\ k\ \le\ \frac n2 ,
\tag{R}
$$

involves $\log n$, so it is read for $n\ge1$. For real $t\ge1$ put
$\varphi(t)=\sqrt t\,\log t$. Then $\varphi(t)\ge0$, and

$$
\varphi'(t)=\frac{\log t+2}{2\sqrt t}>0,\qquad
\varphi''(t)=-\frac{\log t}{4t^{3/2}}\le0\qquad(t\ge1),
\tag{0.1}
$$

so $\varphi$ is increasing and concave on $[1,\infty)$. (The second
derivative is the quotient rule applied to $(\log t+2)/(2\sqrt t)$:
$\bigl(\frac{2\sqrt t}{t}-\frac{\log t+2}{\sqrt t}\bigr)/(4t)
=-\log t/(4t^{3/2})$.)

## 1. The input and its hypothesis

**The theorem.** Theorem 5 of E. Carneiro, M. B. Milinovich and
K. Soundararajan, *Fourier optimization and prime gaps*, Comment. Math. Helv.
94 (2019), no. 3, 533--568, stated in §1.2 of arXiv:1708.04122v2
([[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|its result page]]),
reads: "Assume the Riemann hypothesis. Then, for $x\geq 4$, there is always a
prime number in the interval $[x,\,x+\frac{22}{25}\sqrt{x}\log x]$." Here $x$
is real and the logarithm is natural. It is used below only at integers
$x\ge28$. In the notation above it gives, for every real $x\ge4$, a prime $p$
with

$$
x\le p\le x+\tfrac{22}{25}\varphi(x).
\tag{1.1}
$$

The paper is a refereed journal article, and its authors proved the theorem
as follows. For $4\le x\le4\cdot10^{18}$ they say that it follows from the
computation of Oliveira e Silva, Herzog and Pardi, their (1.15), that
consecutive primes $q<q'$ with $11\le q\le4\cdot10^{18}$ have
$q'-q<(\log q)^2$; for larger $x$ they prove it in their §6, through the
explicit formula, which relates the primes to the zeros of $\zeta$, and
Montgomery and Vaughan's explicit Brun--Titchmarsh inequality. The result
page records the statement as read clause by clause at arXiv v2; the proof
and the computation were not checked here, and the journal version was not
compared.

**The hypothesis and its discharge.** The theorem's one hypothesis is the
Riemann hypothesis, in the paper's words "Assume the Riemann hypothesis"; its
§6.1 uses it, "assuming the Riemann hypothesis", for the zeros
$\frac12+i\gamma$ of $\zeta$ with $\gamma$ real. The Riemann hypothesis says
that every zero of
$\zeta$ other than the trivial zeros $-2,-4,-6,\ldots$ has real part $1/2$.
This is the Lean theorem `riemannHypothesis`
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), whose type is Mathlib's
`RiemannHypothesis`: every complex $s$ with $\zeta(s)=0$ that is not one of
$-2,-4,-6,\ldots$ and is not $1$ has $\operatorname{Re}s=1/2$. The exclusion
of $s=1$ only removes the pole, where Mathlib gives $\zeta$ a finite value.
The library accepts this theorem on the public verification records named on
its source card, and no other declaration of that development is used. Hence
(1.1) holds without hypothesis for every real $x\ge4$, and it is used in that
form below.

## 2. A nonempty range needs n at least 53

*If an integer $k$ satisfies (R), then $n\ge53$.*

Put $\psi(t)=1+\frac{22}{25}\varphi(t)-\frac t2$ for real $t\ge1$. By (0.1),
$\psi$ is concave on $[1,\infty)$, so on $[1,52]$ it is at least the smaller
of $\psi(1)$ and $\psi(52)$, since each point of $[1,52]$ is a convex
combination of the two ends. First, $\psi(1)=1-\frac12=\frac12>0$. Next,
$\sqrt{52}>7.21$, since $7.21^2=51.9841$, and

$$
\log52=2\log10-\log2+\log1.04>2(2.302)-0.6932+0.0392=3.95,
$$

using $\log10>2.302$, $\log2<0.6932$ and $\log(1+t)\ge t-t^2/2$ for $t\ge0$
(the two sides agree at $0$, and the derivatives satisfy
$\frac1{1+t}\ge1-t$), which at $t=0.04$ gives $\log1.04\ge0.0392$. So

$$
\tfrac{22}{25}\varphi(52)>0.88\cdot7.21\cdot3.95=0.88\cdot28.4795
=25.06196>25,
$$

and $\psi(52)=\frac{22}{25}\varphi(52)-25>0$. Hence $\psi(n)>0$, that is
$1+\frac{22}{25}\sqrt n\log n>\frac n2$, for every integer $1\le n\le52$, and
no $k$ satisfies (R) for such $n$. Since $n\ge1$, (R) forces $n\ge53$.

## 3. A prime in the numerator block

Let $n,k$ satisfy (R), and put $x=n-k+1$, an integer. Since $k\le n/2$ and
$n\ge53$ (Section 2),

$$
x\ \ge\ \frac n2+1\ \ge\ 27.5,\qquad\text{so }x\ge28 .
$$

Since $\varphi(n)\ge0$, (R) gives $k\ge1$, so $x\le n$. As $\varphi$
increases on $[1,\infty)$ by (0.1) and $28\le x\le n$, (R) gives

$$
\tfrac{22}{25}\varphi(x)\ \le\ \tfrac{22}{25}\varphi(n)\ \le\ k-1 .
$$

So (1.1) at this $x\ge4$ gives a prime $p$ with

$$
n-k+1=x\ \le\ p\ \le\ x+\tfrac{22}{25}\varphi(x)\ \le\ (n-k+1)+(k-1)=n .
$$

## 4. The prime divides the binomial coefficient

The prime $p$ of Section 3 exceeds $k$:
$p\ge n-k+1\ge\frac n2+1>\frac n2\ge k$.

Since $0\le k\le n$,

$$
n(n-1)\cdots(n-k+1)=\frac{n!}{(n-k)!}=k!\binom nk ,
$$

a product of the $k\ge1$ integers $n-k+1,\ldots,n$. The prime $p$ is one of
these integers, by Section 3, so $p$ divides $k!\binom nk$. If $p$ divided
$k!=1\cdot2\cdots k$, then, being prime, it would divide one of the factors
$1,\ldots,k$, each of which is positive and less than $p$; this is
impossible. So $p\nmid k!$, and since $p$ is prime and divides the product
$k!\binom nk$, it divides $\binom nk$. Thus $\binom nk$ has the prime factor
$p$ with $n-k+1\le p\le n$, the first assertion of the statement.

## 5. The inequality of Problem 683

By Section 4, $\binom nk\ge p\ge2$ and

$$
P\Bigl(\binom nk\Bigr)\ \ge\ p\ \ge\ n-k+1 .
$$

For every real $c>0$, $\min(n-k+1,k^{1+c})\le n-k+1$, so
$P(\binom nk)\ge\min(n-k+1,k^{1+c})$. This is the second assertion. The pair
satisfies $1\le k\le n/2\le n-1$, since $n\ge53$, so it is an instance of the
question of
[[problems/factorials_binomials/E0683/_index|Problem 683]] as its page reads
it, for $1\le k\le n-1$, and it lies in the range $k\le n/2$ that holds the
open content. No step assumes $n$ large: the only arithmetic is that of
Section 2. $\square$

## 6. Consequences

These facts support sentences on the card and on the claim page; the
statement does not use them.

**The first instance.** *No pair with $n\le53$ satisfies (R), and
$(n,k)=(54,27)$ does.* For $n\le52$ this is Section 2. For $n=53$, (R) would
need an integer $k\le26$, but $\sqrt{53}>7.28$, since $7.28^2=52.9984$, and
$\log53>\log52>3.95$, so
$1+\frac{22}{25}\varphi(53)>1+0.88\cdot7.28\cdot3.95=1+0.88\cdot28.756
=26.30528>26$. For $(54,27)$, $27\le54/2$, and $\sqrt{54}<7.35$, since
$7.35^2=54.0225$, and $\log54<4$, since $e>2.718$ gives
$e^2>7.387$ and $e^4>7.387^2>54.5$; so
$1+\frac{22}{25}\varphi(54)<1+0.88\cdot7.35\cdot4=1+25.872<27$.

**The sentence on the claim page.** *For every integer $k\ge9$, every integer
$n$ with $2k\le n\le k^2/(4(\log k)^2)$ satisfies (R).* The second
inequality of (R) is $n\ge2k$. For the first, $\log k\ge\log9>2$, since
$e^2<7.39<9$; so $2\log k>1$ and $\log(2\log k)>0$. Then

$$
\sqrt n\le\frac k{2\log k},\qquad
\log n\le2\log k-2\log(2\log k)<2\log k .
$$

Since $n\ge18$, $\log n>0$, and

$$
\sqrt n\log n\ \le\ \frac k{2\log k}\,\log n\ <\ \frac k{2\log k}\cdot2\log k
\ =\ k .
$$

So $1+\frac{22}{25}\sqrt n\log n<1+\frac{22}{25}k\le k$, the last because
$\frac3{25}k\ge\frac{27}{25}>1$ for $k\ge9$. The set of such $n$ is nonempty
exactly when $2k\le k^2/(4(\log k)^2)$, that is when $8(\log k)^2\le k$,
which holds for every large $k$ since $(\log k)^2/k\to0$; for the other
$k\ge9$ the sentence holds vacuously.

**The reach in $n$.** *Every pair satisfying (R) has
$n<\frac{625}{484}\,k^2/(\log k)^2$.* By (R) and Section 2, $k\ge2$ (since
$\varphi(n)>0$ for $n\ge53$) and $n\ge2k>k$, so $\log n>\log k>0$, and
$\frac{22}{25}\sqrt n\log k<\frac{22}{25}\sqrt n\log n\le k-1<k$. Hence
$\sqrt n<\frac{25}{22}\,k/\log k$, which squares to the bound. Since
$\varphi$ increases, for each $k$ the $n$ satisfying (R) are consecutive
integers, starting at $2k$ when there are any. For $k\ge9$ with
$8(\log k)^2\le k$ there are, by the sentence above, and the largest of
them, $N_k$, satisfies
$k^2/(4(\log k)^2)-1<N_k<\frac{625}{484}\,k^2/(\log k)^2$. So the covered
instances reach $n$ of order $k^2/(\log k)^2$.

**Beyond the accepted partial claims.** The accepted claims of Erdős (1955)
and of Jutila, Ramachandra and Shorey on the Problem 683 page settle the
instances with $k\le n/2$ and $n-k$ at most a constant multiple of
$k\log k$, and of $k\log k\log\log k/\log\log\log k$, respectively. Let
$C>0$. Once $\log\log\log k\ge1$, so that $\log k>1$, each of the two
quantities is at most $k(\log k)^2$, since $\log\log k\le\log k$, so $C$
times either is at most $Ck(\log k)^2$. Once also $k\ge4(C+2)(\log k)^4$,
which holds for every large $k$ since $(\log k)^4/k\to0$,

$$
\frac{k^2}{4(\log k)^2}\ \ge\ (C+2)\,k(\log k)^2\ \ge\ Ck(\log k)^2+k+1 ,
$$

the last because $2k(\log k)^2\ge2k\ge k+1$. Then
$n=\lfloor k^2/(4(\log k)^2)\rfloor$ is at least $2k$, since
$(C+2)k(\log k)^2\ge2k$ and $2k$ is an integer, so it lies in the range of
the sentence above, and
$n-k>\frac{k^2}{4(\log k)^2}-1-k\ge Ck(\log k)^2$. So for every large $k$
that range holds a value of $n$ with $n-k$ larger than $C$ times either
quantity.
