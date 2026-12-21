---
name: factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398
desc: |
  A Lean 4 development that states, with no hypothesis, that n! + 1 is a
  square only for n = 4, 5, 7, in the words of the formal-conjectures
  statement of Problem 398; a height inequality from OpenAI's Lean development
  for Beal's conjecture gives n < 10^6 and a kernel-checked certificate clears
  8 <= n < 10^6. Read at one commit and not built here.
license: unstated
created: 2026-12-19T00:25:48Z
updated: 2026-12-20T03:11:43Z
---

# factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398

[[factorials_binomials/_index|..]]

[[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/erdos_398|erdos_398]]: States in Lean, with no hypothesis, that the natural numbers n with n! + 1 a
square are exactly 4, 5 and 7, the formal-conjectures statement of Problem
398 word for word; derived from a height inequality of OpenAI's Lean
development for Beal's conjecture and a kernel-checked certificate for
8 <= n < 10^6.

***

Florent Tariolle, *A Lean Proof of the Brocard–Ramanujan Conjecture
(Erdős #398)*, a Lean 4 development in the repository
[Tariolle/brocard-ramanujan](https://github.com/Tariolle/brocard-ramanujan),
read at commit `cd40dabce5142bc9f89f0e74c3bb8dbaac38325f`, the head of its
default branch, dated 18 December 2026 (23:01 UTC). The title is the
repository's own description. The README names a commit dated 15 December 2026
(12:12 UTC) as the revision it checked; between that commit and the one read,
the `lean/` folder changes only in its axiom report and its two scripts. A third
commit, `064826230832ae3fdbad50cc0b242df1a528839b`, dated 15 December 2026
(15:19 UTC) and outside the history of the commit read, is the package that
the Palomar registry records (below). Hartley's preprint cites the repository
as its reference [33].

**The paper.** A note by the same author, *A Lean Proof of the
Brocard-Ramanujan Conjecture*, is a second posting: arXiv
[2612.26449](https://arxiv.org/abs/2612.26449), version 1 of 16 December 2026
(12:12 UTC), 9 pages, in math.NT and cs.LO. Its abstract page was read on
2026-12-18. The paper itself was not read for this card, and no file of it is
held. The repository's `notes/erdos-398.tex` has the same title; it was read
only for its credit passages, quoted under **Standing.**

**Dates.** GitHub's record of the repository, read on 2026-12-18, gives its
creation as 15 December 2026 (10:39 UTC). The record does not say when the
repository became public. A commit date is the date its author recorded, not
a date of public posting. The commits that mark the steps of the proof, all of
15 December 2026, are:

- 10:42 UTC: a README only, which calls the work a "Private research
  checkpoint".
- 10:43 UTC: the first Lean files. `lean/Erdos398.lean` states the
  classification with no hypothesis, and the finite range rests on a
  `native_decide` computation; the README says to treat the full integration
  as "unverified in this snapshot".
- 10:45 UTC: the README records a build, and the axiom report lists
  `Brocard.survivors_eq._native.native_decide.ax_1_1` beside the three
  standard axioms; the README says the result is not a kernel-only
  verification.
- 11:08 UTC: the native sieve is replaced by a kernel-checked certificate,
  and the axiom report lists only `propext`, `Classical.choice` and
  `Quot.sound`. The README at the commit read names this commit as the first
  complete Lean proof that uses only those three axioms.
- 12:12 UTC, two commits: the statement in the form of formal-conjectures,
  and the revision the README checked.
- 12:49 UTC, a commit titled "Update README for public release": it removes
  the words "Private research checkpoint".

The repository's `CITATION.cff` gives 15 December 2026 as the release date of
the software and 16 December 2026 for the arXiv preprint. The Palomar entry
records a verification on 15 December 2026 (16:44 UTC) and a registration on
18 December 2026 (21:13 UTC). GitHub's
[public events](https://api.github.com/repos/Tariolle/brocard-ramanujan/events)
show that the repository went public on 15 December at 10:39 UTC and
record the push of `ed398ff4` at 10:43 UTC.

**Standing.** An outside development, unrefereed. The README at the commit
read says nothing about how the proof was made; it names OpenAI's repository
only as the source of the "cyclic spectral estimate" and as an input of the
replay. The package commit's `NOTICE` says the original code "was developed
with AI agents", and its `formalization.yaml` names as automation GPT-6.3
Astra (OpenAI's ChatGPT and Codex) and Claude Opus 5.5 (a port with Claude
Code), gives the review status "agent-reviewed", and asserts no priority,
outside endorsement or peer review.
The note's section "Contributions" says that the author chose the problem and
pointed the agents to effective abc and then to OpenAI's Beal preprint, that
GPT-6.3 Astra agents "found how to apply the spectral inequality to Brocard's
equation" and formalized the proof, and that OpenAI attributes the spectral
theorem itself to an internal model. Two outside checks are reported, as
those parties' statements:

- The Palomar registry entry PALOMAR-2026-12-18-000178, version 1, read on
  2026-12-18, records the theorem `Erdos398.erdos_398` at the package commit,
  on Lean `v4.36.0`, as verified on 15 December 2026 (16:44 UTC) with the
  kernels `con-ron` and `nanoda`. An automated review of 20:15 UTC that day
  has the outcome "neutral" and notes that the package's status
  "agent-reviewed" suggests a separate review, which the submitter should
  describe or relabel. The entry was registered on 18 December 2026 (21:13
  UTC) by a submitter recorded only as the maintainer; it names no account.
- The site Erdős Problem a Day, on
  [its page for this submission](https://erdosproblemaday.com/submission/6bvhda)
  (read 2026-12-18), dates the submission 16 December 2026 and its review
  17 December 2026, with the verdict "VERIFIED". It reports a rebuild of the
  package commit on Lean and Mathlib `v4.36.0`, the three standard axioms
  for the main theorem and for OpenAI's inequality, no axiom declaration,
  `native_decide` or kernel bypass in the package's 861 Lean files, a run of
  `leanchecker --fresh Solution`, a recheck of the certificate by its own code
  (32 primes, each 3 mod 4, in 977 rows covering $8\le n\le999{,}999$), and
  a comparison of the 806 vendored OpenAI files with OpenAI's commit, which
  found 43 that differ and, in that party's words, the files the argument uses
  "byte-identical". The import closure of `Solution.lean`, computed here from
  the import lines, holds all 806 OpenAI files and so all 43 changed ones; the
  identity holds for the files the card names as inputs (below), and an import
  walk cannot show which proof terms are reached. Its stated limits are trust
  in the Lean kernel, its fast arithmetic on natural numbers included, and in
  OpenAI's unrefereed inequality; it did not rebuild OpenAI's repository or
  the Lean 4.34.1 development. The page says the review was done by Claude
  with Patrick White, neither of them a mathematician.

**The statement.** `Erdos398.erdos_398` in `lean/Erdos398Statement.lean`
states $\{n\in\mathbb N:\exists m,\ n!+1=m^2\}=\{4,5,7\}$, with no hypothesis
(result page
[[factorials_binomials/tariolle_2026_lean_proof_brocard_ramanujan_conjecture_erdos_398/erdos_398|erdos_398]]).
Its type is, word for word, the statement `erdos_398` of formal-conjectures'
`FormalConjectures/ErdosProblems/398.lean` at commit
`24fc04406e4499e8d972cea132361e7fa540a082`, which the README names. It is
derived from the theorem `erdos_398` of `lean/Erdos398Pure.lean`, the same
classification written as an equivalence for each $n$.

**The large case.** If $n!+1=m^2$ with $n\ge8$, then $m$ is odd and
$X=(m-1)/2$, $Y=(m+1)/2$ are consecutive integers with $XY=n!/4$. For $n\ge15$
the theorem `pair_bound` (`lean/PrimeBook.lean`) applies the cyclic spectral
estimate to $(X,Y)$ and to $(-Y,-X)$; the README gives the combined
coefficient $0.309+0.155=0.464$. With `obstruction` and `classification`
(`lean/LargeReduce.lean`) and `brocard_endpoint` (`lean/BrocardEndpoint.lean`,
which treats $n\ge10^6$ by elementary bounds for the primorial, the central
binomial coefficient and $\log n!$), `brocard_bound_of_global`
(`lean/Conditional.lean`) gives $n<10^6$ from the hypothesis
`Global Shape.Local`. The theorem `brocard_global` (`lean/BrocardBound.lean`)
supplies that hypothesis as
`global_of_spectral @Spectral.inequality localBridge`, and `brocard_bound`
states the result.

**The inputs from OpenAI's development.** The repository does not copy
OpenAI's files at the commit read: its replay script takes a checkout of
[openai/math](https://github.com/openai/math) at commit
`d8a83e95f2784780115951f4e26343f0de305676` (dated 15 December 2026, 07:46
UTC) and checks the 806 Git blob ids listed in `lean/oai-blobs.txt`. All 806
were found here to match that commit's `lean/` tree. The declarations used,
under `lean/OAI/NumberTheory/Beal/`:

- `Spectral.inequality` (`SpectralBound/Inequality.lean`), of type
  `SpectralInequality` (`Spectral.lean`);
- `Cyclic.global_of_spectral` (`Cyclic/Bridge.lean`) and `localBridge`
  (`Cyclic/LocalEstimate.lean`), with the definitions `Global`
  (`Cyclic/Global.lean`) and `LocalBridge` (`Cyclic/LocalBridge.lean`);
- private declarations of `Cyclic/DegreeSixBound.lean`, which
  `lean/LowJets.lean` and `lean/HeightBridge.lean` reach through
  `import all`; the package commit's `NOTICE` says these two files adapt
  the local and global degree-six arguments of that file.

**The finite case.** For $8\le n<10^6$ a certificate assigns to each $n$ one
of 32 primes $p\equiv3\pmod 4$ and an $a\not\equiv0\pmod p$ with
$n!+1+a^2\equiv0\pmod p$; since $-1$ is not a square modulo such a $p$,
neither is $n!+1\equiv-a^2$. `lean/KernelSound.lean` proves the certificate
format sound and checks the 32 primes by `decide +kernel`;
`lean/KernelSmall.lean` treats $n<8$ and assembles `BrocardKernel.finite`;
`lean/BrocardKernel/Certificate.lean` joins 41 data modules into
`BrocardKernel.complete`. Those 41 data modules are not in the tree at the
commit read: the README says they are "generated on demand" by
`lean/make_certificate.py`, and `lean/certificate-sha256.txt` lists digests
for them. The package commit holds them.

**What it says is machine-checked.** At the commit read,
`lean/lean-toolchain` pins `leanprover/lean4:v4.34.1`, and
`lean/pins/openai-math-manifest.json` names OpenAI's Mathlib revision, which
the README also names. The README's replay expects only the three standard
axioms and "860/860" modules, and says a separate `leanchecker --fresh` run
rechecked the 859 modules of the commit of 11:08 UTC with the same Lean
kernel, not covering the final statement file. `lean/axioms.txt` reports
`propext`, `Classical.choice` and `Quot.sound` or fewer for every theorem it
lists, `Erdos398.erdos_398` among them, and no axiom at all for
`BrocardKernel.complete`. A text search of the 13 Lean files at the commit
read found no `sorry`, `admit`, `axiom` declaration, `unsafe`,
`implemented_by`, `@[extern]`, `@[csimp]`, `ofReduceBool` or `opaque`;
`native_decide` once, in a docstring of `lean/Erdos398Pure.lean` that says it
is not used; `decide +kernel` once each in `lean/KernelSound.lean` and
`lean/KernelSmall.lean`; and `import all` once each in `lean/LowJets.lean` and
`lean/HeightBridge.lean`. The package commit pins Lean `v4.36.0` and Mathlib
`v4.36.0`; its `comparator.json` pairs `Challenge.lean` with `Solution.lean` for
`Erdos398.erdos_398` and permits the three standard axioms. Its 861 Lean files
hold one `sorry`, in `Challenge.lean`, as a challenge file does, and the 41
data modules use `decide +kernel` 977 times. In its 806 files under `OAI/`
the search found `axiom` once, in a comment, and two `opaque` definitions;
43 of those files differ from OpenAI's commit above, all of them in the
import closure of `Solution.lean` and none of them a file named in the list of
inputs.

**Relation to the other work of the same week.** The public records named
here were read on 2026-12-18. The README's note calls A. Berish's Lean 4
proof
([[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/_index|its card]])
independent and contemporaneous, and says that it also uses the two
orientations of the cyclic comparison, with a weight of period 12 for small
prime multiplicities; the note in `notes/erdos-398.tex` says the same. The
review page of Erdős Problem a Day names Berish's Zenodo record of 15
December 2026 (11:25 UTC) without having opened it. Hartley's preprint
([[factorials_binomials/hartley_2026_resolving_brocard_ramanujan_erdos_393_factorials_near_squares/_index|its card]])
credits Tariolle with an earlier argument from the same inequality. The
README does not name Hotta or Goel.

**What it does not give.** Nothing on Problems 393 or 373. No proof of OpenAI's
inequality other than OpenAI's own Lean proof, which is unrefereed. At the
commit read, the tree lacks the 41 data modules of the certificate, so the
finite case as tracked there needs a script to be complete. Nothing of the
development was built here, and no axiom report was produced here.

**License.** At the commit read the repository has no license file and its
README states no terms; GitHub's record, read 2026-12-18, names no license.
The package commit, read the same day, has a `LICENSE` file with the text of
the Apache License 2.0 and a `NOTICE` reading "Copyright 2026 Florent
Tariolle", which puts the original code of that tree under that license and
excludes the paper; the Palomar entry records Apache-2.0 for that commit. The
card does not extend that term to the commit it cites, so the term recorded
is `unstated`. The arXiv record carries arXiv's non-exclusive distribution
license. No file of this source is held: no license on record permits its
redistribution, and the card cites the edition it names above.

**Read status.** Claims checked for `Erdos398.erdos_398` and the equivalence
`erdos_398` of `lean/Erdos398Pure.lean`, read in the Lean source at the commit
above and compared with the formal-conjectures file at the commit it names.
The files of the large and the finite case were read for their structure, and
the OpenAI declarations they use were read at their commit; no step of a proof
was checked. The README was read in full, with `lean/axioms.txt`, the pins,
`CITATION.cff`, and the package commit's `LICENSE`, `NOTICE`,
`formalization.yaml`, `comparator.json`, `Challenge.lean` and `Solution.lean`.
Nothing was built, no certificate was regenerated and no script was run.

Source: <https://github.com/Tariolle/brocard-ramanujan>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0398/_index|#398]]:
  `Erdos398.erdos_398` is the problem's statement with the answer yes, stated
  in Lean with no hypothesis.
