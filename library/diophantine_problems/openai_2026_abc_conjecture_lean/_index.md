---
name: diophantine_problems/openai_2026_abc_conjecture_lean
desc: |
  OpenAI's Lean development for the abc conjecture and its manuscript The abc
  conjecture, added to the OpenAI mathematics release on 12 December 2026,
  with comparator statements for the finiteness, uniform-constant and quality
  forms and for an explicit multiplier. Unrefereed; read as text, and the
  release was not built.
license: Apache-2.0
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T02:22:02Z
---

# diophantine_problems/openai_2026_abc_conjecture_lean

[[diophantine_problems/_index|..]]

[[diophantine_problems/openai_2026_abc_conjecture_lean/abc|abc]]: The comparator statements abc, abc.variants.lt_constant_mul and
abc.variants.quality of OpenAI's release, the finiteness, uniform-constant
and quality forms of the abc conjecture, with the Formal Conjectures text.
Claims checked only; nothing was built.

[[diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|explicit_abc_bound]]: The comparator statements log_radical_bound and explicit_abc_bound of
OpenAI's release, an explicit height threshold above which the radical of
abc exceeds c^(1-eta), and an explicit tower-type multiplier in the abc
inequality. Claims checked only; nothing was built.

***

OpenAI, *The abc conjecture*, OpenAI Math Release preprint, December 11, 2026
edition, with the Lean development under `lean/OAI/NumberTheory/ABC` of the
same release. Released under the Apache License 2.0 in the repository
<https://github.com/openai/math>, read at commit
`d8a83e95f2784780115951f4e26343f0de305676`, a merge dated 15 December 2026
(07:46:08 UTC). The manuscript is the folder
`preprints/The-abc-conjecture-December-11-2026`. The manuscript, the Lean tree
and the two comparator files carded here were added by an earlier merge,
dated 12 December 2026 (17:28:30 UTC).

```bibtex
@misc{OAI:The-abc-conjecture-December-11-2026,
  author = {{OpenAI}},
  title = {{The abc conjecture}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/The-abc-conjecture-December-11-2026/paper.pdf}{OAI:The-abc-conjecture-December-11-2026}},
  year = {2026}
}
```

The manuscript's `paper.pdf` has 82 letter-size pages. Its title page gives
the author line "OpenAI" and the date December 11, 2026; its metadata names the
author OpenAI and records no creation date. Its TeX source is
`build/main.tex` (7,129 lines, bibliography included, no input files), the
text read here. The release's Lean page for the family (below) ties two more
manuscripts of the same date to this Lean work: *Vojta's conjecture and strong
Bombieri–Lang* (folder
`preprints/Vojtas-conjecture-and-strong-Bombieri-Lang-December-11-2026`, 113
letter-size pages, author line "OpenAI", dated December 11, 2026), whose
Appendix A, Theorem A.1 (p. 96), the abc manuscript cites for its explicit
threshold; and *Effective Zilber–Pink for mixed Shimura varieties*, which was
not read.

**Dates.** The manuscript's title page and folder name give 11 December 2026.
The merge that adds the manuscript, 332 files under
`lean/OAI/NumberTheory/ABC`, `lean/docs/383.md` and the comparator files
`lean/ComparatorChallenges/ClassicalABC.lean` and `EffectiveABC.lean` with
their configurations is dated 12 December 2026 (17:28:30 UTC). Its second
parent, "Add December 12 mathematics manuscripts and Lean formalizations", is
dated 16:59:06 UTC that day. A commit date is the date its author recorded,
not a record of public posting; these are the earliest records of the work
read here. The merge of 15 December 2026 adds one file to the ABC folder,
`Witt/Shape.lean`, which the Beal development imports, and changes neither
comparator file nor the modules that prove the theorems carded here.

**Standing.** An unrefereed manuscript and Lean development, released by
OpenAI under its own name. No refereed publication, arXiv version or
independent review of either is recorded here, and no outside replay of these
two comparator challenges was found.

