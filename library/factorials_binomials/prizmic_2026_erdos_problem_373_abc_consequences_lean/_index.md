---
name: factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean
title: "Prizmic (2026): Erdős Problem #373 and other abc consequences, in Lean"
desc: |
  M. V. Prizmic's Lean 4 proofs of 12 December 2026 claim finiteness for the
  factorial equation of Problem 373 and bounds on powerful parts in Problems
  367(i) and 935(i), (iii), all from OpenAI's Lean abc theorem. Read as text
  and not built here.
license: MIT
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T02:40:57Z
---

# Prizmic (2026): Erdős Problem #373 and other abc consequences, in Lean

[[factorials_binomials/_index|..]]

[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_367|erdos_367]]: Mark Vladimir Prizmic claims the $n^{2+o(1)}$ bound for every fixed block
length in Lean. He applies the corresponding bound for the powerful part
of the product, using OpenAI's abc theorem.

[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_373|erdos_373]]: A Lean theorem with no hypothesis, in the Formal Conjectures form, that
n! = a_1!...a_k! with n - 1 > a_1 >= ... >= a_k >= 2 has only finitely many
solutions; proved by applying M. V. Prizmic's Lean proof that abc implies it
to OpenAI's Lean abc theorem. Read as text and not built here.

[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_935|erdos_935]]: Mark Vladimir Prizmic claims the eventual $n^{2+\varepsilon}$ bound and
the zero limit in Problem 935 from OpenAI's Lean abc theorem.

***

