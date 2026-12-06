---
name: problems/additive_bases/E0030
title: Problem 30
desc: |
  Asks whether the largest Sidon set in $\{1,\ldots,N\}$ has size
  $N^{1/2}+O_\epsilon(N^\epsilon)$ for every $\epsilon>0$.
tags:
- Number theory
- Sidon sets
- Additive combinatorics
status: open
claim: none
created: 2026-09-04T09:17:27Z
updated: 2026-12-05T23:10:03Z
---

# Problem 30

[[problems/additive_bases/_index|..]]

[[problems/additive_bases/E0030/evidence/_index|evidence/]]: A second reader's examination of the one derivation on Problem 30's page
that is made here: the explicit lower bound from a prime-gap theorem under
the Riemann hypothesis and Bose's construction.

***

**Statement.** Let $h(N)$ be the maximum size of a Sidon set in
$\{1,\ldots,N\}$. Is it true that, for every $\epsilon>0$,

$$
h(N) = N^{1/2}+O_\epsilon(N^\epsilon)?
$$

**Status.** Open, the erdosproblems.com label (OPEN; page last edited
2026-04-06). The erdosproblems.com proof-claims thread carries one partial claim
(2026-10-02), Haoyu Chen's write-up *An explicit second-order bound for Sidon
sets* ([Zenodo](https://doi.org/10.5281/zenodo.23103979)). It claims
$h(N)\le\sqrt N+(2\sqrt2/3)N^{1/4}+1$ for $N\ge120^4$, with
$2\sqrt2/3=0.9428\ldots$ below the $0.98183$ of [CHO25]. The write-up credits
the proofs to GPT-6 Astra and the referee reports to Claude Opus. A [Lean
proof](https://github.com/chy4pro/automath/tree/442b8e19d364b2200cd4fb87f26ae05d4194797a/lean/sidon30)
of the bound carries no formal-verification credit in this corpus. The claim
settles no instance of the question, so it has no claim page. The thread
listed it without comment. The discussion thread (accessed 2026-10-07)
reports further bounds on the same $N^{1/4}$ coefficient, among them $0.9435$ by
Hou and Zhao (arXiv:2607.01169, 2026). Carter, O'Bryant and Tao state in their
[[../library/additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/corollary_1_2|Corollary 1.2]]
[COT26] that a Sidon set in $\{1,\ldots,N\}$ with $k\ge483$ elements has
$k\le\sqrt N+0.94304N^{1/4}+0.44466$, a coefficient $0.94304$ below the
$0.98183$ of [CHO25] and the $0.9435$ of Hou and Zhao and above Chen's
$0.9428\ldots$. An AI-generated Lean formalization of their paper in Google
DeepMind's formal-papers collection, not built here, says in its README that
the paper's derivation does not establish the constant $0.44466$ for
$483\le k\le9349$, and that its Lean proves the weaker
$k\le\sqrt N+0.94304N^{1/4}+0.448$ for $k\ge483$ and the constant $0.44466$
only for $k\ge9350$. None of these bounds touches the
$O_\epsilon(N^\epsilon)$ question.

**Source.** [erdosproblems.com/30](https://www.erdosproblems.com/30), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #30,
https://www.erdosproblems.com/30.

**References.**

- [BFR21] Balogh, J. and Füredi, Z. and Roy, S., An upper bound on the size of
  Sidon sets. arXiv:2103.15850 (2021).
- [CHO25] Carter, D. and Hunter, Z. and O'Bryant, K., On the diameter of finite
  Sidon sets. Acta Math. Hungar. (2025), 108-126.
- [CMS19] Carneiro, E. and Milinovich, M. B. and Soundararajan, K., Fourier
  optimization and prime gaps. Comment. Math. Helv. 94 (2019), 533--568;
  arXiv:1708.04122v2 (14 September 2018), Theorem 5, §1.2, p. 5 of the arXiv
  version: under the Riemann hypothesis, a prime in
  $[x,x+\frac{22}{25}\sqrt x\log x]$ for every $x\ge4$. Library home:
  [[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/_index|carneiro_et_al_2017_fourier_optimization_prime_gaps]].
- [COT26] Carter, D. and O'Bryant, K. and Tao, T., On the diameter and
  distribution of Sidon sets. arXiv:2610.36207v1 (26 October 2026),
  Corollary 1.2, p. 1: a Sidon set in $\{1,\ldots,N\}$ with $k\ge483$
  elements has $k\le\sqrt N+0.94304N^{1/4}+0.44466$. Library home:
  [[../library/additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/_index|carter_obryant_tao_2026_diameter_distribution_sidon_sets]].
- [ErTu41] Erdős, P. and Turán, P., On a problem of Sidon in additive number
  theory, and on some related problems. J. London Math. Soc. (1941), 212-215.
- [Gu04] Guy, Richard K., Unsolved problems in number theory. Third edition,
  Problem Books in Mathematics, Springer, New York (2004), xviii+437 pp.;
  section C9 "Packing sums of pairs", pp. 175--176: the Erdős--Turán question
  whether $m=n^{1/2}+O(1)$, with the prize offer, Lindström's upper bound and
  Singer's lower bound.
  Library home:
  [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]].
- [Li69] Lindström, B., An inequality for $B_2$-sequences. J. Combinatorial
  Theory (1969), 211-212.
- [OB04] O'Bryant, Kevin, A complete annotated bibliography of work related to
  Sidon sequences. Electron. J. Combin. (2004), 39.
- [OB22] O'Bryant, K., On the size of finite Sidon sets. arXiv:2207.07800
  (2022).
- [Si38] Singer, James, A theorem in finite projective geometry and some
  applications to number theory. Trans. Amer. Math. Soc. (1938), 377-385.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/9d259649abe0b02d7a25f7589b872db679b35e21/FormalConjectures/ErdosProblems/30.lean),
tagged research open with no `formal_proof` attribute.

## Current assessment

Current standing is as stated above; the route analysis records a scoped
mathematical comparison.

The note results/0030 of Manan Gupta's
[[../library/number_theory/gupta_2026_erdos_problem_notes/_index|erdos-notes collection]],
first public on 23 November 2026, states
$\sqrt N-\frac2\pi(N+1)^{1/4}\log(N+1)<h(N)\le\sqrt N+N^{1/4}+1$ for every
$N\ge3$ (its Lemma 4), and with it $|h(N)-\sqrt N|=O(N^{1/4}\log N)$. Its
lower bound comes from Bose's construction and Dudek's form of Cramér's bound
for prime gaps under the Riemann hypothesis, a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]); its upper bound is the one that
erdosproblems.com credits to Erdős and Turán and to Lindström [Li69]. The
route and the form with $\epsilon$ in place of the logarithm are older.
Singer's construction of 1938, with a prime in every interval
$(n-n^\alpha,n]$, gives $h(N)>\sqrt N-N^{\alpha/2}$ for all large $N$, a
bound that O'Bryant's survey
[[../library/additive_bases/obryant_2004_complete_annotated_bibliography_work_related_sidon/_index|*A
complete annotated bibliography of work related to Sidon sequences*]]
[OB04, §4.1] dates to 1941, with $\alpha=0.525$ the record it cites, and
O'Bryant's paper
[[../library/additive_bases/obryant_2022_size_finite_sidon_sets/_index|*On
the size of finite Sidon sets*]] [OB22, p. 1] notes that, assuming the
Riemann hypothesis, Singer's construction gives $s_k\le k^2+k^{3/2+\epsilon}$
and that Bose's and Ruzsa's constructions have the same consequence; the
note adds an explicit lower bound with a logarithm, for every $N\ge3$. The
collection is AI-assisted and unrefereed, and the proof was not checked
here. The bound settles no instance of the question, so it has no claim
page. The note's main theorem, an asymptotic for weighted sums over
maximum-size Sidon sets, concerns a question of Ding's, not this problem.