**Attestation.** The release README says that the repository holds
manuscripts and proof artifacts "produced by an unnamed internal OpenAI
model", that the collection "includes results at different stages of
verification", that "Not all have accompanying Lean formalizations" and that
"Some of the unformalized results could have issues". It calls the
manuscripts raw research data rather than polished papers and defers to the
mathematical community on credit and precedence. Its account of the method
says that most results came from one fixed procedure with an unreleased
internal model, at about three hours of ChatGPT Pro thinking compute per
result; the exceptions it names (a zero-free region for the Riemann zeta
function and the Hodge conjecture for CM abelian varieties) do not include
this family. It also says that the repository has "~42% top-line results
formalized". The manuscript's own README gives the title, the author line, the
date, a summary, build instructions and the citation block, and adds no
sentence about authorship, assistance or verification. The release's history
entry for 12 December says that the three manuscripts of family 383 "give an
explicit bound for integer triples in the abc conjecture", among other
results, and its manuscript map (`CONTENTS.md`) describes the family as
proving the abc conjecture over every number field and an effective form of
Vojta's truncated height conjecture. The catalog `lean/formalization.yaml`
lists `method: agent` under `automation`, and its `review` field reads
`status: unchecked`. These are the source's own statements, recorded as
attestations and not as this corpus's review.

**The manuscript.** Theorem A (Effective $abc$, p. 1) states that for every
real $\varepsilon>0$, with $N=1+\lceil1/\varepsilon\rceil$, every coprime
triple of positive integers with $a+b=c$ satisfies
$c\le\max\{\mathrm{tow}_6(10^{15}N),\mathrm{rad}(abc)^{1+\varepsilon}\}$,
where $\operatorname{tow}_0(t)=t$ and
$\operatorname{tow}_{j+1}(t)=2^{\operatorname{tow}_j(t)}$, and that for rational
$\varepsilon$ the least multiplier is computable. The manuscript takes the
threshold from Theorem A.1 of the Vojta manuscript and calls its route to the
classical conjecture a separate, direct proof. That route runs through the
finite obstruction (Theorem 2.1, p. 9), the passage from a finite list of
triples to integral matrices (Section 4) and the count of Theorem D
(Exceptional ranges, p. 3; proof in Section 13): at level $0<\eta<1$, the
number of $j$ for which some triple with $c\in[2^{2^j},2^{2^{j+1}})$ has
$\log\operatorname{rad}(abc)\le(1-\eta)\log c$ is at most
$\exp(\exp(\exp(C/\eta)))$, with $C=10^{12}$. The manuscript says this count
gives no bound on the last exceptional index. Theorems B and C (p. 2)
give height inequalities for moving binary forms and for marked curves over
number fields of bounded degree, which contain abc over every fixed number
field.

**Formalization.** The release's Lean page for the family,
`lean/docs/383.md`, covers the three manuscripts of family 383. It says that
for every real $\varepsilon>0$ Lean gives an explicit bound
$c\le K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon}$ for coprime
positive integers with $a+b=c$, that the least $K_\varepsilon$ is attained
below an explicit cutoff, and that for rational $\varepsilon$ primitive
recursive functions list the maximizing triples. It links four ranges of the
comparator files: `ClassicalABC.lean` lines 46--66 and `EffectiveABC.lean`
lines 59--69, 73--81 and 86--103. `ClassicalABC.lean` states, with each proof
left as `sorry`, three theorems in the namespace `OAI.NumberTheory.ABC`: `abc`,
`abc.variants.lt_constant_mul` and `abc.variants.quality`
([[diophantine_problems/openai_2026_abc_conjecture_lean/abc|result page]]).
Its configuration `ClassicalABC.json` names the solution module
`OAI.NumberTheory.ABC.Main`, no definitions, the permitted axioms `propext`,
`Quot.sound` and `Classical.choice`, and `"enable_nanoda": false`.
`EffectiveABC.lean` states, also with `sorry`, six theorems in
`OAI.NumberTheory.ABC.Effective`: `log_radical_bound`, `explicit_abc_bound`
([[diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|result page]]),
`strict_cutoff`, `optimal_multiplier`, `primrec_maximizers` and
`primrec_optimum`. Its configuration names the solution module
`OAI.NumberTheory.ABC.Effective.Main` and the same three axioms. The catalog
`lean/formalization.yaml` has a source entry for "The abc conjecture" and
lists under `status.main_results` the three classical declarations, with the
file `OAI/NumberTheory/ABC/Main.lean`, and the six effective ones, with the
file `OAI/NumberTheory/ABC/Effective/Main.lean`. The catalog's `status` field
reads `scope: "Partial progress."` for the whole release, and its `review`
field `status: unchecked`.

