---
name: problems/polynomials/E0521
title: Problem 521
desc: |
  Asks whether the number $R_n$ of real roots of a random degree-$n$ polynomial
  with independent uniform $\pm 1$ coefficients satisfies $R_n/\log n\to 2/\pi$
  almost surely.
tags:
- Analysis
- Polynomials
- Probability
status: solved
claim: disproved
created: 2026-09-04T09:17:27Z
updated: 2026-12-21T04:32:30Z
---

# Problem 521

[[problems/polynomials/_index|..]]

[[problems/polynomials/E0521/claims/_index|claims/]]: The 7 claim pages of Problem 521, one per claimant's result; the problem's
standing derives from them.

***

**Statement.** Let $(\epsilon_k)_{k\geq 0}$ be independently uniformly chosen at
random from $\{-1,1\}$. If $R_n$ counts the number of real roots of
$f_n(z)=\sum_{0\leq k\leq n}\epsilon_k z^k$ then is it true that, almost surely,

$$
\lim_{n\to \infty}\frac{R_n}{\log n}=\frac{2}{\pi}?
$$

**Formulation.** The erdosproblems.com Statement draws the coefficients from
$\{-1,1\}$. Its commentary records that Erdős's source [Er61, p. 252] is
ambiguous between $\{-1,1\}$ and $\{0,1\}$, the constant being $1/\pi$ in the
second case. In the erdosproblems.com discussion on 7 September 2025 the curator
wrote that Erdős "was most likely intending to ask whether, if
$\epsilon_k\in\{-1,1\}$ is an infinite sequence chosen uniformly at random, and
$R_n(f)$ counts the number of real roots of
$\sum_{0\leq k\leq n}\epsilon_k z^k$, then
$\lim_{n\to\infty} R_n(f)/((2/\pi)\log n)=1$", that the curator was "minded to
keep the problem as it's written here" with the caveat that it is not strictly a
problem of Erdős, and, after Tao read the source's binary-digit construction as
$\{0,1\}$-valued, that the curator was "leaning towards Erdős intending
$\{-1,1\}$ as the explanation that implies fewer mistakes on his part". The
Statement is therefore the erdosproblems.com wording unchanged, the reading the
curator adopted; no Statement (modified) is needed, since the wording already
fixes $\{-1,1\}$. The $\{0,1\}$ version, where the constant would be $1/\pi$ and
which has no claim, is a variant and does not enter the standing. Under the
Statement the answer is no: almost surely $R_n/\log n$ has lower limit $1/\pi$
and upper limit at least $2/\pi$, so it does not converge to $2/\pi$
([[problems/polynomials/E0521/claims/2026_08_26_alexeev|Alexeev 2026]], accepted
on the Lean build). The erdosproblems.com label OPEN (page last edited 19
October 2025) reflects that neither claim on its proof-claims tab has been
reviewed, not a different reading of the question.

