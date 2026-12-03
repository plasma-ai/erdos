---
name: theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_proof
title: Proof of the polylogarithmic bound for the collective gcd threshold
desc: |
  A prime q dividing gcd(2^n - 1, ..., M^n - 1) with M = floor(A (log n)^2)
  exceeds M and puts 1, ..., M in the subgroup {x : x^n = 1} of F_q^*; were
  that subgroup proper, Lamzouri, Li and Soundararajan's Theorem 1.1(2) would
  give log q > sqrt(M), and products of distinct primes up to M would give it
  more than n elements once A > 4 and n is large.
tags: []
sources:
- theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index
created: 2026-11-25T17:44:55Z
updated: 2026-11-25T17:44:55Z
---

***

This proves the statement of
[[theory/integer_sequences/L293_collective_gcd_threshold_polylog_bound/_index|L293]].

Throughout, $n\ge2$ is an integer, $p$, $q$ and $\ell$ denote primes,
logarithms are natural, and $\pi(x)$ is the number of primes $p\le x$. For an
integer $M'\ge2$ put

$$
D(M')=\gcd(2^n-1,3^n-1,\ldots,M'^n-1),
$$

the gcd of the whole list. It is a positive integer, since every member of
the list is at least $2^n-1\ge3$. Then

$$
h(n)=\min\{M'\ge2:D(M')=1\},\qquad P(n)=\max\{p:p-1\mid n\}.
$$

The second set contains $2$, and each of its members satisfies
$p\le n+1$, so $P(n)$ is defined and $2\le P(n)\le n+1$. Section 3 shows
that the first set is not empty, so $h(n)$ is defined. If
$2\le M'\le M''$, the list of $D(M'')$ contains that of $D(M')$, so

$$
D(M'')\ \text{divides}\ D(M').
\tag{0.1}
$$

For a fixed real $A>4$ and each $n\ge2$ put

$$
M=\lfloor A(\log n)^2\rfloor,\qquad
r=\Bigl\lfloor\frac{\sqrt M}{\log M}\Bigr\rfloor ,
$$

the second whenever $M\ge2$. Section 5 defines $n_0(A)$ by four conditions
on $M$ and $r$. Sections 1 to 3 hold for every $n\ge2$; Sections 4 to 6 prove
the bound for every $n\ge n_0(A)$, and Section 7 proves the consequence.

## 1. The lower bound

Let $p=P(n)$ and let $M'$ be an integer with $2\le M'<p$. Each integer $k$
with $2\le k\le M'$ satisfies $1<k<p$, so $p\nmid k$, and Fermat's little
theorem gives $k^{p-1}\equiv1\pmod p$. Since $p-1\mid n$,

$$
k^n=\bigl(k^{p-1}\bigr)^{n/(p-1)}\equiv1\pmod p .
$$

So $p$ divides every member of the list of $D(M')$, and $D(M')\ge p>1$.
Hence every $M'\ge2$ with $D(M')=1$ satisfies $M'\ge P(n)$, and

$$
h(n)\ge P(n)\qquad\text{for every }n\ge2 .
\tag{1.1}
$$

When $P(n)=2$ there is no such $M'$, and (1.1) holds since $h(n)\ge2$ by
definition.

## 2. Prime divisors of D(M') exceed M'

*Let $M'\ge2$. Every prime $q$ dividing $D(M')$ satisfies $q>M'$.*

