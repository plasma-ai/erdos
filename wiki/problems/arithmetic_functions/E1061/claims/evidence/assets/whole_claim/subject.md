# Problem 1061

Frozen 2026-12-22T03:43:50Z.
The supplied verification.md is docs/verification.md. The selected paths,
sections and print pages below delimit the subject. Links are identifiers.

## Problem and formulation

wiki/problems/arithmetic_functions/E1061/_index.md, Statement and Statement (modified)

**Statement.** How many solutions are there to

$$
\sigma(a)+\sigma(b)=\sigma(a+b)
$$

with $a+b\leq x$, where $\sigma$ is the sum of divisors function? Is it $\sim
cx$ for some constant $c>0$?

**Statement (modified).** How many solutions are there to

$$
\sigma(a)+\sigma(b)=\sigma(a+b)
$$

with $a+b\leq x$, where $\sigma$ is the sum of divisors function? Is it
$\sim cx$ for some constant $c>0$, or of higher order?

The historical comparison is R. K. Guy, *Unsolved Problems in Number
Theory*, 3rd ed., Springer (2004), B15, p. 105, PDF p. 123, final
paragraph. The supplied image of that paragraph is identified by
[the book and edition](https://doi.org/10.1007/978-0-387-26677-0).
The first sentence there uses $q+r<x$ and includes nonprimitive
solutions. The subsequent density question and the earlier question
about primitive solutions are separate from the two Statements above.

## Claim and consequences

wiki/problems/arithmetic_functions/E1061/claims/2026_06_24_li.md, Claim and Depends on

**Claim.** Let $S(x)$ count the ordered pairs $(a,b)$ of positive integers
with $a+b\le x$ and $\sigma(a)+\sigma(b)=\sigma(a+b)$. For every fixed $R>0$,

$$
\lim_{x\to\infty}\frac{S(x)}{x(\log x)^{R}}=\infty
$$

(Theorem 1.1 of the preprint, the first link, dated June 24, 2026). So $S(x)$
is not asymptotic to $cx$ for any constant $c$, which answers the yes-or-no
question of [[problems/arithmetic_functions/E1061/_index|Problem 1061]] no; in
Guy's formulation (B15), which asks whether the count is $cx+o(x)$ or of
higher order, the count is of higher order. The preprint's Remark 1.2 notes
that there are no solutions with $a=b$, since $\sigma(2m)>2\sigma(m)$, so the
unordered count is exactly $S(x)/2$ and the conclusion does not depend on
whether the problem counts ordered or unordered pairs. The result is a lower
bound: no asymptotic for $S(x)$ is claimed. The construction starts from three
integers of equal abundancy index $\sigma(n)/n$ and reduces the identity to
two equations in six primes, which a linear change of variables places on a
split quadric; a three-parameter rational ruling of the quadric gives many
affine systems of six linear forms, an exact lattice-index computation and an
elementary parameter sieve in codimension two prepare them, and Bienvenu's
higher-dimensional Siegel–Walfisz theorem, the only deep theorem the preprint
uses as a black box, supplies prime points on the planes uniformly. The cores
$(u,v)$ of Theorem 1.3, the two-height core estimate that drives the count,
are not solutions, but $(3600u,3600v)$ are: the fixed multiplier $3600$ is
deliberately not coprime to them. Multiplying such a solution by any $g$
coprime to $3600uv(u+v)$ gives another solution, since $\sigma(g)$ factors out
of all three divisor sums, and counting these multiples over about $\log x$
disjoint shells $c_0Y_j\le u+v\le Y_j$ at geometrically spaced scales
$Y_j=\chi^j$ ($\chi>1/c_0$) gives $S(x)\gg_\kappa x(\log x)^{3\kappa-5}$ for
every $\kappa>0$, hence the stated growth (Section 9).

**Depends on.** No page of this wiki.

## Mathematical content of the source card and result pages

library/arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/_index.md, mathematical summary

Theorem 1.1 claims that S(x), the number of ordered pairs (a,b) with a+b <= x
and sigma(a)+sigma(b) = sigma(a+b), satisfies S(x)/(x (log x)^R) -> infinity for
every fixed R > 0, so in particular S(x) is not asymptotic to cx and Erdős
Problem 1061 is answered in the negative extreme. The construction fixes
(K, M, N) = 3600(15, 31, 508), three integers with the common abundancy index
sigma(n)/n = 806/225 (2.1): if six distinct primes p_1, ..., p_6 > 127 satisfy
the two equations (2.2)-(2.3), then a = K p_1 p_2 and b = M p_3 p_4 satisfy the
identity, with a + b = N p_5 p_6. A linear change of variables turns (2.2)-(2.3)
into the split quadric 15 y_1 y_2 + 31 y_3 y_4 + 462 y_5 zeta = 0 (3.1). Planes
on this quadric, rational in three parameters, carry six affine linear forms in
two variables (3.2)-(3.7); after an exact lattice-index computation and an
elementary sieve over the parameters in codimension two, Bienvenu's
higher-dimensional Siegel-Walfisz theorem gives prime values of all six forms
uniformly on the retained planes. The cores (u,v) so produced are not solutions,
but (3600u, 3600v) are (Sections 2 and 8); the fixed multiplier 3600 is not
coprime to the cores. Multiplying such a solution by any g coprime to
3600uv(u+v) gives another solution, and counting these multiples over
geometrically spaced scales gives the stated growth (Section 9). Theorem 1.3,
the two-height core theorem, is the quantitative engine: there is an absolute
constant c_0 in (0,1) such that for every kappa > 0, with constants c_kappa > 0,
Y_kappa, Q_kappa and Z_kappa depending on kappa, whenever Y >= Y_kappa,
Q_kappa <= Q <= (log Y)^kappa and Z_kappa <= Z <= (log Y)^kappa there are at
least c_kappa Y Q^2 Z (log Y)^{-6} coprime ordered pairs (u,v) with
c_0 Y <= u+v <= Y that satisfy the identity after multiplication by 3600 but
not before. Remark 1.2 records that there are no diagonal solutions, so the
unordered count is exactly S(x)/2. The only deep theorem used as a black box is
Bienvenu's Proposition 2.1 (Green-Tao linear-forms method plus
Mobius-nilsequence and inverse-theorem machinery), specialized in Section 7.

