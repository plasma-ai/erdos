---
name: problems/analysis/E0514
title: Problem 514
desc: |
  Asks whether every transcendental entire function $f$ has a path to infinity
  on which $\lvert f(z)/z^n\rvert\to\infty$ for all $n$, how long it must be,
  and whether $\lvert f\rvert$ can outgrow a fixed function of its maximum
  modulus.
tags:
- Analysis
parts: [path, length, growth]
status: claimed
claim: answered
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 514

[[problems/analysis/_index|..]]

[[problems/analysis/E0514/claims/_index|claims/]]: The 3 claim pages of Problem 514, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $f(z)$ be an entire transcendental function. Does there exist
a path $L$ so that, for every $n$,

$$
\lvert f(z)/z^n\rvert \to \infty
$$

as $z\to \infty$ along $L$?

Can the length of this path be estimated in terms of $M(r)=\max_{\lvert
z\rvert=r}\lvert f(z)\rvert$? Does there exist a path along which $\lvert
f(z)\rvert$ tends to $\infty$ faster than a fixed function of $M(r)$ (such that
$M(r)^\epsilon$)?

**Formulation.** The statement asks three questions, the parts `path`,
`length` and `growth` of this page. Erdős [Er61] (IV.6, p. 249) states
the third as growth faster than a fixed function of $M(r)$, giving
$M(r)^\epsilon$ as an example; the erdosproblems.com display prints "such that"
where such as is meant. The page reads the comparison function as fixed
before the entire function is chosen, which is how both claimants read
it: a function chosen after $f$ makes the question trivially yes, since
$\lvert f\rvert\to\infty$ along the path of the first question and any
slower function of $M(r)$ then works. The standing targets this reading,
with the power $M(r)^\epsilon$ as its special case.

**Status.** Lewis, Rossi and Weitsman's theorem gives a path as in the
first question and bounds its total length inside the disk by
$O(M(r)^\epsilon)$ for every $\epsilon>0$. Oriike claims that for each
fixed divergent comparison some transcendental entire function fails to
outgrow it on every path to infinity. Benson claims a Lean proof of
this negative answer to the third question.