Suppose $q\le M'$. Since $q\ge2$, the number $q^n-1$ is a member of the
list of $D(M')$, so $q\mid q^n-1$. As $q\mid q^n$, this gives $q\mid1$, which
is impossible. So

$$
q\mid D(M')\ \Longrightarrow\ q>M' .
\tag{2.1}
$$

## 3. The subgroup

Let $M'\ge2$ and let $q$ be a prime dividing $D(M')$. In the field
$\mathbf F_q$ put

$$
H=\{x\in\mathbf F_q^\times:x^n=1\}.
$$

It is the kernel of the homomorphism $x\mapsto x^n$ of $\mathbf F_q^\times$
to itself, so it is a subgroup. The group $\mathbf F_q^\times$ is cyclic of
order $q-1$, and in a cyclic group of order $m$ the equation $x^n=1$ has
exactly $\gcd(n,m)$ solutions. So

$$
|H|=\gcd(n,q-1)\le n .
\tag{3.1}
$$

By (2.1), $q>M'$, so the residues of $1,2,\ldots,M'$ are distinct and
nonzero in $\mathbf F_q$. The residue of $1$ lies in $H$, and for
$2\le k\le M'$ the divisibility $q\mid k^n-1$ says that $k^n=1$ in
$\mathbf F_q$. So

$$
H\ \text{contains the residues of}\ 1,2,\ldots,M',
\tag{3.2}
$$

and, being closed under multiplication, $H$ contains the residue of every
product of integers in $[1,M']$, in particular of every product of primes
$p\le M'$:

$$
p_1,\ldots,p_j\le M'\ \text{prime}\ \Longrightarrow\ p_1\cdots p_j
\bmod q\in H .
\tag{3.3}
$$

*In particular $D(n+1)=1$.* If a prime $q$ divided $D(n+1)$, then by (3.2)
with $M'=n+1$ the subgroup $H$ would contain the $n+1$ distinct residues of
$1,\ldots,n+1$, against $|H|\le n$ from (3.1). So the positive integer
$D(n+1)$ has no prime factor and equals $1$. Hence the set that defines
$h(n)$ is not empty, $h(n)$ is defined, and $h(n)\le n+1$, for every
$n\ge2$.

## 4. The input: a prime outside H when H is proper

**The theorem.** Theorem 1.1 of Y. Lamzouri, X. Li and K. Soundararajan,
*Conditional bounds for the least quadratic non-residue and related
problems*, Math. Comp. 84 (2015), no. 295, 2391--2412, stated in §1.1 of
arXiv:1309.3595v1 and v3
([[../library/primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1|its result page]]),
opens "Assume GRH. Let $q\geq3000$ be an integer, and let $H$ be a proper
subgroup of $G=({\mathbb Z}/q{\mathbb Z})^{*}$." Its part (2) reads:
"Suppose $q$ is not divisible by any prime below $(\log q)^{2}$. Then there
is a prime $\ell\leq(\log q)^{2}$ with $\ell$ not lying in the subgroup
$H$." The logarithm is natural, and "$\ell$ lying in $H$" means that the
residue of $\ell$ modulo $q$ lies in $H$. The paper is a refereed journal
article. The result page records the theorem as read clause by clause at
the HTML of arXiv v1 and v3, which agree, and the proof of part (2), in
§3.2, as read for which $L$-functions it uses, not line by line; the journal
version was not compared. The corrigendum that the source card names was not
read. The acknowledgments of v3 say that an error in Lemma 6.1 of the
earlier version affects Theorems 1.2 and 1.3, which v3 corrects, and v3
states Theorem 1.1 as v1 does.

**Its three hypotheses here.** Let $M'\ge3000$, let $q$ be a prime dividing
$D(M')$, let $H$ be as in Section 3, and suppose that
$H\ne\mathbf F_q^\times$. Since $q$ is prime,
$G=(\mathbb Z/q\mathbb Z)^*=\mathbf F_q^\times$. Then:

- $q$ is an integer with $q\ge3000$, since $q>M'\ge3000$ by (2.1);
- $H$ is a proper subgroup of $G$, by Section 3 and the supposition;
- $q$ is not divisible by any prime below $(\log q)^2$: the only prime
  dividing $q$ is $q$ itself, and $q>(\log q)^2$. Indeed $e^t>t^2$ for every
  real $t>0$: the function $e^t/t^2$ has derivative $e^t(t-2)/t^3$, so on
  $(0,\infty)$ its least value is $e^2/4>1$, at $t=2$, as $e>2$. Take
  $t=\log q>0$.

So the theorem gives a prime $\ell\le(\log q)^2$ whose residue modulo $q$ is
not in $H$. Since $\ell\le(\log q)^2<q$, $\ell\ne q$, so this residue is a
nonzero element of $\mathbf F_q$. If $\ell\le M'$, then (3.2) puts it in $H$;
so $\ell>M'$, hence $(\log q)^2\ge\ell>M'$, and since $\log q>0$,

$$
M'\ge3000,\ q\mid D(M'),\ H\ne\mathbf F_q^\times
\ \Longrightarrow\ \log q>\sqrt{M'} ,\ \text{that is},\ q>e^{\sqrt{M'}} .
\tag{4.1}
$$

**The hypotheses and their discharge.** The paper's GRH is the form of its
§2: for a primitive Dirichlet character $\chi$ modulo $q$, with
$\mathfrak a=0$ or $1$ as $\chi$ is even or odd and
$\xi(s,\chi)=(q/\pi)^{s/2}\Gamma((s+\mathfrak a)/2)L(s,\chi)$, "The zeros of
$\xi(s,\chi)$ are precisely the non-trivial zeros of $L(s,\chi)$", and every
such zero is taken to be $\frac12+i\gamma_\chi$ with $\gamma_\chi$ real,
"(throughout the paper we assume the truth of the GRH)". The proof of part
(2) in §3.2 uses Lemmas 2.1 and 2.4, stated under "Assume RH", for $\zeta$,
and Lemmas 2.2 and 2.3, stated under "Assume GRH. Let $q\geq3$ and let
$\chi\pmod q$ be a primitive Dirichlet character", for the primitive
character that induces a nonprincipal character modulo $q$ trivial on $H$.
For a prime $q$ every nonprincipal character modulo $q$ is primitive, so
that character is itself primitive of modulus $q$; the discharge below covers
every primitive character of modulus at least $3$.

- *The generalized Riemann hypothesis.* The Lean theorem
  `LFunction_eq_zero_re`
  ([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
  Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]])
  states that for every integer $N\ge1$, every Dirichlet character $\chi$
  modulo $N$ with complex values and every complex $s$ with
  $0<\operatorname{Re}s<1$ and $L(s,\chi)=0$, $\operatorname{Re}s=1/2$; here
  $L(s,\chi)$ is Mathlib's `DirichletCharacter.LFunction`, the continuation
  of $\sum_{n\ge1}\chi(n)n^{-s}$. Let $\chi$ be primitive modulo $q\ge3$. In
  $\operatorname{Re}s>0$ the factor $(q/\pi)^{s/2}\Gamma((s+\mathfrak a)/2)$
  has neither zeros nor poles, so there the zeros of $\xi(s,\chi)$ are those
  of $L(s,\chi)$. Classically $L(s,\chi)\ne0$ for $\operatorname{Re}s\ge1$,
  and the functional equation $\xi(s,\chi)=\epsilon_\chi\xi(1-s,\bar\chi)$,
  with $|\epsilon_\chi|=1$ and $\bar\chi$ primitive, which the paper's §2
  recalls, carries this to $\operatorname{Re}s\le0$. So every zero of
  $\xi(s,\chi)$ is a zero of $L(s,\chi)$ with $0<\operatorname{Re}s<1$, and
  it has real part $1/2$ by `LFunction_eq_zero_re`. That is the paper's GRH.
