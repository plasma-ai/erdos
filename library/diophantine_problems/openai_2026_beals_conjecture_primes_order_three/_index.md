---
name: diophantine_problems/openai_2026_beals_conjecture_primes_order_three
desc: |
  OpenAI's manuscript Beal's conjecture and primes of order three and its Lean
  development, added to the OpenAI mathematics release on 15 December 2026,
  with comparator statements for Beal's conjecture and Fermat's Last Theorem,
  and the height inequality Cyclic.Global, an intermediate proposition of its
  proof. Unrefereed; read as text, and the release was not built.
license: Apache-2.0
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T03:32:15Z
---

# diophantine_problems/openai_2026_beals_conjecture_primes_order_three

[[diophantine_problems/_index|..]]

[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/beal|beal]]: Theorem 1.1 of OpenAI's manuscript Beal's conjecture and primes of order
three, the Lean theorem conjecture and the comparator statements
beal_conjecture and fermatLastTheorem of the same release. Claims checked
only; nothing was built.

[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/corollary_7_3|corollary_7_3]]: OpenAI claims that every primitive sum of three 3-full integers has at
least two terms divisible by a prime at least five to order exactly three.

[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|cyclic_global]]: The definition Cyclic.Global of OpenAI's Lean development for Beal's
conjecture, a bound for a weighted sum of local gains at the primes by an
archimedean size plus a constant, and the declarations that derive and use
it. Claims checked only; nothing of the release was built.

[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/theorem_1_2|theorem_1_2]]: OpenAI claims height bounds for a primitive sum of three 3-full integers
in terms of the primes at least five occurring to order exactly three.

***

OpenAI, *Beal's conjecture and primes of order three*, OpenAI Math Release
preprint, December 14, 2026 edition, with the Lean development under
`lean/OAI/NumberTheory/Beal` of the same release. Released under the Apache
License 2.0 in the repository <https://github.com/openai/math>, read at commit
`d8a83e95f2784780115951f4e26343f0de305676`, the merge that adds them, dated
15 December 2026 (07:46:08 UTC). The manuscript is the folder
`preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026`.

```bibtex
@misc{OAI:Beals-conjecture-and-primes-of-order-three-December-14-2026,
  author = {{OpenAI}},
  title = {{Beal's conjecture and primes of order three}},
  howpublished = {OpenAI Math Release preprint
                  \href{https://github.com/openai/math/blob/main/preprints/Beals-conjecture-and-primes-of-order-three-December-14-2026/paper.pdf}{OAI:Beals-conjecture-and-primes-of-order-three-December-14-2026}},
  year = {2026}
}
```

The manuscript's `paper.pdf` has 45 A4 pages. Its title page gives the author
line "OpenAI" and the date December 14, 2026; its metadata names the author
OpenAI and records a creation date of 14 December 2026, 00:00:00 UTC. Its TeX
source is `build/main.tex` (3,928 lines, bibliography included, no input
files), the text read here. The folder also holds `verification/`, the
computational supplement, whose README says that its C++ programs and recorded
logs replay the power search below $2^{57}$ of Section 2 and the search over
full numbers of Section 7, with further checks under `finite/`, and that they
do not verify the height inequalities, the unrestricted results of Bruin or
the published computations used for the Nagell–Ljunggren equation; nothing in
it was run here.

**Dates.** The manuscript's title page and folder name give 14 December 2026.
The merge that adds the manuscript, the three companion manuscripts below, the
655 files of `lean/OAI/NumberTheory/Beal`, `lean/docs/385.md` and the
comparator files `lean/ComparatorChallenges/Beal.lean` and
`FermatLastTheorem.lean` with their configurations is dated 15 December 2026
(07:46:08 UTC). Its second parent, "Add December 14 mathematics manuscripts
and Lean formalizations", is dated 07:37:17 UTC that day. A commit date is the
date its author recorded, not a record of public posting; these are the
earliest records of the work read here.