Mark Vladimir Prizmic, *Erdős Problem #373 and other abc consequences proved
unconditionally in Lean via OpenAI's abc theorem, with OEIS conjecture proofs
(snapshot of 13 December 2026, b)*, Zenodo record
[10.5281/zenodo.25135074](https://doi.org/10.5281/zenodo.25135074), resource
type software, version `snapshot-2026-12-13b`, the fourth version of the concept
record
[10.5281/zenodo.24971376](https://doi.org/10.5281/zenodo.24971376).
Its one file is an archive of the repository
[markprizmic1-source/oeis-conjecture-proofs](https://github.com/markprizmic1-source/oeis-conjecture-proofs)
at the tag `snapshot-2026-12-13b`. The record names as its standalone package
the Lean 4 repository
[markprizmic1-source/erdos373-lean](https://github.com/markprizmic1-source/erdos373-lean),
read at its last commit `95789428061ba23a3fcda5509c0dbede0acbbc17`, dated 12
December 2026 (20:47 UTC). The result page for Problem 373 cites that commit.
Files and declarations for that problem are read there unless the archive is
named.

**Dates.** The record was created on 12 December 2026 at 19:51 UTC and carries
the publication date 13 December 2026. The version before it (record
25134529, created at 19:19 UTC the same day) does not mention Problem 373.
GitHub's record of erdos373-lean, read on 2026-12-18, gives its creation as 12
December 2026 (19:49 UTC) and its last push as 20:47 UTC that day. Its three
commits are dated 19:49, 19:56 and 20:47 UTC. In oeis-conjecture-proofs, the
commit that adds the theorem is dated 19:45 UTC and the tagged commit
19:50 UTC; a commit date is the date its author recorded, not a date
of posting. The earliest posting these records document is therefore
12 December 2026, the day of the merge of OpenAI's abc development
(dated 17:28 UTC). The conditional part is older: Prizmic's Lean proof
that abc implies the statement is in a commit dated 9 December 2026
(14:22 UTC), was registered in the Palomar registry on 10 December 2026 as
PALOMAR-2026-12-10-000029, and was added to Formal Conjectures by its pull
request #10113, opened on 10 December (11:23 UTC) and merged on 11 December
2026 (11:00 UTC).

**Standing.** Unrefereed, with no independent human review of the unconditional
theorem found. The README of erdos373-lean says that the Lean code of the
Problem 373 part "was written with Claude (Anthropic)", that this part "was
written by an AI agent and checked by the Lean kernel", that "There was
no line-by-line human review", and that OpenAI's manuscript has not been
refereed. Its `formalization.yaml` records the review status "self-assessed"
with no reviewers. The record says the work was "Produced with the
assistance of Claude (Anthropic); not refereed." The README reports that
`#print axioms Erdos373.erdos_373` gives `propext`, `Classical.choice` and
`Quot.sound`; this is the author's report. The Palomar entry of the conditional
proof records, as the registry's facts, a check by two kernels on 9 December
2026 and an AI review with the outcome "neutral" and one warning, about where
Formal Conjectures is credited. That entry concerns the conditional package,
whose five files of proof are byte for byte those of erdos373-lean's folder
`Erdos373Abc/` and its root module. One outside check of the unconditional
theorem is reported, as that party's statement. The Palomar registry entry
PALOMAR-2026-12-15-000022, version 1, read on 2026-12-19, records the theorem
`Erdos373.erdos_373` at the last commit of erdos373-lean, on Lean `v4.36.0`,
as verified on 12 December 2026 (20:56 UTC) with the kernels `con-ron` and
`nanoda`. An automated review of 13 December 2026 (00:47 UTC) has the outcome
"neutral" and one warning: that the notes call OpenAI's abc proof "unmodified"
while the abstract and the README report changes in 36 of its files. The entry
was registered on 15 December 2026 (07:13 UTC); it names no account and
records the author as the responsible maintainer. Nothing was built or
replayed here.

**The statement and the proof.** `Challenge.lean` copies from Formal
Conjectures' file `FormalConjectures/ErdosProblems/373.lean` the set
`Erdos373.S` and states `Erdos373.erdos_373 : S.Finite` with `sorry`; Formal
Conjectures marks that theorem research open. `Solution.lean` proves it in one
line, by applying `Erdos373Abc.finite_of_abc` to OpenAI's theorem
`OAI.NumberTheory.ABC.abc`. The theorem `finite_of_abc`
(`Erdos373Abc/Main.lean`) takes as hypothesis `AbcConjecture`
(`Erdos373Abc/Bridge.lean`), the statement of Formal Conjectures' `ABC.abc`
written with its own `ABC.radical`; it proves the statement that Formal
Conjectures records as `erdos_373.variants.of_abc`, citing the Palomar entry.
Its route, by the entry's description and the files: write $a=a_1$, $A=a_2$
and $m=n-a$; the product $(a+1)\cdots n$ equals $a_2!\cdots a_k!$, so its
primes are at most $A$, the interval $(a,n]$ contains no prime, and Bertrand's
postulate gives $n<2a$. Abc on $(n-1)+1=n$ bounds $\log n$ by a constant plus a
multiple of $A$. For $m\le n^{1/20}$, two of $a+1,\dots,n$ with small radicals
give a contradiction by abc once $n$ is large; for larger $m$, the prime
number theorem and Mathlib's theorem on primes in short intervals put a prime
in $(a,n]$ once $n$ is large. So every solution has $n$ below a bound, and
there are finitely many. The result page
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_373|erdos_373]]
gives the statement and the steps.

**The input from OpenAI.** The folder `OAI/` holds 585 files of OpenAI's Lean
development, from [openai/math](https://github.com/openai/math) at the merge
`0a7d702ba75db81ba09de7600adeefcd637588c1`, dated 12 December 2026 (17:28
UTC), moved from Lean v4.34.1 to v4.36.0 by `PORTING.patch`. The folder and the
patch are identical with those of Prizmic's erdos393-lean
([[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|card]]),
whose card records the comparison with OpenAI's files: 549 identical, 36
changed as the patch lists, and `ABC/Main.lean` and `ABC/Basic.lean`
unchanged. The theorem used is `OAI.NumberTheory.ABC.abc` of `ABC/Main.lean`
([[diophantine_problems/openai_2026_abc_conjecture_lean/abc|result page]]).
The hypothesis `AbcConjecture` uses the repository's own `ABC.radical`, with
the same body as OpenAI's `radical`, so the one-line proof relies on Lean
unfolding the two definitions. The prime number theorem comes from Mathlib
v4.36.0 (`Nat.isEquivalent_primeCounting` and
`Nat.eventually_exists_prime_mem_Ioc_sub`). The first commit,
`2b0a2615bc6e33a53bf11aaf78addba7ca8c53fa`, built on OpenAI's own pins (Lean
v4.34.1 and OpenAI's Mathlib revision), with the 585 files unchanged and those
two theorems copied from Mathlib v4.36.0 into a folder `Backport/`; the README
says it is superseded. The statements are the same in all three commits.

**The record's archive.** The archive holds the Lean folder
`lean/openai_unconditional/`, whose `MarkPort/Unconditional373.lean` states
`Unconditional.erdos_373 : Erdos373.S.Finite` with the same one-line proof. Its
`Erdos373Abc/` and `Backport/` files are byte for byte those of the first
commit of erdos373-lean. It holds no file of OpenAI's: a script,
`scripts/fetch_oai.sh` (read, not run), would clone openai/math at the merge
above and copy the 585 files that `oai_abc_closure.txt` lists. Its lakefile
pins OpenAI's Mathlib revision and its `lean-toolchain` Lean `v4.34.1`, and its
README says that the official Comparator tool was not run. The same folder
holds `BrocardUnconditional.brocard_finite` in
`MarkPort/UnconditionalBrocard.lean`, which states that $n!+1$ is a square for
only finitely many $n$, from OpenAI's `abc.variants.lt_constant_mul`; the
docstring of the conditional form it applies says that it does not decide
whether the set is $\{4,5,7\}$. The record also lists results on Problems 137
and 977 (the latter for $n!+1$).

**Powerful parts.** The earlier Zenodo record
[10.5281/zenodo.25134529](https://doi.org/10.5281/zenodo.25134529), created on
12 December 2026 at 19:19 UTC and dated 13 December, links to
[snapshot-2026-12-13](https://github.com/markprizmic1-source/oeis-conjecture-proofs/tree/snapshot-2026-12-13).
Commit `54bf62b24ebd9ae34f989d375e2a3bff385fca89` introduces the results.
The tag points to `8e198eaf2df5db1d19c8e0c69efd0d8f82b0a41f`, two commits
later. Its `lean/openai_unconditional/MarkPort/Unconditional935.lean` states
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_935|parts (i) and (iii) of Problem 935]]
and
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/erdos_367|part (i) of Problem 367]].
The first bound concerns the powerful part of a product. It bounds the
product of the powerful parts as well, since a prime occurring to exponent
at least two in any factor contributes its full exponent in the product.
Both proofs use the
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|uniform-constant form of abc]]
through `OpenAIAbcBridge.abcWeak`. The same files occur at
`snapshot-2026-12-13b`. The README reports only the three standard axioms for
both declarations and says the author did not use Comparator.

