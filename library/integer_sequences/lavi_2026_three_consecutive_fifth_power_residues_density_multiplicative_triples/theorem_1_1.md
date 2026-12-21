---
name: integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/theorem_1_1
title: "Theorem 1.1: a completely multiplicative f into μ_3 or μ_5 is 1 at n, n+1 and n+2 for a set of n of positive lower density"
desc: |
  States that, for l = 3 or 5, every completely multiplicative function f
  into the l-th roots of unity equals 1 at n, n+1 and n+2 for a set of n of
  positive lower density, and that if f has infinite pretentious distance
  from every Dirichlet character, then for every value c and every fixed step
  h it equals c at n, n+h and n+2h for a set of n of positive lower density.
created: 2026-12-17T01:33:20Z
updated: 2026-12-17T06:07:29Z
---

***

## Statement

**Notation** (pp. 1--2). $\mathbb N=\{1,2,\ldots\}$ and
$\mu_\ell=\{z\in\mathbb C:z^\ell=1\}$. A function $f:\mathbb N\to\mu_\ell$ is
completely multiplicative when $f(ab)=f(a)f(b)$ for all $a,b\in\mathbb N$.
For $c\in\mu_\ell$, which the paper calls a "colour", and $h\in\mathbb N$,

$$T_{c,h}(f)=\{n\in\mathbb N:f(n)=f(n+h)=f(n+2h)=c\}.$$

The lower natural density of $E\subseteq\mathbb N$ is
$\underline d(E)=\liminf_{X\to\infty}|E\cap[1,X]|/X$. A Dirichlet character
modulo $q$ is a homomorphism from $(\mathbb Z/q\mathbb Z)^\times$ to the unit
circle, extended periodically to the integers and set to $0$ at the integers
not coprime to $q$; the character modulo one is the constant $1$. For
$g_1,g_2:\mathbb N\to\mathbb C$ bounded in modulus by one, the pretentious
distance up to $X$ is given by

$$\mathbb D(g_1,g_2;X)^2=\sum_{\substack{p\le X\\ p\text{ prime}}}
\frac{1-\operatorname{Re}\bigl(g_1(p)\overline{g_2(p)}\bigr)}p
\qquad\text{(display (1.1))},$$

and $\mathbb D(g_1,g_2;\infty)$ is its limit, which exists because the sum
does not decrease with $X$ and may be infinite.

**Theorem 1.1** (p. 2). Let $\ell\in\{3,5\}$ and let $f:\mathbb N\to\mu_\ell$
be completely multiplicative.

1. $\underline d(T_{1,1}(f))>0$.
2. If in addition $\mathbb D(f,\psi;\infty)=\infty$ for every Dirichlet
   character $\psi$ (display (1.2)), then $\underline d(T_{c,h}(f))>0$ for
   every $c\in\mu_\ell$ and every fixed $h\in\mathbb N$.

The paper adds (p. 2) that the density may depend on $f$, $c$ and $h$, and
that it asserts neither a limiting frequency nor an explicit lower bound
uniform in $f$. The hypothesis of the second part cannot be dropped: for
$f\equiv1$ the set $T_{c,h}(f)$ is empty for every $c\ne1$ and every $h$.

**Source.** Y. Lavi, *Three consecutive fifth-power residues and the density
of multiplicative triples*, Zenodo DOI 10.5281/zenodo.25309371, version 1
(dated 17 December 2026), 25 pp.; Theorem 1.1, p. 2, with the definitions on
pp. 1--2; proof, Sections 2 to 7, pp. 4--22. A preprint, not peer reviewed
(see the
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/_index|card]],
which names the edition read and the paper's statement of AI use).

**Read status.** Claims checked: the statement and the definitions it uses
were read clause by clause on the print. The proof was also read step by step,
by Claude Opus 5.5 and separately by Claude Fable 5.2, and no error was found;
that is the corpus's own reading, not a filed check or an outside review (the
card gives its limits), so the theorem is recorded as stated, not as verified
here. The statements of the three outside theorems listed under Dependencies,
and of the two that Proposition 2.2 uses, were compared with their arXiv
texts, and the paper applies them within their hypotheses; their proofs were
not read.

## Proof pointer

If $f$ is at finite distance from some character, only part 1 is claimed, and
a sieve proves it. If $f$ is at infinite distance from every character, the
paper proves part 2, which contains part 1.

