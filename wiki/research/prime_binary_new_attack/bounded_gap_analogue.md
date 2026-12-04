---
name: research/prime_binary_new_attack/bounded_gap_analogue
title: The squarefree analogue and the computability routes
desc: |
  For a set of positive integers with bounded mean gap, a rational binary
  sum forces an integrality condition on every limit law of its gap sequence.
  The squarefree numbers fail it, so the sum of q_n/2^n over the squarefree
  numbers q_n is irrational: author-recorded, checked once, not reviewed. For
  the primes the same step is the sketch's open step. Routes through the
  computability or complexity of the primes are recorded as closed.
created: 2026-12-04T00:45:00Z
updated: 2026-12-04T00:45:00Z
---

***

This is Plasma AI's author-recorded note beside the
[[research/prime_binary_new_attack/proof_sketch|canonical sketch]] for
[[problems/irrationality/E0251/_index|Problem 251]]. It records two things.
The first is an analogue of the problem for sets with bounded mean gap, with
a proof for the squarefree numbers. That proof was checked once, line by
line, by a second reader working from the write-up. It has not been
independently reviewed, and no literature search was made for it. The second
is a barrier record for routes through the computability or complexity of
the primes. Nothing here proves an estimate for the primes or changes the
standing of Problem 251.

## Sets with bounded mean gap

Let $A=\{a_1<a_2<\cdots\}$ be a set of positive integers with gaps
$g_n=a_{n+1}-a_n$, put $S_A=\sum_{n\ge1}a_n2^{-n}$, and suppose
$M=\limsup_N a_N/N<\infty$. For a sequence
$\omega=(\omega_0,\omega_1,\dots)$ of positive integers write

$$
G(\omega)=\sum_{j\ge0}\omega_j2^{-j-1},\qquad
P_K(\omega)=\sum_{0\le j<K}\omega_j2^{-j-1},
$$

and let $\sigma$ be the shift. Put $G_n=G(\sigma^{n-1}g)$, and let $\rho_N$
be the average of the point masses at $\sigma^{n-1}g$ for $1\le n\le N$, on
the space of sequences with the product of the discrete topologies. Since
$\rho_N(\omega_j>B)\le a_{N+j+1}/(NB)\le2M/B$ for large $N$, the family
$(\rho_N)$ is tight. Call its weak-* limit points the gap laws of $A$. Each
is a shift-invariant probability measure with $\mathbb E\,\omega_0\le M$, so
$G<\infty$ almost surely.

**Theorem G1.** Suppose $S_A=a/(2^sd)$ with $d$ odd, and let $\rho$ be a gap
law of $A$. Then:

1. $\mathbb E_\rho[1-\{dP_K\}]\le dM2^{-K}$ for every $K\ge1$;
2. $\rho(dG\in\mathbb Z)=1$;
3. $\rho$-almost surely $\omega_0\equiv dG(\sigma\omega)\pmod2$, so the
   parity of $\omega_0$ is determined by $(\omega_1,\omega_2,\dots)$.

*Proof.* Write $2^NS_A=\sum_{n\le N}a_n2^{N-n}+T_N$ with
$T_N=\sum_{k\ge1}a_{N+k}2^{-k}$. Exchanging sums gives
$T_N=a_{N+1}+G_{N+1}$. For $N\ge s$ the number $d2^NS_A$ is an integer, so
$dG_n\in\mathbb Z$ for every $n\ge s+1$.

For part 1, let $n\ge s+1$. Then $dP_K(\sigma^{n-1}g)=dG_n-x$ with
$x=d2^{-K}G_{n+K}>0$, and since $dG_n$ is an integer,
$1-\{dP_K(\sigma^{n-1}g)\}\le x$. Averaging over $n\le N$,

$$
\int(1-\{dP_K\})\,d\rho_N\le\frac sN+\frac{d}{2^KN}\sum_{n\le N}G_{n+K}.
$$

In $\sum_{n\le N}G_{n+K}$ each gap $g_m$ has total weight at most $1$, and
the gaps beyond index $N+K+L$ have total weight $2^{1-L}G_{N+K+L+1}$, so the
sum is at most $a_{N+K+L+1}+2^{1-L}G_{N+K+L+1}$ for every $L\ge0$. With
$G_m=O(m)$, which follows from $a_m=O(m)$, and $L=2\log_2N$, this is
$(M+o(1))N$. The integrand depends on $\omega_0,\dots,\omega_{K-1}$ only, so
it is bounded and continuous, and the bound passes to the limit $\rho$.

For part 2, $P_K$ increases to $G$. If $dG\notin\mathbb Z$ then
$1-\{dP_K\}\to1-\{dG\}>0$. If $dG\in\mathbb Z$ then $dP_K<dG$, because the
gaps are at least $1$, so $\{dP_K\}\to1$. Hence
$\liminf_K(1-\{dP_K\})=0$ exactly when $dG\in\mathbb Z$, and by Fatou's lemma
and part 1 the expectation of this lower limit is $0$.

