---
name: problems/additive_combinatorics/E0790
title: Problem 790
desc: |
  Every set of $n$ integers has a sum-free subset of size
  $\gg n/(\log n)^2$. Thus $l(n)/\sqrt n$ tends to infinity and
  no fixed $c>0$ gives $l(n)<n^{1-c}$ eventually.
tags:
- Additive combinatorics
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:57:53Z
---

# Problem 790

[[problems/additive_combinatorics/_index|..]]

[[problems/additive_combinatorics/E0790/claims/_index|claims/]]: The 3 claim pages of Problem 790, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $l(n)$ be maximal such that if $A\subset\mathbb{Z}$ with
$\lvert A\rvert=n$ then there exists a sum-free $B\subseteq A$ with $\lvert
B\rvert \geq l(n)$ - that is, $B$ is such that there are no solutions to

$$
a_1=a_2+\cdots+a_r
$$

with $a_i\in B$ all distinct.

Estimate $l(n)$. In particular, is it true that $l(n)n^{-1/2}\to \infty$? Is it
true that $l(n)< n^{1-c}$ for some $c>0$?

**Formulation.** The erdosproblems.com wording as accessed 2026-09-18 (page last
edited 23 January 2026). "Sum-free" here means that no element of $B$ is the sum
of two or more other elements of $B$ (with $r=2$ the relation $a_1=a_2$ has no
solution in distinct elements, so the condition bites for $r\ge3$); this is
the condition of Choi, Komlós and Szemerédi ("no integer in it is the sum of
distinct integers of the same subsequence", p. 307) and of Erdős's $g(n)$ of
1965 ("no $a_{i_k}$ is the sum of other $a_{i_j}$'s", printed p. 188) and
$l(n)$ of 1973 ("no $a_{i_j}$ is the distinct sum of other $a_{i_r}$'s",
printed p. 130). It is stronger than the two-term condition of
[[problems/additive_combinatorics/E0792/_index|Problem 792]], so $l(n)$ is at
most that problem's function in its distinct-summand form and the two-term
results do not transfer here. erdosproblems.com and the 1975 paper state the
question for integers; Erdős stated it for real numbers. Integer sets are real
sets, so the real-set minimum is at most $l(n)$, and Erdős's rotation proof of
the first lower bound works for reals; whether the two functions agree is not
asserted here. The second displayed question is read for all sufficiently
large $n$, the reading of Erdős's 1973 sentence "Probably $l(n)<n^{1-c}$ holds
for some $c>0$" and of the commentary's bounds, all stated with $\ll$: since
$l(n)\le n$, with $l(1)=1$ and $l(2)=2$ (any set of at most two elements is
sum-free, a relation in distinct elements needing $r\ge3$), the inequality
$l(n)<n^{1-c}$ fails at $n=1$ and $n=2$ for every $c>0$, a small-$n$
convention on an estimate question and not a defect of the wording (an
observation made on this page). The booklet of 1999 asks instead whether a
subset of linear size is always possible (item 1.22 b)), which Choi's 1973
bound $l(n)\ll n(\log\log n)^{-1/2}$ had already answered in the negative, and
the 1975 upper bound answers again. The erdosproblems.com source keys are [Er65,
p. 188], [Er73, p. 130] and [Va99, 1.22].

**Status.** Yes to the first question and no to the second.
[[problems/additive_combinatorics/E0790/claims/1975_01_01_choi_komlos_szemeredi|Choi, Komlós and Szemerédi]]
proved $l(n)/\sqrt n\to\infty$ and the upper bound below.
[[problems/additive_combinatorics/E0790/claims/2026_09_13_korsky|Samuel Korsky]]
proved the lower bound.

$$
\frac{n}{(\log n)^2}\ll l(n)\ll\frac{n}{\log n}.
$$

Thus $l(n)=n^{1-o(1)}$. For every fixed $c>0$,
$l(n)/n^{1-c}\to\infty$. The two estimates leave a logarithmic gap.