### theorem_1_1.md

Setting (p. 1). $\sigma(n)=\sum_{e\mid n}e$, and
$S(x)=\#\{(a,b)\in\mathbb N^2:a+b\le x,\ \sigma(a)+\sigma(b)=\sigma(a+b)\}$,
with $\mathbb N=\{1,2,3,\ldots\}$; ordered pairs are counted throughout.

**Theorem 1.1** (p. 1). For every fixed $R>0$,

$$
\lim_{x\to\infty}\frac{S(x)}{x(\log x)^R}=+\infty .
$$

In particular $S(x)\not\sim cx$ for every finite $c>0$.

**Bound (9.3)** (p. 22). For every fixed $\kappa>0$,
$S(x)\gg_\kappa x(\log x)^{3\kappa-5}$; Theorem 1.1 follows by taking a fixed
$\kappa>(R+5)/3$. The conclusion (Section 10, p. 23) restates this bound and
the limit.

The paper's ordered and unordered conventions are recorded on
[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/remark_1_2|Remark 1.2]]:
there are no solutions with $a=b$, so the unordered count is $S(x)/2$ and
Theorem 1.1 holds for it as well.

## Proof pointer

Section 9 (p. 22). Each core $(u,v)$ from
[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_3|Theorem 1.3]],
with $h=u+v$, gives the ordered solution $(3600u,3600v)$, and so does
$(3600gu,3600gv)$ for every $g$ coprime to $\operatorname{rad}(3600uvh)$,
since $\sigma(g)$ then factors out of all three divisor sums. The prime
divisors of $3600uvh$ are $2,3,5,31,127$ and six primes, so a positive
proportion of all $g\le X$ qualify, and the multiplier families of distinct
coprime cores are disjoint (compare greatest common divisors). Summing over
geometrically spaced scales $Y_j$ between $x^{1/2}$ and a constant multiple of
$x$, with $Q_j=Z_j=\lfloor\frac13(\log Y_j)^\kappa\rfloor$ in Theorem 1.3,
each of the $\asymp\log x$ scales contributes
$\gg_\kappa x(\log Y_j)^{3\kappa-6}$ ordered solutions, which gives (9.3).

