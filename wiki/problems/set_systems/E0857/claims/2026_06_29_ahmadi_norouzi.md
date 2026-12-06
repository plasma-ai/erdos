---
name: problems/set_systems/E0857/claims/2026_06_29_ahmadi_norouzi
title: Ahmadi and Norouzi's polynomial improvement of Naslund and Sawin's bound
desc: |
  Ahmadi and Norouzi's preprint of 29 June 2026 claims that a family of
  subsets of $[n]$ with no three sets of pairwise equal intersections has
  $O(n^{1/6}(3/2^{2/3})^n)$ members, where Naslund and Sawin's bound is of
  order $n^{1/2}(3/2^{2/3})^n$. Hence $m(n,3)=O(n^{1/6}(3/2^{2/3})^n)$; the
  claim is pending.
authors:
- Omran Ahmadi
- Hassan Norouzi
status: claimed
claim: proved
scope: partial
published: 2026-06-29
submitted: null
links:
- url: https://arxiv.org/abs/2606.30593v1
  kind: preprint
  date: 2026-06-29
- url: https://github.com/google-deepmind/formal-papers-2026/tree/main/arxiv/2606.30593
  kind: formalization
  date: 2026-12
created: 2026-12-05T23:10:03Z
updated: 2026-12-05T23:10:03Z
---

***

**Claim.** [[problems/set_systems/E0857/_index|Problem 857]] asks for
estimates of $m(n,k)$, the least $m$ such that any $m$ subsets of
$\{1,\ldots,n\}$ include $k$ with pairwise equal intersections. Omran Ahmadi
and Hassan Norouzi, *A Polynomial Improvement of Naslund–Sawin Bound for
Sunflower-Free Families Using Triangular Tensors*, arXiv:2606.30593v1,
submitted on 29 June 2026; carded at
[[../library/set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/_index|ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families]].
Both papers compared here call a family of subsets of $[n]=\{1,\ldots,n\}$
sunflower-free when no three distinct members have pairwise equal
intersections (Ahmadi and Norouzi, pp. 1 and 4; Naslund and Sawin, p. 1 and
Section 2, p. 3), and both bound the size of such a family; write $F_3(n)$
for the largest size.

*The new bound.* Ahmadi and Norouzi's
[[../library/set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/theorem_1_4|Theorem 1.4]]
(p. 2) states that every sunflower-free family $\mathcal F$ of subsets of
$[n]$ satisfies

$$
|\mathcal F|\le O\Bigl(n^{1/6}\Bigl(\frac{3}{2^{2/3}}\Bigr)^n\Bigr),
$$

naming no constant and no range of $n$. Its proof (Section 5.3, pp. 10--11)
gives, for all sufficiently large $n$, with $B_n=\binom{n}{\lfloor n/3\rfloor}$
and $t=\lfloor\frac13\log_2n\rfloor$,

$$
|\mathcal F|\le\bigl(12\cdot4^t+2(n+3)2^{-t}\bigr)B_n=O\bigl(n^{2/3}B_n\bigr).
$$

*The accepted bound.* Eric Naslund and William F. Sawin, *Upper bounds for
sunflower-free sets*, state as their
[[../library/set_systems/naslund_2017_upper_bounds_sunflower_free_sets/theorem_3|Theorem 3]]
(p. 2 of arXiv:1606.09575v1, the edition their library card reads;
[[problems/set_systems/E0857/claims/2016_06_30_naslund_sawin|their claim page]]
gives it as Theorem 1 of the published paper) that every sunflower-free
family $\mathcal F$ of subsets of $[n]$ satisfies

$$
|\mathcal F|\le3(n+1)\sum_{k\le n/3}\binom nk
\qquad\text{and}\qquad
\mu_3^S\le\frac{3}{2^{2/3}}=1.889881574\ldots,
$$

where $\mu_3^S=\limsup_{n\to\infty}F_3(n)^{1/n}$. Their abstract (p. 1)
prints the factor as $3n$, with the estimate $\le(3/2^{2/3})^{n(1+o(1))}$,
and their paper does not write the bound with a power of $n$. Ahmadi and
Norouzi's Theorem 1.3 (p. 2) restates it as
$|\mathcal F|\le3n\sum_{k\le n/3}\binom nk=O(n^{1/2}(3/2^{2/3})^n)$, with the
abstract's factor $3n$; their own account of its proof (Section 3, p. 5) ends
with $3(n+1)$.

