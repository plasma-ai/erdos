---
name: problems/analysis/E0906
title: Problem 906
desc: |
  Asks whether there is a transcendental entire function $f$ such that, for
  every infinite sequence $n_1<n_2<\cdots$, the zeros of the derivatives
  $f^{(n_k)}$ together are dense in the plane.
tags:
- Analysis
- Iterated functions
status: claimed
claim: proved
created: 2026-09-04T09:17:27Z
updated: 2026-12-20T02:34:48Z
---

# Problem 906

[[problems/analysis/_index|..]]

[[problems/analysis/E0906/claims/_index|claims/]]: The 7 claim pages of Problem 906, one per claimant's result. The problem's
standing derives from them.

***

**Statement.** Is there an entire non-zero function $f:\mathbb{C}\to \mathbb{C}$
such that, for any infinite sequence $n_1<n_2<\cdots$, the set

$$
\{ z: f^{(n_k)}(z)=0 \textrm{ for some }k\geq 1\}
$$

is everywhere dense?

**Statement (modified).** Is there an entire transcendental function
$f:\mathbb{C}\to \mathbb{C}$ such that, for any infinite sequence
$n_1<n_2<\cdots$, the set

$$
\{ z: f^{(n_k)}(z)=0 \textrm{ for some }k\geq 1\}
$$

is everywhere dense?

**Notes.** The erdosproblems.com wording is trivially true: every non-zero
polynomial, the constant $1$ among them, is an entire non-zero function whose
derivatives of order above its degree vanish identically, so for every sequence
$n_1<n_2<\cdots$ the set contains the whole plane. The failure covers the whole
class of polynomials, so it is a failure of setting, not of range. Tang pointed
it out, as the erdosproblems.com commentary records. The change replaces
"non-zero" by "transcendental"; a transcendental entire function is non-zero,
and nothing else changes. The evidence is erdosproblems.com's own commentary,
which records the polynomial failure and gives the intended form, $f$
transcendental, while erdosproblems.com kept the label OPEN, which only that
form fits; the formal-conjectures statement file, which counts with
erdosproblems.com, states the same form. The defect is already in the poser's
text: Erdős's question (i) in [Er82e, p. 72, §IV.1] asks for an entire function
$f(z)$ with the roots of the $f^{(n_i)}$ everywhere dense, with no condition
that excludes polynomials, and erdosproblems.com's "non-zero" excludes only the
zero function. The correction does not rest on Erdős's Hungarian paper (Some
remarks on a paper of Kővári, Mat. Lapok 7 (1956), 214--217), where [Er82e] says
the question was raised, or on [BaSc72]. The form follows from the
erdosproblems.com commentary and label, not from the results that settle it. The
polynomial observation answers the erdosproblems.com wording only and counts for
nothing; no claim page records it, since no one presented it as settling the
problem. The page's standing judges the modified Statement.

**Status.** Claimed. Seven manuscripts claim constructions giving a zero
of every sufficiently high derivative in each fixed open disk. Kohlmeyer
and Kruer claim that order one suffices. Several examples conflict with
the 1973 theorem of Boas and Reddy as printed.

**Source.** [erdosproblems.com/906](https://www.erdosproblems.com/906), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #906,
https://www.erdosproblems.com/906.

**References.**

- [BaSc72] Barth, K. F. and Schneider, W. J., On a problem of Erdős concerning
  the zeros of the derivatives of an entire function. Proc. Amer. Math. Soc.
  (1972), 229-232.
- [Er82e] Erdős, Paul, Some of my favourite problems which recently have been
  solved. (1982), 59-79.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/906.lean),
which at the revision linked asks for a transcendental entire function with
the density property and tags the question open.
[[problems/analysis/E0906/claims/2026_07_21_hou|Hou]] and
[[problems/analysis/E0906/claims/2026_09_17_he|He]] report Lean proofs of
their constructions.

## Current assessment

**The question (page last edited 1 October 2025).** The modified Statement
above: a transcendental entire $f$ such that for every infinite sequence
$n_1<n_2<\cdots$ the zeros of the derivatives $f^{(n_k)}$, taken together, are
dense in $\mathbb{C}$. The erdosproblems.com wording, which also admits
polynomials, is answered yes by any non-zero polynomial, as the Notes record.
The erdosproblems.com label was OPEN.

**History.** Erdős [Er82e] writes that the existence of the function of his
question (i), the problem here, and of the function of his question (ii) had
been proved more than ten years before; on p. 72 (section IV.1) the sentence
carries footnote (1), which cites Barth and Schneider, Proc. Amer. Math. Soc. 32
(1972), 229--232 [BaSc72], and three other papers of theirs (J. reine angew.
Math. 234 (1969); J. London Math. Soc. (2) 2 (1970); J. London Math. Soc. (2) 4
(1972)). The erdosproblems.com commentary says that Erdős gives no reference and
that the 1972 paper contains no such result; that report is erdosproblems.com's.
No published solution is recorded on erdosproblems.com or on this wiki.

**Proposed constructions.** The density condition is equivalent to asking
that each fixed open disk meet the zero set of every sufficiently high
derivative. If infinitely many derivatives have no zero in one disk, their
orders form a sequence whose union of zero sets misses the disk. Conversely,
any increasing sequence eventually passes the threshold for each disk.