**Standing.** An unrefereed manuscript and Lean development, released by
OpenAI under its own name. No refereed publication, arXiv version or review of
the mathematics is recorded here. One outside check of the Lean development
was read. A. V. Sutherland's page <https://math.mit.edu/~drew/beal/>, fetched
once on 2026-12-18 (23:49 UTC), says that it was last updated on 15 December
2026 at 15:21 UTC, that its checks were "run with Claude Code", and that all
of them finished and passed. It names the release at commit `d8a83e95f278`,
Lean `v4.34.1` and Mathlib `d13f23b7`, and counts 925 modules and 176,218 lines
of Lean in the two solution modules and their imports from the release, on top
of Mathlib alone. For the two challenges `Beal` (solution module
`OAI.NumberTheory.Beal.GCD`) and `FermatLastTheorem` it reports: a sandboxed
build; the challenge files compiled against a separate copy of Mathlib, with
two `sorry` warnings; the proof's Mathlib identical to that copy;
`#print axioms` showing that both theorems depend on exactly `propext`,
`Classical.choice` and `Quot.sound`; a replay of all 925 modules by Lean's
kernel checker and by lean4lean; checks of exported declarations by the
external kernels con-leche, con-ron and nanoda (the last run although the
release's configurations disable it) and by Lean's default and paranoid
kernels; and acceptance by `lake comparator` and by the standalone Comparator
with the release's own configurations. It says that lean4lean could not read
the exports. It also says that the statements checked are those of the
challenge files and that whether they say what the papers claim is "a separate
question", and that the Beal statement has the same text as the Formal
Conjectures file `BealConjecture.lean` at commit `dafc97c4`. That is
Sutherland's statement, recorded here as his; it names no separate check of
`Cyclic.Global`.

**Attestation.** The release README says that the repository holds
manuscripts and proof artifacts "produced by an unnamed internal OpenAI
model", that the collection "includes results at different stages of
verification", that "Not all have accompanying Lean formalizations" and that
"Some of the unformalized results could have issues". It calls the
manuscripts raw research data rather than polished papers and defers to the
mathematical community on credit and precedence. Its account of the method
says that most results came from one fixed procedure with an unreleased
internal model; the exceptions it names (a zero-free region for the Riemann
zeta function and the Hodge conjecture for CM abelian varieties) do not
include this family. The release's history entry for 14 December says that
the four manuscripts of family 385 "prove Beal's conjecture, giving a new proof
of Fermat's Last Theorem, and settle the Erdős–Mollin–Walsh conjecture". The
manuscript's own README says that its Theorem 1.1 proves Beal's conjecture,
that the height bounds use the absolute spectral height inequalities of one
companion and the product formula of the Erdős–Mollin–Walsh companion, and
that the proof is independent of the enumeration of powerful pairs; it adds
nothing about authorship or assistance. The header of the Lean file
`Beal/Main.lean` says that the original computations used Python, NumPy and
SymPy and that Lean checks the finite computations. The catalog
`lean/formalization.yaml` lists
`method: agent` under `automation`, and its `review` field reads
`status: unchecked`. These are the source's own statements, recorded as
attestations and not as this corpus's review.

**The manuscript.** Theorem 1.1 (p. 1;
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/beal|result page]])
states Beal's conjecture: if $x^i+y^j=z^k$ in positive integers with integer
exponents $i,j,k\ge3$, a prime divides $x$, $y$ and $z$. Its proof (Section 2,
pp. 4--8) assumes Theorem 1.2 (Primes of order three, p. 1), a height bound for
primitive sums of 3-full integers in terms of the primes $p\ge5$ of order
exactly three, and Theorem 1.3 (Eisenstein integers, p. 3), and adds a
search below $2^{57}$ (Lemma 2.1), a descent for three cubes, a trace argument
for prime $k\ge7$ in $x^3+y^3=z^k$, and Bruin's published results for
$k=4,5$. Theorems 1.2 and 1.3 come from Sections 3 to 7: two covers $D$ (degree
six, with a dihedral group of order six) and $X$ (degree twelve) of the
projective line over the point $-B/C$ of a primitive sum $A=B+C$; a comparison
at a single point, Equation (4.3) (p. 14), deduced from Theorem 3.3 of the
companion on spectral height inequalities; its average over a fiber, Equation
(4.6) (p. 15); and local lower bounds for the gains at each prime. The
manuscript also cites Sections 2.3 and 15.2, Lemma 2.7, Definition 2.8 and
Equation (15.13) of the Erdős–Mollin–Walsh companion. It cites Theorem A of
*The abc conjecture* only in a remark and says that its proof is independent
of it. The
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/theorem_1_2|prime-order bounds of Theorem 1.2]]
lead to
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/corollary_7_3|Corollary 7.3]]
(p. 35), which excludes primitive sums of three 4-full integers.
Further results include Theorem 8.1 on repunits and the
Nagell–Ljunggren equation; and Theorem 9.1 on the signed Catalan equation over
the rationals.

