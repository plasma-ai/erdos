# Mathematical subject for Problem 1199

Frozen 2026-12-22 00:32 UTC.

Registry PALOMAR-2026-12-09-000064-v1, member `erdos-1199/Challenge.lean`.
Targets `Erdos1199.erdos_1199`.

# wiki/problems/ramsey_theory/E1199/_index.md

**Statement.** Is it true that in any $2$-colouring of $\mathbb{N}$ there exists
an infinite set $A$ such that all elements of $A+A$ are the same colour?

**Formulation.** The erdosproblems.com wording; the erdosproblems.com page shows
no last-edited date. Here $A+A=\{a+b:a,b\in A\}$ includes the doubles $2a$;
without them, for the pairwise sums of distinct elements, every finite coloring
has such an $A$: Leader and Williams derive this from Ramsey's theorem, and the
erdosproblems.com commentary from Hindman's theorem
([[problems/ramsey_theory/E0532/_index|Problem 532]]). Owings's original wording
([Ow74], Amer. Math. Monthly problem E 2494, p. 902; the quotation in
[HLSXXZ26], p. 1, agrees with it): "Prove or disprove: Given any subset $B$ of
$N$, there exists an infinite set $A\subseteq N$ such that $A+A\subseteq B$ or
$A+A\subseteq N\setminus B$", where the print's $N$ is the set of natural
numbers, with $A+A$ defined on the same page as the set of sums $a_1+a_2$,
$a_1,a_2\in A$, so that the doubles are included; the proposal is posed to prove
or disprove and states no expected answer. Erdős's versions ask for an infinite
sequence with "all the sums $x_i+x_j$ ($i=j$ permitted)" in one class ([Er77c],
p. 58; [Er80], p. 104, writes the sums as $a_i+a_j$). Hindman's form ([Hi79],
p. 19) asks the same for $r$ cells: "Must there exist some $i<r$ and some
sequence $\langle x_n\rangle_{n<\omega}$ of distinct members of $N$ such that
$x_m+x_n\in A_i$ whenever $\{m,n\}\subseteq\omega$?" The erdosproblems.com
question is $r=2$, and the answer is no for every $r\ge3$ ([Hi79], p. 19: "It is
shown in section 2 that the answer is 'no' if $r\ge3$"). The erdosproblems.com
source key is [Er80, p. 104].

# wiki/problems/ramsey_theory/E1199/claims/2026_07_19_huang_lian_shao_xiao_xu_zhang.md

**Claim.** For every partition $\mathbb{N}=C_1\sqcup C_2$ there are
$i\in\{1,2\}$ and an infinite $B\subseteq\mathbb{N}$ with

$$
B+B\subseteq C_i,
$$

where $B+B=\{x+y:x,y\in B\}$ includes the doubles $2x$. This is Theorem 1.1 of
the preprint of Huang, Lian, Shao, Xiao, Xu and Zhang, arXiv:2607.17333 (v1 of
19 July 2026, the date this page is named by; v3 of 29 July 2026), and it is
equivalent to the question of
[[problems/ramsey_theory/E1199/_index|Problem 1199]] (a two-cell partition in
place of a 2-coloring, $B+B$ in place of $A+A$), so a proof settles the problem
in the affirmative. The library records the statement on the result page
[[../library/ramsey_theory/huang_2026_affirmative_answer_owings_sumset_question/theorem_1_1|Theorem 1.1]]
of the card
[[../library/ramsey_theory/huang_2026_affirmative_answer_owings_sumset_question/_index|huang_2026_affirmative_answer_owings_sumset_question]].
The preprint's route, as its abstract and Section 2 name it, is topological
dynamics and ultrafilters: the proof of Theorem 1.1 (Section 3, pp. 14--19)
supposes that no infinite $B$ has $B+B$ monochromatic, builds from the given
coloring a second coloring with a thick color class, and applies Hindman's
admissible-partition theorem, Corollary 2.10 of that 1979 paper (the library's
[[../library/ramsey_theory/hindman_1979_partitions_sums_integers_repetition/corollary_2_10|Corollary 2.10]]
page, recorded as
[[problems/ramsey_theory/E1199/claims/1979_07_01_hindman|its own claim page]]),
to reach a contradiction. The same preprint claims the weighted form,
$(m+\ell)B\cup\{mx+\ell y:x,y\in B,x<y\}$ monochromatic for every
$m,\ell\in\mathbb{N}$ (its Theorem 1.6, p. 4), of which Theorem 1.1 is the case
$m=\ell=1$, and asserts (Section 5.3, p. 35) that the three-fold version,
$B+B+B$ monochromatic, fails for some two-coloring. With Hindman's three-cell
counterexample, which the problem page records, the claim would make two the
largest number of colors for which the question has a positive answer, "the
exact finite-color threshold" in the preprint's phrase (p. 2).

# library/extremal_graph_theory/leung_2026_formal_conjectures_proofs/erdos_1199.md

**Statement.** In `Solution.lean`, for every map from the nonnegative
integers to two colors there is an infinite subset $A$ such that any two
members of $A+A$ have the same color. Here $A+A$ includes $2a$ for each
$a\in A$.
