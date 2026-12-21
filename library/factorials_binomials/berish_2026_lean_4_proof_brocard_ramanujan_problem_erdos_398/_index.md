---
name: factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398
desc: |
  A Lean 4 development whose theorem Brocard.indices states that n! + 1 is a
  square exactly for n = 4, 5 and 7, the Formal Conjectures form of Problem
  398. It uses the cyclic height inequality of OpenAI's Lean development for
  Beal's conjecture, vendored unmodified, and kernel-checked certificates for
  n < 49,152. Read as text and not built here.
license: Apache-2.0
created: 2026-12-19T00:25:48Z
updated: 2026-12-19T23:34:02Z
---

# factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398

[[factorials_binomials/_index|..]]

[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/brocard_indices|brocard_indices]]: The set of natural numbers n for which n! + 1 is a square is {4, 5, 7},
and with the companion Brocard.pairs the solutions (n, m) are (4, 5), (5,
11) and (7, 71). The development contains a Lean proof of both from
OpenAI's Lean development for Beal's conjecture; read as text and not
built here.

***

Alex Berish, *A Lean 4 proof of the Brocard–Ramanujan problem (Erdős 398)*,
software, version 1.0.0, Azerite Labs: the Zenodo record
[10.5281/zenodo.25234335](https://doi.org/10.5281/zenodo.25234335) (concept
DOI [10.5281/zenodo.25234334](https://doi.org/10.5281/zenodo.25234334)). Its
one file, `Brocard-Ramanujan-Lean-1.0.0.zip` (2,561,616 bytes), is the
edition read, and every file and declaration named below is in it. The
archive's comment names commit `0e0f23c6a772f68363a1fffc1942779c53d31ef4` of
the repository [alex-berish/maths](https://github.com/alex-berish/maths), the
commit to which version 2 of Berish's note links, and the record names the
repository's folder `brocard-ramanujan` on its default branch as the code.
That folder at that commit holds the same 835 files as the archive, byte for
byte.

**Dates.** Zenodo created the record on 15 December 2026 (11:25 UTC); its
publication field and the archive's `CITATION.cff` say 15 December 2026.
GitHub's record of the repository, read on 2026-12-18, gives its creation as
14 December 2026 (12:16 UTC). The commit above is dated 15 December 2026
(11:13 UTC), and its message cites the record's DOI; a commit date is the
date its author recorded, not a date of public posting. The earliest
posting these records document is the Zenodo record, 15 December 2026 (11:25
UTC). Version 1 of Berish's note was posted before it, at 09:21 UTC, and
version 2 after it, at 12:34 UTC
([[factorials_binomials/berish_2026_proof_brocard_ramanujan_conjecture/_index|card]]).

**Standing.** Unrefereed software. The README says that "No claim of external
peer review or platform approval is made." The record says: "Alex Berish
directed the research. OpenAI Codex helped develop the argument, wrote the
Lean code and prepared and ran the checks." The README and the `NOTICE` file
say the same in longer words. The development rests on OpenAI's Lean
development for Beal's conjecture, itself unrefereed. One outside check is
reported, as that party's statement, and it is of a port and not of the
archive read here. The Palomar registry entry PALOMAR-2026-12-18-000163,
version 1, read on 2026-12-19, records the theorems `Brocard.indices` and
`Brocard.pairs` at commit `7f150ee2f22fc940ab1edb7b2af38062038b4cdb` of the
repository, on Lean `v4.35.0`, as verified on 15 December 2026 (12:39 UTC)
with the kernels `con-ron` and `nanoda`. The entry describes that commit as a
port of the archived proof: the eight Brocard modules and `Solution.lean`
"unchanged from the original", with changes for Lean 4.35.0 to the files taken
from OpenAI. An automated review of 15:38 UTC that day has the outcome
"neutral" and no warnings. The entry was registered on 18 December 2026 (18:45
UTC); it names no account and records the author as the responsible
maintainer. The port's commit was not read here. Nothing was built or replayed
here; what follows is what the archive's files state and what a reading of
their text found.

**What it states, and how.** `Solution.lean` holds the two final
theorems, quoted on the
[[factorials_binomials/berish_2026_lean_4_proof_brocard_ramanujan_problem_erdos_398/brocard_indices|result page]]:
`Brocard.indices`, the set of natural numbers $n$ with $n!+1$ a square is
$\{4,5,7\}$; and `Brocard.pairs`, $n!+1=m^2$ in natural numbers exactly for
$(n,m)=(4,5),(5,11),(7,71)$. The argument is that of version 2 of Berish's
note, which `Derivation.md` sets out again.

- `Brocard/FiberLocal.lean` and `Brocard/FiberGlobal.lean` turn OpenAI's
  inequality into `SignedBound` (`Brocard/Sharp.lean`), the note's
  Proposition 2 for $X$ with $|X|$ and $|X-1|$ dividing $n!$. The docstring
  of `FiberLocal.lean` calls it a variant of OpenAI's
  `Cyclic/FiberLocal.lean` and `Cyclic/Rational.lean`; it is Berish's own
  file, not a vendored one.
- `Brocard/Sharp.lean` and `Brocard/Weight.lean` sum the loss with the
  period-twelve weight; `cost_upper` bounds the weighted sum by
  $1.23n+6(1+\log n)$ for $n\ge49{,}152$.
- `Brocard/End.lean` holds the cutoff `fiber_cutoff` ($n<49{,}152$ from
  `SignedBound`) and the classification from it.
- `Brocard/Check.lean` and `Brocard/Windows.lean` hold the finite
  certificate (below), and `Brocard/FromSpectral.lean` and `Solution.lean`
  feed OpenAI's inequality, a theorem of its development, into the chain.

**Inputs from OpenAI's development.** The folder `OAI/` holds 806 Lean files
of [openai/math](https://github.com/openai/math), listed in
`upstream-files.txt`, which the README and `NOTICE` say are unmodified
files from commit `d8a83e95f2784780115951f4e26343f0de305676` (dated 15
December 2026, 07:46 UTC). Each of the 806 files and `OAI/LICENSE` was
compared with the file of the same path at that commit, and all are
identical. Besides the Beal folder they include files from OpenAI's
`ABC`, `ExtendedRiemannHypothesis` and `Transcendence` folders that the
Beal development imports. The chain uses `Spectral.inequality`
(`OAI/NumberTheory/Beal/SpectralBound/Inequality.lean`), a theorem of type
`SpectralInequality`; `Cyclic.localBridge` (`Cyclic/LocalEstimate.lean`), a
theorem of type `LocalBridge`; and `Cyclic.global_of_spectral`
(`Cyclic/Bridge.lean`), which gives `Global Shape.Local` from the two, where
`Cyclic.Global` (`Cyclic/Global.lean`) is the definition of the height
inequality. The README says that the conclusion of Beal's conjecture is not
used.

**What it says is machine-checked.** `lean-toolchain` pins
`leanprover/lean4:v4.34.1`, the Lean version that OpenAI's development pins
at the commit above. `lakefile.toml` declares the package `BrocardProof`,
version `1.0.0`, with the libraries `OAI`, `Brocard`, `Audit` and
`Solution`, and requires Mathlib at the tag `v4.34.1`; `lake-manifest.json`
pins one Mathlib revision.

- *The finite range.* `Brocard/Windows.lean` holds 64 theorems, each a
  window of 768 consecutive indices closed by `decide +kernel`, all with one
  modulus, the product of the 18 moduli that the note prints. The windows
  run from index $0$ with residue $0!=1$ to $49{,}152$, each starting where
  the last ends, and `Brocard.Cert.small` joins them with
  `Brocard.Cert.join` (`Brocard/Check.lean`) to conclude that $n<49{,}152$
  and $n!+1=m^2$ force $n\in\{4,5,7\}$. That structure was read from the
  file; the residues were not recomputed.
- *Axioms.* `Verification.md`, the author's record of a check dated 15
  December 2026 with Lean 4.34.1, reports that
  `Spectral.inequality`, `Brocard.Cert.small`, `Brocard.indices` and
  `Brocard.pairs` depend on `propext`, `Classical.choice` and `Quot.sound`
  only, as `Audit.lean` would print them, and that `external/Replay.lean`
  replayed 119,015 declarations, from "785 OAI, 8 Brocard" modules, in an
  empty kernel environment. These are the author's reports.
- *The question.* `external/Verify398.lean` imports the Formal Conjectures
  file `FormalConjectures/ErdosProblems/398.lean` at commit
  `91804c04e56b45f7b1a8c398737b9df77a3118d8` and states a theorem
  `OMA.solution` of type `type_of% @Erdos398.erdos_398`, with proof
  `exact Brocard.indices`. That file, fetched at that commit, matches the
  checksum `Verification.md` records, and states
  `theorem erdos_398 : {n | ∃ m, n ! + 1 = m ^ 2} = {4, 5, 7} := by sorry`,
  the statement of `Brocard.indices` up to notation. `Verification.md`
  reports that the check passed with the same three axioms and that
  `Erdos398.erdos_398` is not reachable from the two answers. The README
  says that "Neither this check nor a local replay constitutes acceptance by
  a third-party platform." The archive has no Comparator configuration.
- *Token scan.* A text search of all 818 Lean files (806 under `OAI/`, 8
  under `Brocard/`, `Solution.lean`, `Audit.lean` and two under
  `external/`) finds no `sorry`, `native_decide`, `implemented_by`,
  `csimp` or `ofReduceBool`. `unsafe` occurs only inside the identifier
  `isUnsafe` and the word "Unsafe" in `external/Replay.lean`. `axiom `
  occurs twice and declares nothing: a comment in
  `OAI/NumberTheory/Transcendence/Tensor/SensorTwo/FlatSpec.lean` and a
  string in `external/Replay.lean`. `extern` occurs 20 times, each inside
  the word "external": 19 in seven files under
  `OAI/NumberTheory/Transcendence/Tensor/` and one in
  `external/Replay.lean`. The search also finds two `opaque` definitions in
  OpenAI's files, `setup` in `OAI/NumberTheory/ABC/Witt/Vec.lean` and
  `evalBundle` in
  `OAI/NumberTheory/Transcendence/Tensor/Diagonal/BoundCore.lean`.
  The Brocard files use `decide +kernel` 64 times, in `Windows.lean`.
- *What was not done.* Nothing was built here: no compilation, no axiom
  report, no kernel replay and none of the archive's Node.js checks. The
  scan cannot show that the files compile or that Lean accepts the proofs;
  it shows only that those escape hatches do not appear in their text.

**Relation to the other work of the same week.** Only what Berish's own
files and records say is recorded here. The README says that version 1 of
the note "takes a different route": its Lean 4.24.0 supplement "assumes
inequality (1), has cutoff ten million, and uses native evaluation". It
says that OpenAI's manuscript already "adds two orderings in its estimates
for 3-full integers", citing that manuscript's TeX source at the commit
above. It cites the Lean file `Challenge.lean` of
[StevenHrovat/abc-consequences-lean](https://github.com/StevenHrovat/abc-consequences-lean)
as a conditional finiteness result for the equation that "assumes abc and is
not an input".
No file of the archive names Hotta, Tariolle, Goel, Hartley or any other
work of that week.

**What it does not give.** No proof independent of OpenAI's development:
the final theorems take `Spectral.inequality` and `Cyclic.localBridge` from
it. The roots are natural numbers; the README notes that integer roots add
the three negatives. Nothing on any other Erdős problem, and nothing on
Brocard's separate conjecture about primes between consecutive prime
squares, which the README says it does not concern.

**License.** The license field of the Zenodo record, read on 2026-12-18, is
`apache2.0`. In the archive, read the same day, `LICENSE` is the text of the
Apache License 2.0, `CITATION.cff` gives `license: Apache-2.0`, and `NOTICE`
says "The original Lean proof and support code in this project are
distributed under the Apache License, Version 2.0." and that the files under
`OAI/` keep "their own notices and licence"; `OAI/LICENSE` is OpenAI's copy
of the Apache License 2.0. GitHub's record of the repository, read the same
day, names no license. The term recorded is Apache-2.0.

No file of this source is held. The Apache License 2.0 that the Zenodo
record and the archive's `LICENSE` and `NOTICE` files state is open, but no
file is held, and the card cites the record it names above.

**Read status.** Claims checked for `Brocard.indices` and `Brocard.pairs`,
read against the problem's statement and the Formal Conjectures statement,
and for `SignedBound`, read against Proposition 2 of the note. The README,
`NOTICE`, `CITATION.cff`, `Verification.md`, `lean-toolchain`,
`lakefile.toml`, `lake-manifest.json`, `Solution.lean`,
`Brocard/FromSpectral.lean` and `external/Verify398.lean` were read in
full; `Brocard/End.lean`, `Brocard/Sharp.lean`, `Brocard/Weight.lean` and
`Brocard/Check.lean` for their statements and definitions; and
`Brocard/Windows.lean` for its structure. No step of a proof was checked,
and nothing was built.

Source: <https://doi.org/10.5281/zenodo.25234335>.

**Bears on.**

- [[../wiki/problems/factorials_binomials/E0398/_index|#398]]:
  `Brocard.indices` is the Formal Conjectures statement of the problem with
  the answer yes; the development contains a Lean proof of it from OpenAI's
  development, read as text and not built here.