**Formalization.** The release's Lean page for the family,
`lean/docs/385.md`, lists the four manuscripts of family 385. It says that
Lean proves Beal's conjecture and, by reduction to coprime bases, Fermat's Last
Theorem, that the Lean proof "differs from the proof in the first paper", and
that the formalization "does not cover the main results of the other three
papers". It links `Beal.lean` lines 22--26 and `FermatLastTheorem.lean`
line 22, and says that these files use `sorry` as a placeholder for each proof.
`Beal.lean` states, with its proof left as `sorry`, the theorem
`BealConjecture.beal_conjecture : bealConjecture`, where `bealConjecture` says
that nonzero natural numbers $A,B,C$ and exponents $x,y,z>2$ with
$A^x+B^y=C^z$ have $\gcd(A,B,C)>1$. Its configuration `Beal.json` names the
solution module `OAI.NumberTheory.Beal.GCD`, no definitions, the permitted
axioms `propext`, `Quot.sound` and `Classical.choice`, and
`"enable_nanoda": false`. `FermatLastTheorem.lean` states, with `sorry`,
`OAI.NumberTheory.Beal.fermatLastTheorem : FermatLastTheorem`, Mathlib's
statement; its configuration names the solution module
`OAI.NumberTheory.Beal.FermatLastTheorem` and the same axioms. The catalog
`lean/formalization.yaml` has a source entry for "Beal's conjecture and primes
of order three" and lists under `status.main_results`
`BealConjecture.beal_conjecture`, with the file
`OAI/NumberTheory/Beal/GCD.lean`, and `OAI.NumberTheory.Beal.fermatLastTheorem`,
with the file `OAI/NumberTheory/Beal/FermatLastTheorem.lean`. The catalog's
`status` field reads `scope: "Partial progress."` for the whole release, and
its `review` field `status: unchecked`. The height inequality that the claims
of the same week use is the definition `Cyclic.Global` of the Lean development
([[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|result page]]);
it is not a comparator statement.

**The companion manuscripts.** The same merge adds three manuscripts of family
385, each with the author line "OpenAI" and dated December 14, 2026 on its
title page and in its folder name. Their READMEs describe a chain: the
measurements of the manuscript on simultaneous adelic comparison give the
product formula of the Erdős–Mollin–Walsh manuscript, the manuscript on
absolute spectral height inequalities uses that formula, and the Beal
manuscript applies its inequalities in Sections 3 and 4.

*Absolute spectral height inequalities on the projective line* (207 pages,
folder
<https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Absolute-spectral-height-inequalities-on-the-projective-line-December-14-2026>).
Its README says that it bounds how closely algebraic points on the
projective line approach rational targets at several finite places, in Theorem
2.1 under a balance condition and in Theorem 3.3 for nonrational points.
`lean/formalization.yaml` has no source entry and no main result for it.

[[diophantine_problems/openai_2026_erdos_mollin_walsh_conjecture_gaps_powerful_progressions/_index|The Erdős–Mollin–Walsh conjecture and gaps in powerful progressions]]
(187
pages, folder
<https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/The-Erdos-Mollin-Walsh-conjecture-and-gaps-in-powerful-progressions-December-14-2026>).
Its README says that Theorem 1.1 shows that no three consecutive
positive integers are powerful and excludes progressions of step two, that
Theorem 1.2 bounds the common difference from below, and that its Theorem 6.6,
a product formula, also enters the proof of Beal's conjecture; it has a
computational supplement of its own. Its Lean status in the release is this:
`lean/formalization.yaml` has no source entry and no main result for it, no
comparator file states any of its theorems, and `lean/docs/385.md` says that
the formalization does not cover its main results. In the Lean tree the name
"Mollin" occurs only in that page's list of manuscripts. The Beal folder has
modules of its own on a product formula (under `Gauss/` and `WindowPrice/`,
for example) that `Spectral.inequality` imports, but no Lean file or release
page says which, if any, statement of this manuscript they formalize. So the
release identifies no theorem of this manuscript, Theorem 1.1 included, with a
Lean statement, and lists none as formalized.