**What it says is machine-checked.** At the last commit, `lean-toolchain` pins
`leanprover/lean4:v4.36.0`; `lakefile.toml` requires Mathlib at `v4.36.0`,
which `lake-manifest.json` pins to one commit. `comparator.json` names the
theorem `Erdos373.erdos_373` and the definition `Erdos373.S`, permits the three
axioms above and enables the second kernel `nanoda`. A text search of the 592
Lean files found `sorry` once, in `Challenge.lean`; `axiom` once, in a comment
of `OAI/NumberTheory/Transcendence/Tensor/SensorTwo/FlatSpec.lean`; `extern`
only as part of the word "external", in seven files of `OAI/`; and none of
`native_decide`, `unsafe`, `implemented_by`, `csimp` and `ofReduceBool`. The
597 Lean files of the first commit gave the same result. In the 36 Lean files
of the archive's folder, `sorry` occurs only in comments and none of the other
words occurs. The import closure of `Solution.lean`, computed from the import
lines, has 513 modules at the last commit and 518 at the first, all in the
tree. Nothing was built here: no kernel check, no axiom report and no
Comparator run was made.

**Relation to the other work of the same week.** These records were read on
2026-12-18.

- Max Guillabert's repository
  ([[factorials_binomials/guillabert_2026_crx_erdos_373/_index|card]]), whose
  first commit is dated 12 December 2026 (21:02 UTC) and whose GitHub record
  gives its creation as 21:05 UTC that day, states the same Formal Conjectures
  theorem from OpenAI's constant form of abc, by a different Lean proof. A
  commit on its second branch, dated 13 December 2026 (00:59 UTC), cites the
  Palomar entry above as the same statement with abc as a hypothesis.
- Prizmic's erdos393-lean, dated 12 December 2026 (21:53 UTC), uses the same
  `OAI/` folder for Problem 393.
