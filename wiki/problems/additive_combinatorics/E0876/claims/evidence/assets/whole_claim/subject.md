# Problem 876

Frozen 2026-12-22 05:02:10 UTC. The contract was `docs/verification.md`.
No native L-claims are consumed.

## wiki/problems/additive_combinatorics/E0876/_index.md

**Statement.** Let $A=\{a_1<a_2<\cdots\}\subset \mathbb{N}$ be an infinite
sum-free set - that is, there are no solutions to

$$
a=b_1+\cdots+b_r
$$

with $b_1<\cdots<b_r<a\in A$. How small can $a_{n+1}-a_n$ be? Is it possible
that $a_{n+1}-a_n<n$?

**Formulation.** The erdosproblems.com wording on 2026-09-18 (the page shows no
last-edited date). "Sum-free" here means that no element is a sum of two or
more distinct smaller elements (with $r=1$ the equation $a=b_1<a$ has no
solution, so $r\ge2$ is forced); this is Erdős's 1962 condition (1),
$a_k=a_{i_1}+\cdots+a_{i_r}$ with $i_1<\cdots<i_r<k$ unsolvable, and Łuczak
and Schoen's $A\cap\mathcal P'(A)=\emptyset$. It is also the condition of
[[problems/additive_combinatorics/E0790/_index|Problem 790]], the
erdosproblems.com cross-reference [790], there for finite sets of integers (no
element is the sum of two or more other distinct elements), and it differs from
the two-term conditions of
[[problems/additive_combinatorics/E0787/_index|Problem 787]] (no sum of two
distinct elements of the chosen subset lies in the given set) and
[[problems/additive_combinatorics/E0792/_index|Problem 792]] (no $a+b=c$ in
the set). The statement poses two questions: how small the gaps
$a_{n+1}-a_n$ can be, and whether $a_{n+1}-a_n<n$ is possible (for all $n$,
or for all large $n$; erdosproblems.com does not say). The maximum of
$\sum_{n\in A}1/n$ over all such sets, which the commentary raises from
[Er75b] and [Er77c], is a related question outside the statement. The
counting function is written $A(x)=|A\cap[1,x]|$.

## wiki/problems/additive_combinatorics/E0876/claims/2026_09_22_korsky.md

**Claim.** Let $a_1<a_2<\cdots$ be positive integers, no term a sum of two
or more distinct earlier terms. Write $\Delta_n=a_{n+1}-a_n$ as in
[[problems/additive_combinatorics/E0876/_index|Problem 876]].
For $F\ge1$ nondecreasing on $[x_0,\infty)$, $x_0\ge1$, with
$F(cx)/F(x)\to1$ for every $c>0$, Korsky claims the following criterion.

- If $\int_{x_0}^{\infty}dx/(xF(x))$ diverges, every such sequence has
  $\limsup_{n\to\infty}\Delta_n/(nF(n))=\infty$.
- If the integral converges, there is such a sequence with
  $\Delta_n\asymp nF(n)$.

If bounded gaps recur, Korsky also claims
$\limsup\Delta_n/n^\gamma>0$ for $\gamma=(1+\sqrt{13})/2$.
The exponent is claimed to be attainable with infinitely many gaps of
one, or with any prescribed nonempty finite pattern of integers recurring
up to translation as consecutive terms.

## Written proof

Samuel Korsky, [Hexagon 2612.00286v1](https://hexagonmath.org/pdf/2612.00286v1),
3 December 2026, manuscript dated 22 September. `korsky-gaps.pdf`,
pp. 1–7, gives Theorems 1.1 and 1.2 and §§2–4. The subject includes
both directions of the integral criterion, the question about
$\Delta_n<n$, the recurring bounded-gap assertion, and the construction
for prescribed finite patterns.

## External premises

- V. Bergelson and D. Simmons,
  [arXiv:1507.02208v2](https://arxiv.org/abs/1507.02208v2),
  24 September 2016, `bergelson-simmons.pdf`, pp. 1 and 9–10.
  Definition 1.1 and Main Theorem 2.1 give the finite-sum convention
  and the three conditions for completeness used in §3.3.
- For the continued-fraction facts used in §§2 and 3.1, P. J. Cameron,
  [A Course on Number Theory](https://webspace.maths.qmul.ac.uk/p.j.cameron/notes/nt.pdf),
  PDF dated 20 April 2009, `cameron.pdf`, printed pp. 24–25,
  31–32 and 34–36. These include the recurrence, coprimality,
  the golden-ratio expansion and the formula for the error of
  convergents with successive denominators $q,Q$. This is an
  alternative source for the properties cited to Khinchin.