**Source.** [erdosproblems.com/514](https://www.erdosproblems.com/514), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #514,
https://www.erdosproblems.com/514.

**References.**

- [Ch26] Chojecki, P., A note on an Erdős path problem for transcendental
  entire functions. Note (2026), https://www.ulam.ai/research/erdos514.pdf.
- [Er61] Erdős, Paul, Some unsolved problems. Magyar Tud. Akad. Mat. Kutató
  Int. Közl. (1961), 221-254.
- [Er80] Eremenko, A. È., Growth of entire and subharmonic functions on
  asymptotic curves. Sib. Math. J. 21 (1980), no. 5, 673-683.
- [GoEr80] Gol'dberg, A. A. and Eremenko, A. È., On asymptotic curves of
  entire functions of finite order. Math. USSR-Sb. 37 (1980), 509-533.
- [Ha60] Hayman, W. K., On the growth of integral functions on asymptotic
  paths. J. Indian Math. Soc. (N.S.) 24 (1960), 251-264.
- [La22] Langley, J. K., Complex flows, escape to infinity and a question of
  Rubel. Ann. Fenn. Math. 47 (2022), 885-894.
- [LRW84] Lewis, John and Rossi, John and Weitsman, Allen, On the growth of
  subharmonic functions along paths. Ark. Mat. (1984), 109-119.
- [Or26] Oriike, Yuta, A negative answer to the universal-function version
  of Erdős's third question in Problem 514. Note (2026), revised May 2026.
- [Ta76] Talpur, M. N. M., On the growth of subharmonic functions on
  asymptotic paths. Proc. London Math. Soc. (3) 32 (1976), no. 2, 193-198.
- [Wu85] Wu, Jang-Mei, Length of paths for subharmonic functions. J. London
  Math. Soc. (2) 32 (1985), 497-505.

**Formalization.** The
[formal-conjectures file](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/514.lean)
states all three questions. The path and length statements are `parts.i`
and `variants.length_bound`. The fixed comparison in the Formulation
above is `variants.fixed_comparison`. The declaration `parts.iii` concerns
the power example, allowing the exponent to depend on $f$. The
[[problems/analysis/E0514/claims/1984_12_01_lewis_rossi_weitsman|path and length page]]
records the developments by HongJin HE and Sven Hardy Benson.
[[problems/analysis/E0514/claims/2026_04_28_oriike|Oriike's page]]
records his Lean file and Benson's formalization for the third question.

## Current assessment

**The question (erdosproblems.com formulation of 2026-09-04; page last edited 18
January 2026).** For a transcendental entire function $f$ with maximum
modulus $M(r)$: does a path to infinity exist on which
$\lvert f(z)/z^n\rvert\to\infty$ for every $n$ (`path`); can the length
of such a path be bounded in terms of $M(r)$ (`length`); and does a path
exist on which $\lvert f\rvert$ grows faster than a fixed function of
$M(r)$, such as $M(r)^\epsilon$ (`growth`)? The Formulation above fixes
the reading of the third question. The label was OPEN; erdosproblems.com credits
Boas, unpublished, with the first question, as [Er61] does, where Erdős
says he conjectured it and Boas proved it without publishing; the
statement was given the word transcendental after a thread comment of 17
January 2026.

**Answers.** The first question is answered yes in refereed print by Theorem 1
of Lewis, Rossi and Weitsman [LRW84], applied to $u=\log\lvert f\rvert$: there
is a path on which $\log\lvert f(z)\rvert/\log\lvert z\rvert\to\infty$, which is
the accepted partial claim
[[problems/analysis/E0514/claims/1984_12_01_lewis_rossi_weitsman|Lewis, Rossi
and Weitsman 1984]]; the same theorem settles
[[problems/analysis/E0515/_index|Problem 515]]. Lewis, Rossi and Weitsman
present Theorem 1 as a generalization of Huber's Theorem A, one path for each
exponent, and of Talpur's Theorem B [Ta76], which already gives, for every $u$
subharmonic in the plane with $M(r,u)/\log r\to\infty$, a path to infinity on
which $u(z)/\log\lvert z\rvert\to\infty$; so the first question was already
answered in refereed print by Talpur's theorem with $u=\log\lvert f\rvert$, and
the 1984 paper's addition is the integral condition on the same path. Talpur's
paper has no claim page: erdosproblems.com does not credit it, and its theorem
is the path clause of the accepted claim. Boas's proof has no manuscript and no
page. The second question is answered yes by the same theorem of [LRW84]: since
$\lvert f\rvert\le M(R)$ on $\lvert z\rvert\le R$, the part of the path inside
$\lvert z\rvert<R$ has length at most
$M(R)^\epsilon\int e^{-\epsilon u}\lvert\mathrm{d}z\rvert=O(M(R)^\epsilon)$
for every $\epsilon>0$, a deduction the accepted claim page writes out. The
paper states no length bound. Theorem 1 of
[[problems/analysis/E0514/claims/2026_04_20_chojecki|Chojecki's note]]
[Ch26] writes out the deduction for the initial segment from Wu's
restatement ([Wu85], Theorem B).

For the third question, Theorem 1 of Oriike's note [Or26] claims that
for every nondecreasing $\Phi\to\infty$ there is a transcendental
entire $f$ with $\liminf\lvert f\rvert/\Phi(M_f)=0$ along every path to
infinity. The revised note derives this from Hayman's theorem [Ha60]
(Theorem 2) on growth along asymptotic paths through a selection lemma, keeping
its direct construction as a second proof. See
[[problems/analysis/E0514/claims/2026_04_28_oriike|Oriike 2026]]. Chojecki's
Theorem 2 claims to refute the power example $M(r)^\epsilon$ independently, from
Langley's theorem [La22], but by its own Remark 7 not the fixed-function
reading. Hayman's paper has no claim page: erdosproblems.com does not credit it,
its theorem refutes the power example directly only as the two notes read it,
and the deduction of the fixed-function answer is Oriike's.

**Other inputs.** A thread post of 7 August 2026 by Eremenko names two
papers, Gol'dberg and Eremenko [GoEr80] and Eremenko [Er80], as
essentially settling the length and growth questions for entire functions
of finite order; the post states no theorem, erdosproblems.com does not credit
the papers, and they are recorded here without a claim page. The joint paper of
Chojecki and Oriike announced in the thread on 5 June 2026 is not recorded as a
preprint. Sothanaphan's thread checks of the two notes (20 April, 29 April and
10 May 2026), and Sothanaphan's streamlined derivation of Chojecki's result
produced with GPT-5.5 Thinking, are recorded on the two claim pages as thread
posts, not as review evidence. The proof-claims tab is empty.

**Lean statements.** HE's
[[../library/ramsey_theory/he_2026_erdos_lean/erdos_514|path argument]]
uses Taylor shifts. Benson's
[[../library/analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/length_variant|length estimate]]
counts every visit to the disk. Its little-o form follows from the
simultaneous big-O bounds by using $\epsilon/2$ in place of $\epsilon$.
His
[[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_fixed_comparison|fixed-comparison statement]]
matches Oriike's Corollary 1, without a monotonicity requirement.
Palomar reports verification of Benson's path and comparison development
on 8 December 2026 and of the length development on 10 December.

**Search scope.** The erdosproblems.com problem page, its discussion thread and
the community database (2026-10-07), and its proof-claims tab; the two notes and
Oriike's Lean file at the revisions the claim pages link; arXiv for the
announced joint paper (2026-10-07, none found). The formal-conjectures
file, HE's development and Benson's registered statements were consulted
on 2026-12-20. The Lean proofs have not been rebuilt or replayed here.

## Known results

- Lewis, Rossi and Weitsman [LRW84] prove, for every subharmonic $u$ in
  the plane with $\max_{\lvert z\rvert=r}u/\log r\to\infty$, a path to
  infinity on which $u(z)/\log\lvert z\rvert\to\infty$ and
  $\int e^{-\lambda u}\lvert\mathrm{d}z\rvert<\infty$ for every
  $\lambda>0$. With $u=\log\lvert f\rvert$ this answers the first question
  yes, and the integral condition bounds the length of the path inside
  $\lvert z\rvert<R$ by $O(M(R)^\epsilon)$, answering the second yes: the
  accepted partial claim
  [[problems/analysis/E0514/claims/1984_12_01_lewis_rossi_weitsman|Lewis,
  Rossi and Weitsman 1984]].
- Wu [Wu85] restates that theorem as Theorem B and sharpens the length
  estimates for paths of subharmonic functions of finite lower order
  (recorded on the
  [[../library/analysis/wu_1985_length_paths_subharmonic_functions/_index|library card]]).
- [[problems/analysis/E0514/claims/2026_04_20_chojecki|Chojecki]]
  [Ch26] claims the first two answers with the bound
  $O(M(R,f)^\epsilon)$ for every $\epsilon>0$ up to first exit and a
  negative answer for the power example of the third.
- [[problems/analysis/E0514/claims/2026_04_28_oriike|Oriike]]
  [Or26] claims a negative answer for every fixed comparison function,
  from Hayman [Ha60] and by a direct construction.
- Benson claims that the
  [[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_cardinal_threshold|least size of a family of divergent comparisons]]
  from which one can choose a comparison for each $f$ is the dominating
  number $\mathfrak d$. This extends the third question.
- Gol'dberg and Eremenko [GoEr80] and Eremenko [Er80] study the length of
  asymptotic curves and the growth along them for entire functions of
  finite order; named in the thread, not assessed here.
<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/_index|benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons]]
- [[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_i|benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons / parts_i]]
- [[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/parts_iii|benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons / parts_iii]]
- [[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_cardinal_threshold|benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons / variants_cardinal_threshold]]
- [[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_fixed_comparison|benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons / variants_fixed_comparison]]
- [[../library/analysis/benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons/variants_hayman|benson_2026_erdos_514_paths_entire_functions_universal_growth_comparisons / variants_hayman]]
- [[../library/analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/_index|benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path]]
- [[../library/analysis/benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path/length_variant|benson_2026_erdos_514_total_disk_length_superpolynomial_escape_path / length_variant]]
- [[../library/analysis/chojecki_2026_note_erdos_path_problem_transcendental_entire/_index|chojecki_2026_note_erdos_path_problem_transcendental_entire]]
- [[../library/analysis/chojecki_2026_note_erdos_path_problem_transcendental_entire/theorem_1|chojecki_2026_note_erdos_path_problem_transcendental_entire / theorem_1]]
- [[../library/analysis/chojecki_2026_note_erdos_path_problem_transcendental_entire/theorem_2|chojecki_2026_note_erdos_path_problem_transcendental_entire / theorem_2]]
- [[../library/analysis/oriike_2026_negative_answer_universal_function_version_erdos/_index|oriike_2026_negative_answer_universal_function_version_erdos]]
- [[../library/analysis/oriike_2026_negative_answer_universal_function_version_erdos/corollary_1|oriike_2026_negative_answer_universal_function_version_erdos / corollary_1]]
- [[../library/analysis/oriike_2026_negative_answer_universal_function_version_erdos/theorem_1|oriike_2026_negative_answer_universal_function_version_erdos / theorem_1]]
- [[../library/analysis/wu_1985_length_paths_subharmonic_functions/_index|wu_1985_length_paths_subharmonic_functions]]
- [[../library/analysis/wu_1985_length_paths_subharmonic_functions/theorem_2|wu_1985_length_paths_subharmonic_functions / theorem_2]]
- [[../library/analysis/wu_1985_length_paths_subharmonic_functions/theorem_b|wu_1985_length_paths_subharmonic_functions / theorem_b]]
- [[../library/ramsey_theory/he_2026_erdos_lean/_index|he_2026_erdos_lean]]
- [[../library/ramsey_theory/he_2026_erdos_lean/erdos_514|he_2026_erdos_lean / erdos_514]]

<!-- END problem library links -->