- J. S. Hartley's preprint of 18 December 2026 credits Prizmic and max-otc with
  Lean derivations of all of Problem 373 from OpenAI's abc theorem, and states
  the case of two factorials itself
  ([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|Corollary 8.7]]).
- The record and the README credit the implication from abc to F. Luca (2007)
  ([[../wiki/problems/factorials_binomials/E0373/claims/2007_11_01_luca|claim page]]);
  `formalization.yaml` says that the Lean proof of it "uses its own argument".

**What it does not give.** No bound on the solutions and no list of them, since
the abc statement it uses asserts only that a set is finite. Nothing on the
open variants of Formal Conjectures: Hickerson's conjecture that
$16!=14!\,5!\,2!$ is the largest solution, and Surányi's that $10!=7!\,6!$ is
the only nontrivial solution of $a!\,b!=n!$. The finiteness of the $n$ with
$n!+1$ a square is weaker than Problem 398, which asks whether $4$, $5$ and $7$
are the only ones.

**License.** In erdos373-lean, read 2026-12-18 at the last commit, the root
`LICENSE` is the MIT License, "Copyright (c) 2026 Mark Vladimir Prizmic"; the
README says "Our files: MIT (`LICENSE`)" and puts `OAI/` under OpenAI's Apache
License 2.0 (`LICENSE-APACHE-OAI`), modified as `PORTING.patch` lists. The
Zenodo record, read the same day, names the Creative Commons Attribution 4.0
International license, and its description says that papers and text are under
CC BY 4.0 and code under MIT; the archive's `LICENSE` is the MIT License with
the same copyright line, and its `LICENSE-TEXT.md` puts the folders `paper/`,
`notes/` and `docs/` under CC BY 4.0. Record 25134529, read on 2026-12-20,
likewise specifies MIT for code and CC BY 4.0 for text and papers. The term
recorded is MIT, for the Lean code this card cites.

No file of this source is held. The MIT License that the repository's
`LICENSE` file and the record's archive state is open, but no file is held, and
the card cites the commit and the record it names above.

**Read status.** Claims checked for `Erdos373.erdos_373`, read at the last
commit against Formal Conjectures' statement file as read on 2026-12-18 and
against OpenAI's `ABC/Main.lean` at the merge above; the archive's
`Unconditional373.lean` and the Brocard statements were read in the archive.
The README, `formalization.yaml`, `comparator.json`, `Challenge.lean`,
`Solution.lean` and the statements and docstrings of `Erdos373Abc/` were read;
the proofs were read for their structure only, and no step was checked. The
files of `OAI/` were compared with OpenAI's by content, not read. The record's
metadata was read in full. The conditional package's own repository was not
cloned; its commit was read where it also appears, in oeis-conjecture-proofs.
For 367 and 935, the two declarations in `Unconditional935.lean` were checked
on 2026-12-20 against the hypotheses and conclusions in `Erdos367All.lean`
and `Erdos935Complete.lean` and the definition of `B` in `Erdos935.lean` at
`snapshot-2026-12-13`. The applications of abc were traced in `OAIAbc.lean`
and `OpenAIAbcBridge.lean`. No proof was verified or rebuilt here.

Source: <https://github.com/markprizmic1-source/erdos373-lean>.

**Bears on.**

- [[../wiki/problems/arithmetic_functions/E0367/_index|Problem 367]]: claims
  the bound $n^{2+o(1)}$ for the product of the powerful parts of any fixed
  number of consecutive integers starting at $n$.
- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]: states
  that the equation has only finitely many solutions, with no hypothesis, as a
  Lean theorem that rests on OpenAI's unrefereed Lean proof of abc.
- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  record's archive states that $n!+1$ is a square for only finitely many $n$,
  without deciding whether $4$, $5$ and $7$ are all of them.
- [[../wiki/problems/diophantine_problems/E0935/_index|Problem 935]]: claims
  that the powerful part of $n(n+1)\cdots(n+\ell)$ is eventually less than
  $n^{2+\varepsilon}$ for each $\ell\ge1$ and $\varepsilon>0$, and tends to
  zero after division by $n^{\ell+1}$ for $\ell\ge2$.
