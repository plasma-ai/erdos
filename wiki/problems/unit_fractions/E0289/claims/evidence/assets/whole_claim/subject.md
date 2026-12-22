# Problem 289

Frozen on 2026-12-22 at 04:11:24 UTC. The contract was
`docs/verification.md`. The problem extract follows. The page and
line references name the editions supplied for review.

## Question

wiki/problems/unit_fractions/E0289/_index.md, lines 25–38, through the
sentence specifying the range of $k$.

**Statement.** Is it true that, for all sufficiently large $k$, there exist
finite intervals $I_1,\ldots,I_k\subset \mathbb{N}$, distinct, not overlapping
or adjacent, with $\lvert I_i\rvert \geq 2$ for $1\leq i\leq k$ such that

$$
1=\sum_{i=1}^k \sum_{n\in I_i}\frac{1}{n}?
$$

**Formulation.** The erdosproblems.com wording, accessed 2026-09-17 (page last
edited 22 September 2025). An interval is a set of consecutive positive integers
$\{a,a+1,\ldots,b\}$, and $|I_i|\ge2$ means $b>a$; two intervals are adjacent
when their union is again an interval, so "distinct, not overlapping or
adjacent" asks for $k$ blocks separated by at least one integer. The question is
for all sufficiently large $k$.

The historical excerpt came from P. Erdős and R. L. Graham,
*Old and New Problems and Results in Combinatorial Number Theory*
(1980), printed p. 34, PDF p. 30. The printed question specifies
$b_i>a_i$. The Formulation above adds separation.

## Joint manuscript and exact subject

Stijn Cambie, Johan Land and Yuren Tang, *Separated intervals with
reciprocal sum one*, Theorem 1 and its application to the question
above. The subject is the joint result itself. The authors credit
GPT-6 with a simplification of the earlier arguments of Land and Tang.

The four-page print `erdos_289_CLT_proof.pdf` and the TeX source
`erdos_289_CLT_proof.tex` are the unmodified root files from
[release v2.0-clt-certificate](https://doi.org/10.5281/zenodo.22731916),
13 September 2026,
[beetree/math_erdos_289](https://github.com/beetree/math_erdos_289/tree/v2.0-clt-certificate).
Line numbers refer to the TeX. Its author field on line 15 names all
three authors. The deposit lists Apache-2.0. The reading set included
the root `LICENSE`.

Theorem 1, p. 1, lines 37–49, asks for a fixed finite set $S$ of
intervals and a threshold $k_0$ such that for every integer $k\ge k_0$
there is a family $F$ of exactly $k$ integer intervals in
$\{2,3,\ldots\}$, separated by at least one unused integer, whose total
reciprocal sum is $1$. Each has two, three or four elements and every
member with more than two elements belongs to $S$. The whole assertion
is in scope. The individual manuscripts [4] and [5] are background.

* Section 1, p. 1, lines 32–62, gives the definitions and statement.
* Section 2, pp. 1–2, lines 64–155, contains Lemmas 1 and 2 and the
  quotient assertion.
* Section 3, pp. 2–3, lines 157–214, gives the starting family.
* Section 4, pp. 3–4, lines 216–289, gives the transfer and conclusion.

## External premises

The supplied excerpts show the source statements. There are no native
L-claim premises, computational certificates or formal proof inputs.

* Section 2, lines 79–81, uses the two-sided Chebyshev estimate
  $\pi(x)\asymp x/\log x$ for sufficiently large $x$, citing Hardy
  and Wright [3]. An independent source for that estimate is Pierre
  Dusart, *Estimates of Some Functions Over Primes without R.H.*,
  [arXiv:1002.0442](https://arxiv.org/abs/1002.0442), p. 2 and
  Theorem 6.9 (6.5), p. 9. Here $\pi(x)$ counts primes at most $x$.
  The lower bound is $(x/\ln x)(1+1/\ln x)$ for $x\ge599$, and the
  upper bound is $(x/\ln x)(1+1.2762/\ln x)$ for $x>1$. The application concerns
  primes $b$ in $(q/D,q/16)$ with $b\ne p$.
* Section 4, lines 247–255, invokes the finite marriage theorem.
  P. Hall,
  [*On Representatives of Subsets*](https://doi.org/10.1112/jlms/s1-10.37.26),
  J. London Math. Soc. 10 (1935), §2 and Theorem 1, pp. 26–27.
  A finite indexed family of sets, allowing repeated sets, admits
  distinct representatives if every selection of $j$ indices has
  union of size at least $j$. Here the indices are copies of stages
  up to a finite cutoff, with centers as candidate representatives.
