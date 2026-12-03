---
name: primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue
title: "Lamzouri, Li and Soundararajan: Conditional bounds for the least quadratic non-residue and related problems"
desc: |
  Under GRH, explicit bounds for the least prime outside a proper subgroup H
  of (Z/qZ)^* and for the least prime in a coset of H, among them the least
  prime in a progression a mod q at most (phi(q) log q)^2 for q > 3, and
  explicit bounds for L(1, chi) and class numbers.
license: reserved
created: 2026-11-25T11:40:54Z
updated: 2026-11-26T03:25:48Z
---

# Lamzouri, Li and Soundararajan: Conditional bounds for the least quadratic non-residue and related problems

[[primes/_index|..]]

[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2|corollary_1_2]]: Under the generalized Riemann hypothesis, for every q > 3 and every reduced
residue class a mod q, the least prime P(a, q) in the class satisfies
P(a, q) <= (phi(q) log q)^2.

[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1|theorem_1_1]]: Under the generalized Riemann hypothesis, for q >= 3000 and a proper
subgroup H of (Z/qZ)^*, the least prime l not dividing q and outside H is
at most (log q + B(q))^2, and if no prime below (log q)^2 divides q some
prime l <= (log q)^2 lies outside H.

***

The copies read for this card are the HTML renderings of
[arXiv:1309.3595v1](https://arxiv.org/abs/1309.3595v1) (13 September 2013)
and [arXiv:1309.3595v3](https://arxiv.org/abs/1309.3595v3) (8 December 2016).
The v3 comment thanks Carneiro and Milinovich for pointing out "an error in
Lemma 6.1 of the previous version, which affects the asymptotic bounds in
Theorems 1.2 and 1.3". Version 2 (28 September 2016) was not read. The arXiv
record names arXiv's non-exclusive distribution license (arXiv:1309.3595),
every other right reserved.

Youness Lamzouri, Xiannan Li, Kannan Soundararajan, "Conditional bounds for
the least quadratic non-residue and related problems," arXiv:1309.3595
(2013); published in Math. Comp. 84 (2015), no. 295, 2391--2412,
doi:10.1090/S0025-5718-2015-02925-1, with a corrigendum in Math. Comp. 86
(2017), 2551--2554, doi:10.1090/mcom/3261, whose abstract says that it
corrects an error in one of the paper's lemmas (from the publisher's pages
of those two DOIs). Neither journal text was read, and the journal version
was not compared with the arXiv copies. The labels and sections on this card
are those of the arXiv copies read.

## Overview

For $q>1$ and a proper subgroup $H$ of $G=(\mathbb Z/q\mathbb Z)^*$, the
paper bounds, assuming the generalized Riemann hypothesis, the least prime
outside $H$ and the least prime in a given coset of $H$. Theorem 1.1
(§1.1), for $q\ge3000$, gives an explicit bound $(\log q+B(q))^2$ for the
least prime $\ell\nmid q$ outside $H$, and a prime $\ell\le(\log q)^2$ outside
$H$ when no prime below $(\log q)^2$ divides $q$; with a computation for the
primes below $3000$ it gives Corollary 1.1, that the least quadratic
non-residue modulo a prime $q\ge5$ is below $(\log q)^2$. Theorems 1.2 and
1.3 are asymptotic bounds of the same kind, with constants that depend on the
index $h=[G:H]$.

Theorem 1.4 (§1.2), for $q\ge20000$, bounds the least prime $p$ in a coset
$aH$: either $p\le10^9$ or
$p\le((h-1)\log q+3(h+1)+\frac52(\log\log q)^2)^2$. The argument behind it,
run for the trivial subgroup in §4.3, with a computation for $q\le20000$,
gives Corollary 1.2: the least prime $P(a,q)$ in a reduced residue class
$a\bmod q$, $q>3$, satisfies $P(a,q)\le(\varphi(q)\log q)^2$, sharpening
Bach and Sorenson's $P(a,q)\le2(q\log q)^2$ (1.2). Theorem 1.5 and
Corollary 1.3 (§1.3) give explicit upper and lower bounds for
$|L(1,\chi)|$, $\chi$ primitive modulo $q\ge10^{10}$, and for the class
number $h(-q)$ of $\mathbb Q(\sqrt{-q})$.

The proofs rest on the explicit formulas of §2: Lemmas 2.1, 2.4 and 2.6 for
$\zeta$, under the Riemann hypothesis, and Lemmas 2.2, 2.3 and 2.5 for a
primitive character $\chi$, under the generalized Riemann hypothesis, which
§2 takes in the form that every zero of the completed $L$-function
$\xi(s,\chi)$ has real part $1/2$, these zeros being "precisely the
non-trivial zeros of $L(s,\chi)$". Sections 3 and 4 compare upper and lower
bounds for the sums $\sum_{n\le x}\Lambda(n)\chi(n)\log(x/n)$ over
characters $\chi$ trivial on $H$.
Section 6, on the asymptotic Theorems 1.2 and 1.3, uses a smoothing kernel
and Lemma 6.1, the lemma the v3 comment corrects.

The versions differ in Theorems 1.2 and 1.3. At v1 Theorem 1.2 has
$\alpha(2)=0.42$, $\alpha(3)=0.49$ and $\alpha(h)=0.51$ for $h>3$, and Theorem
1.3 the factor $\log(2h)/(\log(2h)-2)$; at v3 these are $0.8$, $0.7$, $0.66$
and $\log(2h)/(\log(2h)-4)$, with the bound for the least quadratic
non-residue $(0.8+o(1))(\log q)^2$ in place of $(0.42+o(1))(\log q)^2$. The
remark after Corollary 1.3 reads $h(-q)\ge9052$ at v1 and $9053$ at v3.
Theorem 1.1, Theorem 1.4 and Corollary 1.2 read the same at both, and §§3--4,
which prove them, differ only in wording.

The generalized Riemann hypothesis for Dirichlet $L$-functions and the
Riemann hypothesis are theorems
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]],
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]); the result page below says how they
give the paper's hypothesis.