**The statements and Formal Conjectures.** The definitions `radical` (the
product of the distinct prime factors) and `quality`, and the three statements
of `ClassicalABC.lean`, have the same text as those of
`FormalConjectures/Wikipedia/ABC.lean` in
[google-deepmind/formal-conjectures](https://github.com/google-deepmind/formal-conjectures)
at commit `4489be7ac2d63a9b10b40960ded56f3191755336`, apart from the
namespace (`OAI.NumberTheory.ABC` for `ABC`), the
`@[category research open, AMS 11]` attributes and the wording of some
docstrings. OpenAI's `ABC/Main.lean` keeps that project's copyright header and
says the file was modified. So OpenAI's `abc` is the text of the Formal
Conjectures theorem `ABC.abc`, the finiteness form, and its
`abc.variants.lt_constant_mul`, the uniform-constant form, is the text of
`ABC.abc.variants.lt_constant_mul`.

**What it says is machine-checked.** At both merges `lean/lean-toolchain` pins
`leanprover/lean4:v4.34.1` and `lean/lake-manifest.json` pins one Mathlib
revision; the toolchain file, the manifest and the lakefile are the same at
the two merges. The release reports
no axiom listing for these theorems; its comparator configurations permit only
the three axioms above. Read as text, the import closure of
`OAI.NumberTheory.ABC.Main` inside the release is 507 modules (104,499 lines):
239 of the ABC folder, 220 of `OAI/NumberTheory/Transcendence`, 45 of
`OAI/NumberTheory/ExtendedRiemannHypothesis` and 3 others, on top of Mathlib
and Lean's `Lean.Elab.Tactic.ElabTerm`. That of
`OAI.NumberTheory.ABC.Effective.Main` is 569 modules (117,320 lines), which also
import Lean's `Lean` and `Lean.Elab.Tactic.Basic`. Neither closure contains the
other module. A text search of the 333 files of the ABC folder at the commit
read (`git grep -c`) found no `sorry`, `axiom `, `native_decide`, `unsafe`,
`implemented_by`, `extern`, `csimp`, `ofReduceBool` or `decide +kernel`; it
found one `opaque` declaration (`setup`, `Witt/Vec.lean` line 45), and the
word "admit" only in English prose in 9 comment lines. Over the two closures
the same search found `axiom ` once, in a comment
(`Transcendence/Tensor/SensorTwo/FlatSpec.lean`), "extern" only inside the
word "external" (19 times), and one more `opaque` declaration (`evalBundle`,
`Transcendence/Tensor/Diagonal/BoundCore.lean`). Nothing of the release was
built, replayed or run through Comparator here, and no Lean file here is a
proof of any Erdős problem.

**Relation to the other work of the same week.** The manuscript
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/_index|Beal's conjecture and primes of order three]],
added on 15 December 2026, cites Theorem A in one remark and says its own
proof does not depend on it; read as text, the import closure of its Lean
proof contains seven modules of the ABC folder (Witt vectors and the
logarithmic root discriminant) and neither `ABC.Main` nor `ABC.Effective.Main`.
Works of the same week state that they take theorems of this development as
inputs:
[[factorials_binomials/prizmic_2026_erdos_problem_393_unconditionally_lean_4/_index|Prizmic on Problem 393]],
[[factorials_binomials/prizmic_2026_erdos_problem_373_abc_consequences_lean/_index|Prizmic on Problem 373]],
[[factorials_binomials/guillabert_2026_crx_erdos_373/_index|Guillabert on Problem 373]]
and
[[factorials_binomials/kosters_2026_formal_conjectures_proofs/_index|Kosters]].
Kosters's file `bridge/Bridge.lean` imports the comparator challenge file
`ComparatorChallenges/EffectiveABC.lean`, in which `explicit_abc_bound` is
stated with `sorry`, and not the solution module that proves it.
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|Hartley's card]]
records that his Proposition 9.3 comments on the qualitative theorem.

**What it does not give.** No usable size: the multiplier of
`explicit_abc_bound` is a tower of exponentials, and the least multiplier is
computable only in the sense of a primitive recursive function. The Lean
constants are not the manuscript's: Theorem A and Theorem A.1 of the Vojta
manuscript use $\operatorname{tow}_6(10^{15}N)$, while the Lean cutoff is the
different expression set out on the
[[diophantine_problems/openai_2026_abc_conjecture_lean/explicit_abc_bound|result page]],
and the docstring of `ABC/Effective/Main.lean` cites "Theorem A of OpenAI,
*Effective abc and exceptional hypersurfaces for higher sums*", a title that
is not among the release's manuscript folders at the commit read. The
comparator statements carded here concern natural-number triples only; the
number-field, higher-dimensional and Vojta statements of the family have
comparator files of their own, which were not read. None of the statements
carded here names an Erdős problem, and no Lean file of the release states
Problem 368, 373, 393 or 398. Other comparator files do concern Erdős
problems: `ErdosReciprocal.lean`, for one, states Erdős's conjecture on
arithmetic progressions in sets of divergent reciprocal sum, in a namespace
`Erdos3`.

**License.** The release's root `LICENSE` and `lean/LICENSE`, read
2026-12-18 at the commit above, are the text of the Apache License 2.0, with
the template's copyright line left unfilled ("Copyright [yyyy] [name of
copyright owner]"), and `lean/formalization.yaml` gives the project
`license: "Apache-2.0"`. The term recorded is `Apache-2.0`. The files
`ComparatorChallenges/ClassicalABC.lean` and `OAI/NumberTheory/ABC/Main.lean`
also carry the Formal Conjectures authors' header for the same license. No
file of this source is held. The Apache License 2.0 that the release's
`LICENSE` files state is open, but no file is held, and the card cites the
commit it names above. The manuscripts' PDFs are in the release folders named
above. There is no standalone deposit of the development; the evidence
archive of
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|Hartley's preprint]]
holds 806 Lean files taken from it, seven of them from the ABC folder. The
replay of that tree on 2026-12-20
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt|receipt]])
compiled those files, in the tree's port of them to Lean `v4.35.0-rc2`, and
checked the tree's own 18 theorems; it files no record for a declaration of
this development.