*What is the same and what differs.* The quantity is the same: both theorems
bound $F_3(n)$, the size of a family of distinct subsets of $[n]$ with no
three members of pairwise equal intersections. The base is the same,
$3/2^{2/3}$, and the new bound leaves $\mu_3^S\le3/2^{2/3}$ as it is. The
polynomial factor differs. For $k\le n/3$, $\binom n{k-1}\le\frac12\binom nk$,
so $B_n\le\sum_{k\le n/3}\binom nk\le2B_n$, and Naslund and Sawin's bound lies
between $3(n+1)B_n$ and $6(n+1)B_n$. The new bound is $O(n^{2/3}B_n)$, so
its ratio to theirs is $O(n^{-1/3})$. With $B_n=\Theta(n^{-1/2}(3/2^{2/3})^n)$,
Stirling's formula as the new paper uses it (p. 11), Naslund and Sawin's
bound is of exact order $n^{1/2}(3/2^{2/3})^n$, and the new one is
$O(n^{1/6}(3/2^{2/3})^n)$. The new bound names no constant and holds for
large $n$, while Naslund and Sawin's is explicit for every $n$, so the
improvement concerns large $n$ only. The factors $3n$ and $3(n+1)$ have the
same order.

**Covers.** The case $k=3$, an upper bound only. Under either convention of
the problem page's threshold section, distinct sets or indexed lists, the
claim gives $m(n,3)=O(n^{1/6}(3/2^{2/3})^n)$. It improves the polynomial
factor, not the base, of the bound $F_3(n)\le3(n+1)\sum_{k\le n/3}\binom nk$
in
[[problems/set_systems/E0857/claims/2016_06_30_naslund_sawin|Naslund and Sawin's accepted claim]];
in that claim's form, $m(n,3)\le(3/2^{2/3})^{(1+o(1))n}$, the two bounds read
the same. Not covered: $k\ge4$, a lower bound, an explicit constant, and an
asymptotic formula, which is what the problem asks for.

**Depends on.**
[[../library/set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/theorem_1_4|Theorem 1.4 of the paper]],
the library's result page, whose read status it records; the proof cites a
proposition of Tao and Sawin's notes on slice rank, Gottlieb's full-rank
theorem for inclusion matrices and Stirling's formula from the literature.
Nothing in this wiki.

**Formalization.** The formal-papers collection of google-deepmind on GitHub,
Lean 4 formalizations of research papers generated by AI systems, formalizes
this paper in the folder of its `formal-papers-2026` repository linked above,
read at the repository's commit of 5 December 2026, which the source card
names. Its metadata names Google DeepMind as the author, an autonomous method
with the model "Gemini 4" and the review status "agent-reviewed". Its theorem
`Papers.arxiv_2606_30593.main_theorem` states Theorem 1.4, with some constant
for all large $n$, for families of distinct subsets of an $n$-element set in
which no three distinct members have pairwise equal intersections, the
paper's definition; the work also states Naslund and Sawin's explicit bound
and its order $n^{1/2}(3/2^{2/3})^n$. Its metadata lists only `propext`,
`Classical.choice` and `Quot.sound` as axioms. A search of the 20 modules of
the collection's shared library that the work's imports reach found no
megatheorem, a library statement backed by a private axiom, and no axiom, at
the revision the work pins and at that of 5 December 2026; the
[[../library/set_systems/ahmadi_norouzi_2026_polynomial_improvement_naslund_sawin_bound_sunflower_free_families/_index|source card]]
gives the details. The formalization was not built or replayed here, so it is
a link and not `formalized` evidence, which requires Lean this corpus built
and audited.

**AI use.** The paper's acknowledgments (p. 11) say that the authors asked
ChatGPT for a proof of Lemma 2.5, their slice-rank lemma for triangular
tensors of every order, that its proof "assured us of the validity of the
lemma and was the starting point of this project", and that the paper's own
proof of the lemma is shorter and different. The paper does not print the
system as an author.

**Acceptance.** None documented. The paper is an unrefereed arXiv preprint,
v1 being its only version on 5 December 2026. Neither the paper's proofs nor
the collection's formalization has been checked here, and the formalization
was not built or replayed. The claim is not accepted, and its status is
claimed.

**Dating.** The page is dated by the arXiv submission of v1 on 29 June 2026,
the date arXiv prints for it. The PDF prints the date 30 June 2026, and
nothing in it shows that it was public before its submission.