*Simultaneous adelic comparison and arithmetic tensor geometry* (162 pages,
folder
<https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026>).
Its README says that Theorem 1.3 compares local measurements of a
tensor at the finite places with the cost of a change of coordinates at
infinity, simultaneously for every nonzero tensor with algebraic integer
entries. `lean/formalization.yaml` has no source entry and no main result for
it.

**What it says is machine-checked.** At this commit `lean/lean-toolchain` pins
`leanprover/lean4:v4.34.1` and `lean/lake-manifest.json` pins the same
Mathlib revision as at the merge of 12 December. The release reports no axiom
listing; its comparator configurations permit only the three axioms above.
Read as text, the import closure of
`OAI.NumberTheory.Beal.GCD` inside the release is 924 modules (176,178
lines): 654 of the Beal folder, 214 of `OAI/NumberTheory/Transcendence`, 47 of
`OAI/NumberTheory/ExtendedRiemannHypothesis`, 7 of `OAI/NumberTheory/ABC`
(Witt vectors and the logarithmic root discriminant, not the abc theorems) and
2 others, on top of Mathlib and Lean's `Lean.Elab.Tactic.ElabTerm` and
`Lean.Elab.Term`. With `OAI.NumberTheory.Beal.FermatLastTheorem` it is 925
modules (176,218 lines), the counts on Sutherland's page. A text search of the
655 files of the Beal folder (`git grep -c`) found no `sorry`, `axiom `,
`native_decide`, `unsafe`, `implemented_by`, `extern`, `csimp`,
`ofReduceBool`, `debug.skipKernelTC`, `trustCompiler`, `run_cmd` or `#eval`.
It found `decide +kernel`, a decision by kernel evaluation, on
24 lines in 13 files (under `Klein/`, `Pair/`, `Edwards/Verify.lean` and
`TwoCubes/Sieve.lean`); ten files that define their own syntax, macros or
elaborators (among them `Numerics.lean`, `Rate/Tactic.lean` and
`Tactic/InlineNat.lean`), which were not read; "opaque" once, in a comment
(`Rate.lean`); and "admit" only in English prose, on 8 comment lines. Over the
closure the same search found `axiom ` once, in a comment
(`Transcendence/Tensor/SensorTwo/FlatSpec.lean`), "extern" only inside the word
"external", and two `opaque` declarations (`setup` in `ABC/Witt/Vec.lean` and
`evalBundle` in `Transcendence/Tensor/Diagonal/BoundCore.lean`). Nothing was
built, replayed or run through Comparator here, and no Lean file here is a
proof of any Erdős problem.

**Relation to the other work of the same week.** The abc development of 12
December is carded at
[[diophantine_problems/openai_2026_abc_conjecture_lean/_index|its own card]];
the Beal proof does not import its abc theorems. Version 1 of
[[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|Berish's note]]
assumes "the dihedral height comparison and local estimates" of this
manuscript. That comparison is the one of Section 4.1 on the cover $D$:
Equation (4.3) at a single point, with the constant $f_D=-.256040$ of Equation
(4.4), and Equation (4.6) over a fiber (pp. 14--15). The manuscript labels it
as neither a theorem nor a proposition, and the Lean development has no
declaration that states it; its degree-six bound `DegreeSix` is derived from
`Cyclic.Global` in the hexagonal case (`degreeSix_of_global`). Version 2 of
Berish's note, his
[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|Lean development]],
[[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|Hotta]],
[[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|Tariolle]]
and
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|Hartley]]
are said to use `Cyclic.Global` instead; the
[[diophantine_problems/openai_2026_beals_conjecture_primes_order_three/cyclic_global|result page]]
sets out what it says and how version 2 of Berish's note specializes it.

