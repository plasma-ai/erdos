---
name: problems/set_systems/E0776
title: Problem 776
desc: |
  For $r\ge378$ the least cutoff beyond which an antichain on
  $n$ points can occupy $n-3$ sizes with at least $r$ sets per
  occupied size is $2r+5$.
tags:
- Combinatorics
status: solved
claim: answered
erdosproblems_label: open
created: 2026-09-04T09:17:27Z
updated: 2026-12-22T04:56:43Z
---

# Problem 776

[[problems/set_systems/_index|..]]

[[problems/set_systems/E0776/claims/_index|claims/]]: The 3 claim pages of Problem 776, one per claimant's result; the problem's standing derives from them.

***

**Statement.** Let $r\geq 2$ and $A_1,\ldots,A_m\subseteq \{1,\ldots,n\}$ be
such that $A_i\not\subseteq A_j$ for all $i\neq j$ and for any $t$ if there
exists some $i$ with $\lvert A_i\rvert=t$ then there must exist at least $r$
sets of that size.

How large must $n$ be (as a function of $r$) to ensure that there is such a
family which achieves $n-3$ distinct sizes of sets?

**Formulation.** erdosproblems.com asks how large $n$ must be as a function of
$r$ without saying whether the exact threshold or an estimate of it is wanted,
and its curator wrote in the thread on 10 April 2026 that the problem was
loosely phrased. The source, as Problem 1.1 of [HeTa26b] quotes it, defines
the threshold $n_0(r)$, beyond which $n-3$ distinct sizes are always
achievable, and asks for estimates of $n_0(r)$; this page reads the question
that way. An exact value at every multiplicity would be stronger.

**Status.** [[problems/set_systems/E0776/claims/2026_07_17_thiim|M. Thiim]]
proved that $n_0(r)=2r+5$ for $r\ge378$, so $n_0(r)\sim2r$.
For every $r\ge2$ it suffices to take $n>2\max(r,378)+5$. The
exact values claimed for $2\le r<378$ are separate from this estimate.