## Dependencies

[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_3|Theorem 1.3]],
and through it the paper's one external input, Bienvenu's uniform
higher-dimensional Siegel-Walfisz theorem (the paper's reference [1],
Proposition 2.1).

## Bears on

- [[../wiki/problems/arithmetic_functions/E1061/_index|Problem 1061]]: the
  problem asks how many solutions of $\sigma(a)+\sigma(b)=\sigma(a+b)$ have
  $a+b\le x$, and whether the count is $\sim cx$ for some $c>0$. Theorem 1.1
  asserts that the count exceeds $x(\log x)^R$ for every fixed $R>0$, which,
  if the theorem holds, answers the second question no. It gives a lower bound
  only and does not determine the order of growth.

### remark_1_2.md

**Remark 1.2** (Ordered and unordered conventions, p. 1). The identity
$\sigma(a)+\sigma(b)=\sigma(a+b)$ has no solution with $a=b$: for
$m=2^vm_0$ with $m_0$ odd, the odd part cancels and

$$
\frac{\sigma(2m)}{\sigma(m)}=\frac{\sigma(2^{v+1})}{\sigma(2^v)}
=\frac{2^{v+2}-1}{2^{v+1}-1}>2,
$$

so $\sigma(2m)\neq2\sigma(m)$. Hence the solutions split into pairs
$(a,b)$, $(b,a)$ with $a\neq b$, and the number of unordered solutions with
$a+b\le x$ is exactly $S(x)/2$, where $S(x)$ counts ordered pairs as on
[[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_1|Theorem 1.1]].

## Bears on

- [[../wiki/problems/arithmetic_functions/E1061/_index|Problem 1061]]: the
  remark shows that counting ordered or unordered solutions changes the count
  by exactly a factor $2$, so any answer to whether the count is $\sim cx$ is
  the same under either convention.

### theorem_1_3.md

A *reduced core* is an ordered coprime pair $(u,v)$ (p. 2).

**Theorem 1.3** (Two-height core theorem, p. 2). There is an
absolute constant $c_0$ with $0<c_0<1$ and the following property. For every
$\kappa>0$, there exist constants

$$
c_\kappa>0,\qquad Y_\kappa\ge3,\qquad Q_\kappa\ge1,\qquad Z_\kappa\ge100
$$

such that, whenever

$$
Y\ge Y_\kappa,\qquad Q_\kappa\le Q\le(\log Y)^\kappa,\qquad
Z_\kappa\le Z\le(\log Y)^\kappa,
$$

there are at least

$$
c_\kappa\frac{YQ^2Z}{(\log Y)^6}
$$

distinct ordered pairs $(u,v)\in\mathbb N^2$ satisfying

$$
(u,v)=1,\qquad c_0Y\le u+v\le Y,\qquad
\sigma(3600u)+\sigma(3600v)=\sigma(3600(u+v)),
$$

but

$$
\sigma(u)+\sigma(v)\neq\sigma(u+v).
$$

The pairs produced have the shape (pp. 20-21) $u=15p_1p_2$, $v=31p_3p_4$,
$u+v=508p_5p_6$, with $p_1,\ldots,p_6$ pairwise distinct primes exceeding
$127$.