- *The Riemann hypothesis.* The Lean theorem `riemannHypothesis`
  ([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
  Lean proof of the Riemann hypothesis]]) has Mathlib's type
  `RiemannHypothesis`: every complex $s$ with $\zeta(s)=0$ that is not one of
  $-2,-4,-6,\ldots$ and is not $1$ has $\operatorname{Re}s=1/2$. The
  non-trivial zeros of $\zeta$ are its zeros other than $-2,-4,-6,\ldots$,
  so this is the Riemann hypothesis of Lemmas 2.1 and 2.4; the exclusion of
  $s=1$ only removes the pole, where Mathlib gives $\zeta$ a finite value.

The library accepts these two theorems on the public verification records
named on their source card, and no other declaration of that development is
used. Hence (4.1) holds without hypothesis.

## 5. The count, and the definition of n_0(A)

**The four conditions.** Fix $A>4$. For $n\ge2$, with $M$ and $r$ as in the
conventions, consider

- (C1) $M\ge3000$;
- (C2) $\pi(M)\ge M/(2\log M)$;
- (C3) $1\le r\le\pi(M)$;
- (C4) $r\log(\sqrt M/2)>\log n$.

Let $n_0(A)$ be the least integer $N\ge2$ such that every integer $n\ge N$
satisfies (C1) to (C4). The following four paragraphs show that each
condition holds for every $n$ beyond some point, so that $n_0(A)$ exists.
It is not computed.

