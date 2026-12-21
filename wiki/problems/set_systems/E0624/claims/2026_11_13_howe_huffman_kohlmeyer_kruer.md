---
name: problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer
title: Howe, Huffman, Kohlmeyer and Kruer's Lean disproof by a constant gap
desc: |
  Howe, Huffman, Kohlmeyer and Kruer's Lean proof, certified by the bounty site
  Conjectures.io as its record states, claims $H(2^{100k})\le100k+1217$ for
  every $k\ge2000$, so $H(n)-\log_2n$ does not tend to infinity. It has not been
  replayed here, and the claim is pending.
authors:
- Will Howe
- Grant Huffman
- Jensen Kohlmeyer
- Liam Kruer
status: claimed
claim: disproved
scope: full
published: 2026-11-13
submitted: null
links:
- url: https://github.com/Ghuffy1/erdos624-jsp-submission
  kind: code
- url: https://github.com/Ghuffy1/erdos624-jsp-submission/blob/main/paper/erdos-624-constant-gap.pdf
  kind: preprint
- url: https://github.com/TheJustinSunPrize/awards/pull/5576
  kind: discussion
  date: 2026-11-13
- url: https://conjectures.io/results/6f349986-c876-4902-8b27-52f19652d5cb
  kind: record
  date: 2026-11-16
- url: https://conjectures.io/results/6f349986-c876-4902-8b27-52f19652d5cb/solution
  kind: formalization
  date: 2026-11-19
- url: https://conjectures.io/results/6f349986-c876-4902-8b27-52f19652d5cb/solution/download
  kind: formalization
  date: 2026-11-19
- url: https://github.com/yingchen066/erdos-624-lean
  kind: formalization
  date: 2026-12-07
- url: https://palomar-registry.org/entry?id=PALOMAR-2026-12-07-000016&version=1
  kind: record
  date: 2026-12-07
created: 2026-11-25T07:21:00Z
updated: 2026-11-25T09:29:52Z
---

***

**Claim.** The authors claim that the conclusion of
[[problems/set_systems/E0624/_index|Problem 624]] is false: $H(n)-\log_2n$
does not tend to infinity. For every $k\ge2000$ and $n=2^{100k}$, some map $f$
from the subsets of an $n$-element set $X$ to $X$ sends the subsets of every
$Y\subseteq X$ with $|Y|\ge100k+1217$ onto $X$. So
$H(2^{100k})\le\log_2(2^{100k})+1217$, and the gap stays at most $1217$ along an
unbounded sequence. The proof is a Lean 4 file of 3,532 lines (157,594 bytes)
with no import statement, submitted under the handle JenW1N to the bounty site
Conjectures.io, which had published the problem as the formal-conjectures
declaration `Erdos624.erdos_624` with a counterexample target. The file's final
theorem, `Bounty.target`, is the negation of that declaration, closed by
`Erdos624.Disproof.erdos_624_false`. That theorem applies
`not_tendsto_of_eventual_power_cover` with the constant $1217$ to
`eventual_power_cover`, which takes, for each multiple $d=100k\ge200000$ of
$100$, the covering map of `constant_gap_colouring`. Read from the statements
of its main declarations, the map is assembled from outer and inner labeling
systems over finite fields (`OuterField k`, `InnerField k`). After the
least element of a nonempty subset is removed, an even remainder gets a
color from a ratio of linear labels and an odd one a repair color
(`branchColour`), chosen for all sources and colors at once by a
union bound (`repair_union_budget`, `exists_hitting_assignment`). Like the
Statement, the file lets $f(A)$ be any element of $X$. The Erdős–Hajnal paper
that the problem page cites requires $f(A)\in X\setminus A$, and the
Conjectures.io file treats only the unrestricted case.

