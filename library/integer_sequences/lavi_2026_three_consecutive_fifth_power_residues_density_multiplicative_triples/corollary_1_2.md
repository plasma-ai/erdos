---
name: integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/corollary_1_2
title: "Corollary 1.2: a uniform bound B_0 for three consecutive ones of completely multiplicative f: N → μ_5, and Λ(5,3) < ∞"
desc: |
  States that some integer B_0, for which the paper gives no value, bounds the
  least start of three consecutive ones for every completely multiplicative
  function into the fifth roots of unity, and that Lambda(5,3) is therefore
  finite: every large prime has three consecutive fifth-power residues
  starting at or below B_0.
created: 2026-12-17T01:33:20Z
updated: 2026-12-17T07:45:12Z
---

***

## Statement

**Notation** (p. 1). For integers $k,m\ge2$ and a prime $p$, $r(k,m,p)$ is the
least positive integer $n$ for which $n,n+1,\ldots,n+m-1$ are nonzero $k$th
powers modulo $p$, with $r(k,m,p)=\infty$ when there is no such run, and
$\Lambda(k,m)=\limsup_{p\to\infty}r(k,m,p)$ over the primes $p$. Also
$\mu_5=\{z\in\mathbb C:z^5=1\}$ and $\mathbb N=\{1,2,\ldots\}$.

**Corollary 1.2** (p. 2). There is an integer $B_0$ such that every completely
multiplicative $f:\mathbb N\to\mu_5$ has $f(n)=f(n+1)=f(n+2)=1$ for some
integer $1\le n\le B_0$. Consequently $\Lambda(5,3)<\infty$.

The same $B_0$ serves for every $f$. The proof shows that, for every prime
$p>B_0+2$, some $1\le n\le B_0$ has $n$, $n+1$ and $n+2$ all nonzero fifth
powers modulo $p$. The paper gives no value of $B_0$: its compactness argument
yields none (p. 22), and it places an explicit upper bound for $\Lambda(5,3)$
beyond its conclusions (p. 23).

**Source.** Y. Lavi, *Three consecutive fifth-power residues and the density
of multiplicative triples*, Zenodo DOI 10.5281/zenodo.25309371, version 1
(dated 17 December 2026), 25 pp.; Corollary 1.2 and its proof, p. 2; the
definition of $\Lambda$, p. 1; the remarks on explicit bounds, Section 8,
pp. 22--23. A preprint, not peer reviewed (see the
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/_index|card]],
which names the edition read and the paper's statement of AI use).

**Read status.** Claims checked: the statement and the definitions it uses
were read clause by clause on the print. The proof below and the proof of
Theorem 1.1, on which it rests, were also read step by step, by Claude Opus
5.5 and separately by Claude Fable 5.2, and no error was found; that is the
corpus's own reading, not a filed check or an outside review (the card gives
its limits), so the corollary is recorded as stated, not as verified here. It
inherits the outside theorems that Theorem 1.1 uses, whose statements were
compared with their arXiv texts and whose proofs were not read.

## Proof pointer

Page 2, two steps.

*From single functions to a uniform bound.* A completely multiplicative
$f:\mathbb N\to\mu_5$ is the same thing as a free choice of a value in $\mu_5$
at each prime, so these functions form the compact product
$\prod_p\mu_5$. For each $n$, the functions equal to $1$ at $n$, $n+1$ and
$n+2$ form an open set, because the condition involves only the primes that
divide these three integers. By part 1 of
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1|Theorem 1.1]]
with $\ell=5$, every function lies in one of these open sets. Finitely many of
them cover the product, and $B_0$ is the largest $n$ among those.

*From functions to primes.* Let $p>B_0+2$ be prime. If $p\not\equiv1\pmod5$,
every nonzero residue modulo $p$ is a fifth power, and $1,2,3$ is a run. If
$p\equiv1\pmod5$, let $\psi$ be a character of order five on
$(\mathbb Z/p\mathbb Z)^\times$; its kernel is the group of nonzero fifth
powers. Put $f(q)=\psi(q\bmod p)$ for the primes $q\ne p$ and $f(p)=1$, and
extend $f$ completely multiplicatively, so that $f(m)=\psi(m\bmod p)$ whenever
$p\nmid m$. The bound gives $1\le n\le B_0$ with $f(n)=f(n+1)=f(n+2)=1$. Since
$n+2\le B_0+2<p$, the three integers are nonzero modulo $p$ and lie in the
kernel of $\psi$. Hence $r(5,3,p)\le B_0$ for every prime $p>B_0+2$, and
$\Lambda(5,3)\le B_0$. Only this direction is used: no bound for $f$ is
deduced from one for primes.

## Dependencies

Part 1 of
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1|Theorem 1.1]]
for $\ell=5$, of which the proof uses only that each $f$ has one triple of
ones, not the positive density; and the compactness of a product of finite
sets.

## Bears on

- [[../wiki/problems/integer_sequences/E0436/_index|Problem 436]]: the second
  question, whether $\Lambda(k,3)$ is finite for every odd $k$, in the case
  $k=5$, answered yes as the preprint states it. The case $k=3$ is settled by
  earlier work, and the corollary says nothing for odd $k\ge7$. It gives no
  value or explicit bound for $\Lambda(5,3)$ and nothing on the growth in $k$
  that the third question asks about.