For part 3, $2G(\omega)=\omega_0+G(\sigma\omega)$. By part 2 and shift
invariance both $dG(\omega)$ and $dG(\sigma\omega)$ are integers almost
surely, and $d$ is odd. $\square$

**Corollary G2.** If for every odd $d$ some gap law $\rho$ of $A$ has
$\rho(dG\in\mathbb Z)<1$, then $S_A$ is irrational.

The converse fails. A change of the sequence on a set of indices of density
zero changes no gap law and can change whether the sum is rational; the
interpolation theorem of
[[research/prime_binary_new_attack/critical_length_obstructions|the page on critical-length obstructions]]
makes such changes for the primes.

## The squarefree numbers

Let $Q$ be the set of squarefree positive integers, $q_n$ its $n$-th element
and $\delta=6/\pi^2$ its density.

**Input.** Mirsky's theorem on patterns of squarefree numbers: for distinct
integers $k_0=0,k_1,\dots,k_r$, the density of the $n$ with every $n+k_i$
squarefree is $\prod_p(1-A_p/p^2)$, where $A_p$ is the number of residues of
the $k_i$ modulo $p^2$. It is used as Cellarosi and Sinai quote it (J. Eur.
Math. Soc. 15 (2013), 1343--1374, Section 3). The library holds neither
paper, and Mirsky's paper of 1947 was not read.

**The model.** Let $\Omega=\prod_p\mathbb Z/p^2\mathbb Z$ with its Haar
measure $m$. For $x\in\Omega$ put
$Q_x=\{k\in\mathbb Z:x_p+k\not\equiv0\pmod{p^2}\text{ for all }p\}$, so that
$Q_0\cap\mathbb N=Q$. Let $\Omega_0=\{x:x_p\ne0\text{ for all }p\}$, of
measure $\delta$, and $m_0=m(\cdot\mid\Omega_0)$, which is again a product
measure, uniform on the nonzero residues in each factor. For $x\in\Omega_0$
let $\omega(x)$ be the gap sequence of $Q_x\cap[0,\infty)$, starting from
$0$.

**Lemma G3.** For the squarefree gaps, $\rho_N$ converges to the image
$\rho$ of $m_0$ under $\omega$. So $\rho$ is the only gap law of $Q$.

*Proof.* A block of gaps $v=(v_0,\dots,v_{L-1})$ at index $n$ is a pattern of
squarefree and non-squarefree integers starting at $k=q_n$: squarefree at
$0,v_0,v_0+v_1,\dots,V=\sum_iv_i$ and not squarefree between. Its indicator
is a finite signed sum of indicators that all of a finite set of translates
are squarefree, so by Mirsky's theorem its frequency among $k\le Y$ tends to
the Haar measure $c_v$ of $\{x:Q_x\cap[0,V]=\{0,v_0,\dots,V\}\}$. With
$q_N\sim N/\delta$ this gives $\rho_N(v)\to c_v/\delta$, the $m_0$-measure of
the $x$ whose gap sequence begins with $v$. These limits sum to $1$ over the
blocks of each length, so the convergence is weak-*. $\square$

**Lemma G4.** For every odd $d$, $m_0(dG\circ\omega\in\mathbb Z)<1$.

*Proof.* Let $E=\{x\in\Omega_0:dG(\omega(x))\in\mathbb Z\}$ and suppose
$m_0(E)=1$.

(a) For a prime $p$ and a nonzero residue $y$ modulo $p^2$, let $x^{(p,y)}$
be $x$ with $x_p$ replaced by $y$. Since $m_0$ is a product and its factor at
$p$ is uniform on a finite set, Fubini's theorem gives a set $F$ of full
measure such that $x^{(p,y)}\in E$ for every $x\in F$, every $p$ and every
$y\ne0$.

(b) The translation $x\mapsto x+(1,1,\dots)$ of $\Omega$ is ergodic, since
its orbits are dense by the Chinese remainder theorem, and
$k\in Q_x$ exactly when $x+k(1,1,\dots)\in\Omega_0$. By Birkhoff's theorem,
for almost every $x$ the count $N_x(u)=\#(Q_x\cap(0,u])$ satisfies
$N_x(u)/u\to\delta$; in particular $N_x(u)\ge(\delta/2)u$ for
$u\ge U_0(x)$. Fix $x\in F$ with this property.

