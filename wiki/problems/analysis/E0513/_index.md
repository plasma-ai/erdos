---
name: problems/analysis/E0513
title: Problem 513
desc: |
  Asks for the greatest possible value of
  $\liminf_{r\to\infty}\max_n\lvert a_nr^n\rvert/\max_{\lvert z\rvert=r}\lvert f(z)\rvert$
  over transcendental entire functions $f=\sum a_nz^n$.
tags:
- Analysis
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 513

[[problems/analysis/_index|..]]

[[problems/analysis/E0513/claims/_index|claims/]]: The 6 claim pages of Problem 513, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** Let $f=\sum_{n=0}^\infty a_nz^n$ be a transcendental entire
function. What is the greatest possible value of

$$
\liminf_{r\to \infty} \frac{\max_n\lvert a_nr^n\rvert}{\max_{\lvert z\rvert=r}\lvert f(z)\rvert}?
$$

**Status.** Howe, Huffman, Kohlmeyer and Kruer claim an exact value
$B\approx0.58507882$, attained by a member of the He–Tang family.
Chaudhary claims the same value with a correction to the classification
of residues in their proof. Clunie and Hayman proved
$4/7<B\le2/\pi-c$ for an absolute $c>0$.

**Source.** [erdosproblems.com/513](https://www.erdosproblems.com/513), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #513,
https://www.erdosproblems.com/513.

**References.**

- [ClHa64] Clunie, J. and Hayman, W. K., The maximum term of a power series. J.
  Analyse Math. (1964), 143-186.
- [GrSh63] Gray, Alfred and Shah, S. M., A note on entire functions and a
  conjecture of Erdős. Bull. Amer. Math. Soc. (1963), 573-577.
- [HeTa26] Y. He and Q. Tang, Generalizing the Clunie-Hayman construction in an
  Erdős maximum-term problem. arXiv:2602.12217 (2026).

**Formalization.** The statement is in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/513.lean).
[[../library/analysis/chan_2026_erdos_problem_513_lean/exact_value_claim|Chan Tin Ping]]
and
[[../library/analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem|Sahil Chaudhary]]
give separate Lean developments of the sharp theorem.

## Current assessment

**The question (erdosproblems.com formulation of 2026-09-04; page last edited 2
April 2026).** The statement above: with $\mu(r,f)=\max_n\lvert a_nr^n\rvert$
the maximum term and $M(r,f)$ the maximum modulus of a transcendental entire
$f$ on $\lvert z\rvert=r$, the question asks for the largest possible value
of $\liminf_{r\to\infty}\mu(r,f)/M(r,f)$; write $B$ for the supremum of
these values over all such $f$. The label was OPEN; erdosproblems.com
cross-references [[problems/analysis/E0227/_index|Problem 227]]. The discussion
thread holds six comments: two of December 2025 agreeing that the statement
needs the word transcendental, which Clunie and Hayman assumed; Tang's
announcement of 13 February 2026 of the paper [HeTa26]; Tao's of the same day of
a page for the constant $B$ in Tao's repository of optimization constants;
Sothanaphan's of 1 March 2026 announcing the computation recorded below; and the
curator's of 2 April 2026 on citing the upper bound $2/\pi-c$.

**Known results.** As the erdosproblems.com commentary records them:
$1/2\le B\le1$ is elementary; Kövári observed, unpublished, that $B>1/2$; an
argument of Clunie reported by Gray and Shah [GrSh63] gives
$B\le2/\pi\approx0.63662$; Clunie and Hayman [ClHa64] proved $4/7<B\le2/\pi-c$
for an absolute $c>0$, with $4/7\approx0.57143$, the accepted partial claim
[[problems/analysis/E0513/claims/1964_12_01_clunie_hayman|Clunie and Hayman
1964]], the best refereed bounds on $B$; the Gray and Shah note has no claim
page, because its bound $B\le2/\pi$ is Clunie's argument reported by the
two authors and is contained in the bound Clunie and Hayman published the
following year.
[[problems/analysis/E0513/claims/2026_02_12_he_tang|He and Tang]]
[HeTa26] claim $B>0.58507$ (their Theorem 1.2; the commentary
prints $0.5850724$) by generalizing the Clunie-Hayman construction to a
two-parameter family $f_{K,\epsilon}$ with an exact formula for the limit
inferior over all radii and a ball-arithmetic certificate of a
unit-circle maximum. The commentary further credits a slight improvement to
$B>0.5850788$ to a computation by GPT, as the commentary names the system,
prompted by Sothanaphan. That computation is Sothanaphan's note of 27
February 2026, which names GPT-5.2 Thinking, announced in the discussion
thread on 1 March 2026 and recorded on its claim page,
[[problems/analysis/E0513/claims/2026_02_27_sothanaphan|Sothanaphan's
certified parameter improvement]]: an interval-arithmetic certificate for a
new parameter choice in the He-Tang family giving $B\ge0.585078819653$, of
which the commentary's figure is a truncation.
[[problems/analysis/E0513/claims/2026_08_02_lystad|Lystad]]
claims $B\ge0.5850788196$ and reports an independent verification of
Sothanaphan's bound by interval arithmetic.

