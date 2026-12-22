---
name: problems/diophantine_problems/E0323
title: Problem 323
desc: |
  Peilin Liu proves both lower bounds for the number of distinct sums
  of $m$ nonnegative $k$th powers up to $x$. For fixed $1\le m<k$ the
  count has order $x^{m/k}$. For $m=k$ it is $\gg_{k,\epsilon}x^{1-\epsilon}$
  for every $\epsilon>0$.
tags:
- Number theory
- Powers
parts:
- i
- ii
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:32:36Z
---

# Problem 323

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0323/claims/_index|claims/]]: The 2 claim pages of Problem 323, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Let $1\leq m\leq k$ and $f_{k,m}(x)$ denote the number of
integers $\leq x$ which are the sum of $m$ many nonnegative $k$th powers. Is it
true that

$$
f_{k,k}(x) \gg_\epsilon x^{1-\epsilon}
$$

for all $\epsilon>0$? Is it true that if $m<k$ then

$$
f_{k,m}(x) \gg x^{m/k}
$$

for sufficiently large $x$?

**Formulation.** The integers $m,k$ are fixed as $x$ tends to infinity.
The constants and thresholds may depend on $k,\epsilon$ in part (i)
and on $k,m$ in part (ii). The count includes zero, allows repeated
summands and counts each sum once.

**Status.** Yes to both questions.
[[problems/diophantine_problems/E0323/claims/2026_12_12_liu|Peilin Liu]]
proves $f_{k,k}(x)\gg_{k,\epsilon}x^{1-\epsilon}$ for every $k\ge1$
and every $\epsilon>0$, and $f_{k,m}(x)\gg_{k,m}x^{m/k}$ for
$1\le m<k$. The first bound leaves open whether $f_{k,k}(x)=o(x)$
for $k>2$.

**Source.** [erdosproblems.com/323](https://www.erdosproblems.com/323), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #323,
https://www.erdosproblems.com/323.

**References.**

- [ErGr80] Erdős, P. and Graham, R., Old and new problems and results in
  combinatorial number theory. Monographies de L'Enseignement Mathematique
  (1980). Library card:
  [[../library/number_theory/erdos_1980_old_new_problems_results_combinatorial_number_theory/_index|erdos_1980_old_new_problems_results_combinatorial_number_theory]].

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/40e7c98697de6f66b8cbdbf641749ab39ed9c152/FormalConjectures/ErdosProblems/323.lean).
Liu's
[[../library/number_theory/liu_2026_number_theory_notes/erdos_323_lean|Lean theorem]]
proves both lower bounds for natural $x$. Replacing a real cutoff $x$
by $\lfloor x\rfloor$ preserves the count and changes the bounds by
at most a constant factor.

## Current assessment

Liu's Lean proof counts a large family of tuples in which each sum
occurs a bounded number of times. For $2\le m\le k$, take
$P=\lfloor(x/m)^{1/k}\rfloor$. Every tuple of $m$ bases in $[1,P]$
gives a sum at most $x$. A sieve selects $\gg P^{m-\eta}$ tuples, and
a rank argument using OpenAI's arithmetic Jacobian bound controls the
multiplicity within that family. For $m=k$ one can take
$\eta=\min(1,k\epsilon)$, and for $m<k$ one can take $\eta=0$.
For $m=1$ the count is exactly $\lfloor x^{1/k}\rfloor+1$.

For fixed $m<k$, sorting the bases gives the matching upper bound

$$
f_{k,m}(x)\le\binom{\lfloor x^{1/k}\rfloor+m}{m}
=\left(\frac{1}{m!}+o(1)\right)x^{m/k}.
$$

This determines the order of growth. It also shows why the lower
constant must be allowed to depend on the parameters. Taking $k=m+1$
rules out a common positive constant as $m$ grows. Liu's
[[../library/number_theory/liu_2026_number_theory_notes/erdos_323|written Theorem 2]]
claims more, namely that $f_{k,m}(x)/x^{m/k}$ tends to a specific
positive constant. Its argument estimates collisions among unordered
tuples. The asymptotic formula remains unverified.