(c) Fix $R\ge U_0(x)$ with $3\cdot2^{-\delta R/2}<1/d$ and with more than
$R/3+1$ elements of $Q_x$ in $[R,2R]$, which holds for large $R$ because
$\delta>1/3$. Then $Q_x\cap[R,2R]$ contains $r<r''$ with $r''-r\le2$. Take a
prime $p$ with $p^2>2R+2$, $p^2\ge\max(U_0(x),4/\delta)$ and
$C_\delta2^{-\delta p^2/4}<2^{-2R-1}$, where
$C_\delta=2/(1-2^{-\delta/4})$. Let $Q'$ be the set defined as $Q_x$ is but
by all primes except $p$, and $N'$ its counting function; $Q'\supseteq Q_x$,
so $N'\ge N_x$. Let $r'$ be the least element of $Q'$ above $r$; then
$r'\le r''\le r+2<p^2$.

(d) For $1\le c<p^2$ put $B_c=Q_{x^{(p,-c)}}=Q'\setminus(c+p^2\mathbb Z)$;
it contains $0$. With
$T(B)=\sum_{u\ge0}2^{-\#(B\cap(0,u])}=2G(\omega(B))$, part (a) gives
$dT(B_r),dT(B_{r'})\in2\mathbb Z$. Compare $D=T(B_r)-T(B_{r'})$ term by term
in $u$. The term is $0$ for $u<r$. It is $2^{-N'(u)}=2^{-N'(r)}$ for
$r\le u<r'$, where $r$ is missing from $B_r$ and nothing is yet missing from
$B_{r'}$. It is $0$ for $r'\le u<r+p^2$, where each set is missing one
point. For $u\ge r+p^2$ it is at most $2^{-N'(u)}2^{1+u/p^2}$ in absolute
value, since each set is missing at most $1+u/p^2$ points of $(0,u]$. So
$D=D_1+D_2$ with

$$
D_1=(r'-r)2^{-N'(r)}\in[2^{-2R},2^{1-\delta R/2}],\qquad
|D_2|\le\sum_{u\ge p^2}2^{1-(\delta/2-1/p^2)u}
\le C_\delta2^{-\delta p^2/4}<\frac{D_1}2,
$$

using $(\delta/2)R\le N'(r)\le2R$. Hence
$0<D<\tfrac32D_1\le3\cdot2^{-\delta R/2}<1/d$, while $dD$ is an integer. This
is a contradiction. $\square$

**Theorem G5.** $\sum_{n\ge1}q_n2^{-n}$ is irrational, where $q_n$ is the
$n$-th squarefree number.

*Proof.* Here $M=1/\delta$. By Lemma G3 the only gap law of $Q$ is $\rho$,
and by Lemma G4 $\rho(dG\in\mathbb Z)<1$ for each odd $d$. Corollary G2
applies. $\square$

This is not [[problems/irrationality/E0259/_index|Problem 259]], which
concerns $\sum n/2^n$ over the squarefree $n$: there the squarefree number is
the exponent, and here it is the coefficient of the $n$-th term. Whether
Theorem G5 is known was not searched. The same argument should cover the
$k$-free numbers; that was not checked.

## Why this does not reach the primes

Lemma G4 uses one property of the squarefree numbers: the law of the gap
sequence does not change when one point of the set is moved, because the
model is a product. It uses no entropy, mixing or independence. For the
primes the mean gap grows, so no gap law in the sense above carries the
condition, and the corresponding statement must hold uniformly for blocks of
about $\log_2\log X$ consecutive gaps. That is the hypothesis of the sketch's
open step, in its forms CPS($d$) and ZPC($d$). The analogue shows that the
mechanism of the sketch closes when the block length is bounded. It gives
nothing at the growing length.

## Computability and complexity routes

A round of five angles asked whether a rational value of $S$ would contradict
a proved theorem on the computability or complexity of the primes: automata
and digit theorems; circuit, query and communication complexity; dynamics,
entropy and disjointness; algorithmic information and logic; and the digit
sequence of $S$ itself. None does. The record below is author-level. The two
routes that claimed a proof were checked; the constructions cited were not.

- Rationality makes the binary digits of $S$ eventually periodic, with
  period the order of $2$ modulo the odd part of the denominator. It makes
  nothing about the set of primes simple.
- The round's constructions give sets with the growth of the primes, one of
  them encoding the primes, whose binary sums are rational. Every proved
  lower bound for the primes in these models concerns one integer at a time
  and holds for such sets too.
- $S$ depends only on the joint residues, modulo powers of $2$, of about
  $\log_2\log X$ consecutive gaps. No theorem of these kinds controls that.
- If the denominator had odd part $d>1$, the residue of $\pi(x)$ modulo the
  order of $2$ modulo $d$ could be computed in polylogarithmic time on
  average over primes $x$. No lower bound for computing $\pi(x)$ modulo an
  integer is known, so this contradicts no theorem, and nothing of the kind
  follows for a dyadic denominator.

A further round on automata, circuits, entropy, disjointness or logic would
reproduce this one. The direction reopens only with a statement about the
joint residues of $\log_2\log X+O(1)$ consecutive gaps, which is the open
step itself.