**Exact value and attainment.**
[[problems/analysis/E0513/claims/2026_11_18_howe_huffman_kohlmeyer_kruer|Howe, Huffman, Kohlmeyer and Kruer]]
claim $B=1/A_*$, where $1.70917142<A_*<1.70917143$ and
[[../library/analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|three equations]]
specify the minimizing circle norm $A_*$ in the He–Tang family. For
the universal upper bound they study the gaps between indices of
successive maximal terms at radii where two terms tie. In §9.2 they
treat $\{0,u,v\}$ as an arithmetic progression when $u+2v=0$ modulo
the middle gap.
[[problems/analysis/E0513/claims/2026_11_26_chaudhary|Chaudhary]]
notes that $\{0,1,6\}$ modulo $13$ contradicts this classification.
He uses a reflection to apply the estimate for $\{0,v,3v\}$ instead.

**Search scope.** The erdosproblems.com problem page and proof-claims tab
(2026-10-06), its discussion thread (2026-10-07), Sothanaphan's note, the
description of Lystad's Zenodo record, and the library card of [HeTa26].
Hexagon v1, the erdosproblems.ai submission and the Lean statements of
Chan and Chaudhary were read on 2026-12-20. The sharp bound and the
correction have not been verified here. Neither development was replayed.

## The all-radius interface

The [[../library/analysis/he_2026_generalizing_clunie_hayman_construction_erdos_maximum/theorem_2_8|He–Tang formula]]
controls the liminf over all radii, not only the geometric subsequence.
For $A_n=\varepsilon^{n(n-1)/2}K^{-n(n+1)/2}$, $K>1$ and
$|\varepsilon|=1$, the nonzero coefficients have
$|A_n|^{1/n}\to0$, so $f=\sum_{n\ge0}A_nz^n$ is transcendental entire.
Between $K^m$ and $K^{m+1}$ its maximum term has index $m$.
Thus $\log\mu(r,f)$ is affine in $\log r$, while Hadamard's
three-circles theorem makes $\log M(r,f)$ convex. Their difference is
concave, so its minimum on each such interval occurs at an endpoint.
The bilateral scaling identity and the $O(1/r)$ negative Laurent tail
therefore give the source's exact formula
$\beta(f)=1/A(K,\varepsilon)$ for the full liminf.

This checks the analytic interface of Section 2 through Theorem 2.8, with
Hadamard's theorem imported. It supplies no universal upper bound or reduction
of every entire function to this family. The numerical certificate in Section 3
and Appendix A is not checked here. The proposed upper bound over all
transcendental entire functions requires the separate gap argument above.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/chan_2026_erdos_problem_513_lean/_index|chan_2026_erdos_problem_513_lean]]
- [[../library/analysis/chan_2026_erdos_problem_513_lean/canonical_exact_attained|chan_2026_erdos_problem_513_lean / canonical_exact_attained]]
- [[../library/analysis/chan_2026_erdos_problem_513_lean/exact_value_claim|chan_2026_erdos_problem_513_lean / exact_value_claim]]
- [[../library/analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/_index|chaudhary_2026_erdos_513_corrected_proof_lean_formalization]]
- [[../library/analysis/chaudhary_2026_erdos_513_corrected_proof_lean_formalization/sharp_maximum_term_theorem|chaudhary_2026_erdos_513_corrected_proof_lean_formalization / sharp_maximum_term_theorem]]
- [[../library/analysis/he_2026_generalizing_clunie_hayman_construction_erdos_maximum/_index|he_2026_generalizing_clunie_hayman_construction_erdos_maximum]]
- [[../library/analysis/he_2026_generalizing_clunie_hayman_construction_erdos_maximum/proposition_3_5|he_2026_generalizing_clunie_hayman_construction_erdos_maximum / proposition_3_5]]
- [[../library/analysis/he_2026_generalizing_clunie_hayman_construction_erdos_maximum/theorem_1_2|he_2026_generalizing_clunie_hayman_construction_erdos_maximum / theorem_1_2]]
- [[../library/analysis/he_2026_generalizing_clunie_hayman_construction_erdos_maximum/theorem_2_8|he_2026_generalizing_clunie_hayman_construction_erdos_maximum / theorem_2_8]]
- [[../library/analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/_index|howe_et_al_2026_sharp_constant_erdos_maximum_term_problem]]
- [[../library/analysis/howe_et_al_2026_sharp_constant_erdos_maximum_term_problem/theorem_1_1|howe_et_al_2026_sharp_constant_erdos_maximum_term_problem / theorem_1_1]]

<!-- END problem library links -->
