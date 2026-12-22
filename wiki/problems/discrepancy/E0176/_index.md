---
name: problems/discrepancy/E0176
title: Problem 176
desc: |
  Asks for good upper bounds on $N(k,\ell)$, the least $N$ such that every
  $f:\{1,\ldots,N\}\to\{-1,1\}$ has a $k$-term arithmetic progression $P$ with
  $\lvert\sum_{n\in P}f(n)\rvert\geq\ell$, in particular whether every $c>0$ has
  some $C>1$ with $N(k,ck)\leq C^k$.
tags:
- Additive combinatorics
- Arithmetic progressions
- Discrepancy
status: solved
claim: answered
erdosproblems_label: open
parts: [ell_ck, ell_two, ell_sqrt_k]
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T03:14:29Z
---

# Problem 176

[[problems/discrepancy/_index|..]]

[[problems/discrepancy/E0176/claims/_index|claims/]]: The 6 claim pages of Problem 176, one per claimant's result.
The problem's standing derives from them.

[[problems/discrepancy/E0176/evidence/_index|evidence/]]: Written proofs for the proportional question at $c=1$ and the two
polynomial bounds, with exact finite checks for discrepancy two.

***

**Statement.** Let $N(k,\ell)$ be the minimal $N$ such that for any
$f:\{1,\ldots,N\}\to\{-1,1\}$ there must exist a $k$-term arithmetic progression
$P$ such that

$$
\left\lvert \sum_{n\in P}f(n)\right\rvert\geq \ell.
$$

Find good upper bounds for $N(k,\ell)$. Is it true that for any $c>0$ there
exists some $C>1$ such that

$$
N(k,ck)\leq C^k?
$$

What about

$$
N(k,2)\leq C^k
$$

or

$$
N(k,\sqrt{k})\leq C^k?
$$

**Formulation.** We read the erdosproblems.com wording accessed
2026-09-04 with $k,N$ positive integers and the common difference a positive
integer. The comparison with the real threshold includes equality.
The erdosproblems.com commentary notes that for $\ell=k$ the quantity is the
two-color van der Waerden number, $N(k,k)=W(k)$, of
[[problems/additive_combinatorics/E0138/_index|Problem 138]]. A comment in the
erdosproblems.com thread (19 March 2026) notes that a $k$-term sum has the
parity of $k$, so that $N(k,\ell+1)=N(k,\ell)$ whenever $k$ and $\ell$ differ in
parity; the rest of this paragraph is the page's own. A $k$-term progression
carries $k$ signs, so $\lvert\sum_{n\in P}f(n)\rvert\le k$ with the parity of
$k$. Absolute discrepancy at least $k-1$ therefore forces all signs to
agree, so $N(k,k-1)=W(k)$ as well. A monochromatic progression suffices
for any $\ell\le k$. By van der Waerden's theorem the minimum exists in
that range. Thus the first displayed question concerns $0<c\le1$, since
for $c>1$ no $N(k,ck)$ exists. At $c=1$ it asks whether $W(k)$ is at most
exponential in $k$.

Erdős and Graham [ErGr79, printed p. 331]
([[../library/additive_combinatorics/erdos_1979_old_new_problems_results_combinatorial_number/_index|Old and new problems and results in combinatorial number theory]])
define their $f(n,k)$ with the strict condition $\sum_{u=0}^{n-1}g(a+ud)>k$ on
an $n$-term progression, write that $\lim_nW(n)^{1/n}=\infty$ seems likely, and
ask whether perhaps $\lim_nf(n,cn)^{1/n}<\infty$. They print no range for $c$,
and under their strict condition $f(n,n)$ does not exist, so their question
concerns $c<1$. Erdős's own earlier statement [Er63d, printed p. 32]
([[../library/discrepancy/erdos_1963_ramsey_es_van_der_waerden_tetelevel/_index|On combinatorial questions connected with a theorem of Ramsey and van der Waerden]])
uses the non-strict condition
$\lvert\sum_{u=0}^{l-1}h(a+ud)\rvert\ge\varepsilon l$ for $0\le\varepsilon\le1$,
notes that $B(1,n)=B(n)$, the van der Waerden case, and suggests that
$B(\varepsilon,n)/\log n$ may have a limit for every $\varepsilon$, perhaps $0$
at $\varepsilon=1$. erdosproblems.com's non-strict $\ge\ell$ follows [Er63d],
whose range includes $\varepsilon=1$ and stops there, so the instance $c=1$
stays part of the Statement and [ErGr79]'s strict form is a variant that leaves
it out. The three displayed questions are the parts `ell_ck`, `ell_two`
and `ell_sqrt_k`, in order. The general request for good upper bounds
specifies no target and is open-ended.

