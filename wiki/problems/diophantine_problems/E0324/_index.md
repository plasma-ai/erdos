---
name: problems/diophantine_problems/E0324
title: Problem 324
desc: |
  For some $f\in\mathbb{Z}[x]$, the sums $f(a)+f(b)$ are distinct
  over all pairs of nonnegative integers $a<b$.
tags:
- Number theory
- Powers
- Sidon sets
status: solved
claim: proved
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T02:30:34Z
---

# Problem 324

[[problems/diophantine_problems/_index|..]]

[[problems/diophantine_problems/E0324/claims/_index|claims/]]: The 7 claim pages of Problem 324, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Does there exist a polynomial $f(x)\in\mathbb{Z}[x]$ such that
all the sums $f(a)+f(b)$ with $a<b$ nonnegative integers are distinct?

**Status.** Yes.
[[problems/diophantine_problems/E0324/claims/2026_12_12_guillabert|Max Guillabert's Lean proof]]
shows that some integer polynomial has distinct sums on all pairs
$0\le a<b$.
Dubickas and Novikas exclude cubics.

**Source.** [erdosproblems.com/324](https://www.erdosproblems.com/324), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #324,
https://www.erdosproblems.com/324.

**References.**

- [DuNo21] Dubickas, Arturas and Novikas, Aivaras, No cubic integer polynomial
  generates a Sidon sequence. Math. Nachr. 294 (2021), 1859-1865.
- [Gu04] Guy, Richard K., Unsolved problems in number theory. 3rd ed., Problem
  Books in Mathematics, Springer, New York (2004), xviii+437 pp. Section F30 "A
  polynomial whose sums of pairs of values are all distinct", printed p. 403,
  which states the problem as Erdős's and names $x^5$ as "a likely answer", with
  Ruzsa's almost polynomial Sidon set [Ru01b]. Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].
- [Ru01b] Ruzsa, I. Z., An almost polynomial Sidon sequence. Studia Sci. Math.
  Hungar. (2001), 367-375.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/324.lean).
[[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324|Guillabert's theorem]]
proves existence without hypotheses. Grzegorz Roguski's Lean release
also states the unconditional result. His version registered by Palomar
assumes sharp higher abc.

## Current assessment

Guillabert's theorem gives one polynomial for all pairs, including
comparisons between pairs that share an entry. It specifies neither the
polynomial nor its degree. Guillabert describes a construction using
$(X+1)^n$ for one large odd $n$. A collision would give a sum of four
signed powers equal to zero with no two terms canceling. Guillabert
uses a height estimate from OpenAI's Vojta development to bound the
exponent in such a collision independently of the two pairs.

[[problems/diophantine_problems/E0324/claims/2026_12_12_liu|Peilin Liu]]
and [[problems/diophantine_problems/E0324/claims/2026_12_12_bie|Pinxian Bie]]
claim that $(MX+1)^9$ works for all sufficiently large integers $M$.
Liu uses strong Bombieri–Lang on diagonal hypersurfaces and a Wronskian
argument to control exceptional curves.
Bie claims an explicit step $M=U_{541}$, where $U_0=1000$ and
$U_{j+1}=4^{U_j}$, from an integer Jacobian estimate.

[[problems/diophantine_problems/E0324/claims/2026_12_14_stark|Vincent Stark]]
claims that almost all prime steps work for each fixed degree at least
eight, using a meromorphic function theorem of Ng and Yeung for degree
eight. [[problems/diophantine_problems/E0324/claims/2026_12_14_roguski|Roguski]]
claims all sufficiently large steps work at each fixed degree at least
nine. Both arguments use sharp higher abc.

All five arguments draw on unrefereed results in OpenAI's mathematics
release. Guillabert's development includes the Lean proof of the
four-term bound it uses.

## Known Results

No polynomial of degree at most three works. Degrees one and two fail by
explicit families of colliding sums (erdosproblems.com calls the quadratic case
easy to check; Dubickas and Novikas give the families in their introduction),
and the cubic case is Theorem 1.1 of Dubickas and Novikas [DuNo21], a refereed
result on
[[problems/diophantine_problems/E0324/claims/2021_10_03_dubickas_novikas|its claim page]].
The erdosproblems.com commentary calls the failure of $x^4$ classical; Euler's
identity $59^4+158^4=133^4+134^4$ is a collision.
[[problems/diophantine_problems/E0324/claims/2026_09_16_ren|Collin Yuanjie Ren]]
claims Lean proofs for degrees at most two and for $x^4$.

Ruzsa's set $\{n^5+\lfloor cn^4\rfloor:n\ge n_0\}$ [Ru01b] is a Sidon set
for some $c\in[0,1]$ but is not the value set of a polynomial, so it settles
no instance. erdosproblems.com expects $f(x)=x^5$ to work, and notes that the
Lander, Parkin and Selfridge conjecture would give the property for $x^n$ with
every $n\ge5$. The December constructions above leave $x^5$ undecided.

[Notes on a single Fermat surface](https://github.com/1337isnot1337/solved-conjectures/tree/89237e268a05e9f7f7c91fae93d5b921c2a2736f/research/erdos-324-polynomial-sidon)
claim that $(pX+1)^e$ works for every sufficiently large prime $p$ if
$e\ge13$ is fixed and rational points on $X_1^e+X_2^e=X_3^e+X_4^e$
are not Zariski dense in that projective surface.
[Adkins](https://github.com/dannyadkins/vibemath/tree/42b441a0e5588c36bcdf57f2050bb89f41a77275/notes/erdos-324)
claims a degree-seven example under a four-term height bound. His Lean
theorem takes the bound as a hypothesis.

## Route analysis

The [[research/diophantine_representation_interfaces/rational_coefficients|a
rational coefficient would remove a floor]] account records the following scope.
If a rational c=A/B works in Ruzsa's tail n^5+floor(cn^4), restricting n=B(t+T)
gives the integer polynomial B^5(t+T)^5+AB^3(t+T)^4 and solves the exact
question.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/diophantine_problems/bie_2026_explicit_solution_erdos_problem_324/_index|bie_2026_explicit_solution_erdos_problem_324]]
- [[../library/diophantine_problems/bie_2026_explicit_solution_erdos_problem_324/theorem_1_1|bie_2026_explicit_solution_erdos_problem_324 / theorem_1_1]]
- [[../library/diophantine_problems/dubickas_2021_no_cubic_integer_polynomial_generates_sidon/_index|dubickas_2021_no_cubic_integer_polynomial_generates_sidon]]
- [[../library/diophantine_problems/dubickas_2021_no_cubic_integer_polynomial_generates_sidon/lemma_2_1|dubickas_2021_no_cubic_integer_polynomial_generates_sidon / lemma_2_1]]
- [[../library/diophantine_problems/dubickas_2021_no_cubic_integer_polynomial_generates_sidon/theorem_1_1|dubickas_2021_no_cubic_integer_polynomial_generates_sidon / theorem_1_1]]
- [[../library/diophantine_problems/dubickas_2021_no_cubic_integer_polynomial_generates_sidon/theorem_p1860|dubickas_2021_no_cubic_integer_polynomial_generates_sidon / theorem_p1860]]
- [[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/_index|guillabert_2026_erdos_problem_324_lean]]
- [[../library/diophantine_problems/guillabert_2026_erdos_problem_324_lean/erdos_324|guillabert_2026_erdos_problem_324_lean / erdos_324]]
- [[../library/diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/_index|roguski_2026_degree_nine_polynomial_sidon_sets]]
- [[../library/diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/erdos_324|roguski_2026_degree_nine_polynomial_sidon_sets / erdos_324]]
- [[../library/diophantine_problems/roguski_2026_degree_nine_polynomial_sidon_sets/theorem_1_2|roguski_2026_degree_nine_polynomial_sidon_sets / theorem_1_2]]
- [[../library/diophantine_problems/stark_2026_polynomial_sidon_sequences_every_degree_least_eight/_index|stark_2026_polynomial_sidon_sequences_every_degree_least_eight]]
- [[../library/diophantine_problems/stark_2026_polynomial_sidon_sequences_every_degree_least_eight/theorem_1|stark_2026_polynomial_sidon_sequences_every_degree_least_eight / theorem_1]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]
- [[../library/number_theory/liu_2026_number_theory_notes/_index|liu_2026_number_theory_notes]]
- [[../library/number_theory/liu_2026_number_theory_notes/erdos_324|liu_2026_number_theory_notes / erdos_324]]

<!-- END problem library links -->