**Read status.** Claims checked for the three statements of
`ClassicalABC.lean` and for `log_radical_bound` and `explicit_abc_bound`: each
was read clause by clause in the comparator file and in the solution module
at the commit read, compared with the Formal Conjectures file, and traced one
level down to the declarations its proof cites. The manuscript's Theorems A
and D (`build/main.tex` lines 128--137 and 257--263) and Theorem 2.1
(lines 769--814) were read as statements, and Theorem A.1 of the Vojta
manuscript on its PDF (p. 96); the proofs were not read. Nothing of the
release was built, and nothing here is independently reviewed.

Source: <https://github.com/openai/math>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: with
  [[../wiki/problems/factorials_binomials/E0393/claims/2002_01_01_luca|Luca's abc-conditional theorem]],
  `abc.variants.lt_constant_mul` would give $f(n)\to\infty$, and Prizmic and
  Kosters claim Lean derivations of this from the development, which is
  unrefereed.
- [[../wiki/problems/factorials_binomials/E0373/_index|Problem 373]]: with
  [[../wiki/problems/factorials_binomials/E0373/claims/2007_11_01_luca|Luca's 2007 deduction]]
  from the abc conjecture, the qualitative theorem would give finiteness, and
  Prizmic and Guillabert claim Lean derivations of this from the development,
  which is unrefereed.
- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: through
  Overholt's deduction from a weak form of the abc conjecture, the qualitative
  theorem would give finitely many solutions and no bound; the development is
  unrefereed.
- [[../wiki/problems/arithmetic_functions/E0368/_index|Problem 368]]: the
  release states nothing about the largest prime factor $F(n)$ of $n(n+1)$.
  The abc conjecture at $(a,b,c)=(n,1,n+1)$ bounds $\operatorname{rad}(n(n+1))$
  from below by $n^{1-\varepsilon}$ for every fixed $\varepsilon>0$ and all
  sufficiently large $n$, from which the problem page draws
  $F(n)\ge(1-o(1))\log n$; the development is unrefereed.
