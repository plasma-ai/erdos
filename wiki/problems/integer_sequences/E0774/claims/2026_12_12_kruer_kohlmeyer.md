---
name: problems/integer_sequences/E0774/claims/2026_12_12_kruer_kohlmeyer
title: Kruer and Kohlmeyer's uniform coloring theorem
desc: |
  Kruer and Kohlmeyer prove that a fixed positive extraction fraction
  gives a uniform bound on the number of dissociated sets needed to
  cover a subset of the natural numbers.
authors:
- Liam Kruer
- Jensen Kohlmeyer
status: accepted
claim: proved
scope: full
evidence:
- formalized
published: 2026-12-12
submitted: null
links:
- url: https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738
  kind: record
  date: 2026-12-12
- url: https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738/solution
  kind: formalization
- url: https://conjectures.io/results/697cba67-ca9f-4e38-9825-f3785e92c738/solution/download
  kind: formalization
created: 2026-12-20T02:37:39Z
updated: 2026-12-22T03:53:37Z
---

***

**Claim.** For every $c>0$, Liam Kruer and Jensen Kohlmeyer claim one
finite number of colors suffices for all subsets $A$ of the natural numbers
in which each finite $B\subseteq A$ contains a dissociated subset of size
at least $c|B|$. Each color class is dissociated. In particular, any
infinite such $A$ is a finite union as in
[[problems/integer_sequences/E0774/_index|Problem 774]].

**Covers.** The full finite-union question for infinite $A$. The
uniform theorem also covers finite $A$. The coloring may depend on $A$,
but the bound on the number of colors depends only on $c$. The theorem
gives no explicit dependence on $c$.

**Depends on.** The
[[../library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/erdos774_uniform|Lean coloring theorem]]
uses weighted extraction and a finite coloring estimate. Taking the
family of color classes gives the exact union in `Bounty.target`.

**Credit.** Conjectures.io gives only the handle JenW1N, identified with
the two authors on the
[[problems/divisors/E0018/claims/2026_09_16_jenw1n|Problem 18 page]].
The
[[problems/set_systems/E0624/claims/2026_11_13_howe_huffman_kohlmeyer_kruer|Problem 624 submission]]
names four contributors. Whether others contributed here is unknown.

**Dating.** Conjectures.io records receipt at 17:51:19 UTC on 12 December
2026, before
[[problems/integer_sequences/E0774/claims/2026_12_12_yu|Yu's deposit]]
at 21:22:43 UTC that day. The claim uses the verification day. The time
the solution file became public is unknown.

**Conjectures.io check.** Conjectures.io reports Lean kernel verification
at 17:54:43 UTC on 12 December 2026 and review approval on 15 December.
The decision makes the full bounty conditional on acceptance of the
required chat logs.
The task pins Lean `v4.35.0-rc2` and selects only `Bounty.target`. The
report lists `propext`, `Quot.sound` and `Classical.choice` as permitted
axioms and says the second kernel was not run.

**Acceptance.** Formalized. On 2026-12-22 Plasma AI rebuilt the unchanged
submission retrieved on 20 December in a reduced project on the task's
Lean `v4.35.0-rc2`. Plasma AI also selected the uniform theorem for
comparison. Comparator accepted both declarations against an independent
`Challenge.lean`. The
[[../library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/replay_receipt|replay receipt]]
records the Lean kernel replays from an empty environment of the full
dependency closures of `Bounty.Erdos774.erdos774_uniform` and
`Bounty.target`, with 41,127 and 41,136 constants respectively. The only
axioms were `propext`, `Classical.choice` and `Quot.sound`. Both types
matched the challenge. The statement comparison passed for all 1,087
constants in the uniform theorem and all 1,102 in the target.

A fresh GPT-6 reviewer found
[[../library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/report|both statements faithful]].
A distinct GPT-6 grader in a fresh context gave the review a
[[../library/integer_sequences/kruer_kohlmeyer_2026_erdos_problem_774/evidence/verify/statement_fidelity/grade|PASS]]
on 2026-12-22. The target alone allows the number of pieces to depend
on $A$. The separate uniform theorem gives the common bound in the
Claim paragraph, which is as reviewed. These checks cover only the
JenW1N submission.