**Status.** OpenAI's superexponential bound for $W(k)=N(k,k)$ rules
out the proportional bound at $c=1$. Kenta Kitamura proved a cubic bound
for $N(k,2)$ and a quintic bound for $N(k,\sqrt k)$. These give the
requested exponential bounds for $k\ge2$ and $k\ge1$, respectively.
The general request for good upper bounds remains open.

**Source.** [erdosproblems.com/176](https://www.erdosproblems.com/176), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #176,
https://www.erdosproblems.com/176.

**References.**

- [Er63d] Erdős, Pál, On combinatorial questions connected with a theorem of
  Ramsey and van der Waerden. Mat. Lapok (1963), 29-37.
- [ErGr79] Erdős, P. and Graham, R. L., Old and new problems and results in
  combinatorial number theory: van der Waerden's theorem and related
  topics. Enseign. Math. (2) 25 (1979), 325--344; printed p. 331.
- [Sp73] J. Spencer, Problems 185. Bull. Canad. Math. Soc. (1973), 185.

**Formalization.** Kitamura's two Lean developments address the two
smaller thresholds. AItoBit's
[Lean package](https://github.com/AItoBit/erdos176-palomar)
states bounds at $2$ and $c\sqrt k$ for $0\le c<1$. Cowgill's deduction
is in prose. The formalization of OpenAI's bound is for $W(k)$.

## Current assessment

**The question (erdosproblems.com formulation, page last edited 4 April 2026).**
Bloom's catalog labeled the problem OPEN. Its commentary identifies
$N(k,k)$ with the van der Waerden number $W(k)$ of Problem 138. It credits
Spencer [Sp73] with $N(k,1)=2^t(k-1)+1$ when $k=2^tm$ with $m$ odd
and notes that Erdős and Graham knew no good bound even for $N(k,2)$.
The erdosproblems.com thread held thirteen comments on 2026-10-06 and
the proof-claims tab was empty.

**Proportional thresholds.** With two colors, OpenAI's
[[../library/additive_combinatorics/openai_2026_quantitative_superexponential_bounds_van_der_waerden_numbers/theorem_1_1|Theorem 1.1]]
gives $W(k)>k^{k/100000}$ for all sufficiently large $k$. Thus
[[problems/discrepancy/E0176/claims/2026_10_06_openai|at the endpoint]]
$N(k,k)^{1/k}\to\infty$. This one value of $c$ suffices to refute the
proposed bound as stated.
For each fixed $0<c<1$,
[[problems/discrepancy/E0176/claims/2026_12_12_openai_codex|OpenAI Codex]]
claims a signing avoiding absolute discrepancy $ck$ up to length
$\lfloor\exp(b_c k^{3/2}/\sqrt{\log k})\rfloor$ for some $b_c>0$ and all
large $k$. This would also avoid the strict excess in [ErGr79].

**Smaller thresholds.** Kitamura proved
[[problems/discrepancy/E0176/claims/2026_06_21_kitamura|a cubic bound at two]]
and
[[problems/discrepancy/E0176/claims/2026_06_23_kitamura|a quintic bound at the square root]].
Both proofs bound the mean square of progression sums on a cycle and
account for all starts where the progression wraps around the interval.
At the square-root threshold, a sum missing the target has integer square
at most $k-1$. Weighting the differences gives the required gap between
the lower and upper estimates. The resulting bounds give $N(k,2)\le16^k$
for $k\ge2$ and $N(k,\sqrt k)\le64^k$ for $k\ge1$. A singleton shows
that $N(1,1)=1$ and that $N(1,2)$ does not exist.

Zach Hunter announced $N(k,c\sqrt k)=O_c(k^3)$ in the thread on 1 April
2026. A comment of 21 June relates this to Kitamura's first argument.
[[problems/discrepancy/E0176/claims/2026_09_30_aitobit|AItoBit]] claims
$N(k,2)\le50k^3$ for $k\ge2$ and
$N(k,c\sqrt k)\le4\lceil2/(1-c^2)\rceil^2k^3$ for $k\ge1$ and
$0\le c<1$.
[[problems/discrepancy/E0176/claims/2026_12_12_cowgill|Bo Cowgill]]
claims $N(k,\sqrt k)\le64k^5$ by taking $c=\sqrt{1-1/(2k)}$ in AItoBit's
estimate and rounding the squared discrepancy up.

**Results without a claim page.** Spencer's exact value
$N(k,1)=2^t(k-1)+1$ for $k=2^tm$, $m$ odd, settles the case $\ell=1$ of the
request for upper bounds, and with the parity identity it gives
$N(k,2)=N(k,1)$ for even $k$. erdosproblems.com cites it as [Sp73], an item
titled "Problems 185" in a 1973 Canadian bulletin, which this corpus has not
identified as a refereed research article rather than a problem-section
entry, and its proof is not recorded here; the value is recorded in this
section and on the Kitamura pages, which credit it, instead of on a page of
its own. The dated note of Matthew J. Goss, Jr. (forum name quantiterate),
*The parity collapse and entropy drain: first bounds on Erdős's discrepancy
threshold $N(k,2)$*, Zenodo, 19 June 2026, doi:10.5281/zenodo.20763838,
linked from the thread, derives $N(k,2)$ for even $k$ from parity and
Spencer's formula, computes $N(3,2)=9$, $N(5,2)=22$, $N(7,2)=49$,
$N(9,2)=65$ and $N(11,2)=112$, and conjectures $N(k,2)\le k^2$ for all
$k\ge2$; the even case is Spencer's result, the computed values decide no
displayed question, and the conjecture is not a result, so the note gets no
page.

For $0<c\le1$ the erdosproblems.com commentary credits [Er63d] with a
lower bound $N(k,ck)>(1+\alpha_c)^k$ with $\alpha_c\to0$ as $c\to0$
and $\alpha_c\to\sqrt2-1$ as $c\to1$. Erdős's
[[../library/discrepancy/erdos_1963_ramsey_es_van_der_waerden_tetelevel/theorem_iii|Theorem III]]
gives a lower bound exponential in $c^2k$ but does not state that limiting
base. [Hunter's comment](https://www.erdosproblems.com/forum/thread/176#post-78)
of 12 August 2025 states the local lemma bound
$N(k,ck)\gg2^k/\bigl(k^{O(1)}\sum_{i\ge(1+c)k/2}\binom ki\bigr)$, so
$N(k,ck)\ge(2-o(1))^k$ for large $k$ as $c\to1$. The sum includes
equality as in Hunter's comment. The strict inequality in the
erdosproblems.com commentary would give an empty sum at $c=1$.
These lower bounds alone settle none of the three questions.

T. Alexander Lystad's deposits of
[1 August](https://doi.org/10.5281/zenodo.21739847) and
[2 August 2026](https://doi.org/10.5281/zenodo.21761884) report values
of $N(k,2)$ for $2\le k\le13$ and $k=15$, including $N(13,2)=158$ and
$N(15,2)=225$. [Keven Crick](https://doi.org/10.5281/zenodo.25389578)
reports $N(6,4)=42$, $N(8,4)=66$, $N(10,4)=102$ and $N(7,5)=176$.

**Scope.** The endpoint argument does not settle the question restricted
to $0<c<1$ or the strict variant of [ErGr79]. The search of
erdosproblems.com was supplemented on 2026-12-20 by the Lean statements,
Cowgill's review, the Codex argument and Zenodo descriptions.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/davis_2026_solved_conjectures/_index|davis_2026_solved_conjectures]]
- [[../library/additive_combinatorics/davis_2026_solved_conjectures/erdos_176|davis_2026_solved_conjectures / erdos_176]]
- [[../library/additive_combinatorics/erdos_1979_old_new_problems_results_combinatorial_number/_index|erdos_1979_old_new_problems_results_combinatorial_number]]
- [[../library/additive_combinatorics/openai_2026_quantitative_superexponential_bounds_van_der_waerden_numbers/_index|openai_2026_quantitative_superexponential_bounds_van_der_waerden_numbers]]
- [[../library/additive_combinatorics/openai_2026_quantitative_superexponential_bounds_van_der_waerden_numbers/theorem_1_1|openai_2026_quantitative_superexponential_bounds_van_der_waerden_numbers / theorem_1_1]]
- [[../library/discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/_index|aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds]]
- [[../library/discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_sqrt|aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds / ap_prop_sqrt]]
- [[../library/discrepancy/aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds/ap_prop_two|aitobit_2026_erdos_problem_176_two_cubic_finite_forcing_bounds / ap_prop_two]]
- [[../library/discrepancy/erdos_1963_ramsey_es_van_der_waerden_tetelevel/_index|erdos_1963_ramsey_es_van_der_waerden_tetelevel]]
- [[../library/discrepancy/erdos_1963_ramsey_es_van_der_waerden_tetelevel/theorem_iii|erdos_1963_ramsey_es_van_der_waerden_tetelevel / theorem_iii]]

<!-- END problem library links -->