*(C1).* Since $3000$ is an integer, $\lfloor A(\log n)^2\rfloor\ge3000$
exactly when $A(\log n)^2\ge3000$, so (C1) holds exactly for
$n\ge\exp(\sqrt{3000/A})$.

*(C2).* By the prime number theorem, $\pi(x)\log x/x\to1$ as $x\to\infty$,
so there is a real $X_0\ge2$ such that $\pi(x)\ge x/(2\log x)$ for every
real $x\ge X_0$. Since $M>A(\log n)^2-1$, (C2) holds for every
$n\ge\exp(\sqrt{(X_0+1)/A})$.

*(C3).* It follows from (C1) and (C2). First, $\sqrt t>\log t$ for every
real $t>0$: the function $\sqrt t-\log t$ has derivative
$1/(2\sqrt t)-1/t$, which vanishes only at $t=4$, so its least value on
$(0,\infty)$ is $2-\log4>0$, as $4<e^2$. So $\sqrt M/\log M>1$ and $r\ge1$.
Second, $r\le\sqrt M/\log M\le M/(2\log M)\le\pi(M)$: the middle inequality
because $\sqrt M\ge2$, the last by (C2).

*(C4).* Suppose (C1). Then $\log(\sqrt M/2)=\frac12\log M-\log2>0$ and
$r>\sqrt M/\log M-1$, so

$$
r\log\frac{\sqrt M}2
>\Bigl(\frac{\sqrt M}{\log M}-1\Bigr)\Bigl(\frac12\log M-\log2\Bigr)
=\frac{\sqrt M}2-\frac{(\log2)\sqrt M}{\log M}-\frac{\log M}2+\log2
>\frac{\sqrt M}2\,g(M),
\tag{5.1}
$$

where, for real $t>1$,

$$
g(t)=1-\frac{2\log2}{\log t}-\frac{\log t}{\sqrt t}.
$$

For $t\ge3000$, $g(t)>1-0.175-0.15>0$. Indeed $\log t\ge\log3000>8$, since
$e^8<2.72^8<2996.1$, and $2\log2<1.4$, since $2^{10}=1024<2.7^7<e^7$, so
$2\log2/\log t<1.4/8=0.175$. Writing $u=\sqrt t$, $\log t/\sqrt t=2\log u/u$,
which decreases in $u$ for $u>e$ (its derivative is $2(1-\log u)/u^2$);
since $u\ge\sqrt{3000}>54$ and $\log54<4$, because $e^4>2.718^4>54.5$, it
is less than $2\log54/54<8/54<0.15$. Also $A(\log n)^2\ge M\ge3000$, so
$A-(\log n)^{-2}>0$, and

$$
M>A(\log n)^2-1=(\log n)^2\bigl(A-(\log n)^{-2}\bigr),
\qquad
\sqrt M>\log n\,\sqrt{A-(\log n)^{-2}} .
$$

With $g(M)>0$ and (5.1) this gives, under (C1),

$$
r\log\frac{\sqrt M}2>\Phi(n)\log n,
\qquad
\Phi(n)=\frac12\,g(M)\sqrt{A-(\log n)^{-2}} .
\tag{5.2}
$$

As $n\to\infty$, $M\to\infty$, so $1/\log M\to0$ and $\log M/\sqrt M\to0$,
and $g(M)\to1$; also $(\log n)^{-2}\to0$. So $\Phi(n)\to\sqrt A/2$, and
$\sqrt A/2>1$ because $A>4$. Hence there is $N_4\ge\exp(\sqrt{3000/A})$
such that $\Phi(n)\ge1$ for every $n\ge N_4$, and for those $n$, (C1) holds
and (5.2) gives $r\log(\sqrt M/2)>\log n$, which is (C4).