**The coefficient triple** (Section 2, p. 3). With
$(K,M,N)=(54000,111600,1828800)=3600(15,31,508)$ the paper records
$\sigma(K)/K=\sigma(M)/M=\sigma(N)/N=806/225$ (2.1). If six pairwise distinct
primes $p_1,\ldots,p_6>127$ satisfy

$$
15p_1p_2+31p_3p_4=508p_5p_6 \quad(2.2),\qquad
15(p_1+p_2)+31(p_3+p_4)-508(p_5+p_6)=462 \quad(2.3),
$$

then $a=Kp_1p_2$ and $b=Mp_3p_4$ have $a+b=Np_5p_6$ and
$\sigma(a)+\sigma(b)=\sigma(a+b)$.

**Why 3600 is needed** (p. 21). For such a core, with $h=u+v$, the paper
computes the discrepancy (8.13)

$$
\sigma(u)+\sigma(v)-\sigma(h)=-\tfrac{88}{5}p_3p_4-\tfrac{416}{5}p_5p_6
+24(p_1+p_2+1)+32(p_3+p_4+1)-896(p_5+p_6+1),
$$

which is negative on the region used, while Section 2 gives
$\sigma(3600u)+\sigma(3600v)=\sigma(3600h)$. The paper says this clause is not
needed for the lower bound on $S(x)$.

## Proof pointer

Sections 3 to 8 (pp. 3-21). A linear change of variables turns (2.2)-(2.3)
into the split quadric $15y_1y_2+31y_3y_4+462y_5\zeta=0$ (3.1, p. 3), whose
planes, rational in three parameters $(\alpha,\beta,\gamma)$, carry six affine
linear forms in two variables (3.2)-(3.7, p. 4). The paper computes the exact
index of the integral points on each plane (Lemma 4.2, p. 6), sieves the
parameters (Lemma 5.1 and Proposition 5.3), checks local admissibility
(Section 6), and applies its specialization of Bienvenu's theorem
(Propositions 7.1 and 7.2) to get $\gg_\kappa T^2/(q^2(\log T)^6)$ prime points
on each retained plane. Section 8 sums over the planes, discards coordinate
collisions and plane overlaps, and divides by the at most $8$ orderings within
the three prime pairs to reach the count (8.11), p. 21.

## Dependencies

External input named by the paper: Bienvenu's prime-supported uniform
higher-dimensional Siegel-Walfisz theorem (the paper's reference [1],
Proposition 2.1), resting on the Green-Tao linear-forms method and the
Möbius-nilsequence and inverse-theorem machinery; the paper states and proves
the specialization it uses in Section 7.

## Bears on

- [[../wiki/problems/arithmetic_functions/E1061/_index|Problem 1061]]: the
  theorem is the quantitative input to
  [[arithmetic_functions/li_2026_resolution_erdos_problem_1061_sum_divisors/theorem_1_1|Theorem 1.1]];
  each pair it counts gives the solution $(3600u,3600v)$ of
  $\sigma(a)+\sigma(b)=\sigma(a+b)$ with $a+b\le3600Y$. With $Q$ and $Z$ of
  order $(\log Y)^\kappa$ it gives $\gg_\kappa Y(\log Y)^{3\kappa-6}$ such
  solutions with $a+b\le3600Y$,
  and Theorem 1.1 uses multiples of them to get its bound.

## Written proof