The authors' manuscript and separate Lean development claim bounds for
both conventions. Writing $H_0$ for this problem's unrestricted $H$ and
$H$ for the threshold using proper inputs mapped outside themselves,
they state $H_0(n)\le\log_2 n+1317$ and $H(n)\le\log_2 n+1318$ for all
sufficiently large $n$. The manuscript credits all authors equally and
acknowledges assistance from OpenAI's AI systems.

**Submission note.** The Palomar posting is a separate formalization by
Ying Chen (account yingchen066), registered as PALOMAR-2026-12-07-000016,
version 1, on 7 December 2026. Its abstract reads

> Machine-checked Lean 4 (v4.36.0) + Mathlib formalization disproving Erdős
> Problem 624. The compared theorem Erdos624Challenge.erdos_624 asserts the
> exact negation of FormalConjectures.Erdos624.erdos_624
> (FormalConjectures/ErdosProblems/624.lean). In Erdos624/, this negation is
> proved by formalizing the November 2026 two-stage finite-field ratio-hashing
> and repair method of Will Howe, Grant Huffman, Jensen Kohlmeyer, and Liam
> Kruer ("A constant-gap bound for the Erdős–Hajnal set-mapping problem"),
> sharpened on the dyadic subsequence n = 2^(8*k) over Ground k = GF(2^(4k)) ×
> GF(2^(4k)) via purely finite-dimensional ZMod 2 linear algebra and pure-ℕ
> union and Bernoulli bounds to establish H(2^(8*k)) ≤ 8*k + 31 for all k ≥ 30,
> refuting H(n) - log₂(n) → ∞. This repository is an independent, streamlined
> source-based Lean 4 (v4.36.0) Palomar-packaged formalization (the authors'
> repository Ghuffy1/erdos624-jsp-submission and Jensen Kohlmeyer's
> Conjectures.io submission already contain Lean 4 formalizations) and makes no
> claim of mathematical originality.

