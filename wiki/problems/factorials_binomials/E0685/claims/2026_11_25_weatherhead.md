---
name: problems/factorials_binomials/E0685/claims/2026_11_25_weatherhead
title: Weatherhead's statement of the range above sqrt(n) under the Riemann hypothesis
desc: |
  Jake Weatherhead's preprint states that, under the Riemann hypothesis, a
  theorem, Younis's Theorem 1.3 gives the asymptotic of Problem 685 pointwise
  for $\sqrt n<k<n^{17/30}$, above which it credits the asymptotic to Younis
  and shoonya. Its file is dated 14 July 2026; the day it became public is not
  on record, and the page is dated 25 November 2026, the day it was read here
  as public. The claim is pending.
authors:
- Jake Weatherhead
status: claimed
claim: proved
scope: partial
published: 2026-11-25
submitted: null
links:
- url: https://github.com/jakeweatherhead/erdos685/blob/386e88fd240cd975369fedc37c7abe0d26fe625a/paper/jakeweatherhead-erdos685.pdf
  kind: preprint
- url: https://www.researchgate.net/publication/409471385_Erdos_Problem_685_at_Density_One_An_Unconditional_Proof_of_the_Erdos-Gupta-Khare_Second-Moment_Conjecture
  kind: preprint
created: 2026-11-25T17:16:58Z
updated: 2026-11-25T17:16:58Z
---

***

**Claim.** Jake Weatherhead's preprint *Erdős Problem #685 at Density One:
An Unconditional Proof of the Erdős–Gupta–Khare Second-Moment Conjecture*,
in its GitHub repository's first commit of 14 July 2026, states in its
Section 2, as the corollary it calls "Smooth-number range", that for
$k^2\ge n$ the primes above $k$ dividing $\binom nk$ are as many as the
integers in $(n-k,n]$ with a prime factor above $k$. Its introduction then
says of the asymptotic of
[[problems/factorials_binomials/E0685/_index|Problem 685]] that above
$n^{17/30}$ "the pointwise statement holds unconditionally", crediting
Younis's preprint and "the observation of shoonya", and that "Under the
Riemann hypothesis, Younis [4, Thm. 1.3] reaches this strip pointwise", its
reference [4] being Younis's preprint and the strip being
$\sqrt n<k<n^{17/30}$. The Riemann hypothesis is a theorem
([[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]]), so the preprint's sentence claims
the asymptotic for $\sqrt n<k<n^{17/30}$ without hypothesis. This page lists
the preprint's author: the statement for this problem first appears in his
preprint, which names
[[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|Younis's Theorem 1.3]]
as its input; Younis's preprint says nothing about binomial coefficients.
The range above $n^{17/30}$ is recorded on
[[problems/factorials_binomials/E0685/claims/2026_04_02_shoonya|shoonya's claim page]].

**Covers.** The first question for $\sqrt n<k<n^{17/30}$, as printed;
Younis's Theorem 1.3 applies to intervals of length $x^\theta$ with
$\theta>1/2$ fixed, so through it the sentence reaches $k\ge n^{1/2+\delta}$
for each $\delta>0$, not every $k$ just above $\sqrt n$ (an observation made
here). With shoonya's range, every $k$ with
$n^{1/2+\delta}\le k\le n^{1-\delta}$. Not covered: $n^\epsilon<k\le\sqrt n$,
where the preprint claims density-one forms only (recorded on the problem
page, under Known Results), and the second question.

**AI use.** The preprint's acknowledgments say that Anthropic's Claude Opus
4.8 assisted with problem-space exploration, scripting and initial proof
drafting, that OpenAI's ChatGPT 5.6 Sol was used to streamline the proofs and
highlight key ideas, and that the author takes full responsibility for the
paper's contents.

**Dating.** The page is dated 25 November 2026, the day the repository was
read here, the earliest record found that shows the preprint public. The
repository's files are older. GitHub's records, read on 2026-11-25, give the
repository's creation at 18:52 UTC on 14 July 2026, its first commit, of
20:22 UTC that day, which holds the preprint (the first link), and commits
to its README from 14 to 25 July 2026. The README has linked a posting of
the paper on ResearchGate (the second link) since a commit of 14 July 2026.
These dates are those of the files, not of their publication.

The day the preprint became public is not on record. When read on
2026-11-25, the repository had no release, tag, star or fork, and GitHub's
event list for it, which keeps 30 days of events, was empty. The Wayback
Machine held no capture of the repository when read on 2026-11-25. The
ResearchGate page refused an automated read, so the date of that posting
was not read.

**Depends on.**
[[../library/primes/younis_2024_asymptotics_smooth_numbers_short_intervals/theorem_1_3|Younis's Theorem 1.3]],
claimed under the Riemann hypothesis in an unrefereed preprint, and
[[../library/primes/alpoge_2026_lean_proof_riemann_hypothesis_dirichlet_l_functions/riemann_hypothesis|the
Lean proof of the Riemann hypothesis]].

**Standing.** Claimed. The statement is a sentence of the preprint's
introduction, which credits Younis's Theorem 1.3; neither preprint is
refereed, and neither was checked here. The repository's README points to a
ResearchGate copy, which was not read. Its Lean development is on Lean
v4.31.0, which is within the range whose kernel could accept a forged proof
under the bug disclosed on 2 August 2026, so the README's account of its
build and axiom check does not exclude one. By that account it covers the
paper's theorems, not this sentence of the introduction; it was not built
here (problem page, Known Results). A search of 2026-11-25 for earlier
statements of this range covered the corpus's own library and the problem's
sources, the cached erdosproblems.com pages and threads, arXiv, the
formal-conjectures files, the community database and public repositories of
AI-assisted work; it did not cover MathSciNet, zbMATH, books or the survey
literature outside the library. It found none: shoonya's post covers only
$k\ge n^{17/30+\delta}$, and Younis's preprint names no Erdős problem. The
corpus has its own proof, from Schoenfeld's refereed corollary and the Lean
proof of the Riemann hypothesis, of the range
$n^{2/3+\epsilon}\le k\le n^{1-\epsilon}$: Plasma AI's native claim
[[theory/number_theory/L298_large_prime_factors_short_intervals_two_thirds/_index|L298]],
part (b), at tier 1, which does not reach this page's strip.