**What it does not give.** No Lean statement of Theorems 1.2 and 1.3, of
Corollary 7.3, of the Nagell–Ljunggren or Catalan results, or of the main
theorems of the three companions. No Lean declaration of the manuscript's
comparison (4.3) or (4.6). The development proves `Spectral.inequality` and
`Cyclic.localBridge`, and `global_of_spectral` joins them into
`Global Shape.Local`; no standalone theorem of the tree states
`Global Shape.Local`. The inequality is formed only as a local step inside the
proof of `OAI.NumberTheory.Beal.conjecture`, although the term
`global_of_spectral @Spectral.inequality localBridge`, built from public
declarations, has that type. The Lean proof of Beal's conjecture is not the
manuscript's, by the release's own statement. No Lean file of the release
states Problem 368, 373, 393 or 398. On p. 2 the manuscript cites Erdős on
primitive sums of three 3-full integers and identifies the exclusion of
three 4-full terms in Corollary 7.3 with his question [13, p. 33].

**License.** The release's root `LICENSE` and `lean/LICENSE`, read
2026-12-18 at the commit above, are the text of the Apache License 2.0, with
the template's copyright line left unfilled ("Copyright [yyyy] [name of
copyright owner]"), and `lean/formalization.yaml` gives the project
`license: "Apache-2.0"`. The term recorded is `Apache-2.0`. The files
`ComparatorChallenges/Beal.lean` and `OAI/NumberTheory/Beal/GCD.lean` also
carry the Formal Conjectures authors' header for the same license. No file of
this source is held. The Apache License 2.0 that the release's `LICENSE` files
state is open, but no file is held, and the card cites the commit it names
above. The manuscripts' PDFs are in the release folders named above. There is
no standalone deposit of the development; the evidence archive of
[[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/_index|Hartley's preprint]]
holds 806 Lean files taken from it, 536 of them from the Beal folder. The
replay of that tree on 2026-12-20
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/evidence/verify/replay_receipt|receipt]])
compiled those files, in the tree's port of them to Lean `v4.35.0-rc2`, and
checked the tree's own 18 theorems; it files no record for a declaration of
this development.

**Read status.** Claims checked for Theorem 1.1, read clause by clause in
`build/main.tex` (lines 115--121), for the two comparator statements and their
configurations, and for the definition `Cyclic.Global` and the declarations
that derive and use it, read in the Lean source at the commit read. The proof
of Theorem 1.1 (Section 2), the statements of Theorems 1.2 and 1.3 and
Corollary 7.3, and Equations (4.3) to (4.6) were read; the proofs of
Theorems 1.2 and 1.3 and all Lean proofs below the top-level steps named on the
result pages were not. Theorem 1.2 and Corollary 7.3 were also checked
against the PDF, including the search description on pp. 35–36. For the
companion on powerful progressions see its separate card. The other two
companions were read only in their READMEs, title pages and PDF metadata.
Nothing of the release was built, and nothing here is independently reviewed.

Source: <https://github.com/openai/math>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0398/_index|Problem 398]]: the
  Brocard–Ramanujan claims of
  [[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|Berish]]
  (version 2 and
  [[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|his Lean development]]),
  [[factorials_binomials/hotta_2026_brocard_ramanujan_equation_separation_factorials_perfect_powers/_index|Hotta]],
  [[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/_index|Tariolle]]
  and
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|Hartley]]
  state that they apply `Cyclic.Global` to points built from the consecutive
  integers $(m-1)/2$ and $(m+1)/2$ where $n!+1=m^2$; the development is
  unrefereed.
- [[../wiki/problems/factorials_binomials/E0393/_index|Problem 393]]: all but
  the elementary ones of
  [[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|Hartley]]'s
  claims on $f(n)$ rest on height bounds that he takes from `Cyclic.Global`;
  the development is unrefereed.
- [[../wiki/problems/diophantine_problems/E0939/_index|Problem 939]]
  has two summands for $r=4$. Corollary 7.3 would exclude every such sum.