**The count.** *Let $n\ge n_0(A)$ and let $q$ be a prime dividing $D(M)$.
Then $q-1\mid n$, so $q\le P(n)$.*

By (C1), $M\ge3000$, so Sections 2 and 3 apply with $M'=M$: $q>M$, and the
subgroup $H$ of Section 3 satisfies (3.1) to (3.3) with $M'=M$. Suppose that
$H\ne\mathbf F_q^\times$. Then (4.1) with $M'=M$ gives $q>e^{\sqrt M}$.

Let $S$ be the set of integers that are products of $r$ distinct primes
$p\le M$. By (C3), $1\le r\le\pi(M)$, and by unique factorization distinct
sets of $r$ primes have distinct products, so

$$
|S|=\binom{\pi(M)}r .
$$

Every $s\in S$ satisfies, since $r\le\sqrt M/\log M$,

$$
2\le s\le M^r=e^{r\log M}\le e^{\sqrt M}<q .
$$

So distinct elements of $S$ are distinct integers in $[2,q-1]$, their
residues modulo $q$ are distinct and nonzero, and by (3.3) they lie in $H$.
Hence $|H|\ge|S|$. For integers $1\le r\le N$,

$$
\binom Nr=\prod_{i=0}^{r-1}\frac{N-i}{r-i}\ge\Bigl(\frac Nr\Bigr)^r ,
$$

since $r(N-i)-N(r-i)=i(N-r)\ge0$ for $0\le i<r$. With $N=\pi(M)$, (C2) and
$r\le\sqrt M/\log M$ give

$$
\frac{\pi(M)}r\ge\frac{M/(2\log M)}{\sqrt M/\log M}=\frac{\sqrt M}2 ,
\qquad
|S|\ge\Bigl(\frac{\sqrt M}2\Bigr)^r .
$$

By (C4), $\log|S|\ge r\log(\sqrt M/2)>\log n$, so $|S|>n$. Then
$|H|\ge|S|>n$, against (3.1). So $H=\mathbf F_q^\times$, that is,
$\gcd(n,q-1)=q-1$, and $q-1\mid n$. As $q$ is a prime with $q-1\mid n$,
$q\le P(n)$ by the definition of $P(n)$:

$$
n\ge n_0(A),\ q\mid D(M)\ \Longrightarrow\ q\le P(n).
\tag{5.3}
$$

## 6. The bound

Let $n\ge n_0(A)$ and $M^*=\max\{P(n),M\}$, so $M^*\ge M\ge3000$. Suppose
that a prime $q$ divides $D(M^*)$. By (0.1), $D(M^*)$ divides $D(M)$, so
$q\mid D(M)$, and (5.3) gives $q\le P(n)\le M^*$. But (2.1) with $M'=M^*$
gives $q>M^*$. So the positive integer $D(M^*)$ has no prime factor, and
$D(M^*)=1$. As $M^*\ge2$, $h(n)\le M^*$. With (1.1),

$$
P(n)\le h(n)\le\max\{P(n),\lfloor A(\log n)^2\rfloor\}
\qquad\text{for every }n\ge n_0(A).
\tag{6.1}
$$

## 7. The third question

Fix $\epsilon>0$ and apply (6.1) with $A=5$, which is greater than $4$.
Since $(\log n)^2/n^\epsilon\to0$ as $n\to\infty$, there is $N_\epsilon$
such that $n^\epsilon>5(\log n)^2$ for every $n\ge N_\epsilon$. Put
$n_1(\epsilon)=\max\{n_0(5),N_\epsilon\}$. Let $n\ge n_1(\epsilon)$ with
$P(n)>n^\epsilon$. Then

$$
P(n)>n^\epsilon>5(\log n)^2\ge\lfloor5(\log n)^2\rfloor ,
$$

so $\max\{P(n),\lfloor5(\log n)^2\rfloor\}=P(n)$, and (6.1) gives
$P(n)\le h(n)\le P(n)$, that is, $h(n)=P(n)$.

"For all large $n$" enters only in the four conditions of Section 5, which
define $n_0(A)$, and in the choice of $N_\epsilon$ in Section 7. No
computation is involved.
