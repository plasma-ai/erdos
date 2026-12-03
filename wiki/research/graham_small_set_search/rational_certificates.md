---
name: research/graham_small_set_search/rational_certificates
title: Rational certificates and torsion in sequencing arguments
desc: |
  An exact characteristic-eleven witness against transferring rational
  row-span certificates of zero-sum relations to finite abelian groups.
created: 2026-10-28T19:25:00Z
updated: 2026-10-29T16:09:03Z
---

***

This is an author-recorded, focused obstruction met in the
[[research/graham_small_set_search/_index|audit of a small-set sequencing
search]] for [[problems/additive_combinatorics/E0475/_index|Problem 475]].
It refutes a general certificate inference, not Graham's conjecture or the
theorem statements of the source that uses the inference.

## The invalid transfer

Let $C$ be an integer matrix whose rows encode relations among elements
$a_1,\ldots,a_n$ of an abelian group:

$$
Ca=0.
$$

If $u\in\mathbb Z^n$ belongs to the **integer** row span of $C$, then
$u\cdot a=0$ follows. Membership in the **rational** row span alone gives
only

$$
d(u\cdot a)=0
$$

for some nonzero integer $d$. This implies $u\cdot a=0$ in a torsion-free
group, or in $\mathbb F_p$ if $p\nmid d$, but not in an arbitrary finite
abelian group. In particular, the size condition $p>n$ does not itself
justify cancellation of the denominator.

## A binary incidence witness with $p>n$

Take $n=10$, $p=11$, and $a_i=i\in\mathbb F_{11}$. Let $C$ have the
incidence vectors of the following ten subsets of $\{1,\ldots,10\}$ as its
rows, in the displayed order:

$$
\begin{gathered}
\{1,10\},\ \{2,9\},\ \{3,8\},\ \{4,7\},\ \{5,6\},\\
\{1,2,8\},\ \{1,3,7\},\ \{2,3,6\},\ \{1,4,6\},\ \{2,4,5\}.
\end{gathered}
$$

Every row is binary and represents a nonempty proper subset. Its integer
sum under $a=(1,\ldots,10)$ is exactly $11$. Thus $Ca=0$ in
$\mathbb F_{11}$, with all ten $a_i$ nonzero and pairwise distinct.
Nevertheless,

$$
\det C=11,
$$

so the rational row span is all of $\mathbb Q^{10}$ and contains every
unit vector. Explicitly, if $r_i$ denotes row $i$, then

$$
-2r_3-5r_4-r_5+2r_6+5r_7-3r_8+4r_9+r_{10}=11e_1.
$$

Dividing by eleven is legitimate over $\mathbb Q$ but not over
$\mathbb F_{11}$. The certificate forces $11a_1=0$, which holds, and does
not force $a_1=0$, which is false.

The torsion can also be seen without computing a determinant. The first
five relations give $a_{11-i}=-a_i$ for $1\le i\le5$. The next four give

$$
a_3=a_1+a_2,\quad a_4=a_1+a_3,\quad
a_5=a_2+a_3=a_1+a_4.
$$

Consequently $a_2=2a_1$, $a_3=3a_1$, $a_4=4a_1$, and $a_5=5a_1$.
The last relation is precisely $11a_1=0$. The universal abelian group
presented by these rows is therefore cyclic of order eleven, rather than
the trivial group inferred by rational linear algebra.

This set is not a counterexample to sequencing. For example,

$$
(1,2,4,8,5,10,9,7,3,6)
$$

has partial sums $(1,3,7,4,9,8,6,2,5,0)$ in $\mathbb F_{11}$.


## Repairs

For a prime field, retain exact rational coefficients and check that their
denominators are coprime to the prime, treating exceptional primes
separately. For an arbitrary abelian group, retain integer combinations
producing the forbidden vectors: a vector follows from the recorded
relations in every abelian group exactly when it lies in their integer row
span, since $\mathbb Z^n$ modulo that span is the universal group the
relations present. Smith or Hermite normal form checks the membership; rank
alone cannot.

## Verification

Clause 1 of [the entry point](evidence/main.py) constructs the ten rows,
verifies the determinant and the displayed integer combination by exact
arithmetic, checks every relation modulo eleven and the displayed valid
sequencing, and confirms that the unit vector is absent from the modular row
span. This is an author check of the witness.