*Finite distance* (Lemma 3.1, pp. 10--11). Let $\mathbb D(f,\chi;\infty)<\infty$
with $\chi$ modulo $Q$. Then $\chi^\ell$ is principal, since otherwise
$\mathbb D(1,\chi^\ell;X)^2$ would grow like $\log\log X$; as $\ell$ is odd,
$\chi(-1)=1$. The primes $p\nmid Q$ with $f(p)\ne\chi(p)$ have a convergent
sum of reciprocals; call them exceptional. Take a finite set $J$ of primes
that contains those dividing $Q$ and is so large that the exceptional primes
outside $J$ have reciprocal sum $\sigma<1/3$. Put $D_0=Q\prod_{p\in J}p$, fix a
multiple $t\ge2$ of $D_0$, and let $m=1+D_0n$. Then $m$, $t^\ell m-1$ and
$t^\ell m+1$ have no prime factor in $J$, and a union bound shows that for
$n\le N$ all but at most $3\sigma N+o(N)$ of the $n$ leave the three without
an exceptional prime factor. At these three numbers $f$ agrees with $\chi$,
their residues modulo $Q$ are $1,-1,1$, and $f(t^\ell)=1$, so $f=1$ at
$t^\ell m-1$, $t^\ell m$ and $t^\ell m+1$. This gives
$\underline d(T_{1,1}(f))\ge(1-3\sigma)/(t^\ell D_0)$.

*Infinite distance, preparation* (pp. 11--12). Since $\ell$ is prime, every
power $f^b$ with $1\le b<\ell$ also has infinite distance from every
character. Lemma 3.2 strengthens this to
$\inf_{|t|\le CX}\mathbb D(f^b,\psi(n)n^{it};X)\to\infty$ for every fixed
$\psi$ and $C\ge1$. Let $\chi$ modulo $Q$ be a character with
$\mathbb D(f,\chi;X)^2=o(\log\log X)$ if there is one, and the constant $1$
otherwise. In both cases the primes $p\nmid Q$ with $f(p)\ne\chi(p)$ have a
divergent sum of reciprocals (display (3.4)).