The same route with a sharper prime-gap theorem gives a slightly stronger
explicit bound. Under the Riemann hypothesis,
[[../library/primes/carneiro_et_al_2017_fourier_optimization_prime_gaps/theorem_5|Theorem 5]]
of Carneiro, Milinovich and Soundararajan [CMS19] puts a prime in
$[x,x+\frac{22}{25}\sqrt x\log x]$ for every real $x\ge4$; for
$x\le4\cdot10^{18}$ the paper takes this from the prime-gap computation of
Oliveira e Silva, Herzog and Pardi. Put $y=\sqrt{N+1}$ and
$x=y-\frac{22}{25}\sqrt y\log y$. For $N\ge120$ one has $x\ge4.0014\ldots$ and
$x+\frac{22}{25}\sqrt x\log x\le y$, so there is a prime $p$ with
$x\le p\le y$. Then $p^2-1\le N$, and Bose's construction gives a Sidon set of
$p$ integers in $\{1,\ldots,p^2-1\}$ [OB04, §3.3 and the annotation of its
reference 6]: the survey states the set, its size and its property modulo
$p^2-1$, from which the property for integers follows. Hence, the Riemann
hypothesis being a theorem as above, for every integer $N\ge120$,

$$
h(N)\ \ge\ \sqrt{N+1}-\tfrac{11}{25}\,(N+1)^{1/4}\log(N+1),
$$

with the natural logarithm. This is a consequence of the two cited results
and of that hypothesis, credited to their authors. It is not a claim of this
project and it is not new as a route, as the paragraph above shows. It implies
the note's bound for every $N\ge2$, and it says nothing on the
$O_\epsilon(N^\epsilon)$ question. In the published literature Theorem 5 is
conditional on the Riemann hypothesis. A second reader (Claude Opus, in a fresh
context, 2026-12-05) examined the derivation and found the statement to hold as
written with the Riemann hypothesis taken as given; its
[record](evidence/verify/second_reader_lower_bound/_index.md) also checks by
computation, without that hypothesis, that the inequality holds for every $N$
from $2$ to about $10^{22}$ and fails at $N=1$. The reader did not check the
proof of Theorem 5 line by line, the computation it rests on, Bose's paper
itself, which is not held, or the proof of the Riemann hypothesis.

