---
name: factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4
title: "Prizmic (2026): Erdős Problem 393 in Lean 4, unconditionally"
desc: |
  A Lean 4 repository by M. V. Prizmic, one commit dated 12 December 2026, that
  states with no hypothesis that the least spread f(n) of Problem 393 tends to
  infinity, in the Formal Conjectures form, by applying D. Veljjanoski's Lean
  proof of Luca's abc implication to OpenAI's Lean abc theorem. Read as text at
  that commit and not built here.
license: MIT
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

# Prizmic (2026): Erdős Problem 393 in Lean 4, unconditionally

[[factorials_binomials/_index|..]]

[[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/erdos_393|erdos_393]]: A Lean theorem with no hypothesis, in the Formal Conjectures form, that the
least spread f(n) of Problem 393 tends to infinity, with the corollary that
n! = x(x+1) for only finitely many n; proved by applying D. Veljjanoski's Lean
proof of Luca's abc implication to OpenAI's Lean abc theorem. Not built here.

***

Mark Vladimir Prizmic, *Erdős Problem 393 in Lean 4, unconditionally*, the
Lean 4 repository
[markprizmic1-source/erdos393-lean](https://github.com/markprizmic1-source/erdos393-lean),
read at its one commit `e78c82a592812d0846bcea18b4701cffccd52a4c`, dated 12
December 2026 (21:53 UTC). The title is the heading of the README; the commit
message reads "Erdős Problem 393 unconditionally in Lean 4, via OpenAI's Lean
proof of abc". Every file, declaration and pin named on this card and its
result page is read at that commit.

**Dates.** The commit's author date is 12 December 2026, 21:53:02 UTC. GitHub's
record of the repository, read on 2026-12-18, gives its creation as 12 December
2026 (21:54 UTC) and its last push as the same minute. These are commit and
creation times, which do not show when the repository became public; the
earliest date on which these records show the work public is the Palomar
registration of 15 December 2026 (14:28 UTC). The merge of OpenAI's abc
development that the repository uses is dated 17:28 UTC on 12 December. The part
of the proof that is not OpenAI's is older: D. Veljjanoski's Lean proof of the
abc implication, which the repository copies, is in a commit dated 2 November
2026 (09:57 UTC) and was registered in the Palomar registry the same day.

**Standing.** An outside Lean development, unrefereed, with no independent human
review found. The metadata file `formalization.yaml` records the review status
"self-assessed" with no reviewers and names Claude Opus 5.5 as the model of
an agent method. It says that an AI agent "composed Veljjanoski's development
with the ported OpenAI abc library" and wrote "the three-line bridge" and the
deduction of the variant, and that "there was no line-by-line human review."
Its review notes report that `lake build` with Lean and Mathlib v4.36.0 succeeds
with no `sorry` outside `Challenge.lean`, and that `#print axioms` gives
`propext`, `Classical.choice` and `Quot.sound` for both theorems; these are
the author's reports. The README says that OpenAI's abc proof is a preprint
that "has not been refereed". The Palomar entry PALOMAR-2026-11-02-000011 of
Veljjanoski's proof records, as the registry's facts, a check by two kernels
and an AI review with the outcome "neutral"; it concerns Veljjanoski's own
repository on Lean `v4.35.0-rc4`, not this one. One outside check of this
repository is reported, as that party's statement. The Palomar registry entry
PALOMAR-2026-12-15-000042, version 1, read on 2026-12-19, records the theorems
`Erdos393.erdos_393` and `Erdos393.erdos_393.variants.infinitely_often_one`, the
second stating that $f(n)=1$ for only finitely many $n$, at the commit above, on
Lean `v4.36.0`, as verified on 13 December 2026 (00:08 UTC) with the kernels
`con-ron` and `nanoda`. An automated review of 03:39 UTC that day has the
outcome "neutral" and two warnings: that the submission's statement that it
removes the abc hypothesis "for the first time" is not supported, and that its
relation to Luca's paper, labeled `independently-proves`, should read
`adapts`. The entry was registered on 15 December 2026 (14:28 UTC); it names
no account and records the author as the responsible maintainer. Nothing was
built or replayed here.

**The statements.** `Challenge.lean` copies from Formal Conjectures' file
`FormalConjectures/ErdosProblems/393.lean`, at the commit the README names,
the definition `Erdos393.f` and states two theorems, each with
`sorry`: `Erdos393.erdos_393`, that $f(n)\to\infty$, and
`Erdos393.erdos_393.variants.infinitely_often_one`, that $f(n)=1$ for only
finitely many $n$. The second is the negation of the Formal Conjectures variant
of that name, which asks whether $f(n)=1$ infinitely often. `comparator.json`
names both theorems and the definition `Erdos393.f`, permits the axioms
`propext`, `Quot.sound` and `Classical.choice`, and enables the second kernel
`nanoda`. The result page
[[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/erdos_393|erdos_393]]
gives the statements and compares them with the problem.

**The proof.** `Solution.lean` proves `erdos_393` in one line, by applying
`Erdos393.erdos_393.variants.luca` to OpenAI's theorem
`OAI.NumberTheory.ABC.abc`, and deduces the variant from $f(n)\ge2$ for all
large $n$. The theorem `erdos_393.variants.luca`, the earlier conditional
implication, is in `Erdos393Luca.lean`, which the README credits to
Daniel Veljjanoski; the Palomar registry registered his proof on 2
November 2026. It is byte for byte the file `Solution.lean` of his repository
[veljjanoski/erdos393-palomar](https://github.com/veljjanoski/erdos393-palomar)
at commit `ec05768609980a27995453bc1701e6fa3004d675`, the commit that the
Palomar entry names. Its hypothesis is the statement of Formal Conjectures'
`ABC.abc`, written out: for every $\varepsilon>0$ only finitely many coprime
triples $a+b=c$ of positive integers have
$c>\operatorname{rad}(abc)^{1+\varepsilon}$. Its proof follows
[[factorials_binomials/luca_2002_diophantine_equation_result_m/_index|Luca's argument for P(x) = n!]]
(2002), applied to the polynomials $\prod_{i\in T}(x+i)$ for the finitely many
shapes $T$ of a factorization of bounded spread.

**The input from OpenAI.** The folder `OAI/` holds 585 files of OpenAI's Lean
development, from the repository
[openai/math](https://github.com/openai/math) at the merge
`0a7d702ba75db81ba09de7600adeefcd637588c1`, dated 12 December 2026 (17:28
UTC), whose `lean/lean-toolchain` pins Lean `v4.34.1`. The README says the
files were moved to Lean v4.36.0 by `PORTING.patch` and that "the changes are
proof-level only". A comparison of the files with `lean/OAI` at that merge
found 549 identical and 36 changed, exactly the 36 files the patch lists; the
patch removes 84 lines and adds 103. It leaves `OAI/NumberTheory/ABC/Main.lean`
and `OAI/NumberTheory/ABC/Basic.lean` unchanged, and of the lines it changes
only one begins a declaration, that of `partner_partner`, where a term proof
becomes a tactic proof. The theorem used is `OAI.NumberTheory.ABC.abc` in
`ABC/Main.lean`, with the radical `radical` of `ABC/Basic.lean`
([[diophantine_problems/openai_2026_abc_conjecture_lean/abc|result page]]).
`Erdos393Luca.lean` defines its own `ABC.radical` with the same body, so the
one-line proof relies on Lean identifying the two radicals by unfolding their
definitions, which a build would check. The import closure of `Solution.lean`,
computed from the import lines, has 509 modules (507 of `OAI/`,
`Erdos393Luca` and `Solution`), and all of them are in the tree.

**What it says is machine-checked.** `lean-toolchain` pins
`leanprover/lean4:v4.36.0`; `lakefile.toml` requires Mathlib at `v4.36.0`,
which `lake-manifest.json` pins to one commit. The metadata reports the axioms
`propext`, `Classical.choice` and `Quot.sound` for both theorems. A text
search of the 588 Lean files of the tree found
`sorry` twice, both in `Challenge.lean`; `axiom` once, in a comment of
`OAI/NumberTheory/Transcendence/Tensor/SensorTwo/FlatSpec.lean`; `extern` only
as part of the word "external", in seven files of `OAI/`; and none of
`native_decide`, `unsafe`, `implemented_by`, `csimp` and `ofReduceBool`.
Nothing was built here: no kernel check, no axiom report and no Comparator run
was made, and the search cannot show that the tree compiles.

**Relation to the other work of the same week.** These records were read on
2026-12-18. A commit date is the date its author recorded, not a date of
posting.

- The folder `OAI/` and `PORTING.patch` are identical with those of Prizmic's
  repository `erdos373-lean` at its last commit, dated 12 December 2026
  (20:47 UTC), which derives Problem 373 in the same way
  ([[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|card]]).
- Formal Conjectures marks `erdos_393` open and `erdos_393.variants.luca`, the
  conditional form, solved, citing Veljjanoski's Palomar entry. The repository
  answers the first with the second and OpenAI's theorem.
- M. Kosters's repository
  ([[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|card]])
  adds a theorem `erdos_393` that takes an explicit abc bound as a hypothesis in
  a commit dated 14 December 2026 (02:10 UTC), and a file `bridge/Bridge.lean`,
  in a commit dated the same day (18:25 UTC), that fills the hypothesis with
  `explicit_abc_bound` as OpenAI's statement-only challenge file states it; that
  card sets out what the bridge checks.
- J. S. Hartley's preprint of 18 December 2026 states $f(n)\to\infty$ with the
  rate $f(n)\ge(1/23-o(1))\log n$, from a height inequality of OpenAI's
  development for Beal's conjecture
  ([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_f|Theorem F]]),
  and much more about $f(n)$. It does not cite this repository.

**What it does not give.** Only $f(n)\to\infty$: no rate, no threshold and no
explicit constant, since the abc statement it uses asserts only that a set is
finite. No quantitative rate for $f(n)$, which the problem's question about
its behavior also concerns; Hartley's preprint claims $f(n)\sim n$
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/theorem_i|Theorem I]]).
The variant gives that $n!=x(x+1)$ for only finitely many $n$, with no list of
them. Nothing on Problems 373 or 398.

**License.** The root `LICENSE`, read 2026-12-18 at the commit above, is the
MIT License, "Copyright (c) 2026 Mark Vladimir Prizmic", and
`formalization.yaml` names MIT. `LICENSE-APACHE-OAI` and
`LICENSE-APACHE-VELJJANOSKI` are each the text of the Apache License 2.0, for
`OAI/` and for `Erdos393Luca.lean`. The term recorded is MIT, for the
repository's own files.

No file of this source is held. The MIT License that the repository's
`LICENSE` file states is open, but no file is held, and the card cites the
commit it names above.

**Read status.** Claims checked for the two theorems, read at the commit above
against Formal Conjectures' statement file as read on 2026-12-18 and against
OpenAI's `ABC/Main.lean` at the merge above. The README, `formalization.yaml`,
`comparator.json`, `Challenge.lean` and `Solution.lean` were read in full, and
`Erdos393Luca.lean` for its statements, its docstrings and the structure of
its proof; no step of any proof was checked. The files of `OAI/` were compared
with OpenAI's by content, not read. The Formal Conjectures file was read as
published on 2026-12-18, not at the commit the README names.

Source: <https://github.com/markprizmic1-source/erdos393-lean>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: states
  $f(n)\to\infty$ with no hypothesis, as a Lean theorem that rests on OpenAI's
  Lean proof of abc; that is Luca's conditional result
  ([[../wiki/problems/factorials_binomials/E0393/claims/2002_01_01_luca|claim page]])
  without its hypothesis, with no quantitative rate for $f(n)$.
