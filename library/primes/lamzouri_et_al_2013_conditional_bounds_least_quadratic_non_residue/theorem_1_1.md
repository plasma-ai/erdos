---
name: primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/theorem_1_1
title: "Theorem 1.1 (§1.1): under GRH, a small prime outside a proper subgroup of (Z/qZ)^*"
desc: |
  Under the generalized Riemann hypothesis, for q >= 3000 and a proper
  subgroup H of (Z/qZ)^*, the least prime l not dividing q and outside H is
  at most (log q + B(q))^2, and if no prime below (log q)^2 divides q some
  prime l <= (log q)^2 lies outside H.
created: 2026-11-25T16:49:41Z
updated: 2026-11-26T00:27:42Z
---

***

## Statement

**Theorem 1.1** (§1.1). "Assume GRH. Let $q\geq3000$ be an integer, and let
$H$ be a proper subgroup of $G=({\mathbb Z}/q{\mathbb Z})^{*}$."

1. Put $A(q)=\max(0,2\log\log q-8/5-\sum_{p\mid q}(\log p)/(p-1))$ and
   $B(q)=\max(0,2\log\log q+3+2\omega(q)(\log\log q)^2/\log q-2A(q))$,
   where $\omega(q)$ is the number of distinct prime factors of $q$. The
   least prime $\ell$ with $\ell\nmid q$ and $\ell\notin H$ satisfies
   $\ell\le(\log q+B(q))^2$.
2. "Suppose $q$ is not divisible by any prime below $(\log q)^{2}$. Then
   there is a prime $\ell\leq(\log q)^{2}$ with $\ell$ not lying in the
   subgroup $H$."

Logarithms are natural. GRH is the paper's standing hypothesis in the form
of §2: for a primitive Dirichlet character $\chi$, every zero of the
completed function $\xi(s,\chi)$ has real part $1/2$, these zeros being
"precisely the non-trivial zeros of $L(s,\chi)$". The proof of part (2)
(§3.2) uses Lemmas 2.1 and 2.4, stated under "Assume RH", for $\zeta$, and
Lemmas 2.2 and 2.3, stated under "Assume GRH" for a primitive character,
for the primitive character that induces a nonprincipal character modulo
$q$ trivial on $H$.

Both hypotheses are theorems
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]],
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), as Dependencies below says, so the
theorem holds unconditionally. For a prime $q\ge3000$ part (2) applies to
every proper subgroup of $\mathbf F_q^\times$, since $(\log q)^2<q$.

**Source.** Y. Lamzouri, X. Li, K. Soundararajan, Conditional bounds for the
least quadratic non-residue and related problems, arXiv:1309.3595v1 (2013)
and v3 (2016); Math. Comp. 84 (2015), no. 295, 2391--2412,
doi:10.1090/S0025-5718-2015-02925-1. Labels and sections are those of the
arXiv copies named on the
[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/_index|source card]]:
the theorem in §1.1, the convention in §2, the proof in §3.

**Read status.** Claims checked: the theorem and the convention of §2 were
read clause by clause at the HTML of arXiv v1 and v3, which agree; the proof
of part (2) in §3.2 was read for which $L$-functions it uses, not checked
line by line. The journal version was not compared, and the corrigendum that
the source card names was not read. Nothing here is independently reviewed.

## Proof pointer

§3. Lemma 3.1, unconditional, bounds the contribution of the powers of the
primes dividing $q$. Supposing that every prime $\ell\le X$ with
$\ell\nmid q$ lies in $H$, the authors take a nonprincipal character $\chi$
modulo $q$ trivial on $H$, which exists because $H$ is proper, and compare
upper and lower bounds for the real part of
$S(X,\chi)=\sum_{n\le X}\Lambda(n)\chi(n)\log(X/n)$: §3.1 with
$X=(\log q+B(q))^2$ for part (1), and §3.2 with $X\ge(\log q)^2$ for part
(2), where the lemmas of §2 apply to the primitive character $\tilde\chi$
inducing $\chi$.

## Dependencies

- The generalized Riemann hypothesis in the paper's form above, as a
  hypothesis ("Assume GRH"), through Lemmas 2.2 and 2.3 in §3.2. It is
  proved by `LFunction_eq_zero_re`
  ([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
  Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]),
  which gives real part $1/2$ for every zero of $L(s,\chi)$ with
  $0<\operatorname{Re}s<1$, every character $\chi$, together with the
  classical fact that for primitive $\chi$ every zero of $\xi(s,\chi)$ lies
  in $0<\operatorname{Re}s<1$, as the
  [[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2|Corollary
  1.2 page]] explains.
- The Riemann hypothesis, as a hypothesis ("Assume RH", Lemmas 2.1 and
  2.4). It is proved as `riemannHypothesis`
  ([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
  Lean proof of the Riemann hypothesis]]).
- Lemma 3.1, unconditional.

## Bears on

- [[../wiki/problems/integer_sequences/E0770/_index|Problem 770]]: a prime
  $q$ dividing $\gcd(2^n-1,\ldots,M^n-1)$ exceeds $M$, and the subgroup
  $\{x:x^n=1\}$ of $\mathbf F_q^\times$ contains $1,\ldots,M$; so for
  $q\ge3000$ part (2) gives $\log q>\sqrt M$ whenever that subgroup is
  proper. The argument for the polylogarithmic bound for $h(n)$ under GRH is
  credited to Samuel Korsky for the subgroup and product-counting argument
  and to this theorem for the analytic input; the problem page records the
  bound as claimed by outside works and as proved from this theorem's part
  (2) by Plasma AI's native claim L293, at tier 1. By the dates, the product
  count with a character-nonresidue bound is Korsky's; the subgroup step is
  in Erdős's 1974 lemma and Zeng's claim of 24 July 2026. Erdős's 1974
  paper, on p. 199, proves
  [[number_theory/erdos_1974_remarks_problems_number_theory/lemma_p199|the
  lemma that the gcd up to $n+1$ is $1$]] by placing $1,\ldots,n+1$ among
  the roots of $x^n\equiv1$ modulo a prime dividing every $k^n-1$, a step of
  a bound on decompositions of the cube that he introduces as an improvement
  "due to BURGESS and myself"; the notes of Zeng's claim of 24 July 2026
  place $1,\ldots,M$ in the subgroup
  ([[integer_sequences/zeng_2026_collective_coprimality_threshold/prime_divisor_subgroup|its
  subgroup step]]) and count reduced fractions inside it. The problem is not
  decided.