*A limiting law* (Section 4, pp. 12--15). Suppose
$\underline d(T_{c,1}(f))=0$ for some $c$. Along a sequence $X_i\to\infty$ the
set $T_{c,1}(f)$ has $o(X_i)$ members up to $X_i$. Cutting off the integers
below a suitable $Y_i=o(X_i)$ leaves intervals on which the set has
logarithmic frequency tending to zero. Sampling $n$ there with weight $1/n$
and recording both $(f(n+j))_{j\in\mathbb Z}$ and the residues of $n$ modulo
every integer gives, in the limit, a shift-invariant law $\nu$ on
$\mu_\ell^{\mathbb Z}\times\widehat{\mathbb Z}$. Write $M_{c'}(s)$ for the
$\nu$-probability that the values at $0$, $s$ and $2s$ all equal $c'$, so that
$M_c(1)=0$. Three facts are used later. First, with $x_h$ the value at place
$h$, $\int x_0^b\,\overline{x_h^b}\,d\nu=0$ for $1\le b<\ell$ and $h\ne0$
(display (4.2)). Second, $M_{c'}$ extends continuously from the positive
integers to $\widehat{\mathbb Z}$, with $M_{c'}(v)=M_{c'/\chi(v)}(1)$ at every
unit $v$ (display (4.5)). Third, by complete multiplicativity, the probability
that the start is divisible by $r$ and the values at $0$, $rs$ and $2rs$ all
equal $c$ is $M_{c/f(r)}(s)/r$ (display (4.6)).

*Passage to a connected group* (Section 5, pp. 15--18). On an ergodic
component of $\nu$ the factor generated by the eigenfunctions is a rotation on
$\widehat{\mathbb Z}\times H$ with $H$ compact, metrizable, connected and
abelian. Let $F_z(w)$ be the conditional probability of the color $c$ at
$(z,w)$. By (4.2), $\int_HF_z=1/\ell$ for almost every $z$, on almost every
component. Call a step $u=rv$, with $r\in\mathbb N$ and $v$ a unit of
$\widehat{\mathbb Z}$, permitted when $f(r)\chi(v)=1$. Proposition 5.1
(p. 16): for any countable collection of permitted steps, almost every
component has $\int_{r\widehat{\mathbb Z}}[F_z,F_{z+u},F_{z+2u}]\,dz=0$ for
each step of the collection, with the bracket of
[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/proposition_2_2|Proposition 2.2]].
The same holds with $z$ at the middle place. It follows from (4.5), (4.6) and
$M_c(1)=0$, after three-term averages are projected to the rotation (Lemma
5.2, p. 17).

*Enough permitted steps* (Section 6, pp. 19--20). A Haar-random
$\delta\in\widehat{\mathbb Z}$ is approximated by steps $u_j(\delta)$ of the
form $rv$. Lemma 6.1 (p. 19): the indicator that $u_j(\delta)$ is permitted
converges weakly in $L^2(\widehat{\mathbb Z})$ to the constant $1/\ell$. This
uses the divergence in (3.4) and the primality of $\ell$.

*The contradiction* (Section 7, pp. 20--22). Fix one good component. Along a
subsequence, the averages of $F_z$ over $z$ near $0$ have a weak limit $\Phi$
with integral $1/\ell$; put $S=\{\Phi>0\}$. Averaging the zero integrals over
the permitted steps gives
$[F_{-\delta},S,F_\delta]=[S,F_\delta,F_{2\delta}]=0$ for almost every $\delta$
(display (7.6)). Letting $\delta$ tend to $0$ along a suitable sequence, the
functions $F_\delta,F_{-\delta},F_{2\delta},F_{-2\delta}$ have weak limits
with integral $1/\ell$ that vanish outside $S$. The sets $A,B,C,D$ where these
limits are positive lie in $S$, have measure at least $1/\ell\ge1/5$ and
satisfy $[A,S,B]=[S,A,C]=[S,B,D]=0$, which Proposition 2.2 excludes. Hence
$\underline d(T_{c,1}(f))>0$ for every $c$. For a step $h$, multiplication by
$h$ maps $T_{c/f(h),1}(f)$ into $T_{c,h}(f)$, so
$\underline d(T_{c,h}(f))\ge\underline d(T_{c/f(h),1}(f))/h>0$ (p. 22).

The paper names three uses of the restriction $\ell\in\{3,5\}$ (p. 3):
oddness, for $\chi(-1)=1$; primality, for the bijective power maps on
$\mu_\ell$; and $1/\ell\ge1/5$, for Proposition 2.2.

## Dependencies

[[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/proposition_2_2|Proposition 2.2]]
of the paper, with what it depends on, and Lemmas 3.1, 3.2, 5.2, 6.1 and 7.1
and Proposition 5.1, which have no pages here. Outside
theorems used as stated in their sources:

- T. Tao, *The logarithmically averaged Chowla and Elliott conjectures for
  two-point correlations*, arXiv:1509.05422, Corollary 1.5 (the paper's
  Theorem B, p. 13), for display (4.2);
- T. Tao and J. Teräväinen, *The structure of logarithmically averaged
  correlations of multiplicative functions, with applications to the Chowla
  and Elliott conjectures*, arXiv:1708.02610, Theorem 1.2 (the paper's
  Theorem C, p. 14), for display (4.5);
- O. Klurman, A. P. Mangerel and J. Teräväinen, *On Elliott's conjecture and
  applications*, arXiv:2304.05344, Lemma 5.1 (Lemma 6.1 of the published
  version, by the paper's reference [12]), for Lemma 3.2 (p. 11).

The paper also uses the prime number theorem in arithmetic progressions
(p. 10), a triangle inequality of Granville and Soundararajan (p. 12), and
known results of ergodic theory: the ergodic decomposition, the Halmos--von
Neumann representation, the van der Corput theorem and the equidistribution of
a group rotation (pp. 15--18). The truncation in Section 4 follows an argument
of Tao and Teräväinen (p. 12). None of the three papers listed is held in this
library.

## Bears on

- [[../wiki/problems/integer_sequences/E0436/_index|Problem 436]]: part 1 with
  $\ell=5$ gives
  [[integer_sequences/lavi_2026_three_consecutive_fifth_power_residues_density_multiplicative_triples/corollary_1_2|Corollary 1.2]],
  the finiteness of $\Lambda(5,3)$, which is the case $k=5$ of the second
  question. The positive density is more than the problem asks. For $\ell=3$
  the problem's question was settled before, by the value
  $\Lambda(3,3)=23532$. The theorem says nothing for odd $k\ge7$.
