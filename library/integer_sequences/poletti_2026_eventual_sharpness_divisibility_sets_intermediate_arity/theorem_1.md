---
name: integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/theorem_1
title: "Theorem 1: |A| ≤ ⌈N/(r+1)⌉ for subsets of [1, N] with property P_r, r = 13, 14, 15 and N large"
desc: |
  States, for r = 13, 14 and 15 and an explicit threshold M_*(r), that a set
  with property P_r, maximum M at least M_* and nearly M/(r+1) members lies
  in (M/2, M], that a subset of [1, N] with property P_r has at most the
  ceiling of N/(r+1) members once N is at least (r+1) M_*, and which sets
  attain the bound.
created: 2026-12-07T23:58:46Z
updated: 2026-12-07T23:58:46Z
---

***

## Statement

A finite set $A$ of positive integers has property $\mathcal P_r$ when no
member of $A$ divides a sum of exactly $r$ strictly larger members of $A$,
repetitions allowed (Section 1, p. 1).

**The constants** (Section 2, p. 2, and Section 5, p. 7). Fix
$r\in\{13,14,15\}$ and put

$$c=\frac1{r+1},\quad \delta=\frac1{2r^2(r+1)},\quad T=128r^2(r+1),\quad
E=200r^3,\quad s=\frac1r+\frac1E,$$

$$\rho=1-c-\frac1{200r^2},\quad \theta=\rho s,\quad \eta=c-\theta,\quad
n_{\mathrm{loc}}=10^6rE,\quad
g=\frac{r-3}{(r+1)(r^3-r^2-2)},\quad h=g-\frac1E.$$

The paper states that $\eta>0$ and $n_{\mathrm{loc}}\ge2T$ (p. 2) and that
$0<h<c$ (p. 7). Lemma 7 (p. 8) uses

$$L=\max\Bigl\{n_{\mathrm{loc}},\,2T,\,2E+1,\,
\Bigl\lceil\frac{2E+1}h\Bigr\rceil\Bigr\},\qquad
C=\min\{j\in\mathbb Z_{>0}:j^5\ge L\}.$$

The proof of the theorem (p. 9) puts

$$\varepsilon=\min\{\eta/3,\ \delta/2,\ h/8\},\qquad
n_1=\Bigl\lceil\max\Bigl\{L,\,\frac{3(E+1)}{2\eta},\,\frac{4(2E+1)}{\delta},\,
\frac{4(2E+1)}h,\,\Bigl(\frac{4C}h\Bigr)^5\Bigr\}\Bigr\rceil,$$

$$M_\star=\Bigl\lceil\max\Bigl\{\frac{3n_1}{2\eta},\
60\Bigl(\frac1\eta+2\Bigr)\Bigr\}\Bigr\rceil.$$

**Theorem 1** (pp. 1--2). Let $r\in\{13,14,15\}$, let
$\varepsilon_r=\varepsilon$ and $M_\star(r)=M_\star$ be as above, and let $A$
be a nonempty finite set of positive integers with property $\mathcal P_r$ and
maximum $M$. Then:

1. If $M\ge M_\star(r)$ and $|A|\ge(c-\varepsilon_r)M$, then
   $A\subseteq(M/2,M]$.
2. If $M\ge M_\star(r)$, then $|A|\le\lceil M/(r+1)\rceil$.
3. A set with property $\mathcal P_r$ and maximum $M\ge M_\star(r)$ has
   $\lceil M/(r+1)\rceil$ members exactly when it is one of the families of
   the upper-half input: with $f=\lfloor rM/(r+1)\rfloor$, the interval
   $[f+1,M]$, and $[f,M]\setminus\{M-1\}$ when $M\equiv r\pmod{r+1}$.
4. If $M\ge M_\star(r)$ and $|A|\ge(c-\varepsilon_r)M$, then with
   $d=\lceil M/(r+1)\rceil-|A|$ at most $2d+1$ integers of $[\min A,M]$ are
   missing from $A$.
5. For every integer $N\ge(r+1)M_\star(r)$, the largest size of a subset of
   $[1,N]$ with property $\mathcal P_r$ is $\lceil N/(r+1)\rceil$.

The theorem's own wording refers to its constants as "explicit positive
$\varepsilon_r$ and integer $M_\star(r)$ specified in Section 6 (the listed
ambient threshold divided by $r+1$)"; their definitions are those of the
proof, given above. The paper prints these values (the table after the
theorem, p. 2, and Section 6, p. 10):

- $r=13$: $\varepsilon_{13}=16907/311886120000$, $C=356$ and
  $14M_\star(13)=143376349125503504928225025952174722362532$;
- $r=14$: $\varepsilon_{14}=7843/193616640000$, $C=378$ and
  $15M_\star(14)=761809445126295346175737956182669716407705$;
- $r=15$: $\varepsilon_{15}=5627/182250000000$, $C=400$ and
  $16M_\star(15)=3651680612152895656239062113322578935845040$.

It gives $M_\star(r)$ as having 41, 41 and 42 decimal digits (p. 2) and
$(r+1)M_\star(r)$ as having 42, 42 and 43 (p. 10). Of the thresholds it says:
"The constants below are sufficient, not optimal" (p. 2) and "No optimality is
claimed" (p. 10).

The paper claims nothing for $3\le r\le12$. For $r\ge16$ it refers to the
author's second preprint: "Combining Theorem 1 with [7] gives the eventual
exact ceiling for every fixed $r\ge13$" (p. 10), where [7] is that preprint,
whose statement is recorded on
[[integer_sequences/poletti_2026_effective_density_descent_eventual_sharpness_large_arity_divisibility_sets/theorem_7|its Theorem 7]].
It adds: "We do not claim the original two-summand question or priority for
these general techniques" (p. 10). A closing remark (p. 10) draws a
consequence of the theorem for the counting formulas of a further preprint of
the author's; the paper says that the remark "is not an input to the proofs
above", and it is not part of the statement recorded here.