**Source.** [erdosproblems.com/790](https://www.erdosproblems.com/790),
accessed 2026-09-18: the problem page (OPEN, with the erdosproblems.com note
that no finite computation can resolve it; last edited 23 January 2026; source
keys [Er65, p.188], [Er73, p.130], [Va99, 1.22]; commentary citing [CKS75] and
Problem 876; a thanks line naming one contributor; indicators "Formalised
statement? No" and the OEIS indicator "Possible"), its one-comment discussion
thread (30 October 2025) and its proof-claim tab with one full claim (13
September 2026). Cite as: T. F. Bloom, Erdős Problem #790,
https://www.erdosproblems.com/790, accessed 2026-09-18.

**References.**

- [CKS75] Choi, S. L. G., Komlós, J. and Szemerédi, E., On sum-free
  subsequences. Trans. Amer. Math. Soc. 212 (1975), 307--313, DOI
  10.1090/S0002-9947-1975-0376594-1 (Crossref record accessed 2026-09-18);
  the Theorem, display (1.1), printed p. 307; the closing remark, printed
  p. 313. Library home:
  [[../library/additive_combinatorics/choi_1975_sum_free_subsequences/_index|choi_1975_sum_free_subsequences]];
  result page
  [[../library/additive_combinatorics/choi_1975_sum_free_subsequences/theorem|Theorem]].
- [Er65] Erdős, P., Extremal problems in number theory. Proc. Sympos. Pure
  Math. VIII (Theory of Numbers), Amer. Math. Soc. (1965), 181--189, DOI
  10.1090/pspum/008/0174539; the $g(n)$ passage with inequality (30),
  printed p. 188; the Additions (a later layer), printed p. 190. Library
  home:
  [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/_index|erdos_1965_extremal_problems_number_theory]];
  result page
  [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/inequality_30|inequality (30)]].
- [Er73] Erdős, P., Problems and results on combinatorial number theory. A
  survey of combinatorial theory (Proc. Internat. Sympos., Colorado State
  Univ., Fort Collins, Colo., 1971), North-Holland (1973), 117--138;
  Section 9, the $l(n)$ paragraph, printed p. 130. Library home:
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]];
  result page
  [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/section_9|Section 9]].
- [Va99] Various, Some of Paul's favorite problems. Booklet for the
  conference "Paul Erdős and his mathematics", Budapest, July 1999; item
  1.22 b). Library home:
  [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]];
  result page
  [[../library/number_theory/various_1999_some_pauls_favorite_problems/problem_1_22|Problem 1.22]].
- [Ch73] Choi, S. L. G., The largest sum-free subsequence from a sequence
  of $n$ numbers. Proc. Amer. Math. Soc. 39 (1973), no. 1, 42--44, DOI
  10.1090/S0002-9939-1973-0313216-3: for the real-number function, the
  bound $g(n)>\frac{35}{36}n^{1/2}$ for $n\ge n_0$, as the zbMATH review
  (Zbl 0248.10041) states it, where [Er73] reports $l(n)>(1+c)n^{1/2}$; and
  On sequences not containing a large sum-free subsequence, Proc. Amer.
  Math. Soc. 41 (1973), no. 2, 415--418, DOI
  10.1090/S0002-9939-1973-0325563-X: for $n$ large, a sequence of $n$
  integers whose largest sum-free subsequence has at most
  $cn(\log\log n)^{-1/2}$ integers (the abstract, Crossref record), so
  that $l(n)=o(n)$. Not held; listed as references 2 and 4 of [CKS75] and
  in the Additions of [Er65].

**Formalization.** The
[[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790|Left to Solve proofs]]
give both estimates and both answers on the same definition of $l(n)$.
The account `0xa2d` contributed the lower bound and its consequences,
and `caa1982` the upper bound. Earlier formalizations by
[[../library/ramsey_theory/he_2026_erdos_lean/erdos_790|HongJin HE]]
and, separately, Jensen Kohlmeyer and Liam Kruer state Korsky's lower
bound and its consequences.