**Formal statement.** The task is Conjectures.io's counterexample task for the
formal-conjectures declaration `Erdos624.erdos_624`
([`FormalConjectures/ErdosProblems/624.lean` at the formal-conjectures commit
of
2026-09-01](https://github.com/google-deepmind/formal-conjectures/blob/7d1a8c9912747679d0093f6d1216420c33ee5ffa/FormalConjectures/ErdosProblems/624.lean),
the commit Conjectures.io's problem page links), whose type the record prints as

```lean
Filter.Tendsto (fun n => ↑(Erdos624.H n) - Real.logb 2 ↑n)
  Filter.atTop Filter.atTop
```

and whose challenge asks for `¬ (fcTypeOfName% "Erdos624.erdos_624")`. There
`H n` is, for $n>0$, the least $m$ such that some map
`Finset (Fin n) → Fin n` sends the subsets of every $Y$ with $|Y|\ge m$ onto
`Fin n`, and $0$ for $n=0$. That is the Statement's $H(n)$, read as the least
size that works, with $f$ defined on all subsets and free to take any value.
The target is the negation of the Statement's conclusion, with the same
quantity and limit, so a proof of it refutes the Statement as written.
Conjectures.io's problem page shows the same type and does not mark the file as
changed by its audit patch.

**Dating.** The result was first made public on 13 November
2026 (01:47 UTC; 8:47 p.m. Eastern on 12 November) by pull request 5576 to the
Justin Sun Prize awards repository, opened by the GitHub account Ghuffy1. Its
[first commit](https://github.com/TheJustinSunPrize/awards/commit/5feb2b5ead7a54623294947a8b4c6508ed44ff85),
titled "Submit complete Erdos 624 constant-gap counterexample for JSP-000505",
marks the prize catalog's entry for the problem "Solved — submitted for
mathematical review". It names "Will Howe, Grant Huffman, Jensen Kohlmeyer, and
Liam Kruer (equal contribution)" as proof contributors, says that AI assistance
is disclosed, and carries the author field "Codex submission preparation". It
links a Lean source with two targets, a local verification report and a
preprint, *A constant-gap bound for the Erdős–Hajnal set-mapping problem*
(dated 12 November 2026), all in the repository
`Ghuffy1/erdos624-jsp-submission`. The repository's creation date is
13 November UTC. Its exact date of public access is unclear. Chen's
7 December registration describes both the paper and the Lean source.
On 16 November 2026 a second commit, by Ghuffy1, cut the entry's
status to "Solved", dropped the four names from the preprint's link text and
kept them as proof contributors; the pull request was then renamed "Withdrawn
submission", its description replaced by a withdrawal notice, and it was closed
without merging. Both commits stay readable. Conjectures.io's record credits the
handle JenW1N, which Kohlmeyer and Kruer's other Conjectures.io records carry
(see
[[problems/integer_sequences/E1057/claims/2026_10_10_jenw1n|their Problem 1057 record]]),
and its review decision cites the pull request and the first commit as the
team's public evidence. The Lean file names no author and declares no AI
system. The authors' repository
has both the manuscript and its TeX source.

**Depends on.** The authors' paper states the power-of-two bound in
[[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_2|Theorem 1.2]].
[[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/theorem_1_1|Theorem 1.1]]
uses restriction and the transfer in
[[../library/set_systems/howe_et_al_2026_constant_gap_bound_erdos_hajnal_set_mapping_problem/lemma_2_1|Lemma 2.1]]
for the general bounds. The statements were checked on pp. 1–2 of the
manuscript. The Conjectures.io file has no import statement and, read as text,
declares no axiom. Its inputs are Lean core, Mathlib and formal-conjectures,
which Conjectures.io's task supplies.

**Formalization.** In the authors' `JSP624.lean`, `jsp_000505_false`
and `jsp_000505_original_false` state the two negations.
`Erdos624/Bounds.lean` states the eventual upper bounds. Separately,
[[../library/set_systems/chen_2026_formalized_disproof_erdos_problem_624_lean_4/erdos_624|Chen's Lean version]]
claims the unrestricted negation via $H_0(2^{8k})\le8k+31$ for $k\ge30$,
with no general-$n$ or outside-input result. Chen credits the four authors
with the method. Chen's metadata report author review and assistance from
`gemini-3.1-pro`. Neither development was built here.

**Standing.** Claimed. Conjectures.io's verification, review and certification
are reported, not counted. Its Lean kernel verified the file on 16 November 2026
(21:53 UTC) on Lean `v4.35.0-rc2`, the toolchain its task bundle pins, with the
axioms `propext`, `Quot.sound` and `Classical.choice` permitted. Its report
records a clean static scan, "Statement unchanged" and "Lean kernel accepted",
and gives its second kernel as not run. Its review approved the record on 19
November 2026 under its policy v4, and the record was certified and its proof
published the same day. The review decision says that the proof "bounds the gap
between H(n) and log base 2 of n on an unbounded sequence" and that a production
run and an independent replay verified it. It also grants an exception to
Conjectures.io's submission-time priority rule: the team's first submission,
received at 8:05 p.m. Eastern on 12 November, failed because an extra namespace
wrapper hid the required theorem, but its log archive already held the exact
file that later passed; one advisory review had recommended denial. This corpus
has not rebuilt the file or replayed it in the kernel and has not reviewed the
argument; it has read the file as text, its header and final declarations, and
its own search of the file found no `sorry`, `axiom` declaration,
`native_decide`, `implemented_by`, `unsafe`, `set_option` or `import`. The claim
would be accepted, as `formalized`, on this repository's rebuild of the file on
its pinned toolchain, a kernel replay from an empty environment of every
declaration `Bounty.target` depends on with no axioms beyond those three, and a
check that the target is the negation of the Statement. There is no refereed
publication. Bloom's catalog labeled the problem OPEN, and erdosproblems.com
lists no proof claim for it, read 2026-11-25; its proof-claims tab was frozen on
6 October 2026, before the result.