## Known Results

The problem comes from Erdős and Graham's 1980 monograph [ErGr80], where
the authors call it unattackable by the methods available to them. The
erdosproblems.com commentary notes its bearing on Waring's problem.

The case $k=2$ is settled: Landau's theorem of 1908, that the integers
up to $x$ which are sums of two squares number asymptotically
$cx/\sqrt{\log x}$, gives the first question a yes at $k=2$, and at $k=2$
the second question is the trivial count of squares. See
[[problems/diophantine_problems/E0323/claims/1908_01_01_landau|Landau's theorem]].
At $k=3$ the first question is the weaker form of
[[problems/diophantine_problems/E0325/_index|Problem 325]] at $k=3$.
Wooley proved $f_{3,3}(x)\gg x^{0.91709477}$
([[../library/diophantine_problems/wooley_2015_sums_three_cubes_ii/theorem_1_1|Theorem 1.1]]).

Several cases of the second question are known. At $m=1$ it holds for every $k$,
since the $k$th powers up to $x$ number $\lfloor x^{1/k}\rfloor+1$. At $m=2$
and $k=3$ it follows from Heath-Brown's 1997 corollary
([[../library/diophantine_problems/heath_brown_1997_density_rational_points_cubic_surfaces/corollary_p3|Corollary]],
refereed in Acta Arith. 79): the pairs $0\le a\le b\le(x/2)^{1/3}$ number
$\gg x^{2/3}$ and have $a^3+b^3\le x$; an integer $n$ is $a^3+b^3$ for at
most $d(n)\ll_\epsilon x^\epsilon$ such pairs, since $a+b$ divides $n$ and,
with $n$, fixes $a$ and $b$; and the corollary leaves at most
$O(x^{4/9+\epsilon})$ integers up to $x$ with two or more representations,
which take at most $O(x^{4/9+2\epsilon})$ pairs, so the integers with one
representation give $f_{3,2}(x)\gg x^{2/3}$. With $m=1$, this answers the
second question yes at $k=3$. At $m=2$ and every even $k\ge4$ it follows from
Erdős and Mahler's theorem
([[../library/diophantine_problems/erdos_2019_number_integers_represented_binary_form/main_theorem|main theorem (a)]],
refereed in J. London Math. Soc. 13, 1938): $x^k+y^k$ has nonzero
discriminant, and for even $k$ the positive values $\lvert x^k+y^k\rvert$ over
integers $x,y$ are the positive sums of two nonnegative $k$th powers, so
$f_{k,2}(x)\gg x^{2/k}$; for odd $k$ the paper only asserts, without proof,
the restricted form it would need. At $m=3$ and every $k\ge33$ it follows from
Browning and Heath-Brown's corollary,
[[problems/diophantine_problems/E0325/claims/2004_03_17_browning_heath_brown|accepted on Problem 325]]:
$f_{k,3}(x)\ge(c/6+o(1))x^{3/k}$.

## Route analysis

The [[research/diophantine_representation_interfaces/power_sums|power-sum
representations and collision counts]] account records the following scope. The
unrestricted binary-form theorem gives m=2 for even k>=4 by absolute values.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/erdos_2019_number_integers_represented_binary_form/_index|erdos_2019_number_integers_represented_binary_form]]
- [[../library/diophantine_problems/erdos_2019_number_integers_represented_binary_form/main_theorem|erdos_2019_number_integers_represented_binary_form / main_theorem]]
- [[../library/diophantine_problems/heath_brown_1997_density_rational_points_cubic_surfaces/_index|heath_brown_1997_density_rational_points_cubic_surfaces]]
- [[../library/diophantine_problems/heath_brown_1997_density_rational_points_cubic_surfaces/corollary_p3|heath_brown_1997_density_rational_points_cubic_surfaces / corollary_p3]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_323|liu_2026_number_theory_notes / erdos_323]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_323_lean|liu_2026_number_theory_notes / erdos_323_lean]]

<!-- END problem library links -->