## Current assessment

**The two questions.** The erdosproblems.com formulation asks first
whether $l(n)/\sqrt n$ tends to infinity and then whether the upper
bound admits a fixed power saving.
The 1975 theorem resolves the first. For the second, the explicit
lower bound for $n\ge2$ gives, with natural logarithms,

$$
\frac{l(n)}{n^{1-c}}\ge\frac{n^c}{1024(\log n)^2}\to\infty
\qquad(c>0).
$$

This proves the prediction in the
[[../library/additive_combinatorics/choi_1975_sum_free_subsequences/remark_p313|closing remark of the 1975 paper]].
The upper estimate still gives $l(n)=o(n)$, so a fixed positive
fraction of the input is impossible. A related question for infinite
sequences appears in
[[problems/additive_combinatorics/E0876/_index|Problem 876]].

**The origins.** [Er65], printed p. 188, defines the function in Erdős's words:
"Denote by $g(n)$ the largest integer so that from any set of $n$ real numbers
$a_1,\dots,a_n$ one can always select $g(n)=k$ of them $a_{i_1},\dots,a_{i_k}$
so that no $a_{i_k}$ is the sum of other $a_{i_j}$'s." After the companion
$h(n)$ (the function of
[[problems/additive_combinatorics/E0789/_index|Problem 789]]) the paper states,
by the method of its Theorem 2, the displays "(30) $g(n)\ge\sqrt{(n/2)}$ and
(31) $h(n)\ge n^{1/3}$", describes the set $I_r$ behind (30) as the $\alpha$ for
which $a_r\alpha\pmod1$ lies between $1/\sqrt{2n}$ and $\sqrt{2/n}$, calls both
displays probably far from best possible, and claims that complicated arguments
give $g(n)=o(n)$, adding that probably $g(n)<n^{1-c_9}$ for some $c_9>0$. The
printed (30) is $\sqrt{n/2}$, erdosproblems.com's $(n/2)^{1/2}$. [Er73], printed
p. 130, restates the definition for real numbers with "no $a_{i_j}$ is the
distinct sum of other $a_{i_r}$'s", recalls Erdős's $l(n)\ge\sqrt{n/2}$ and
Choi's improvement to $l(n)>(1+c)\sqrt n$ (a constant above $1$ that the zbMATH
review of [Ch73] does not match: it gives $35/36$), expects
$l(n)/\sqrt n\to\infty$ while noting that Choi's method does not even seem to
give $l(n)>2\sqrt n$, withdraws the claim $l(n)=o(n)$ for want of a
reconstructible proof, and closes with "Probably $l(n)<n^{1-c}$ holds for some
$c>0$." The Additions to the 1965 paper (printed p. 190, a later layer) list
Choi's papers of 1973. [Va99], item 1.22 b): "Avoid $b_2$ [sic]
$=b_2+b_3+\dots+b_m$ for any number of distinct $b_i\in B$. Is $k>cn$ always
possible?" (the first symbol is evidently $b_1$). The three passages prove
nothing beyond the sketch of (30).