**Source.** P. Poletti, *Eventual sharpness for divisibility sets of
intermediate arity*, Zenodo DOI 10.5281/zenodo.24946919, version 1.0
(7 December 2026), 11 pp.; Theorem 1, pp. 1--2, its proof, p. 9, and
Section 6, p. 10. An AI-assisted preprint, not peer reviewed (see the
[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/_index|card]],
which names the edition read).

**Read status.** Claims checked: the statement and the definitions it uses
were read clause by clause on the print on 2026-12-07, and the displays above
were compared with it symbol by symbol. The proof and the lemmas it uses were
read step by step on 2026-12-07 by two readers working apart, each recomputing
every explicit constant, and no error was found; that reading is not a filed
check. Both readers obtained the printed values of $\varepsilon_r$, $C$ and
$(r+1)M_\star(r)$ from the definitions above, exactly; the program under
[evidence/](evidence/_index.md) recomputes them as well, which is arithmetic
only. The theorem depends on
[[integer_sequences/poletti_2026_eventual_sharpness_divisibility_sets_intermediate_arity/lemma_4|Lemma 4]],
whose finite calculation is rechecked under
[evidence/](evidence/_index.md), and on Theorems 1, 2 and 4 of the author's
first preprint, which are recorded as stated on
[[integer_sequences/poletti_2026_sharp_bounds_extremal_configurations_divisible_sum_free_sets_upper_half/_index|its card]].
It uses no theorem of the second preprint.

## Proof pointer

Page 9, four steps, after Lemmas 4 to 7 (pp. 3--9) and a preparation on p. 8.

*Preparation* (p. 8). For a subset $A$ of $[1,N]$ with property
$\mathcal P_r$, let $n$ be the first maximizer of $|A\cap[1,t]|-\theta t$ over
the integers $0\le t\le N$ and put $B=A\cap[1,n]$. Every suffix of $B$ has
density at least $\theta$, and $|A|\le|B|+\theta(N-n)$ (display (6)). When
$n\ge n_{\mathrm{loc}}$, Lemma 4 leaves at most $E$ members of $B$ at most
$n/r$, and trimming the rest (Lemma 2) removes at most $E$ more; the set $G$
that remains has $|B|\le|G|+2E$. If $G$ is empty or lies in $(n/2,n]$, the
first preprint's Theorem 2 gives $|B|\le cn+2E+1$. Otherwise $a=\min G$ has
$n/r<a\le n/2$; write $n=ka+u$ with $2\le k\le r-1$ and $0\le u<a$. The core
$D_k=\{z\in[1,u]:ia+z\in G\text{ for }i=1,\ldots,k\}$ satisfies
$|G|\le1+\min(ksa,(k-1)sa+|D_k|)$ (display (8)), and for every integer
$1\le t\le u$ the shell $D_k\cap(\lfloor t/k\rfloor,t]$ again has property
$\mathcal P_r$.

*Step 1, a coarse bound.* Lemma 7 (p. 8): every subset $A$ of $[1,N]$ with
property $\mathcal P_r$ has $|A|\le cN+CN^{4/5}$, for every positive integer
$N$. Its proof (p. 9) is a strong induction on $N$, applied to the prefix $B$
of the preparation; a prefix with $n\le L$ satisfies the bound because
$C^5\ge L$. For $n>L$ the core is cut into shells with endpoints $t_i$,
starting at $u$ and passing from $t_i$ to $\lfloor t_i/k\rfloor$; each $t_i$
is below $N$, so the induction applies to each shell, and Lemma 6 (p. 8) gives
$\sum_it_i\le ku/(k-1)$ and $\sum_it_i^{4/5}\le n^{4/5}$. The capacity bound
of Lemma 5 (pp. 7--8),
$\min(ks,(k-1)s+ckx/(k-1))/(k+x)\le c-h$ for $2\le k\le r-1$ and $0\le x<1$,
then turns display (8) into $|B|\le(c-h)n+Cn^{4/5}+2E+1$, which is at most
$cn+Cn^{4/5}$ because $hn\ge2E+1$ for $n>L$. This induction stands where the
second preprint has its descent.

*Step 2.* For $M\ge M_\star$ and $|A|\ge(c-\varepsilon)M$, the prefix $B$ has
maximum $n\ge2\eta M/3\ge n_1$ and at least $(c-\varepsilon)n$ members
(display (7)). If a member of $B$ were at most $n/2$, either $G$ would be
empty or lie in $(n/2,n]$, and the first preprint's Theorem 4 would give
$|B|<(c-\delta)n+2E<(c-\varepsilon)n$; or $G$ would have a member at most
$n/2$, and the shells with the coarse bound of Step 1 would give
$|B|\le(c-h/2)n<(c-\varepsilon)n$. So $B\subseteq(n/2,n]$.

*Step 3.* The first preprint's Theorem 1 gives $\min B>(r-1)n/r$ and its
Theorem 2 gives $|B|\le cn+1$; a comparison with display (7) gives
$n\ge2M/3-1/\eta$, and then $\min A=\min B>M/2$.

*Step 4.* With $A\subseteq(M/2,M]$ the first preprint's Theorem 2 gives the
bound, the equality cases and the count of missing integers at maximum $M$; a
set with fewer than $(c-\varepsilon)M$ members is already below the bound; a
subset of $[1,N]$ with more than $\lceil cN\rceil$ members would have maximum
at least $M_\star$; and the interval $[\lfloor rN/(r+1)\rfloor+1,N]$ attains
the bound, since a sum of $r$ later members of it lies strictly between $ra$
and $(r+1)a$ for each member $a$.
