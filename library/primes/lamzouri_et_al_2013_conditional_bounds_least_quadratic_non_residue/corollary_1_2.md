---
name: primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/corollary_1_2
title: "Corollary 1.2 (§1.2): under GRH, the least prime in a progression is at most (phi(q) log q)^2"
desc: |
  Under the generalized Riemann hypothesis, for every q > 3 and every reduced
  residue class a mod q, the least prime P(a, q) in the class satisfies
  P(a, q) <= (phi(q) log q)^2.
created: 2026-11-25T11:40:54Z
updated: 2026-11-25T13:16:31Z
---

***

## Statement

**Corollary 1.2** (§1.2, quoted). "Assume GRH. Let $q>3$, and let
$a\pmod q$ be a reduced residue class. The least prime in the arithmetic
progression $a\pmod q$ satisfies $P(a,q)\le(\phi(q)\log q)^2$."

Here $P(a,q)$ is the least prime $p\equiv a\pmod q$, $\phi$ is Euler's
function and $\log$ the natural logarithm; "reduced" means $(a,q)=1$. GRH is
the paper's standing hypothesis in the form of §2: for a primitive Dirichlet
character $\chi$ modulo $q$, with $\mathfrak a=0$ or $1$ as $\chi$ is even or
odd, every zero of the completed function
$\xi(s,\chi)=(q/\pi)^{s/2}\Gamma((s+\mathfrak a)/2)L(s,\chi)$ has real part
$1/2$; the paper notes that these zeros are "precisely the non-trivial zeros
of $L(s,\chi)$".
The proof also uses the Riemann hypothesis for $\zeta$ (Lemmas 2.1 and 2.4,
"Assume RH").

For a prime $q>3$ the corollary gives a prime $\equiv1\pmod q$ at most
$((q-1)\log q)^2$.

Both hypotheses are theorems
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]],
[[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), as Dependencies below says, so the
corollary holds unconditionally: $P(a,q)\le(\varphi(q)\log q)^2$ for every
$q>3$ and every $a$ with $(a,q)=1$.

**Source.** Y. Lamzouri, X. Li, K. Soundararajan, Conditional bounds for the
least quadratic non-residue and related problems, arXiv:1309.3595v1 (2013)
and v3 (2016); Math. Comp. 84 (2015), no. 295, 2391--2412,
doi:10.1090/S0025-5718-2015-02925-1. Labels and sections are those of the
arXiv copies named on the
[[primes/lamzouri_et_al_2013_conditional_bounds_least_quadratic_non_residue/_index|source card]]:
the corollary in §1.2, the convention in §2, the proof in §4.

**Read status.** Claims checked: the corollary and the convention of §2 were
read clause by clause at the HTML of arXiv v1 and v3, which agree; the proof
in §4 was read for which $L$-functions it uses, not checked line by line.
The computation for $q\le20000$ was not checked, and the journal version was
not compared. The corrigendum that the source card names (Math. Comp. 86
(2017), 2551--2554) was not read. Nothing here is independently reviewed.

## Proof pointer

§4. The sentence before the corollary attributes it to "our work leading up
to Theorem 1.4 and some computation for $q\le20000$". In §4.3 the authors
check the corollary by computer for $q\le20000$. For $q>20000$ they suppose
that no prime below $X=(\phi(q)\log q)^2$ is $\equiv a\pmod q$ and take $H$
trivial, so that the characters trivial on $H$ are all the characters modulo
$q$, $h=\phi(q)$ and $X\ge10^9$. The lower bound
for $\sum_{n\le X,\,n\equiv a}\Lambda(n)\log(X/n)$ comes from (4.3), for the
principal character, and (4.9), for the others, of §4.1; the upper bound is
(4.10) of §4.2 with a count of the square roots of $a$ modulo $q$; the two
contradict each other.

## Dependencies

- The generalized Riemann hypothesis in the paper's form above, as a
  hypothesis ("Assume GRH"). The proof uses it through Lemmas 2.2 and 2.3 in
  (4.4)--(4.9), for the primitive characters, of modulus at least $3$, that
  induce the nonprincipal characters modulo $q$. It is proved by
  `LFunction_eq_zero_re`
  ([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/l_function_eq_zero_re|the
  Lean proof of the Riemann hypothesis for every Dirichlet $L$-function]]),
  which gives real part $1/2$ for every zero of $L(s,\chi)$ with
  $0<\operatorname{Re}s<1$, every character $\chi$, together with the
  classical fact that for primitive $\chi$ every zero of $\xi(s,\chi)$ lies
  in $0<\operatorname{Re}s<1$. In $\operatorname{Re}s>0$ the factor
  $(q/\pi)^{s/2}\Gamma((s+\mathfrak a)/2)$ has neither zeros nor poles, so
  there the zeros of $\xi(s,\chi)$ are those of $L(s,\chi)$; $L(s,\chi)$
  does not vanish on $\operatorname{Re}s\ge1$, and the functional equation
  $\xi(s,\chi)=\epsilon_\chi\xi(1-s,\bar\chi)$ carries this to
  $\operatorname{Re}s\le0$.
- The Riemann hypothesis, as a hypothesis ("Assume RH", Lemmas 2.1 and 2.4),
  used for the principal character in (4.3), for the prime powers
  $p^{2k+1}$, $k\ge1$, in (4.10) and in the sum over the nonprincipal
  characters of §4.1. It is proved as `riemannHypothesis`
  ([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
  Lean proof of the Riemann hypothesis]]).
- Lemma 3.1, unconditional, and the authors' computation for $q\le20000$.

## Bears on

- [[../wiki/problems/integer_sequences/E0695/_index|Problem 695]]: along
  [[integer_sequences/ford_2010_prime_chains_pratt_trees/remark_p4|the chain
  of least primes of Ford, Konyagin and Luca's §1.3 remark]], each the least
  prime $\equiv1$ modulo the one before, the corollary bounds the step from a
  prime $q>3$ by $((q-1)\log q)^2$, a fixed-power least-prime estimate in
  place of Linnik's $q^L$. The problem page records that such an estimate
  gives only $\log p_k=O(C_1^k)$, far from the growth that its second
  question asks for; the corollary does not bear on the first question, and
  the problem is not decided.