**Read status.** Claims checked for Theorem 1.1 and Corollary 1.2, the two
results the corpus consumes, as their result pages record; the statements
of §1 and the convention of §2 were read for this card at v1 and v3.
Corollary 1.1 is cited as §1 states it, for comparison only, on the pages of
Problems 980 and 981; the computation for the primes below $3000$ that it
adds to Theorem 1.1 was not checked. Nothing else is consumed.

**Results.**
[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1|Theorem 1.1]]
(§1.1): under GRH, for $q\ge3000$ and a proper subgroup $H$ of
$(\mathbb Z/q\mathbb Z)^*$, a prime $\ell\nmid q$ outside $H$ at most
$(\log q+B(q))^2$, and one at most $(\log q)^2$ when no prime below
$(\log q)^2$ divides $q$.
[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2|Corollary 1.2]]
(§1.2): under GRH, $P(a,q)\le(\varphi(q)\log q)^2$ for every $q>3$ and every
reduced residue class $a\bmod q$.

**Bears on.**
[[../wiki/problems/integer_sequences/E0695/_index|#695]]:
[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2|Corollary 1.2]]
bounds the least prime $\equiv1$ modulo a prime $q>3$ by
$((q-1)\log q)^2$, so each step of the chain of least primes obeys a
fixed-power least-prime estimate; the problem page records that such an
estimate gives only $\log p_k=O(C_1^k)$, and the problem is not decided.
[[../wiki/problems/integer_sequences/E0770/_index|#770]]:
[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1|Theorem 1.1]],
part (2), gives for a prime $q\ge3000$ a prime at most $(\log q)^2$ outside
the subgroup $\{x:x^n=1\}$ of $\mathbf F_q^\times$ whenever that subgroup is
proper. The argument for the polylogarithmic bound for $h(n)$ under the
generalized Riemann hypothesis is credited to Samuel Korsky for the subgroup
and product-counting argument and to this theorem for the analytic input. By
the dates, the product count with a character-nonresidue bound is Korsky's;
the subgroup step is in Erdős's 1974 lemma and Zeng's claim of 24 July 2026.
The problem page records the bound as claimed by outside works and as proved
from this theorem's part (2) by Plasma AI's native claim L293, at tier 1,
and the problem is not decided.

No file of this source is held: no license on record permits its redistribution,
and the card cites the versions it names above.
