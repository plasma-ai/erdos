---
name: factorials_binomials/guillabert_2026_crx_erdos_373
title: "Guillabert, crx-erdos-373 (2026): Erdős Problem #373, Lean 4 proof"
desc: |
  A Lean 4 repository by M. Guillabert, first commit dated 12 December 2026,
  that states with no hypothesis, in the Formal Conjectures form, that
  n! = a_1!...a_k! with n - 1 > a_1 >= ... >= a_k >= 2 has finitely many
  solutions, from OpenAI's Lean abc theorem in its constant form. Its default
  branch lacks two OpenAI modules the proof imports; read as text, not built.
license: Apache-2.0
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T03:10:44Z
---

# Guillabert, crx-erdos-373 (2026): Erdős Problem #373, Lean 4 proof

[[factorials_binomials/_index|..]]

[[factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|erdos_373]]: A Lean theorem with no hypothesis, in the Formal Conjectures form, that
n! = a_1!...a_k! with n - 1 > a_1 >= ... >= a_k >= 2 has only finitely many
solutions, derived from OpenAI's Lean abc theorem in its constant form. The
default branch lacks two OpenAI modules the proof imports; the second branch
has them. Read as text and not built here.

***

Max Guillabert, *Erdős Problem #373: Lean 4 proof*, the Lean 4 repository
[max-otc/crx-erdos-373](https://github.com/max-otc/crx-erdos-373), read on its
default branch at commit `4209d300d3e0ff208e8e2a7c9e65d7fb13dcd557`, dated 13
December 2026 (09:06 UTC), and on a second branch at commit
`bac5a8b7c870c7a12cd328f52ecdd5ce203100dd`, dated 13 December 2026 (00:59
UTC). The title is the heading of the README. The README is signed "Max
Guillabert (CRX), 12 December 2026", the commits name Max Guillabert as their
author, the repository is held by the GitHub account max-otc, and
`formalization.yaml` names Max Guillabert as author and maintainer. Its
acknowledgements say that the research process was run by CRX, with a link to
`crxfx.com`; the repository says nothing more about CRX, and that site was not
read. Files and declarations named below are read at both commits unless one
is named.

**Dates.** The first commit is dated 12 December 2026 (21:02 UTC).
GitHub's record of the repository, read on 2026-12-18, gives its creation
as 12 December 2026 (21:05 UTC) and its last push as 13 December 2026
(09:06 UTC). The default branch has two commits: the first, and a second
that changes only the README. The second branch continues from the
first commit with `1116a2d9f6534135f84ab15e071672bff5fffb90`, dated 12
December 2026 (22:46 UTC), which moves the tree to Lean `v4.35.0-rc2`,
and the commit cited above, which cites a Palomar entry. The first
commit and the creation fall on 12 December 2026, the day of the merge
of OpenAI's abc development (dated 17:28 UTC). GitHub's
[public events](https://api.github.com/repos/max-otc/crx-erdos-373/events)
and [activity log](https://api.github.com/repos/max-otc/crx-erdos-373/activity),
read on 2026-12-20, put the first commit on the public main branch at
21:05 UTC on 12 December. Palomar registered the port on 15 December
2026 (12:34 UTC). The files `Challenge.lean`,
`Solution.lean` and `Derivations.lean` are the same in all four commits.

**Standing.** Unrefereed, with no independent human review of the mathematics
found. `formalization.yaml` says that the proofs and the Lean development
"were written by AI systems", Claude models with a port by Codex, in a
research process run by CRX; it names the model `claude-opus-5-5` and the
framework Claude Code, and records the review status "agent-reviewed".
The README of the cited default-branch commit says that this label
covers CRX's Lean build and axiom check, that "no separate AI review
is on record" and that "No human mathematician has checked the proof."
The README and the metadata report that the theorem depends only on
`propext`, `Classical.choice` and `Quot.sound`. The metadata of the default
branch says that the build behind that report was of "the same derivation, in
a combined development", on Lean v4.34.1, and that this package cuts that
development down to Problem 373; the second branch reports a build on Lean
`v4.35.0-rc2`. These are the author's reports. The metadata of the second
branch says that Palomar's Comparator check "follows submission". One outside
check is reported, as that party's statement. The Palomar registry entry
PALOMAR-2026-12-15-000036, version 1, read on 2026-12-19, records the theorem
`Erdos373.erdos_373` at the first commit of the second branch,
`1116a2d9f6534135f84ab15e071672bff5fffb90`, on Lean `v4.35.0-rc2`, as verified
on 12 December 2026 (23:08 UTC) with the kernels `con-ron` and `nanoda`. An
automated review of 13 December 2026 (02:47 UTC) has the outcome "neutral" and
one warning: that the status "agent-reviewed" implies a separate review, which
the notes do not describe. The entry was registered on 15 December 2026 (12:34
UTC); it names no account and records the author as the responsible
maintainer. Nothing was built or replayed here.

**The statement and the proof.** `Challenge.lean` copies from Formal
Conjectures' file `FormalConjectures/ErdosProblems/373.lean`, at the commit
the README names, the set `Erdos373.S` and the theorem
`Erdos373.erdos_373 : S.Finite`, with `sorry`. `Solution.lean` defines the set
again and proves the theorem by applying
`AbcCond.Erdos373.erdos_373_of_abc`, of `Derivations.lean`, to OpenAI's
theorem `OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`. The theorem
`erdos_373_of_abc` takes as hypothesis `AbcCond.MasserOesterle`, the constant
form of abc as Formal Conjectures states it in
`ABC.abc.variants.lt_constant_mul`: for every $\varepsilon>0$ some $K$ has
$c<K\operatorname{rad}(abc)^{1+\varepsilon}$ for all positive coprime
$a+b=c$. Its conclusion is that the file's own copy `AbcCond.Erdos373.S` of
the set is finite. `Derivations.lean` imports only Mathlib. Its route, from its
docstring: with $a=a_1$, $b=a_2$ and $d=n-a$, every prime factor of
$(a+1)\cdots(a+d)$ is at most $b$ and Bertrand's postulate gives $n\le2a+1$; a
count of the powers of $2$ with Stirling's bound gives $d\le4(\log a)^2$ once
$b$ is very large; abc on the $d-1$ consecutive pairs in $(a,n]$, multiplied
together, then bounds $\log a$; and for smaller $b$ abc on $(n-1)+1=n$ bounds
$n$. The README credits Luca (2007) for the
implication, Luca, Saradha and Shorey for the averaging over consecutive
pairs, and the repository synsis/CanonLeanBridge for list and finiteness
helpers, adapted under the Apache License 2.0. The result page
[[factorials_binomials/guillabert_2026_crx_erdos_373/erdos_373|erdos_373]]
gives the statement and the steps.

The one-line proof relies on Lean identifying two pairs of separately defined
constants with the same bodies by unfolding: `AbcCond.radical` with OpenAI's
`radical`, and `AbcCond.Erdos373.S` with `Erdos373.S`. A build would check
this.

**The input from OpenAI.** The theorem used is
`OAI.NumberTheory.ABC.abc.variants.lt_constant_mul`, stated beside `abc` in
`OAI/NumberTheory/ABC/Main.lean` of
[openai/math](https://github.com/openai/math) at the merge
`0a7d702ba75db81ba09de7600adeefcd637588c1`, dated 12 December 2026 (17:28
UTC); see the result page
[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|abc]]. The README
says that `OAI/` is the import closure of `OAI.NumberTheory.ABC.Main`, 505
files copied verbatim, and that `OAI/SHA256SUMS` lists them.

On the default branch the 505 Lean files of `OAI/` are identical with
OpenAI's at that merge, but the closure needs 507. Two files are missing from
both commits of that branch and from `SHA256SUMS`:
`OAI/LinearAlgebra/Unitriangular/Basic.lean`, which
`OAI/NumberTheory/ABC/Decoder/GroupDefs.lean` imports, and
`OAI/LinearAlgebra/Determinant/Jacobi.lean`, which
`OAI/NumberTheory/ABC/Zero/Wronskian.lean` imports. `Solution.lean`
imports `ABC/Main.lean` directly, and both importing files are among
the modules that `ABC/Main.lean` imports, directly or through others,
so the two missing files are dependencies of `ABC/Main.lean`; OpenAI's
repository has both at the merge. So the tree on the default branch
cannot be built as published. The two commits that the second branch
adds hold both files: their `OAI/` has 507 Lean files, 503 identical with
OpenAI's and four changed as `OAI/PATCHES.md` lists, for names that changed in
Mathlib. The import closure of `Solution.lean` there, computed from the import
lines, has 509 modules, all in the tree.

**What it says is machine-checked.** On the default branch `lean-toolchain`
pins `leanprover/lean4:v4.34.1` and `lakefile.toml` pins OpenAI's Mathlib
revision, both OpenAI's own pins. On the second branch they are
`leanprover/lean4:v4.35.0-rc2` and another Mathlib revision.
`comparator.json` names only the theorem `Erdos373.erdos_373` and the three
axioms above, with no definition. A text search of the 508 Lean files of the
default branch and the 510 of the second found `sorry` once, in
`Challenge.lean`; `axiom` once, in a comment of
`OAI/NumberTheory/Transcendence/Tensor/SensorTwo/FlatSpec.lean`; `extern` only
as part of the word "external", in seven files of `OAI/`; and none of
`native_decide`, `unsafe`, `implemented_by`, `csimp` and `ofReduceBool`.
`Derivations.lean` checks with `decide`, in an `example` that no theorem uses,
that $16!=14!\,5!\,2!$ gives an element of the set. Nothing was built here: no
kernel check, no axiom report and no Comparator run was made.

**Relation to the other work of the same week.** These records were read on
2026-12-18. A commit date is the date its author recorded, not a date of
posting.

- M. V. Prizmic's Zenodo record and repository
  ([[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|card]])
  state the same Formal Conjectures theorem from OpenAI's finite-set form of
  abc, `OAI.NumberTheory.ABC.abc`; the record was created on 12 December 2026
  (19:51 UTC) and the
  first commit of the repository is dated 19:49 UTC that day. The two Lean
  proofs are different texts and take different routes. The commit cited above
  on the second branch cites Prizmic's conditional Palomar entry
  PALOMAR-2026-12-10-000029 as the same statement with abc as a hypothesis;
  neither README mentions Prizmic's unconditional theorem.
- J. S. Hartley's preprint of 18 December 2026 credits Prizmic and max-otc with
  Lean derivations of all of Problem 373 from OpenAI's abc theorem, and states
  the case of two factorials itself
  ([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/corollary_8_7|Corollary 8.7]]).
- The implication from abc is Luca's (2007)
  ([[../wiki/problems/factorials_binomials/E0373/claims/2007_11_01_luca|claim page]]),
  whom the README credits.

**What it does not give.** No bound on the solutions and no list of them: the
constant $K$ of the abc form it uses is not explicit. Nothing on Hickerson's
conjecture that $16!=14!\,5!\,2!$ is the largest solution or on Surányi's that
$10!=7!\,6!$ is the only nontrivial solution of $a!\,b!=n!$, both open in
Formal Conjectures. No buildable tree on the default branch, as set out above.

**License.** The root `LICENSE`, read 2026-12-18 at both commits, is the text
of the Apache License 2.0, with the template's copyright line left unfilled;
the README says "Apache-2.0 (`LICENSE`)" and that the definitions and
statements copied from Formal Conjectures are under its Apache-2.0 licence, and
`formalization.yaml` names Apache-2.0. `OAI/LICENSE` is OpenAI's Apache License
2.0. The term recorded is Apache-2.0.

No file of this source is held. The Apache License 2.0 that the repository's
`LICENSE` file states is open, but no file is held, and the card cites the
commits it names above.

**Read status.** Claims checked for `Erdos373.erdos_373`, read at both commits
against Formal Conjectures' statement file as read on 2026-12-18 and against
OpenAI's `ABC/Main.lean` at the merge above. The README, `formalization.yaml`,
`comparator.json`, `Challenge.lean` and `Solution.lean` were read in full, and
`Derivations.lean` for its statements, its docstrings and the structure of its
proof; no step of any proof was checked. The files of `OAI/` were compared
with OpenAI's by content, not read, and the import closure was computed from
their import lines.

Source: <https://github.com/max-otc/crx-erdos-373>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]: states
  that the equation has only finitely many solutions, with no hypothesis, as a
  Lean theorem that rests on OpenAI's unrefereed Lean proof of abc; the tree
  on the default branch lacks two of the OpenAI modules it imports.
