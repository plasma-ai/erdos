---
name: primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3
title: "Theorem 1.3 (§1): under the Riemann hypothesis, smooth numbers in (x, x + h] for theta > 1/2"
desc: |
  Claims under the Riemann hypothesis, a theorem, that for 1/2 < theta <= 1
  the y-smooth numbers in (x, x + h] number alpha h Psi(x, y)/x (1 +
  O(min{1/u + h log(u + 1)/(x log y), log(u + 1)/log y})), alpha the saddle
  point, uniformly for x^theta <= h <= x and (log x)^K <= y <= 2x.
created: 2026-11-25T16:49:41Z
updated: 2026-11-26T20:51:32Z
---

***

## Statement

**Theorem 1.3** (§1). "Assume the Riemann Hypothesis is true." Let
$1/2<\theta\le1$. There are a constant $K=K(\theta)>2$ and a function
$f_\theta(x,y)$, independent of $h$, such that

$$
\frac{\Psi(x+h,y)-\Psi(x,y)}{h}
=\alpha\frac{\Psi(x,y)}{x}\Bigl(1+O_\theta\Bigl(\min\Bigl\{\frac1u
+\frac{h\log(u+1)}{x\log y},\frac{\log(u+1)}{\log y}\Bigr\}\Bigr)\Bigr)
$$

and

$$
\frac{\Psi(x+h,y)-\Psi(x,y)}{h}=f_\theta(x,y)
+O_\theta\Bigl(\frac{\Psi(x,y)}{x}\Bigl(\frac1{x^{1/K}}
+\frac{h\log(u+1)}{x\log y}+\frac{y}{x\log x}\Bigr)\Bigr)
$$

uniformly for $x^\theta\le h\le x$ and $(\log x)^K\le y\le2x$. Here
$\Psi(x,y)$ counts the integers $n\le x$ with no prime factor above $y$,
$u=\log x/\log y$, and $\alpha=\alpha(x,y)$ is the saddle point, the
$\sigma>0$ that minimizes $x^\sigma\zeta(\sigma,y)$ with
$\zeta(s,y)=\prod_{p\le y}(1-p^{-s})^{-1}$; $\alpha=1-O(\log(u+1)/\log y)$ by
the preprint's (1.5), Hildebrand and Tenenbaum's approximate formula for
the saddle point. The statement ends: "For any $L>2,$ the result also holds
for $(\log x)^{L}\leq y\leq 2x$ and some $\theta=\theta(L)<1.$"

The Riemann hypothesis is a theorem
([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), so the preprint claims the theorem
without hypothesis; its proof was not checked here.

**Source.** K. Younis, *Asymptotics for smooth numbers in short intervals*,
arXiv:2409.05761v1 (9 September 2024), §1; proof in Section 7. The
[[primes/younis_2024_asymptotics_smooth_numbers_short_intervals/_index|source card]]
names the version read.

**Read status.** Claims checked: the statement was read clause by clause at
the HTML of v1. The proof was not checked; the preprint is unrefereed.

## Proof pointer

Section 7, which revisits the method of Sections 2--6 under the Riemann
hypothesis. In §7.1 the saddle-point argument covers
$(\log x)^K\le y\le x^{1/2-\varepsilon}$ with $K\ge10/\varepsilon^2$, and a
form of Perron's formula weighted by the smooth numbers covers
$(\log x)^{2+10\varepsilon}\le y\le(\log x)^K$ for $\theta$ close to $1$;
§7.2 counts primes in short intervals for $y\ge x^{1/100}$; and the end of
the section covers $x^{1/2-\varepsilon}<y<x^{1-2\varepsilon}$ as in Section
6.

## Dependencies

- The Riemann hypothesis, as a hypothesis ("Assume the Riemann Hypothesis
  is true"). It is proved as `riemannHypothesis`
  ([[primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
  Lean proof of the Riemann hypothesis]]).
- Hildebrand's short-interval theorem for smooth numbers, as the preprint
  cites it in Section 7.

## Bears on

- [[../wiki/problems/primes/E1184/_index|Problem 1184]]: as for Theorem 1.1,
  with the saddle point $\alpha(x,y)\to1$, the theorem would give the asserted
  asymptotic for every fixed $\alpha<2$ (an observation made here; the preprint
  does not name the problem). Jake Weatherhead's preprint on Problem 685, in a
  file dated 14 July 2026, makes the same application of the theorem to the
  count of integers in an interval of length $k$ with a prime factor above $k$,
  which is $f(n-k,k)$ here, as the account shoonya's post of 2 April 2026 does
  with Theorem 1.1. No claim of priority is
  made for this short deduction. A search on
  2026-11-25 of the corpus's library and the problem's sources, the cached
  erdosproblems.com page and thread, arXiv, the formal-conjectures files, the
  community database teorth/erdosproblems and public repositories of AI-assisted
  work found no earlier statement of it for Problem 1184 itself; MathSciNet,
  zbMATH, books and the survey literature outside the library were not searched.
  The problem is not decided.
- [[../wiki/problems/factorials_binomials/E0685/_index|Problem 685]]: Jake
  Weatherhead's pending claim, recorded on the problem page, states that
  under the Riemann hypothesis the theorem reaches the asymptotic pointwise
  for $\sqrt n<k<n^{17/30}$. The problem is not decided.