The first two proposals were posted on the erdosproblems.com discussion
thread on 25 April 2026, each with a dated manuscript.
[[problems/analysis/E0906/claims/2026_04_25_almeida|Almeida's claim]], whose
manuscript says it was prepared with AI assistance and whose document metadata
names ChatGPT, uses the planar Gaussian entire function
$\sum_k\xi_kz^k/\sqrt{k!}$ with independent standard complex Gaussian
coefficients, an expected zero count of order $\sqrt n$ from the Edelman-Kostlan
formula, an Offord-type bound on the probability of a zero-free disk, and the
Borel-Cantelli lemma over rational disks.
[[problems/analysis/E0906/claims/2026_04_25_chojecki|Chojecki's claim]], a note
presented as done with GPT-5.5 Pro, uses the Gaussian series
$\sum_k\xi_kz^k/(k!)^{1-\beta}$ with $1/2<\beta<1$; its claimant later confirmed
on the thread that it is a full solution and that Almeida posted first.
[[problems/analysis/E0906/claims/2026_07_21_hou|Hou's claim]], filed on the
proof-claims tab on 21 July 2026 with assistance from the AI system named as
ChatGPT 5.6 Sol, uses a random Fock series with independent coefficients uniform
on the unit disk, a hole-probability estimate through Jensen's formula, and a
growth bound $\lvert f(z)\rvert\le\sqrt2\exp(\lvert z\rvert^2)$, with a Lean
development whose self-reported axiom report is the three standard axioms; its
August 2026 revision credits the two earlier proposals.
[[problems/analysis/E0906/claims/2026_09_17_he|He's claim]], filed on the tab on
17 September 2026 with assistance from the systems named as GPT-5.6 Sol, GPT-6
Astra and Aristotle, uses the explicit sparse Fock series with exponents
$\lfloor j^{3/2}\rfloor$, locating the zeros of $F^{(n)}$ within $Cn^{-1/6}$ of
every point of a fixed annulus, which strengthens the density condition
quantitatively, with a Lean development, and does not claim to be the first
solution.

[[problems/analysis/E0906/claims/2026_10_04_kohlmeyer_kruer|Kohlmeyer and Kruer]]
(4 October 2026) claim an example of order one and infinite exponential
type, using slowly growing weights in a random series. They also claim
that finite exponential type is impossible. Two proposals dated 12 December
2026 use explicit series with quadratic phase.
[[problems/analysis/E0906/claims/2026_12_12_rking00|Rking00]] claims an
order-three example with zeros within $O_{a,b}(n^{-1/3})$ of every point
of $0<a\le |z|\le b$ for large $n$.
[[problems/analysis/E0906/claims/2026_12_12_johnson|Johnson]] claims an
order-two example and a criterion for how slowly a solution can grow.

**A conflicting theorem.** Theorem 1 of Boas and Reddy (Bull. Amer. Math. Soc.
79 (1973), 64-65; expanded in J. Math. Anal. Appl. 42 (1973), 466-473), as Hou's
manuscript reports it, states that a transcendental entire function of order at
most 2 and finite type has arbitrarily large disks on each of which infinitely
many of its derivatives have no zero, so no such function has the property
asked for. Hou's, He's and Johnson's order-two functions satisfy
$\lvert f(z)\rvert\le\sqrt2\exp(\lvert z\rvert^2)$, and Almeida's Gaussian
series has order 2 and type $1/2$ almost surely. Each of these four examples
would contradict the printed theorem. Chojecki's functions have order
$1/(1-\beta)>2$ and the Rking00 example has order 3. Kohlmeyer and Kruer
specify infinite type at order one. The conflict remains unresolved.

**Search scope.** The erdosproblems.com problem page and proof-claims tab as
cached on 2026-10-06 and the discussion thread, supplemented on 2026-12-20
by Hou's arXiv abstract, two Justin Sun Prize submissions, the Hexagon and
Zenodo preprints and the draft posted by Rking00. No refereed solution was
found. Neither Lean development was built here and no independent check
of the seven arguments is recorded here.

## Known Results

- [[../library/analysis/kohlmeyer_kruer_2026_cofinite_derivative_zeros_order_one_threshold/theorem_2|Kohlmeyer and Kruer]]
  claim a solution with $\log M_f(r)=O(r\log r\log\log r)$, where
  $M_f(r)=\max_{|z|=r}|f(z)|$, and exclude finite exponential type.
- [[../library/analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/theorem_section_3|Johnson]]
  claims that for any positive function $H$ on $[1,\infty)$ a solution
  with $\log M_f(r)\le rH(r)$ eventually exists exactly when
  $H(r)\to\infty$.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/_index|johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906]]
- [[../library/analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/section_2|johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906 / section_2]]
- [[../library/analysis/johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906/theorem_section_3|johnson_2026_quadratic_phases_zeros_high_derivatives_erdos_problem_906 / theorem_section_3]]
- [[../library/analysis/kohlmeyer_kruer_2026_cofinite_derivative_zeros_order_one_threshold/_index|kohlmeyer_kruer_2026_cofinite_derivative_zeros_order_one_threshold]]
- [[../library/analysis/kohlmeyer_kruer_2026_cofinite_derivative_zeros_order_one_threshold/theorem_2|kohlmeyer_kruer_2026_cofinite_derivative_zeros_order_one_threshold / theorem_2]]
- [[../library/analysis/rking00_2026_zeros_high_derivatives_quadratic_phase_entire_function/_index|rking00_2026_zeros_high_derivatives_quadratic_phase_entire_function]]
- [[../library/analysis/rking00_2026_zeros_high_derivatives_quadratic_phase_entire_function/theorem|rking00_2026_zeros_high_derivatives_quadratic_phase_entire_function / theorem]]
- [[../library/discrete_geometry/erdos_1982_my_favourite_problems_which_recently_have/_index|erdos_1982_my_favourite_problems_which_recently_have]]

<!-- END problem library links -->
