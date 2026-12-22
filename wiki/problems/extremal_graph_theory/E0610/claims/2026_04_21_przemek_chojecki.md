---
name: problems/extremal_graph_theory/E0610/claims/2026_04_21_przemek_chojecki
title: The 2026 note and Lean derivation assembling the answer
desc: |
  The note posted by Przemek Chojecki derives the claimed order of
  $n-T(n)$ from a disputed clique-coloring bound and Kim's theorem.
  The lower bound on $T(n)$ uses only Kim's theorem.
authors:
- Przemek Chojecki
status: claimed
claim: proved
scope: full
published: 2026-04-21
submitted: 2026-04-21
links:
- url: https://www.erdosproblems.com/forum/thread/610#post-5678
  kind: discussion
  date: 2026-04-21
- url: https://www.ulam.ai/research/erdos610.pdf
  kind: preprint
  date: 2026-04-21
- url: https://www.ulam.ai/research/erdos610.lean
  kind: formalization
  date: 2026-04-21
created: 2026-10-07T06:54:14Z
updated: 2026-12-22T04:46:47Z
---

***

**Claim.** $T(n)=n-\Theta(\sqrt{n\log n})$, where
$T(n)=\max\{\tau(G):|V(G)|=n\}$ is the largest clique transversal number of
a graph on $n$ vertices, so both displayed questions of
[[problems/extremal_graph_theory/E0610/_index|Problem 610]] have the answer
yes.

**Submission note.** Przemek Chojecki posted the following on
[erdosproblems.com](https://www.erdosproblems.com/forum/thread/610#post-5678)
on 21 April 2026.

> This problem can be nicely settled with fairly recent results by
> Joret–Micek–Reed–Smid.
> [Here's a short note by GPT-5.4 Pro](https://www.ulam.ai/research/erdos610.pdf)
> and
> [here's a formalization in Lean by Aristotle](https://www.ulam.ai/research/erdos610.lean)
> (external references are treated as sorries).
>
> What is shown is:
>
> $$
> T(n)=n-\Theta(\sqrt{n\log n}).
> $$
>
> where
>
> $$
> T(n):=\max\{\tau(G): |V(G)|=n\},
> $$

**Covers.** The claimed two-sided estimate is for all sufficiently
large $n$. Assuming the coloring bound, the upper inequality works for
all positive $n$ after decreasing the absolute constant $c$. Taking
$\omega(n)=c\sqrt{\log n}$ gives the other answer. Remark 8 leaves
open the stronger exact bound of
[[problems/extremal_graph_theory/E0151/_index|Problem 151]].

**Dating.** The forum post and the anonymous four-page note
*A note on the clique-transversal number* both date to 21 April 2026.
The post credits GPT-5.4 Pro with the note and Aristotle with the Lean
file. The written review used the copy retrieved on 22 December 2026
from the unversioned Ulam URL.

**Depends on.** Theorem 3 of the note invokes
[[../library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/corollary_2|Corollary 2]]
of
[[problems/extremal_graph_theory/E0610/claims/2020_06_19_joret_micek_reed_smid|Joret, Micek, Reed and Smid]].
In [arXiv v1](https://arxiv.org/abs/2006.11353v1), pp. 2–3,
a clique coloring forbids a monochromatic inclusion-maximal clique
of size at least two. The claimed bound on the number of colors is
$A\sqrt{n/\log n}$ for every graph of sufficiently large order $n$.
The complement of a largest color class would then be a transversal
of size at most $n-\sqrt{n\log n}/A$.

For the other direction,
[[../library/ramsey_theory/kim_1995_ramsey_number_has_order_magnitude/theorem_1_1|Kim's Theorem 1.1]]
(typescript p. 1) supplies a triangle-free graph with
$\alpha(G)\le9\sqrt{n\log n}$ for each sufficiently large $n$.
In these graphs the counted cliques are exactly the edges, so
$\tau(G)=n-\alpha(G)$. Theorem 6 of the note instead deduces the
required examples from Kim's Ramsey consequence on p. 2. For
$t=\lceil20\sqrt{n\log n}\rceil$ and all large $n$, the review gives
$R(3,t)\ge t^2/(324\log t)\ge400n/324>n$. Induced restriction to
exactly $n$ vertices preserves both triangle-freeness and $\alpha<t$.

**Written review.** On 22 December 2026 a fresh independent GPT-6
reviewer found
[[problems/extremal_graph_theory/E0610/claims/evidence/verify/whole_claim/report|both deductions valid under the stated premises]].
A distinct GPT-6 grader in a fresh context
[[problems/extremal_graph_theory/E0610/claims/evidence/verify/whole_claim/grade|passed the review]].
The review covers the complete written note. The external proofs of
Kim's theorem and the maximum-degree bound used in Corollary 2 were
outside its scope. The mathematical claim above matches the frozen
excerpt.

**Formalization.** The Lean file read on 19 September 2026 proves the
transfer and the triangle-free identity. It declares `jmrs_theorem` and
`kim_theorem` with `sorry` and derives `main_theorem` from them. The
written review did not assess the file. No Lean build is held.

**Standing.** Claimed. The
[[../library/extremal_graph_theory/joret_2021_tight_bounds_clique_chromatic_number/evidence/verify/proof_gap/_index|graded assessment of Ivan Melnyk's example]]
identifies a gap in the proof of the maximum-degree bound in all
three editions of the paper. The review of the note checks the
deduction of Corollary 2 from that bound and leaves the gap untouched.
The lower bound for $T(n)$ stands independently. Both affirmative
answers still rely on the disputed corollary.
