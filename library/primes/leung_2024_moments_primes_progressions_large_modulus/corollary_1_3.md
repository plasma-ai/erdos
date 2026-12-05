---
name: primes/leung_2024_moments_primes_progressions_large_modulus/corollary_1_3
title: "Corollary 1.3 (p. 4): under a uniform prime k-tuple conjecture, the least prime of a class mod q is exponentially distributed"
desc: |
  Leung's corollary that, under his uniform q-variant of the prime k-tuple
  conjecture, the proportion of reduced classes a mod q whose least prime is
  at most t phi(q) log q tends to 1 - e^{-t} for each fixed t > 0.
created: 2026-12-05T02:37:23Z
updated: 2026-12-05T02:37:23Z
---

***

**Source.** Corollary 1.3 and Remark 1.1, p. 4, with Conjecture 1.1, p. 2,
of S.-K. Leung, *Moments of primes in progressions to a large modulus*,
arXiv:2402.07941v2 (Forum Math., published online 9 July 2025), as
identified on the
[[primes/leung_2024_moments_primes_progressions_large_modulus/_index|source card]].

## Statement

Setting (pp. 3–4). For $(a,q)=1$, $p(q,a)$ is the least prime congruent to $a$
modulo $q$, and $\Lambda$ is the von Mangoldt function.

**Hypothesis: Conjecture 1.1** (p. 2), the paper's uniform $q$-variant of the
Hardy–Littlewood prime $k$-tuple conjecture. Let $k,q,D,N\ge1$ be integers with
$\phi(q)\le N/\log N$ and $D\le N$, and let $\mathcal D\subseteq[1,D]$ be a set
of $k$ distinct multiples of $q$. Then for every $1\le x\le N$, with an
absolute constant $0<\delta<1/2$,

$$
\sum_{\substack{1\le n\le x\\(n,q)=1}}\ \prod_{d\in\mathcal D}\Lambda(n+d)
=\mathfrak S(\mathcal D;q)\,\#\{1\le n\le x:(n,q)=1\}
+O_{k,\delta}(N^{1-\delta}),
$$

where, with $v_p(\mathcal D)$ the number of classes modulo $p$ that
$\mathcal D$ meets,

$$
\mathfrak S(\mathcal D;q)
=\Bigl(\frac{\phi(q)}{q}\Bigr)^{-k}
\prod_{p\nmid q}\Bigl(1-\frac1p\Bigr)^{-k}
\Bigl(1-\frac{v_p(\mathcal D)}{p}\Bigr).
$$

**Corollary 1.3** (p. 4). Assume Conjecture 1.1, and let $t>0$ be a fixed
real number. Then, $a$ running over the reduced residues modulo $q$,

$$
\lim_{q\to\infty}\frac{1}{\phi(q)}
\#\{a\bmod q:\ p(q,a)\le t\,\phi(q)\log q\}=1-e^{-t}.
$$

In particular the mean of $p(q,a)$ over the reduced residues is
$(1+o(1))\phi(q)\log q$.

**Remark 1.1** (p. 4) recalls that Erdős proved unconditionally (1949,
Theorem 2) that the $\liminf$ of the same proportion is positive for each
fixed $t>0$.

## Proof pointer

The paper calls the corollary a direct consequence of Theorem 1.2 (p. 3;
proof in Section 5, pp. 19–21). A sketch written here: Theorem 1.2 shows that,
for $\phi(q)\asymp N/\log N$, the moments of $\pi(N;q,a)$ over the reduced
classes are those of a Poisson variable with mean $N/(\phi(q)\log N)$, up to
$O(\log\log N/\log N)$. Take $N=t\phi(q)\log q$, so that the mean tends to $t$;
the method of moments makes the proportion of classes holding no prime up to
$N$ tend to $e^{-t}$, and a class holds a prime up to $N$ exactly when
$p(q,a)\le N$. The proof of Theorem 1.2 expands the $k$-th power of
$\pi(N;q,a)$ through Stirling numbers of the second kind into counts of
$j$-tuples of primes in one class, writes each tuple as $n+d_1,\ldots,n+d_j$
with every $d_i$ a multiple of $q$, applies Conjecture 1.1, and averages the
singular series along the progression (Lemma 5.1).

## Read status

**Read status.** Claims checked: Conjecture 1.1, Corollary 1.3 and Remark 1.1
were read clause by clause on the page images of arXiv v2 (pp. 2 and 4).
Theorem 1.2 and the proof in Section 5 were read in the PDF's text layer for
their structure only; no step was checked. Nothing here is independently
reviewed.

## Dependencies

- Conjecture 1.1, an unproved hypothesis, assumed throughout.
- Theorem 1.2 of the same paper.

## Bears on

- [[../wiki/problems/integer_sequences/E0971/_index|Problem 971]]: the
  problem asks for $c>0$ such that, for all large $d$, $\gg\phi(d)$ reduced
  residues $a$ have $p(a,d)>(1+c)\phi(d)\log d$. With $t=1+c$ the corollary
  gives, under Conjecture 1.1, that the proportion of such residues tends to
  $e^{-(1+c)}$ for every fixed $c>0$: the answer yes, conditionally, and with
  the limiting proportion. The paper does not name the problem.