Eric Li, *A resolution of Erdős Problem 1061 on the sum-of-divisors function*,
[arXiv:2606.25849v1](https://arxiv.org/abs/2606.25849v1), 24 June 2026.
The proof in [Li v1](https://arxiv.org/pdf/2606.25849v1) covers
§§2–10 and Appendix A. The supplied pages were p. 1 and pp. 3–25.
The mathematical excerpts for p. 2 came from the
[author's v1 source](https://arxiv.org/src/2606.25849v1),
`erdos1061_public_v15.tex`, lines 137–183 and 190–211. Their contents
are restated here.

The ordered coprime pairs of Theorem 1.3, stated above, are reduced
cores. Multiplication by 3600 makes them solutions. The deep input
cited is Bienvenu, Proposition 2.1, specialized in §7. Its background
includes the work of Green and Tao and of Green, Tao and Ziegler.
The preprint mentions Pollack and Pomerance for context and OEIS
A110177 for fixed sums. The lattice, local and sieve deductions are
part of the proof. The prime-pattern threshold is qualitative.

Positive integers start at 1. The primes start at 2. The arithmetic
functions are Euler's totient, the Möbius function, the number of
distinct prime divisors and their product. The parameters $Y,Q,Z,T$
are positive reals, and $q,A,B,C$ and the lattice variables are
integers. Counts in half-open boxes allow the indicated rounding
errors. Fix $W$ in (4.1), then $M_0$ in Lemma 5.1, then the prime
cutoff $P$, then $Z_0$ and then $q_0$. The thresholds
$Q_\kappa,Z_\kappa,Y_\kappa$ may depend on $\kappa$ and are uniform
over the stated ranges.

## Outside theorem

Pierre-Yves Bienvenu, *A higher-dimensional Siegel–Walfisz theorem*,
Acta Arithmetica 179 (2017), no. 1, 79–100,
[DOI 10.4064/aa8600-10-2016](https://doi.org/10.4064/aa8600-10-2016).
The [journal print](https://www.impan.pl/shop/publication/transaction/download/product/92171)
is the reference for the statements. PDF pages 1–6 correspond to print pp. 79–84.

* Pages 79–80 define $\Lambda_q(n)=q\,1_{(n,q)=1}/\varphi(q)$,
  $\beta_\infty=\operatorname{Vol}(K\cap\Psi^{-1}(\mathbb R_+^t))$
  and $\beta_p=\mathbb E_{a\in(\mathbb Z/p\mathbb Z)^d}
  \prod_{i=1}^t\Lambda_p(\psi_i(a))$.
* Definition 1.1, p. 80, treats affine-linear systems
  $\Psi=(\psi_i)_{i=1}^t:\mathbb Z^d\to\mathbb Z^t$, $d,t\ge2$.
  Finite complexity means no form belongs to the affine-linear span
  of another. Admissibility also requires every $\beta_p\ne0$.
  The size is $(\log N)^{-B}(\sum_i |\psi_i(0)|/N+
  \sum_{i,j}|\dot\psi_i(e_j)|)$ with the linear part evaluated on
  the standard basis. A prime is exceptional if two distinct forms
  are affinely related modulo it.
* Lemma 1.2, p. 81, gives $\beta_p=1+O_{d,t}(p^{-2})$ away from
  exceptional primes, and convergence and nonvanishing of the product
  for an admissible system.
* Page 83 gives the asymptotic conventions. Proposition 2.1, p. 84,
  uses $\Lambda'=1_{\mathbb P}\log$. For an admissible system of
  size $\|\Psi\|_{N,B}\le L$ and a convex body $K\subset[-N,N]^d$
  satisfying $\operatorname{Vol}(K)\gg N^d\log^{-A}N$ and
  $\Psi(K)\subset([N^{9/10},\infty))^t$, it states
  $$
  \sum_{n\in\mathbb Z^d\cap K}\prod_{i=1}^t\Lambda'(\psi_i(n))
  =\beta_\infty\prod_p\beta_p\,(1+o_{d,t,A,B,L}(1)).
  $$

Li cites these results in §§6–7. The author's Propositions 7.1 and
7.2 form part of the submitted proof. The journal paper is supplied
in full so that its statements, conventions and any relevant context
can be checked in the original. The historical, fixed-sum and
background literature cited in §1 is distinct from this premise.