## Route analysis

The [[research/sidon_extension_interfaces/finite_extremality|finite sidon
extremality and prefix extension]] account records the following scope. The
cited diameter estimate gives h(N)<=sqrt(N)+0.98183 N^(1/4)+O(1), still exponent
1/4.

The [[research/sidon_extremal_error/_index|Sidon error-term attack]]
records tier-0 barriers for fixed nonnegative linear-capacity arguments
and specified quartic moment repairs, while a signed linear completion
solves the corresponding linear constraints. Full moment-matrix positivity
remains open, as do both the extremal upper bound and the all-$N$ lower
bound required by the question.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/additive_bases/balogh_2021_upper_bound_size_sidon_sets/_index|balogh_2021_upper_bound_size_sidon_sets]]
- [[../library/additive_bases/balogh_2021_upper_bound_size_sidon_sets/theorem_1_1|balogh_2021_upper_bound_size_sidon_sets / theorem_1_1]]
- [[../library/additive_bases/carter_2025_diameter_finite_sidon_sets/_index|carter_2025_diameter_finite_sidon_sets]]
- [[../library/additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/_index|carter_obryant_tao_2026_diameter_distribution_sidon_sets]]
- [[../library/additive_bases/carter_obryant_tao_2026_diameter_distribution_sidon_sets/corollary_1_2|carter_obryant_tao_2026_diameter_distribution_sidon_sets / corollary_1_2]]
- [[../library/additive_bases/chen_2026_explicit_second_order_bound_sidon_sets/_index|chen_2026_explicit_second_order_bound_sidon_sets]]
- [[../library/additive_bases/erdos_1941_problem_sidon_additive_number_theory_related/_index|erdos_1941_problem_sidon_additive_number_theory_related]]
- [[../library/additive_bases/erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_lower_bound|erdos_1941_problem_sidon_additive_number_theory_related / theorem_p212_lower_bound]]
- [[../library/additive_bases/erdos_1941_problem_sidon_additive_number_theory_related/theorem_p212_upper_bound|erdos_1941_problem_sidon_additive_number_theory_related / theorem_p212_upper_bound]]
- [[../library/additive_bases/hou_2026_improved_upper_bound_finite_sidon_sets/_index|hou_2026_improved_upper_bound_finite_sidon_sets]]
- [[../library/additive_bases/kolountzakis_1996_density_b_h_g_sequences_minimum/_index|kolountzakis_1996_density_b_h_g_sequences_minimum]]
- [[../library/additive_bases/kolountzakis_1996_density_b_h_g_sequences_minimum/theorem_1|kolountzakis_1996_density_b_h_g_sequences_minimum / theorem_1]]
- [[../library/additive_bases/martin_2005_constructions_generalized_sidon_sets/_index|martin_2005_constructions_generalized_sidon_sets]]
- [[../library/additive_bases/martin_2005_constructions_generalized_sidon_sets/theorem_2|martin_2005_constructions_generalized_sidon_sets / theorem_2]]
- [[../library/additive_bases/obryant_2022_size_finite_sidon_sets/_index|obryant_2022_size_finite_sidon_sets]]
- [[../library/additive_bases/obryant_2022_size_finite_sidon_sets/theorem_1|obryant_2022_size_finite_sidon_sets / theorem_1]]
- [[../library/additive_bases/obryant_2022_size_finite_sidon_sets/theorem_2|obryant_2022_size_finite_sidon_sets / theorem_2]]
- [[../library/additive_bases/obryant_2022_size_finite_sidon_sets/theorem_4|obryant_2022_size_finite_sidon_sets / theorem_4]]
- [[../library/additive_bases/plagne_nd_recent_progress_finite_b_h_g/_index|plagne_nd_recent_progress_finite_b_h_g]]
- [[../library/additive_bases/plagne_nd_recent_progress_finite_b_h_g/problem_4|plagne_nd_recent_progress_finite_b_h_g / problem_4]]
- [[../library/additive_bases/singer_1938_theorem_finite_projective_geometry_some_applications_number_theory/_index|singer_1938_theorem_finite_projective_geometry_some_applications_number_theory]]
- [[../library/additive_bases/singer_1938_theorem_finite_projective_geometry_some_applications_number_theory/theorem_p380|singer_1938_theorem_finite_projective_geometry_some_applications_number_theory / theorem_p380]]
- [[../library/number_theory/gupta_2026_erdos_problem_notes/_index|gupta_2026_erdos_problem_notes]]
- [[../library/number_theory/guy_2004_unsolved_problems_number_theory/_index|guy_2004_unsolved_problems_number_theory]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/_index|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions]]
- [[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions / riemann_hypothesis]]

<!-- END problem library links -->