**Status.** Disproved. The Lean proof in
[[problems/polynomials/E0521/claims/2026_08_26_alexeev|Alexeev's repository]],
with Codex as formal author, shows that almost surely $R_n/\log n$ has
lower limit $1/\pi$ and upper limit at least $2/\pi$.
[[problems/polynomials/E0521/claims/2026_11_12_chen_et_al|Chen et al.]]
claim a strictly larger upper limit and identify all subsequential limits.

**Source.** [erdosproblems.com/521](https://www.erdosproblems.com/521), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #521,
https://www.erdosproblems.com/521.

**References.**

- [Do24] Y. Do, A strong law of large numbers for real roots of random
  polynomials. arXiv:2403.06353 (2024).
- [EO56] Erdős, Paul and Offord, A. C., On the number of real roots of a random
  algebraic equation. Proc. London Math. Soc. (3) (1956), 139-160.
- [Er61] Erdős, Paul, Some unsolved problems. Magyar Tud. Akad. Mat. Kutató Int.
  Közl. (1961), 221-254.

**Formalization.** Statement in
[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/6fbb54f24ccc2e64dcfaffc28c58950e377110d2/FormalConjectures/ErdosProblems/521.lean)
(pinned at the file's last change, 2026-09-18), tagged `research solved`
with answer false since 2026-08-07, linking the Star Fleet Math Lean proof
recorded on [[problems/polynomials/E0521/claims/2026_07_23_snyder|Snyder 2026]];
the formal-conjectures catalog links, it does not referee, and this corpus has
neither built nor audited that proof. A second Lean development, in Boris
Alexeev's lean-proofs repository with Codex as its formal author, which the
formal-conjectures catalog does not link, was built and audited by this corpus:
its declarations `Erdos521.erdos521_oscillation` and `Erdos521.not_erdos_521`
use only `propext`, `Classical.choice` and `Quot.sound` and match the
repository's comparator challenge, as
[[problems/polynomials/E0521/claims/2026_08_26_alexeev|Alexeev 2026]]
records.

## Current assessment

The question, as erdosproblems.com states it, asks whether $R_n/\log n\to2/\pi$
almost surely for one infinite sequence of independent uniform signs, where
$R_n$ counts the real roots of the degree-$n$ partial polynomial.
erdosproblems.com records that the source [Er61, p. 252] is ambiguous between
$\{-1,1\}$ and $\{0,1\}$ coefficients, the constant being $1/\pi$ in the second
case; the thread's discussion of September 2025 between the erdosproblems.com
curator and Tao found the literal text to use binary digits while the section's
other problems use signs. The erdosproblems.com Statement is the $\{-1,1\}$
version, its commentary notes the $\{0,1\}$ alternative, and the curator leans
towards $\{-1,1\}$. Every claim recorded here addresses the $\{-1,1\}$ reading;
the $\{0,1\}$ variant has no claim. What is known: Erdős and Offord [EO56] give
$(2/\pi+o(1))\log n$ real roots with high probability, and Do [Do24] proves the
strong law $R_n[-1,1]/\log n\to1/\pi$ for the roots in $[-1,1]$. Comments of
September 2025 observed that the available concentration bounds give only
polynomial tails, too weak for an almost-sure statement, and suggested the law
might fail. In April 2026 the thread developed a disproof strategy: Letwin's
Gaussian-process limit of the rescaled polynomial near the endpoints of
$[-1,1]$, Tao's buckets, and Kovač's suggestion to look for degrees with no
real root outside $[-1,1]$. The first six claims follow that route.
They look for infinitely many degrees with no exterior real root via cone
or record events for the walk built from the reversed coefficients. The
first note claims this with positive probability, the three later notes
and the Alexeev development almost surely. Snyder's Lean statement gives
only the negation of the proposed law. On the event of infinitely many
such degrees, Do's law gives lower limit $1/\pi$ almost surely, while
convergence in probability keeps the upper limit at least $2/\pi$.
A note posted by Kovač on 2026-04-25 claims to settle the same
question for standard Gaussian coefficients, which is a question of Pritsker
rather than this problem. On the thread for Problem 522 (21 April 2026) Letwin
wrote that Letwin's own solutions include this problem and that Michelen and
Yakir have a stronger result implying Problem 522; no manuscript was found.
Of these six claims, two are AI-generated notes
posted by their prompters, two are Lean developments without a write-up (one
credited to Snyder, one with Codex as formal author in Alexeev's repository),
and of the two on the tab, Sneiderman's describes itself as a synthesis of
earlier arguments while An and Lin's is self-contained. None has been checked
by a named reader on the thread.

Vincent Lin and XianJun An proposed a disproof of Erdős Problem 521
using simultaneous records of a two-dimensional reflected random walk.
Lin had proposed the reflected-walk approach to the exact lower limit on
13 June 2026 as vvncent in Mathematics Stack Exchange question 5140475.
Rob Sneiderman cited that question in his 21 July note. The joint
[[problems/polynomials/E0521/claims/2026_08_01_an_lin|Lin–An preprint]]
was registered on 1 August. The
[[problems/polynomials/E0521/claims/2026_08_26_alexeev|Lean formalization]]
in Boris Alexeev's repository credits Lin and An for the oscillation claim
and Sneiderman for the finite-prefix restart.

The Lean development in Alexeev's repository,
which this corpus built and audited, proves the lower limit $1/\pi$ and the
upper limit at least $2/\pi$ almost surely, so the problem is disproved; the
written notes and Snyder's development have not been examined here, and the
$\{0,1\}$ variant, which does not enter the standing, remains open.

Chen, Liu, Peng, Wang and Zhang claim a more precise oscillation law.
They compare the exterior root count with the zero count of a stationary
Gaussian process. Their claimed upper limit exceeds $2/\pi$ strictly, and
their estimate for the change from one degree to the next would force
every intermediate value to be a limit point. Their
[[../library/polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/corollary_1_3|Corollary 1.3]]
covers both counting conventions for signs.

Search scope: the erdosproblems.com problem page as exported (last edited 19
October 2025), its discussion thread (20 comments, accessed 2026-10-07) and
proof-claims tab, the community database entry (open), the formal-conjectures
file and the index entry of the pinned Lean proof, Boris Alexeev's lean-proofs
repository, the GitHub repositories and notes linked from the thread, and an
arXiv author search for Letwin (no paper on this problem); no OpenAI release
item names this problem. MathSciNet and zbMATH were not searched and X was not
used. The erdosproblems.ai submission of 15 November and the statements
of arXiv:2611.16157v1 and v2 were also read on 20 December 2026, without
verification of the proofs.

## Known Results

- [EO56]: for $\pm1$ coefficients, $R_n=(2/\pi+o(1))\log n$ with probability
  tending to one; this is convergence in probability, not the almost-sure law
  asked here.
- [Do24]: for one infinite sequence of signs, almost surely
  $R_n[-1,1]/\log n\to1/\pi$ for the roots in $[-1,1]$; the roots outside
  $[-1,1]$ depend on the last coefficients and are not covered.
- Accepted on a Lean build here:
  [[problems/polynomials/E0521/claims/2026_08_26_alexeev|Alexeev 2026]], a
  Lean development with Codex as formal author, proves that for $\{-1,1\}$
  coefficients, almost surely, $R_n/\log n$ has lower limit $1/\pi$ and upper
  limit at least $2/\pi$, counting distinct real roots, so the almost-sure
  law fails.
- Claimed, not accepted: $R_n/\log n$ does not converge almost surely, with
  lower limit $1/\pi$ (and upper limit at least $2/\pi$) for $\{-1,1\}$
  coefficients, on
  [[problems/polynomials/E0521/claims/2026_04_30_kovac|Kovač 2026]] (positive
  probability of the lower limit, by a cone-record criterion),
  [[problems/polynomials/E0521/claims/2026_05_07_kwon_zou|Kwon–Zou 2026]]
  (almost surely, by a Lévy zero–one argument),
  [[problems/polynomials/E0521/claims/2026_07_21_sneiderman|Sneiderman 2026]]
  (almost surely, by a finite-prefix restart),
  [[problems/polynomials/E0521/claims/2026_08_01_an_lin|An–Lin 2026]]
  (almost surely infinitely many even degrees with no exterior root, by a
  reflected random walk),
  and [[problems/polynomials/E0521/claims/2026_07_23_snyder|Snyder 2026]] (a
  Lean theorem, linked by formal-conjectures).
- [[problems/polynomials/E0521/claims/2026_11_12_chen_et_al|Chen et al.]]
  claim the full interval $[1/\pi,1/\pi+C_*]$ almost surely, where
  $C_*>1/\pi$ solves the rate equation in
  [[../library/polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/theorem_1_2|Theorem 1.2]].
  The theorem concerns distinct real roots for independent identically
  distributed centered coefficients of variance one with a finite absolute
  exponential moment. The sign case also allows multiplicities.
- Claimed variant, not this problem: for standard Gaussian coefficients the
  almost-sure law is claimed to fail with positive probability of a lower
  limit at most $1/\pi+\delta$, in the AI-generated note of 2026-04-25
  recorded on the Kovač page, which answers a question posed at the 2019 AIM
  workshop on random polynomials; unreviewed.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/number_theory/erdos_1961_unsolved_problems/_index|erdos_1961_unsolved_problems]]
- [[../library/polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/_index|chen_et_al_2026_limit_point_set_real_roots_random_polynomials]]
- [[../library/polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/corollary_1_3|chen_et_al_2026_limit_point_set_real_roots_random_polynomials / corollary_1_3]]
- [[../library/polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/theorem_1_1|chen_et_al_2026_limit_point_set_real_roots_random_polynomials / theorem_1_1]]
- [[../library/polynomials/chen_et_al_2026_limit_point_set_real_roots_random_polynomials/theorem_1_2|chen_et_al_2026_limit_point_set_real_roots_random_polynomials / theorem_1_2]]
- [[../library/polynomials/do_2024_strong_law_large_numbers_real_roots/_index|do_2024_strong_law_large_numbers_real_roots]]
- [[../library/polynomials/do_2024_strong_law_large_numbers_real_roots/lemma_2_3|do_2024_strong_law_large_numbers_real_roots / lemma_2_3]]
- [[../library/polynomials/do_2024_strong_law_large_numbers_real_roots/theorem_1_1|do_2024_strong_law_large_numbers_real_roots / theorem_1_1]]
- [[../library/polynomials/erdos_1956_number_real_roots_random_algebraic_equation/_index|erdos_1956_number_real_roots_random_algebraic_equation]]
- [[../library/polynomials/erdos_1956_number_real_roots_random_algebraic_equation/theorem|erdos_1956_number_real_roots_random_algebraic_equation / theorem]]

<!-- END problem library links -->
