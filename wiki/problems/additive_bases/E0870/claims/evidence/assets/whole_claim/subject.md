# Problem 870

Frozen 2026-12-22 at 04:02:09 UTC.

The subject is Koch's written argument for Theorem 1 in full and its
consequence for the question below. The contract is in `verification.md`.
No native L-claim rows or computer calculations are consumed.

## wiki/problems/additive_bases/E0870/_index.md

**Statement.** Let $k\geq 3$ and $A$ be an additive basis of order $k$. Does
there exist a constant $c=c(k)>0$ such that if $r(n)\geq c\log n$ for all large
$n$ then $A$ must contain a minimal basis of order $k$? (Here $r(n)$ counts the
number of representations of $n$ as the sum of at most $k$ elements from $A$.)

**Formulation.** Count all representations under the given convention.
A basis represents all sufficiently large integers. Minimality means
that no proper subset is such a basis. Counting ordered tuples in place
of unordered representations changes the count by a factor of at most
$k!$. The separate historical formulation using the maximum number of
pairwise disjoint representations is outside the question here.

## wiki/problems/additive_bases/E0870/claims/2026_11_30_koch.md

**Claim.** For every $k\ge3$ and $0<\gamma<1/(k-1)$ Koch claims a set $A$
with at least $n^\gamma$ representations of every sufficiently large $n$
by $k$ distinct elements. In the at-most-$k$ convention of
[[problems/additive_bases/E0870/_index|Problem 870]] its subbases are
precisely its cofinite subsets. Thus no subbasis is minimal, although the
count eventually exceeds every constant multiple of $\log n$. The claim
also covers exactly $k$ terms, with or without repetitions.

**Depends on.**
[[../library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1|Theorem 1]]
uses a random construction. The lower limit of the maximum disjoint count
can be any fixed positive integer, so the examples do not satisfy the
growing disjoint-count hypothesis of Erdős and Nathanson.

## library/additive_bases/koch_2026_polynomially_many_representations_additive_bases_without_minimal_subbases/theorem_1.md

**Statement.** Fix integers $k\ge3$, $d\ge1$ and a real number
$0<\gamma<1/(k-1)$. Koch claims a set $A$ of positive integers such that
each sufficiently large $n$ is the sum of at least $n^\gamma$ different
$k$-element subsets of $A$. Consider sums of exactly $k$ distinct terms,
exactly $k$ terms allowing repeats, or one to $k$ terms allowing repeats.
For each convention the same $A$ has the following properties.

- A subset $B$ represents all sufficiently large integers if and only if
  $A\setminus B$ is finite.
- The maximum number of representations of $n$ whose sets of summands are
  pairwise disjoint has lower limit $d$ as $n\to\infty$.

Infinitely many integers require all $k$ terms even with repetition.

## Written proof

Bennet Luis Koch, *Polynomially many representations in additive bases
without minimal subbases*, [Zenodo 24667305](https://doi.org/10.5281/zenodo.24667305),
version 2.0 of 30 November 2026, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
`koch.tex` is an extract from `Polynomial_Representations.tex` in
`Polynomial_Representations_Sources.zip`. It keeps lines 3–7, 17–27,
31–166, 180 and 184 verbatim. The extract is for reading as text.
The page numbers follow `Polynomial_Representations.pdf` in the same
deposit.

- Page 1 gives the definitions and Theorem 1.
- Sections 2–4 contain Lemma 2 (p. 2), Lemma 3 (p. 3), Lemma 4 (pp. 4–5)
  and Lemma 5 (p. 5).
- Section 5, pp. 5–6, runs through the end of the proof of Theorem 1.
  The subsequent separate observation about a divergent disjoint count
  is outside the subject.

The endpoint $\gamma=1/(k-1)$ is outside the quantifier range.

## External results and conventions

- In Lemma 2, Koch [10] is Yufei Zhao, *Probabilistic Methods in
  Combinatorics*, [MIT 18.226, Fall 2022, lectures 16–17](https://ocw.mit.edu/courses/18-226-probabilistic-methods-in-combinatorics-fall-2022/mit18_226_f22_lec16-17.pdf).
  `zhao-115.png` and `zhao-121.png` give Setup 8.1.1 and Theorem 8.2.2.
  For independent inclusions in a finite set with possibly unequal
  probabilities, $X$ counts contained members of a fixed family,
  $\mu=\mathbb EX$ and $\Delta$ sums joint probabilities over ordered
  pairs of distinct intersecting members. The lower-tail bound is
  $\Pr(X\le\mu-t)\le\exp(-t^2/(2(\mu+\Delta)))$ for $0\le t\le\mu$.
  The application takes the balanced sets of sum $n$ and $t=\mu/2$.
- In Lemma 4, Koch [6] is P. Erdős and R. Rado, *Intersection theorems
  for systems of sets*, [J. London Math. Soc. 35 (1960), 85–90](https://doi.org/10.1112/jlms/s1-35.1.85).
  `er-85.png` and `er-86.png` give the definitions and Theorem I(i).
  For fixed positive integers $a,b$, sufficiently many sets of size
  at most $b$ contain more than $a$ members with the same pairwise
  intersection. The use is $b=2k-1$ and $a=K_0+2k-1$.
- The elementary probability facts used throughout are Markov's
  inequality $\Pr(X\ge t)\le\mathbb E X/t$ for $X\ge0$ and $t>0$,
  and the first Borel–Cantelli lemma, that summable event probabilities
  imply only finitely many occurrences almost surely, without an
  independence hypothesis.
- For the historical distinction only, `en-1.png` and `en-8.png`
  give the abstract and Problem 3 in P. Erdős and M. B. Nathanson,
  *Partitions of Bases into Disjoint Unions of Bases*,
  [J. Number Theory 29 (1988), 1–9](https://doi.org/10.1016/0022-314X(88)90088-1).
  The abstract defines $f(n)$ for order $h$. Problem 3 does not
  separately redefine it for $h>2$.