**The 1975 bounds.** The
[[../library/additive_combinatorics/choi_1975_sum_free_subsequences/theorem|Theorem]]
of [CKS75], printed p. 307: "Let $f(n)$ denote the largest quantity so that
every sequence of $n$ distinct integers has a sum-free subsequence consisting of
$f(n)$ integers", a subsequence being sum-free "if no integer in it is the sum
of distinct integers of the same subsequence"; "THEOREM. We have (1.1)
$(n\log n/\log\log n)^{1/2}\ll f(n)\ll n(\log n)^{-1}$." The paper's $f(n)$ is
erdosproblems.com's $l(n)$. The upper bound (Section 2, pp. 307--310) is the
explicit set $A=A_0\cup\dots\cup A_{s+1}$ with $A_i=2^i[t,2t)$ for $i\le s$,
$A_{s+1}$ any $n-t(s+1)$ further integers and $t=[n(\log n/3)^{-1}]$, shown by a
lemma on sequences with few distinct pairwise sums to have no sum-free
subsequence larger than a constant times $n(\log n)^{-1}$ (display (2.4)); the
lower bound (Section 3, pp. 310--313) extracts subsequences with monotone gaps
and proves a Proposition P by induction on blocks. The closing remark (p. 313)
says that iterating the lower-bound process gives $f(n)>\sqrt n\,w^2/2$, and
after $k$ iterations $f(n)>\sqrt n\,w^k/k!$, which reaches $n^{1/2+\epsilon}$, a
computation the authors omit as messy; it ends: "It is conceivable that
$f(n)>n^{1-\epsilon}$ for every $\epsilon$ and $n\ge n_0(\epsilon)$." The lower
bound settles the first question. The paper credits earlier results of
Erdős, Choi and Cantor. Its reference for Cantor says “to appear.”

**Korsky's lower bound.** Korsky replaces the extraction of subsequences
with monotone gaps by repeated halving. Each element of a positive set
gets $O(\log n)$ distances. A difference between two elements is
approximated within a factor of two by a distance at one endpoint.
In a forbidden sum, the difference of the largest two terms lies
between the third-largest term and $n$ times that term. The distance
lists constrain which dyadic intervals can contain the third term.
Averaging over colorings gives a large subset avoiding these relations.
Removing zero and choosing one sign extends the argument to integers.

**Sources and limits.** The 2026 search covered erdosproblems.com, the
community database, Formal Conjectures, arXiv, Crossref and the printed
sources above. The two 1973 papers by Choi were known through other
sources. The erdosproblems.com label was OPEN through 6 October
2026. On 22 December 2026 the
[[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790|five Lean statements]]
were checked, including the explicit lower bound and the 1975 upper
bound. The 1975 lower estimate follows from Korsky's bound. Its
original proof was outside that check. The precise order of growth
remains undetermined by these results.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_combinatorics/bedert_2025_large_sum_free_subsets_sets_integers/_index|bedert_2025_large_sum_free_subsets_sets_integers]]
- [[../library/additive_combinatorics/choi_1975_sum_free_subsequences/_index|choi_1975_sum_free_subsequences]]
- [[../library/additive_combinatorics/choi_1975_sum_free_subsequences/lemma|choi_1975_sum_free_subsequences / lemma]]
- [[../library/additive_combinatorics/choi_1975_sum_free_subsequences/remark_p313|choi_1975_sum_free_subsequences / remark_p313]]
- [[../library/additive_combinatorics/choi_1975_sum_free_subsequences/theorem|choi_1975_sum_free_subsequences / theorem]]
- [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/_index|erdos_1965_extremal_problems_number_theory]]
- [[../library/additive_combinatorics/erdos_1965_extremal_problems_number_theory/inequality_30|erdos_1965_extremal_problems_number_theory / inequality_30]]
- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/_index|erdos_1973_problems_results_combinatorial_number_theory]]
- [[../library/additive_combinatorics/erdos_1973_problems_results_combinatorial_number_theory/section_9|erdos_1973_problems_results_combinatorial_number_theory / section_9]]
- [[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/_index|left_to_solve_2026_erdos_790_lean]]
- [[../library/additive_combinatorics/left_to_solve_2026_erdos_790_lean/erdos_790|left_to_solve_2026_erdos_790_lean / erdos_790]]
- [[../library/number_theory/various_1999_some_pauls_favorite_problems/_index|various_1999_some_pauls_favorite_problems]]
- [[../library/number_theory/various_1999_some_pauls_favorite_problems/problem_1_22|various_1999_some_pauls_favorite_problems / problem_1_22]]
- [[../library/ramsey_theory/he_2026_erdos_lean/_index|he_2026_erdos_lean]]
- [[../library/ramsey_theory/he_2026_erdos_lean/erdos_790|he_2026_erdos_lean / erdos_790]]

<!-- END problem library links -->