**Source.** [erdosproblems.com/776](https://www.erdosproblems.com/776), accessed
2026-09-04. Cite as: T. F. Bloom, Erdős Problem #776,
https://www.erdosproblems.com/776.

**References.**

- [HeTa26b] Y. He and Q. Tang, An Erdős-Trotter problem on antichains with
  multiplicity r on each occurring level. arXiv:2602.09803 (2026).

**Formalization.** Thiim's Lean 4.30.0
[[../library/set_systems/thiim_2026_leanified_proof_erdos_problem_776/is_erdos_threshold_of_ge_378|threshold and existence theorems]]
cover the symbolic range. The erdosproblems.com page showed no
formalized statement and formal-conjectures had no statement file
for this problem.

## Current assessment

The question, in the erdosproblems.com formulation above, is attributed by the
erdosproblems.com commentary to Erdős and Trotter. Call a family of subsets of
$\{1,\ldots,n\}$ admissible for $r$ when no member contains another and every
size that occurs among its members occurs at least $r$ times, and let $g(n,r)$
be the largest number of distinct sizes such a family can have. The commentary
records that $g(n,1)=n-2$ for $n>3$, and that for $r>1$ and large $n$ the value
$n-3$ is attained and $n-2$ never; the problem defines the threshold $n_0(r)$,
the least $N$ such that $g(n,r)=n-3$ for every $n>N$, and asks for estimates of
it, as the Formulation records.

For $r\ge378$, Thiim proves that $g(n,r)=n-3$ for every $n>2r+5$
with least possible strict cutoff $2r+5$. Equality must therefore fail
at $2r+5$ itself. For $r\ge4$ and $n\ge r+1$, Thiim also proves that
$g(n,r)=n-3$ exactly when some admissible family attains $n-3$ sizes.
Thus the existence question has the same last failure for $r\ge378$.
The proof uses Kruskal–Katona shadow bounds to constrain successive
levels and extends a construction by adding two points at a time.

For $2\le r<378$ and $n>761$, use the family for $r=378$. Lowering
the required multiplicity preserves admissibility. This also gives
$g(n,r)=n-3$ in this range. Indeed, multiplicity rules out sizes $0$
and $n$. If singletons occur, at least two of them occur and larger
sets must avoid their points. At most one set of size $n-2$ is then
possible, so all sizes lie between $1$ and $n-3$. Complementation
handles size $n-1$. Otherwise the only possible sizes are $2$ through
$n-2$. Each case gives at most $n-3$ sizes.

[[problems/set_systems/E0776/claims/2026_02_10_he_tang|He and Tang]]
[HeTa26b] claim $n_0(2)=3$, $n_0(3)=8$ and, for $r\ge4$,
$2r+2\le n_0(r)\le 2r+2\log_2 r+O(\log\log r)$. These bounds would
already give $n_0(r)\sim2r$. The erdosproblems.com commentary credits
them with these results. They report using ChatGPT-5.2 Thinking.
Thiim's manuscript of 17 July 2026 also claims $n_0(r)=2r+4$ for
$4\le r\le10$ and $n_0(r)=2r+5$ for $11\le r\le377$, using finite
computations. [[problems/set_systems/E0776/claims/2026_07_21_ronen|Ronen]]
claims the same value $n_0(4)=12$, using He and Tang's construction
for $n\ge20$.

Four items in the erdosproblems.com discussion thread have no claim page. The
curator, Thomas Bloom, wrote on 10 April 2026 that, the problem being loosely
phrased, they were minded to mark it solved on He and Tang's results and asked
for views; Bloom's catalog retained the label OPEN. The comment is recorded on
He and Tang's page. Tang posted on 17 April 2026 numerical experiments suggesting
$n_0(r)\le 2r+4$ for $4\le r\le10$ and asked whether $n_0(r)=2r+C$ for a
constant $C$; a conjecture from experiments is not a claim. Thiim posted on 15
July 2026 the value $n_0(11)=27$, with a construction checked by computer and
the guess $n_0(r)=2r+5$ for $r\ge11$; it is a precursor of the full claim two
days later, which subsumes it. A post of 6 September 2026 reports an independent
rederivation of the cases $r=5$, $6$ and $11$ from the Kruskal–Katona
recurrence, with finite certificates, a verifier, and Lean lemmas that import
Thiim's development, produced with GPT-6 and Claude; it is a replication of
part of the full claim, not a result of its own, and is noted on Thiim's page.

**Search scope.** The erdosproblems.com problem page, its discussion thread and
its proof-claims list, the arXiv record of He and Tang's paper, and the
formal-conjectures repository; the list held two entries, and on 2026-10-07
the thread held nine posts and the repository no file for the problem.

<!-- BEGIN problem library links -->

## Linked library material

These entries are derived from explicit links on library pages. They are
navigation only and do not by themselves record mathematical progress.

- [[../library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/_index|he_2026_erdos_trotter_problem_antichains_multiplicity_each]]
- [[../library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/definition_1_3|he_2026_erdos_trotter_problem_antichains_multiplicity_each / definition_1_3]]
- [[../library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/lemma_2_5|he_2026_erdos_trotter_problem_antichains_multiplicity_each / lemma_2_5]]
- [[../library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/theorem_1_4|he_2026_erdos_trotter_problem_antichains_multiplicity_each / theorem_1_4]]
- [[../library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/theorem_1_5|he_2026_erdos_trotter_problem_antichains_multiplicity_each / theorem_1_5]]
- [[../library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/theorem_a_2|he_2026_erdos_trotter_problem_antichains_multiplicity_each / theorem_a_2]]
- [[../library/set_systems/he_2026_erdos_trotter_problem_antichains_multiplicity_each/theorem_a_4|he_2026_erdos_trotter_problem_antichains_multiplicity_each / theorem_a_4]]
- [[../library/set_systems/thiim_2026_leanified_proof_erdos_problem_776/_index|thiim_2026_leanified_proof_erdos_problem_776]]
- [[../library/set_systems/thiim_2026_leanified_proof_erdos_problem_776/is_erdos_threshold_of_ge_378|thiim_2026_leanified_proof_erdos_problem_776 / is_erdos_threshold_of_ge_378]]

<!-- END problem library links -->
