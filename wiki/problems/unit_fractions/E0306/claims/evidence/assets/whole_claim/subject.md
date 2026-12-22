# Written Subject for Problem 306

Frozen 2026-12-22 03:23:59 UTC. The source is the September paper of
Shisheng Li.
The mathematical inputs below concern the written argument alone.
There are no native L-claim premises or external computational inputs.

## wiki/problems/unit_fractions/E0306/_index.md

**Statement.** Let $a/b\in \mathbb{Q}_{>0}$ with $b$ squarefree. Are there
integers $1<n_1<\cdots<n_k$, each the product of two distinct primes, such that

$$
\frac{a}{b}=\frac{1}{n_1}+\cdots+\frac{1}{n_k}?
$$

**Formulation.** The statement is erdosproblems.com's (page last edited 21 June
2026). The denominators are semiprimes with two distinct prime factors (the
formal file writes $\omega(n_i)=2$ and $\Omega(n_i)=2$), and $b$ squarefree
is necessary, since a square factor of $b$ cannot divide a common
denominator that is a product of distinct primes. The case $b=1$ (every
natural number) is a special case; the erdosproblems.com commentary reports the
analogous statement for denominators with three distinct prime factors,
which is a different denominator class.

## wiki/problems/unit_fractions/E0306/claims/2026_09_26_li.md

**Claim.** Every positive rational $a/b$ with $b$ squarefree is a finite
sum of distinct unit fractions whose denominators are each the product of
two distinct primes: the whole statement of
[[problems/unit_fractions/E0306/_index|Problem 306]], answered yes. This is
the theorem of the preprint Unit fractions with semiprime denominators: an
elementary proof of Erdős Problem #306, arXiv:2609.32140, v1 of 26
September 2026, 13 pages, by Shisheng Li.

**Route (as the abstract and the claim's summary describe it).** After a
reduction to small targets, the proof takes a single complete bipartite
graph whose two sides are the set of primes in $(y^2,2y^2]$ together with
$2$ and the primes dividing $b$, and a tuned initial segment of the primes
in $(y^8,y^9]$; the denominators are the edges $pq$. The number of subgraphs
whose reciprocal sum is congruent to $a/b$ modulo $1$ is written as a finite
Fourier sum over frequencies indexed by the two sides. The small integer
frequencies give a positive main term, and every other frequency is
negligible by a divisor-counting bound and a form of the Chinese remainder
theorem without wrap-around; since the total reciprocal mass is small, a
subgraph with the right residue has sum exactly $a/b$. Chebyshev-type bounds
are the only facts about primes the proof uses.

## Written Argument

Shisheng Li, *Unit fractions with semiprime denominators: an elementary proof
of Erdős Problem #306*,
[arXiv:2609.32140v1](https://arxiv.org/abs/2609.32140v1),
26 September 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
The following restatement and locators replace the TeX passages from
[erdos306.tex](https://arxiv.org/src/2609.32140v1), lines 17–19, 43–47,
52–63 and 107–424. These cover the notation, Theorem 1.1 (p. 1), the
outline in §1 and the proof in §§2–9 (pp. 4–12).

- Theorem 1.1 gives the affirmative answer above. Theorem 3.1 (p. 5)
  treats $0<\tau=a/b\le1/400$ for every sufficiently large integer $y$
  depending on $b$. Each denominator is $vu$ for primes
  $v\le 2y^2<y^8<u\le y^9$. For any reduced target choose a prime
  $q\nmid ab$ large enough to use this result on $a/(bq)$, then add
  $q$ representations with disjoint intervals for the larger prime.
- Lemma 2.1 and Corollary 2.2 (pp. 4–5) bound the prime product by
  $4^x$ for $x\ge2$, give at least $x/(7\log x)$ primes in $(x/2,x]$
  eventually and hence reciprocal mass at least $1/50$ in $(y^8,y^9]$.
- Lemma 4.1 and Proposition 4.2 (p. 6) use the graph in the Route.
  Write $V$ for the small primes on the first side, $U$ for the prefix
  on the second, $A$ for the products $vu$, and $H_V=\sum_{v\in V}1/v$.
  Half the reciprocal sum, $\mu$, satisfies $0\le\tau-\mu\le H_V/(2y^8)$,
  $\mu\ge\tau/2$ and $|U|\ge\tau y^8/H_V$. A subset with sum congruent
  to $\tau$ modulo one must represent it exactly since $2\mu\le1/2$.
- Sections 5–6, equations (2)–(4), count such subsets by a normalized
  Fourier sum modulo $L=\prod_{p\in V\cup U}p$. Its frequencies correspond
  bijectively to pairs of residue vectors on the two sides of the graph.
  Proposition 7.1 (pp. 8–9) bounds the contribution of $|h|\le y^7$
  from below by $1/L$ by pairing opposite frequencies.
- Lemmas 8.1–8.4 (pp. 9–11) control the absolute cosine products in a
  column. For fixed residues on $V$, at most one residue modulo $u$
  gives a product above $\exp(-|W|\delta^2/8)$, with $W$ the primes
  in $(y^2,2y^2]$ and $\delta=1/(400\log y)$. If all the phases of
  one column are within $1/(8y^2)$ of integers, the residues on $V$
  come from one integer $M$ with $|M|\le y^7/4$.
- Proposition 9.1 and the proof of Proposition 4.2 (pp. 11–12) bound
  the sum of absolute coefficients for $|h|>y^7$ by $1/2$ before
  division by $L$. The proportion of successful subsets is at least
  $1/(2L)$. The outline also discusses replacing the interval for
  the larger primes by $(y^{2k},y^{2k+2\lambda}]$ for fixed $k>3$,
  $0<\lambda<1$, with adjusted constants.

## Prime Bounds in Lemma 2.1

The five displays are identified by equation number and restated below.
The dates for the three online copies are 2026-12-22 UTC.

**Erd32, reference 3.** P. Erdős, *Beweis eines Satzes von Tschebyschef*,
Acta Sci. Math. (Szeged) 5 (1932), pp. 194–198.
[Page 195](https://users.renyi.hu/~p_erdos/1932-01.pdf#page=2), §§1–2.
The letters $a,b$ denote natural numbers and $p$ ranges over primes.
Equation (1) gives $\prod_{a<p\le 2a}p<2^{2(a-1)}$ for $a\ge5$.
Equation (3) gives $\prod_{10<p\le b}p<2^{2b}$ for $b\ge10$.

**Prime product.** Vašek Chvátal, *A Glorious Beginning*, lecture notes
for Discrete Mathematics of Paul Erdős, NDMI107 (2020),
[§2, p. 3](https://kam.mff.cuni.cz/~chvatal/bertrand.pdf#page=3).
Equation (7) is $\prod_{p\le m}p<4^m$ for every positive integer $m$.

**Ram19, reference 7.** S. Ramanujan, *A proof of Bertrand’s postulate*,
J. Indian Math. Soc. 11 (1919), pp. 181–182. The Paper 24 edition,
[p. 264](https://ramanujan.sirinudi.org/Volumes/published/ram24.pdf#page=2),
gives (14) and (17). Here $\nu(x)=\sum_{p\le x}\log p$ and
$\pi(x)$ counts primes up to and including $x$. For real $x>300$,

$$
\nu(x)-\nu(x/2)>x/6-3\sqrt x,\qquad
\pi(x)-\pi(x/2)>\frac{x/6-3\sqrt x}{\log x}.
$$
