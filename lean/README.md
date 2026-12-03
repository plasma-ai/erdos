# The Lean kernel corpus

This directory is one Lake project for the repository's native Lean mathematics.
It holds four native claims:
[L17](../wiki/theory/ramsey_theory/L17_rainbow_odd_cycle_threshold/_index.md),
the rainbow odd-cycle threshold of Problem 809, which is built on the
source-owned formalization under `Erdos/Library/Problem809/`;
[L20](../wiki/theory/integer_sequences/L20_roots_of_unity_analytic_sidon/_index.md)
and
[L21](../wiki/theory/integer_sequences/L21_roots_of_unity_proportional_dissociation/_index.md),
the roots-of-unity Sidon theorems of the Problem 774 research, whose proofs are
under `Erdos/RootsOfUnitySidon/`; and
[L22](../wiki/theory/number_theory/L22_near_logarithmic_dissociated_subset/_index.md),
the near-logarithmic dissociation bound of Problem 963, whose proof is under
`Erdos/Problem963/`. `Erdos/Core.lean` holds only comments. Each claim's page
records its current standing. Source files and a committed manifest do not by
themselves establish a fresh build, statement fidelity, or acceptance.

The toolchain is frozen to Lean `v4.34.1` and to the Mathlib revision pinned in
`lean/lakefile.toml`. A pin change is a corpus-level decision and requires the
full audit self-test, a change to the gate's launcher, which admits the
toolchain file and the manifest by their exact content, and a fresh reading of
the pinned sources for the source pass's list of refused forms ("Deriving the
List of Refused Forms" below).

## Warrant Model

The gate runs in this order. First the launcher's own checks on the project's
files, before its first call of Lake or of the toolchain ("Building" and
"Tracked Text" below). Then `lake build audit` builds the audit alone, from
`Audit/`, and the audit's source pass, `lake exe audit --sources`, reads every
corpus source with Lean's own parser and refuses what is off its lists ("Source
Pass" below); no corpus file is compiled before it passes. Then the gate has
four parts:

1. `lake build` checks every proof in every module under `Erdos/` as it is
   built, unless a source switches that check off. Part 4 repeats the check for
   every declaration, where no source can switch it off; it does not reach an
   `example`, which leaves no declaration, so the source pass refuses every
   `example` before the build. The `Erdos.+` Lake glob builds all such modules
   unconditionally, so a module that nothing imports is still built.

2. `lake exe audit --check` separately enumerates every Lean file under
   `Erdos/`, imports every module, and checks every constant defined there. A
   constant may depend on no axioms beyond `propext`, `Classical.choice` and
   `Quot.sound`, plus the compiler axioms the audit admits. An axiom is admitted
   only when it originates in a corpus module, its type is
   `@Eq Bool e Bool.true` for a `Bool` term `e`, and the audit's own compiled
   evaluation of `e` returns `true`. This is the shape `native_decide` mints,
   and the audit re-evaluates every such axiom on every run. Every other axiom
   is rejected: `sorryAx`, an axiom of any other type, an axiom of this shape
   whose `e` fails to compile or evaluates to `false`, and every axiom declared
   outside the corpus other than the three above.

   The audit also rejects unsafe or opaque constants, partial definitions,
   constants of the quotient kind (which part 4 does not check against their own
   name and type), foreign implementation attributes, `@[csimp]` theorems, and
   compiler metaprogramming in the mathematics library. A `csimp` rewrite
   changes what compiled code computes without appearing in the kernel's
   dependency graph, so it could make a compiler axiom's re-evaluation circular.
   Compiler metaprogramming includes the constants that a `notation`, `infix`,
   `prefix` or `postfix` and a `syntax`, `macro` or `elab` declaration leave,
   since each reaches `Lean.*`. Notation is refused. The audit refuses the
   constants that a `notation`, a `macro` or any other syntax command leaves in
   a corpus module. A term macro and a notation leave constants of the same
   shape, and a macro's body is code, so the audit cannot admit one and refuse
   the other. It stays refused though the gate reads every source before
   anything is compiled: that reading matches the compiler's only while no
   corpus file adds syntax. In its place: give the term a name with a `def` or
   an `abbrev`, or write it out. The audit also checks claim shape and
   regenerates the committed manifest in memory to detect drift.

   The audit refuses a corpus module that imports a module from outside the
   checked surface. An imported module is admitted when it is a corpus module, a
   built module of the toolchain's library, or a module of a dependency package
   whose built file lies in that package's build folder and whose source the
   package's own git checkout tracks at the commit `lake-manifest.json` pins.
   Refused are the audit library under `Audit/`, because a statement's surface
   would record its constants by name and type only, never expanded, and a stray
   built module on the search path, in the project's own build folder or planted
   in a package's, which neither the audit nor part 4 checks. A package that
   `lake-manifest.json` does not list, or whose files at the pinned commit
   cannot be listed, is refused too.

   Every corpus module must have its built file, by resolved path, in the
   project's own build folder, `.lake/build/lib/lean/`; a missing or unreadable
   built file counts as outside it. The search path puts the dependency
   packages' build folders ahead of the project's, so a built file of a corpus
   module planted in one of them would be the one the audit and part 4 read,
   while Lake builds the source; and Lean looks up every module under the
   corpus's name in the first folder that holds that name, so one planted file
   turns every corpus module there. Check 0 runs before anything is loaded for
   use, and again on what the load reached. The first run is the one that holds:
   a planted module can carry an initializer that ends the audit with status 0
   and no line as soon as the audit loads it, so a check made after the load
   would never speak. The first run checks where the corpus's built files lie,
   then loads every module they reach as plain data, which runs no initializer,
   and applies the import rule above to each ("Source Pass" below). On a refusal
   there the audit prints a `FAIL` line for each module, such as
   `FAIL module X: its built file is outside the project's build folder`, then
   `read no module: AUDIT FAIL`, and exits 1. After the load a module that the
   load reached and the first run did not judge is a failure
   (`FAIL module X: loaded, but not judged before the load`). A module under
   `Audit`, and a module under the corpus's name that has no source, are refused
   by the rule above wherever their built files lie. No source under `Erdos/`
   may be a symbolic link, nor any folder there: the audit refuses one before it
   reads a module
   (`FAIL <path>: a symbolic link; the gate reads sources as files and refuses links`,
   then `read no source: AUDIT FAIL`).

   The audit reports its compiler axioms. Each declaration whose proof uses
   admitted axioms gets one line before any failures,
   `NOTE <declaration> (<module>): <k> compiler axiom(s) evaluated true in <t>s`
   where `<k>` counts the axioms (`1 compiler axiom`, `3 compiler axioms`) and
   `<t>` is the wall-clock seconds of that declaration's evaluations. A rejected
   axiom of the shape reads
   `FAIL <axiom> (<module>): compiler axiom evaluates to false` or
   `FAIL <axiom> (<module>): compiler axiom does not compile: <message>`, and a
   `csimp` theorem reads `FAIL <const> (<module>): has @[csimp]`. The summary
   line counts the admitted axioms after the claim count, as
   `K claims, C compiler axioms: AUDIT PASS`. Read the summary line:
   `AUDIT PASS` with a nonzero compiler-axiom count is a pass with a recorded
   assumption. Each audit run re-runs every compiled evaluation, so the
   evaluation time of every compiler axiom is added to every gate run.

3. `scripts/gate.sh` checks that the audit self-test stamp still matches the
   audit source, toolchain and dependency pins, self-test harness, and refusal
   fixtures.

4. The kernel replay: the toolchain's checker, `leanchecker`, replays every
   built module of the corpus and of the audit library. It finds them by the
   name prefixes `Erdos` and `Audit`, not by a list of sources, so no module the
   build produced under those prefixes is left out. It reads the built file
   found first on the search path, which part 2 requires, for every corpus
   module, to be the one in the project's own build folder. For each module it
   sends the definitions, theorems, axioms, opaque constants and inductive types
   to the kernel in the environment of that module's imports, and compares the
   constructors and recursors with the ones the kernel generates. It does not
   compare the flags a built inductive type stores, such as whether it is
   recursive or how many indices it has, with the ones the kernel computes, and
   the audit does not read them. It skips unsafe and partial constants, and it
   does not check a constant of the quotient kind against its own name and type;
   the audit refuses all three, save a partial execution helper beside a total
   definition (`<name>._unsafe_rec`), which the kernel lets no safe declaration
   use. It also skips a theorem that an import already holds with the same
   statement. The kernel check of part 1 runs inside the build, where a source
   can switch it off: by an option (`debug.skipKernelTC`), or by code that runs
   while a file is compiled and adds a declaration itself. The source pass
   refuses both, by lists; the replay does not rest on a list. The audit of part
   2 reads the built environment and does not ask the kernel again. The checker
   honors no option of a source, so a definition or theorem the kernel never
   checked fails here. A built module whose source has since been removed is
   replayed too: if the replay refuses one, delete its built files under
   `.lake/build`. The replay starts from each module's built imports, so it
   takes the Mathlib binaries as distributed, and it sees declarations only,
   which is why the source pass refuses an `example`.

The assumed surface is what the gate takes as given. For a kernel-only proof,
the code of this project taken as given is its one small, reviewed executable
(`Audit/`, lib `ErdosAudit`), which sits atop the compiler's own
`collectAxioms`. The kernel guarantee itself comes from the toolchain:
`lake build` checks each proof, and the toolchain's checker in part 4 checks
each declaration again, honoring no option of a source. Also taken as given are
the toolchain itself and the built files of every module outside the corpus: the
toolchain's library as distributed, and the dependency packages' modules, which
come from the cache download or, where the cache holds none, from a local build
of the package's source. The replay starts from them and does not check them,
and the audit checks that each such module's source is tracked at the pinned
commit, not that its built file matches that source. Which packages those are is
set by `lakefile.toml` and `lake-manifest.json`, which the gate admits only as
its launcher carries them, so that review of the launcher guards a change to
either ("Building" below); the stamp is a digest that anyone can recompute. Code
that runs while a file is compiled could change those files or the checker
before either is used: the source pass refuses each listed way a source runs
code of its own, and "Source Pass" below says what that list rests on. A
compiler-assumed proof also takes as given the Lean compiler, interpreter and
runtime that evaluated each admitted `e`; `docs/compiler_trust.md` lists them.

Two things stay open:

- A built file of a dependency package's module is not compared with its source.
  The manifest's digest in the launcher and the source pass's record of the pins
  bind the packages' commits, not the built files a checkout holds. For a forged
  one to be planted, a tracked path would have to land in the build folder,
  which the rule on the names at the top of `lean/` refuses; or the manifest
  would have to name another package or another place, which its digest refuses;
  or code would have to run during the build, which the source pass refuses.
- The replay does not compare an inductive type's stored flags with the ones the
  kernel computes (part 4). The only known way to forge them is code that runs
  while a file is compiled, which the source pass refuses; the self-test holds
  one such forgery as a fixture.

What rests on the machine's own state is listed under "Tracked Text" below.

A passing gate on a corpus with no claims certifies only this mechanism. It
proves no Erdős statement and gives no statement-fidelity or independent-review
credit.

## Source Pass

Code that a source runs while it is compiled could change that source, the audit
or a built file before any later check looks. So what a source may hold is
checked first, on its text: after the launcher's own checks, `lake build audit`
builds the audit alone, from `Audit/`, and `lake exe audit --sources` reads
every file under `Erdos/` with Lean's own parser. No corpus module is compiled
or imported for it. The pass refuses:

- **A command that is not on the list of allowed commands.** Allowed are
  `theorem`, `lemma`, `def`, `abbrev`, `instance`, `structure` and `inductive`;
  `namespace`, `section`, `end`, `open`, `variable`, `universe`, `omit` and
  `include`; `set_option` and `attribute`; `#guard` and `#print axioms`; and
  module comments. So an `example` is refused: it leaves no declaration for
  parts 2 and 4 to check, and a kernel pin is a named theorem. Refused with it
  are the commands that run code as a file is compiled (`run_cmd`, `#eval`,
  `initialize`), the ones that declare syntax (`macro`, `syntax`, `notation`,
  `elab`), `#guard_msgs`, `axiom`, `opaque`, `mutual` and `#exit`.
- **An option that is not on its list, wherever it is set:** before a command,
  alone, in a tactic block or in a term. Allowed are `maxHeartbeats`,
  `maxRecDepth`, `exponentiation.threshold`, `synthInstance.maxSize`,
  `linter.unusedVariables`, `linter.unusedSimpArgs`, `linter.unusedSectionVars`
  and `linter.unnecessarySeqFocus`. So `debug.skipKernelTC`, which switches the
  build's kernel check off, and `warn.sorry` are refused.
- **An attribute that is not on its list, and the erasure of one.** Allowed are
  `simp`, `irreducible`, `ext` and `instance`. So `implemented_by`, `extern`,
  `csimp` and `init` are refused, and any attribute that makes a tactic, an
  elaborator or a parser run other code.
- **Each form on the list of refused forms,** through which a proof or a term
  runs code written in the file: a block of code (`by_elab`, `run_tac`,
  `run_conv`, Qq's `by_elabq` and `run_tacq`, Lake's `run_io`); a term that is
  compiled and run (`eval%`, `include_str`, Mathlib's `trace`,
  `success_if_fail_with_msg`, `from_lrat`, `pi_lower_bound`, `pi_upper_bound`,
  `inclusion`, `dyadic_interval`, `plausible`, `with_panel_widgets`, Lake's
  version terms); a tactic's setting given as a term, `(name := e)` or
  `(config := e)`, and Aesop's `(config := e)` and `(simp_config := e)`, since
  some tactics run the term (`+name` and `-name` are unaffected); a declaration
  run by name (Aesop's `(add …)`, `infer_param`); a comment of the Verso kind,
  which runs the code blocks in it; the `unsafe` modifier and the `unsafe` term;
  and the name `autoParam` written out, with which Lean runs a syntax the file
  defines.
- **Every syntax quotation,** `` `(…) ``. One that names a parser,
  `` `(p| …) ``, has the compiler run the parser `p` on the text that follows,
  as the file is parsed, and `p` may be a definition of the corpus. The pass
  does not have corpus definitions: it would read the same text as an ordinary
  quotation of a term, while the compiler's `p` may stop anywhere, even inside
  what the pass took for a comment, and go on to commands the pass never saw.
  The pass cannot tell the two apart, and the corpus holds no metaprogramming
  and needs no quotation.
- **What it cannot read as the compiler does:** a file the parser cannot read to
  its end; a file that begins with `module`; an imported module that part 2's
  import rule would refuse, before anything loads it; an `open` that may mean a
  namespace of the corpus's own (below); and a declared name or a path that
  holds a tab or a line break.

Each refusal in a source's text prints a `FAIL` line with the file, the line and
the reason. A refusal by one of the lists of what is allowed points to
`docs/lean_authoring.md` "What a source may hold"; that of an `example` says
instead to state it as a named theorem. The pass ends with its verdict line,
`read <n> of <n> sources in <k> import environments, <c> commands: SOURCES PASS`,
or `SOURCES FAIL` in place of the last two words, or
`read no source: SOURCES FAIL` when it refuses before any source is read. The
launcher requires the passing line, with the two counts equal
(`Error: the audit's source pass ended without its verdict line.`), and the
audit's own verdict line after `lake exe audit --check` in the same way
(`Error: the audit ended without its verdict line.`). That shows the audit
spoke, not that nothing made it speak.

The first three lists say what is allowed, so a new kind of command, option or
attribute is refused until a change adds it. The list of refused forms says what
is refused, so it is complete only for the versions it was read from.
`Audit/Sources.lean` records the toolchain and every dependency commit beside
it, and the pass refuses to run on any other pin
(`FAIL lean-toolchain pins <name>; the list of refused forms was read from <name>`
and
`FAIL package <name>: the manifest pins <commit>; the list of refused forms was read from <commit>`):
a move of a pin includes reading the new sources again ("Deriving the List of
Refused Forms" below).

Three forms that compile and run a term stay allowed, since the proof standard
admits compiled evaluation: `#guard`, `native_decide` and `decide +native`. They
compile the term as safe code. On this toolchain safe code can write to the
error stream (`dbg_trace`, `panic!`) and can abort, and nothing else: it reaches
no file and no process without `unsafe`, `implemented_by`, `extern` or an
initializer, and the pass refuses each of those.

How a file is read. A parse depends on the syntax its environment declares, and
an author controls every file's imports. So each file is parsed in the
environment its own compile has: exactly the modules outside the corpus that it
reaches, through corpus imports too. Corpus modules are left out; they add no
syntax, since every one of them passes this pass, which allows no command that
declares any. Files that reach the same modules share one environment, and each
environment is loaded in a process of its own, `LEAN_NUM_THREADS` at a time.
Within a file the pass follows the compiler's own loop, and between commands it
applies only what changes how later text parses: `namespace`, `section`, `end`
and `set_option` by Lean's own elaborators, and `open` by the function the
parser uses for `open … in`.

One thing about `open` the pass cannot see. Inside `namespace A`, `open B` means
`A.B` when that namespace exists, and the outer `B` only when it does not. The
pass does not know the namespaces that corpus declarations make. So where it
takes `open B` as a library's `B`, it checks every name the corpus declares, and
refuses the `open` when the corpus may have made a nearer `A.B`; write
`open _root_.B` there.

What the pass does not close. It reads syntax kinds before macros expand, so it
rests on the reading that found every library syntax leading to a refused form.
The interpreter and the kernel are compiled code that the toolchain does not
ship as source, and were not read. `bv_decide` runs a solver the toolchain
ships, and LeanSearchClient's search terms and tactics make network requests;
neither runs code written in the file, and neither is refused. A worker of the
pass has no time limit: a source that keeps the parser running hangs the gate,
which fails safe.

What still runs unchecked, before the pass has finished or beside it. The
audit's own build compiles `Audit/`, so code there runs before any check: a
change to `Audit/` is guarded by review alone, as the stamp is. Lake loads the
project before it builds anything, and that runs each dependency package's own
configuration. And the dependency packages' code runs: their initializers when
the pass loads their modules, and their build wherever the cache holds no built
file for a module. A package is taken as given at its pinned commit, and a built
file of a package's module is not compared with its source.

Initializers. A module loaded for use runs its initializers, and one running
inside the audit or inside a worker of the source pass could end the program or
speak for it. The audit loads the built corpus that way, since the state of the
attributes it checks is loaded with the initializers: it cannot load the corpus
without. Two things keep such code out. No corpus initializer exists by the time
anything is loaded: the source pass refuses `initialize` and the `init`
attribute before any corpus file is compiled, and loads no corpus module itself.
And nothing is loaded for use before it is judged: both passes first load every
module they will reach as plain data, which runs no initializer and builds no
extension state, and apply the import rule and the rule on where a corpus
module's built file lies to every module reached; only then does the load for
use happen, after which the rules run again on what was loaded, and a module
that was loaded but not judged is a failure. That first step reads built files
as data and judges names and places. It does not compare a package's built file
with its source.

## Claim Surface

Each native theory claim has one immutable L-number and a rigid triple in
`namespace Erdos.L<id>`:

- `def Erdos.L<id>.statement : Prop` is always present;
- `theorem Erdos.L<id>.claim : Erdos.L<id>.statement` is present only when the
  proposition is proved;
- `theorem Erdos.L<id>.refutation : ¬ Erdos.L<id>.statement` is present only
  when its negation is proved.

The proof or refutation type must be syntactically the `statement` constant.
Multipart statements use named part definitions in the same claim namespace.

An `E<nnnn>` is an erdosproblems.com catalog identity, not a Lean claim
namespace. A problem page may link several precise L-claims. Do not force a
question asking for a value, classification, or several subanswers into one
surrogate proposition.

Source-owned formal results use source-local namespaces. The universal audit
checks their kernel and axiom hygiene, but their presence is not a native claim,
a match to the cited source, or coverage of a whole problem. A surfaced native
claim requires its own L-number, exact statement, and provenance. Tier 2
additionally requires an independent whole-statement fidelity audit. No native
declaration alone supplies whole-problem coverage.

## Mathematics Layout

`Erdos.Core` remains small and stable. One-source definitions and helpers stay
under a source-local module such as `Erdos.Library.<Source>`. Claim-specific
statement parts and adapters stay with their `Erdos.L<id>` folder. Reusable,
source-independent mathematics belongs in a focused namespace such as
`Erdos.NumberTheory` or `Erdos.Combinatorics` only after a real shared interface
exists and after Mathlib has been searched.

Anything under `Erdos/` is accepted audit input. Keep unfinished exploratory
Lean outside that tree until its retained claim surface is coherent.

## Manifest

`Manifest.json` is generated by `lake exe audit --emit` and committed. `--check`
re-derives it byte for byte; `--print` writes the same rendering to standard
output, after the audit's report lines and before its verdict line, whether or
not the audit passes (it exits 1 on a failure), and neither reads nor writes the
file; the self-test reads a probe's rows this way. Each surfaced claim records
its triple, axioms, compiler axioms, one record per axiom and per declaration
whose proof term uses it, source module, direct L-claim kernel dependencies, and
statement pretty-print hashes; the top-level `compiler` array holds the same
records for the whole corpus, and an admitted axiom that no declaration uses has
no record, though the summary line counts it.

The own-namespace-unfolded hash does not expand shared or source-local
definitions outside `Erdos.L<id>`, so a semantic change there leaves both
statement hashes unchanged. The row's `surface` object closes that gap. Its
`sha256` digests a canonical serialization of the statement's definitional
closure: the walk from the statement's type and value through every corpus
constant it reaches, shared and claim-local alike. The walk takes a definition's
type and value, an inductive type's type and constructors, and a theorem's type
alone, never a proof (`Audit/Surface.lean`). It stops at the Mathlib boundary,
where each constant outside our modules is recorded by name and type and is not
expanded. `constants` and `external` count the corpus constants expanded and the
boundary constants recorded. Binder names are omitted, so renaming a bound
variable changes nothing. An edit inside any definition a statement reaches
changes its row, and a toolchain or Mathlib bump changes every row, which forces
a full re-check.

Clause (b) of the carry-forward rule (`docs/verification.md` "Exact subjects and
durable evidence") holds when (1) the claim's committed row on the new tree,
surface included, equals its row on the bound tree in every field both rows
carry except `module`, (2) `--check` passes on the new tree, (3) the card's
statement field is unchanged, and (4) no toolchain or Mathlib pin changed.
Condition (2) makes the committed row the live one: `--check` compares a tree
only with a fresh render of itself and never sees the bound tree. The root
`scripts/claim_carry_forward.py` computes conditions (1), (3) and (4) between
two trees without Lean, in two legs when the bound tree's row predates the
surface field; condition (2) is the gate's part. The refusal suite under
`scripts/selftest/` cannot exercise the surface check, because a fixture adds a
probe module and cannot change an existing definition. A fresh build and audit
still check the live tree, but the hashes alone are not whole-statement fidelity
evidence. Keep statement-exclusive semantics in the claim namespace, disclose
shared dependencies, and audit fidelity separately.

## Building

Use Mathlib's binary cache; never build Mathlib from source:

```bash
cd lean
lake exe cache get
LEAN_NUM_THREADS=4 lake build
LEAN_NUM_THREADS=4 lake exe audit --check
```

Lake compiles one module per worker thread of its Lean runtime, and
`LEAN_NUM_THREADS` sets the number of threads. Memory use grows with the thread
count, and the default of one thread per CPU can take most of a machine's
memory. `scripts/gate.sh` and `scripts/audit_selftest.sh` set the variable to 4,
unless it is already set, before any Lake command, and each refuses a value that
is not a positive whole number (exit 2); set it the same way for a manual build.
Lower the thread count to fit the machine, and start a build only when the
memory it needs is free; a second build at the same time needs as much again.
The same variable caps the modules the kernel replay checks at once. The thread
cap trades time for memory: an incremental gate compiles nothing, so only its
kernel replay takes longer with fewer threads, while a fresh full build takes
longer as well.

The kernel replay is not incremental: every gate run replays every built module,
each from a fresh import of its dependencies. On the roughly 280 built modules
of the corpus and the audit library it takes about two minutes at
`LEAN_NUM_THREADS=4` and needs about 8 GiB (a measured peak footprint of 7.7
GiB). Its resident size reads higher, about 12 GiB, because that figure counts
the shared mappings of the Mathlib binaries once for every worker thread.

The source pass is not incremental either: every run reads every source. On the
corpus's 278 files, which reach 187 different sets of modules, it takes about a
minute and a half at `LEAN_NUM_THREADS=4`.

After changing accepted modules, run a full build before regenerating the
manifest because the audit imports every globbed module's `.olean`:

```bash
LEAN_NUM_THREADS=4 lake build
lake exe audit --emit
lake exe audit --check
```

Run the refusal suite after changing `Audit/`, a pin, the self-test harness, or
a fixture:

```bash
scripts/audit_selftest.sh
```

Each refusal fixture must fail the audit with its expected diagnostic. Among
them are a constant of the quotient kind (`quotient_const.lean`); a term-level
notation (`notation_term.lean`) and a term macro that builds the name of the
option that switches the kernel check off from two pieces, used by an example to
prove `False` (`macro_option_name.lean`), both refused as metaprogramming; and
three imports from outside the checked surface: the audit library
(`audit_import.lean`), a stray built module in the project's build folder
(`import_stray_build.lean`) and the same module planted in a dependency
package's (`import_stray_package.lean`), the stray module carrying an
initializer that would end an audit with status 0 as soon as the audit loaded
it, so that each fixture fails unless the module is judged before any load; and
a corpus module's built file planted in a dependency package's build folder
(`built_elsewhere.lean`), whose module carries an initializer that ends an audit
with status 0 and no line as soon as the audit loads it, so the audit must
refuse it before it loads anything. For a fixture with a `-- STRAY:` line the
harness compiles `scripts/selftest/stray/AuditSelfTestStray.lean` into the
folder of built modules that the line names before the build; with a module's
name after the folder it compiles `scripts/selftest/stray/<module>.lean` there
instead, and it never replaces a built file that already stands at the place.
For one with a `-- SHADOW:` line it plants after the build, by hard links into
the folder that line names, ahead of the project's own on the search path, a
copy of every built corpus module, the probe's among them: the search path turns
every corpus module to that folder, so with the probe's copy alone an audit
without its check before the load would stop at the first module it could not
find, before the probe's initializer runs. Each admit fixture (`-- MODE: admit`)
must pass with its expected report line, and the kernel replay of its probe
module must pass too; the print fixture (`-- MODE: print`,
`compiler_record.lean`, a `native_decide` claim and a claim that uses it) must
pass under `lake exe audit --print` with its expected lines, and the manifest it
prints must hold the minted axiom's compiler record, naming the declaration
whose proof term uses it, in both claim rows and in the top-level array; each
replay fixture (`-- MODE: replay`: a declaration whose kernel check an option
switched off, and a declaration added by code that runs while the file is
compiled) must pass the audit, and the kernel replay of its probe module must
refuse it with its expected lines. Each source fixture (`-- MODE: sources`,
`source_*.lean`) holds what the source pass must refuse before a build, and is
never compiled: the harness makes it the one source of a scratch project with
this project's pins and built dependencies, and the pass must refuse it with its
expected lines. They hold an `example` in three layouts, commands, options and
attributes off their lists, every form on the list of refused forms, a file the
parser cannot read, an `open` that a corpus namespace may turn elsewhere, a
declared name that holds a line break, a quotation that names a parser of the
corpus's own, an import the audit would refuse, the stray module with its
initializer named by a source, a module under the name of a real package's
module (`Qq`) with the same initializer, planted ahead of that package on the
search path, a `module` header, an initializer that ends the audit as soon as it
loads the corpus, and three pieces of code run at compile time: one that forges
an inductive type's stored flags, which the kernel replay does not compare, one
that builds an `example` of `False` from strings, and one that swaps a
function's compiled code. The same scratch project with another toolchain and
other package commits must be refused for its pins, and the same project with a
symbolic link among its sources must be refused too. The control requires the
unmodified corpus to pass the source pass, the build and the audit. A fixture
may carry several `-- EXPECT:` lines, and each must appear in the output. The
harness places each compiler record by reading the printed manifest's structure
with `python3`, never by matching its text, against the fixture's
`-- RECORD: <claim id or top> <declaration>` lines; a row or array those lines
leave unnamed must hold no record from the probe, and a print fixture without
them fails. The harness refuses a missing compiled Mathlib cache before creating
a probe. It also refuses an existing probe path, including a symlink. On exit it
removes its injected source, the probe's built module, a planted stray module,
and the planted copies with the folders they made, which left behind would turn
every corpus module to the package's build folder; the gate replays every built
module, and a refused probe left built would fail it. It rewrites the stamp only
after every refusal, each admit fixture, the print fixture, each replay fixture,
each source fixture, the two controls on the scratch project and the control
pass. It takes the stamp's digest before the first fixture and again after the
control, and writes the first only when the two match, so an input edited during
the run is never certified. Each failure prints the last 40 lines of the failing
command's output. Ignored build state may change on any run.

The stamp covers only what the refusal suite tests. It does not test the gate
script (`scripts/gate.sh`) or the digest helper (`scripts/selftest_digest.sh`);
the root Python tests (`tests/`) cover those two scripts, and a change to either
still requires those tests and a full gate. The stamp is a regenerated
fingerprint, like `Manifest.json`: after editing any of its inputs, rerun
`scripts/audit_selftest.sh`; never edit the stamp by hand.

The ordinary Lean gate, run in place on the working tree, is:

```bash
scripts/gate.sh
```

It builds the audit alone and runs the source pass ("Source Pass" above), then
performs a full build, checks the manifest, rejects a missing or stale self-test
stamp, and then runs the kernel replay; it checks only that the stamp is
current, and only a passing self-test writes it. The replay is
`lake env "$(lean --print-prefix)/bin/leanchecker" Erdos Audit`: the checker is
named by its path in the toolchain, because Lake's environment puts package
executables ahead of the toolchain's, and no flag skips it. A build whose log
reports a declaration using `sorry` fails the gate, beside the audit's refusal
of the axiom a `sorry` leaves. Lake replays the saved warnings of up-to-date
modules, so every build reports each one. Its last line says what it judged
("Tracked Text" below).

Before any call of Lake or of the toolchain, the gate refuses five things about
the project's layout. Before the source pass reads a source, a symbolic link
anywhere under `lean/` outside its build folder, which it prunes (a build folder
that is a link, or links inside package checkouts, pass): the gate reads sources
as files, a link's target can lie outside what a reviewer reads, and Lake and
the audit follow one
(`Error: lean/ holds a symbolic link (<path>); the gate reads sources as files and refuses links.`).
A `lakefile.lean`, which Lake would prefer to the `lakefile.toml` the stamp
binds. A `.git` entry anywhere under `lean/` outside its build folder, a file or
a folder, in any case of the name, before the gate asks git whether it stands in
a checkout: nothing under `lean/` is a repository of its own, and such an entry
would have git answer for another repository or for none, so that the gate would
take a checkout for no checkout and judge no tracked file
(`Error: lean/ holds a .git entry (<path>); nothing under lean/ is a repository of its own.`).
In the clean mode the rule runs on the unpacked copy. Any tracked file under
`.lake`, in any ASCII case of the name, where the built files that the build
takes as given are kept. And any tracked name at the top of `lean/` other than
the nine the gate admits, `.gitignore`, `Audit`, `Erdos`, `Manifest.json`,
`README.md`, `lake-manifest.json`, `lakefile.toml`, `lean-toolchain` and
`scripts`, compared byte for byte
(`Error: lean/<name> is not one of the names the gate admits at the top of lean/.`).
That list closes the kind the two rules before it guard, a name such as `.la`
followed by the Kelvin sign and `e`, which a disk that folds Unicode case writes
into `.lake`, included; those two rules come first for their nearer messages. In
a checkout the gate then refuses an index with unmerged entries under `lean/`,
which names no tree
(`Error: the index has unmerged entries under lean/; the gate names the tree it judges and cannot.`),
and applies T1 and T3, which see that what it compiles is what is tracked
("Tracked Text" below).

Then, still before any call of Lake or of the toolchain, the gate makes three
admissions, each an exact comparison with what its launcher carries. The
toolchain file is exactly `leanprover/lean4:v4.34.1` and one line break,
compared byte for byte: elan reads it, what elan makes of a second line or other
white space is not the gate's to guess, and a toolchain from another origin
brings other binaries
(`Error: lean/lean-toolchain is not the toolchain the gate admits (leanprover/lean4:v4.34.1).`).
A caller's `ELAN_TOOLCHAIN` outranks the toolchain file, so when it is set,
empty included, it must be the same name
(`Error: ELAN_TOOLCHAIN is set to '<value>', not the toolchain the gate admits (leanprover/lean4:v4.34.1).`);
inside `lake env` elan sets it to that name. The `lakefile.toml`, its comments
and blank lines aside, is the one text the launcher carries, with any 40-digit
commit for Mathlib: an option for the compiler, however its key is spelled, a
build folder, another library or another requirement changes what the build does
or where its files go, and is admitted only by changing that text in the
launcher with it
(`Error: lean/lakefile.toml is not the configuration the gate admits:`, then the
difference). The SHA-256 digest of `lake-manifest.json` is the one the launcher
carries: a dependency package's Lake configuration is code that runs when Lake
loads the project, before the audit exists, so every field Lake reads there, a
package's type, folder, commit or configuration file, is admitted only with that
digest, the Mathlib commit the lakefile leaves free among them
(`Error: lean/lake-manifest.json is not the manifest the gate admits; a pin moves only with a change to the launcher.`).
The lakefile, the manifest, the toolchain file, the launcher, the audit and the
stamp are the gate's own base; a change to any of them is judged by review and
not by the gate; the three admissions make a change to the first three show as a
change to the launcher.

A Fidelity pin is a named theorem, or a `#guard` when it needs compiled
evaluation. Before its first build, `lake build audit`, the gate also requires
Mathlib's compiled root object at
`.lake/packages/mathlib/.lake/build/lib/lean/Mathlib.olean` (or the older
`lib/Mathlib.olean` location). If that file is missing, the gate exits with
instructions to run `lake exe cache get`; it never falls back to building
Mathlib from source. The file's presence does not prove the whole cache is
current or complete; Lake's own trace checks detect stale or partial build
state. After a pin change, run `lake exe cache get` before running the gate. The
gate does not run mathematical evidence programs outside this native Lean
project.

The repository gate, `uv run --no-sync erdos gate --path . --lean`, runs this
same script. With `--lean-if-changed` it runs the script only when the `lean/`
tree a commit made now would record differs from the validated-tree receipt
`lean/.lake/validated.json`, or while a file under `lean/` outside the build
folder is one Git does not track, ignored ones included. Before it reads the
receipt, it compares the names `lean/` tracks at its top with the nine the gate
admits and applies T1 to every path `lean/` tracks; while any is refused, a
receipt committed under `.lake` among them, the leg fails with the gate's
message for that path and does not skip. The repository gate writes that receipt
in the ignored Lake cache after this script passes on inputs that did not change
during the run. A receipt says the tracked text passed, so it is written only
for the tracked text; a gate on an edited tree, or beside untracked files,
passes with the second form of the last line and leaves no receipt, and the next
conditional run then runs the whole Lean leg. The receipt names the `lean/` tree
by its git identity, not by a byte pin. The receipt is a gate convenience and
never an acceptance record. A tier-2 warrant is bound to the Lean tree that its
dated clean gate, run by a non-author, checked. It carries forward over later
changes to the Lean build inputs while the ordinary gate passes and the claim's
statement is unchanged in meaning (`docs/verification.md`). The warrant also
carries forward, whatever a record itself says, when a change touches only
Markdown, license texts or attribution records under `lean/`, or only comments
in a Lean file (`docs/verification.md`). See [docs/tools.md](../docs/tools.md)
for the receipt contract.

At every native tier-2 promotion, a non-author also runs the clean-checkout
form:

```bash
scripts/gate.sh --clean [rev]
```

This reads the names at the top of `lean/`, and every path under it, from Git's
own listing of the requested committed revision (`HEAD` by default), before the
archive is written or unpacked, since a disk that folds names could merge two of
them in the unpacked folder, and refuses the revision when it tracks anything
under `.lake` in any ASCII case, a `lakefile.lean`, any name outside the nine,
or a path T1 refuses. It then archives the revision into a temporary directory
and, before anything is fetched, applies to the copy the `lakefile.lean` rule,
the link rule, T2, which checks that the copy is the committed text, and the
three admissions; the fetch is itself a call of Lake, which reads the toolchain
file and the manifest. Only then does it fetch the revision's Mathlib binary
cache and check the cache sentinel. It then hands the archived tree to its own
launcher, which checks the tree's build, audit, stamp and kernel replay, and to
its own self-test harness, which reruns the full refusal suite there. The
calling launcher checks nothing else, so an old revision otherwise runs under
its own launcher. A revision whose lakefile, toolchain file or manifest the
calling launcher does not admit is refused; run the clean gate from a checkout
of that revision instead. Uncommitted changes are not included. Unknown flags or
extra arguments fail before any build. A clean gate checks the committed text
independently of any working tree: T2 shows the unpacked copy to be, byte for
byte, the revision's blobs, and the last line,
`Lean clean gate passed on tree <id>.`, names the revision's own `lean` tree. It
does not replace statement-fidelity review or award mathematical standing by
itself.

## Tracked Text

What the gate compiles is, byte for byte, what is tracked. Three rules see to it
before anything is built or fetched.

T1, the names. Every tracked path under `lean/` is made only of the bytes
`A-Z a-z 0-9 . _ / -`, and no two tracked paths under `lean/` are equal ignoring
ASCII case, which maps `A-Z` to `a-z` and nothing else; the bytes are compared
as bytes. A disk that folds case, or folds other characters, writes two such
paths as one file, and the text compiled is then not the text a reader sees at
one of them. In a checkout the gate reads the paths from `git ls-files -z`; in
the clean mode, from the revision's own listing before the archive is written or
unpacked; and the repository gate's Lean leg reads them before it reads a
receipt, and fails rather than skips
(`Error: lean/<path> has a byte outside A-Z a-z 0-9 . _ / - in its name.` and
`Error: lean/<a> and lean/<b> differ only in case.`).

T2, the clean copy. Git's archive applies attributes, so an unpacked copy can
differ from the blobs it was made from. In the clean mode, after the archive is
unpacked and before the cache is fetched, every entry of the revision's listing
must be a regular file whose unpacked bytes, hashed without git's filters, are
its blob, and the copy must hold no other file; a missing file is not the
committed text
(`Error: lean/<path> in the clean copy is not the committed text.`,
`Error: lean/<path> is tracked as something other than a regular file.` and
`Error: the clean copy of lean/ holds <n> files where the revision tracks <m>.`).

T3, the checkout. In a checkout, before any build, the gate judges every file in
the index by its content, never by git's record of its size and time. First,
after the refusal of unmerged entries and T1 and before any hash, every entry of
`git ls-files -s -z` run in `lean/` must have mode 100644 or 100755
(`Error: lean/<path> is tracked as something other than a regular file.`). With
`core.symlinks false` set on a machine, git writes a tracked link to disk as a
plain file, so the rule on links sees none; and a gitlink leaves no file to
judge. Then, with B the entry's blob id, R the file hashed without git's filters
and F the file hashed under its path's filters, each file falls in one of five
cases:

1. R = B: the tracked text.
2. R ≠ B and F = B: refused, since git reports the file unmodified while the
   build would compile other text, as after an `ident` expansion or a conversion
   of line ends
   (`Error: lean/<path> is not the text git tracks, though git reports it unmodified.`).
3. R ≠ B, F ≠ B and F ≠ R: refused, since the bytes are neither the blob nor
   what git would store for them, so an attribute or a setting converts them
   (`Error: lean/<path> is neither the text git tracks nor what git would store for it; an attribute or a setting converts it.`).
   An edit not yet staged on a path with a converting attribute is refused here,
   knowingly.
4. R ≠ B and F = R: an edit not yet staged, since the bytes are what git would
   store; counted.
5. No file at the path: counted as an edit.

A file marked assume-unchanged or skip-worktree is judged by its content like
any other, so an edited one is counted as an edit. An entry other than a regular
file is refused in a checkout by its mode, as above, and in the clean mode by
T2.

The gate's last line has three forms. In a checkout with nothing counted it is
`Lean gate passed on tree <id>.`; in a checkout with an edit or an untracked
file it is
`Lean gate passed, not on the tracked text: <n> tracked files edited, <m> untracked.`,
where `<m>` counts every file under `lean/` outside the build folder that git
does not track, ignored ones included, since Lake compiles a source whether or
not git ignores it; outside a checkout, where nothing is tracked, it is
`Lean gate passed.`, as it is inside the clean mode's copy before that mode's
own line. The id is that of `lean/` in the index the gate was given, taken with
the two counts before any build by
`git write-tree --prefix="$(git rev-parse --show-prefix)"` in `lean/`. An index
can be a copy or hold staged work that no commit has, so the id says which tree
was gated: a gate is the gate of record for a head `H` when its id equals
`git rev-parse H:lean`.

The tree must hold every file the index lists. An empty file added with intent
to add (`git add -N`) is in the index, and is its own blob, so nothing counts it
as edited, but `git write-tree` leaves it out of the tree; the gate counts the
paths of the listing T1 read and the files of the tree it names, and refuses
when they differ
(`Error: the tree of lean/ holds <held> files where the index lists <listed>; the gate names the tree it judges and cannot.`).
In a checkout the launcher names a tree or gives two counts, so where the
repository gate's Lean leg took a fingerprint, the bare line fails it
(`the launcher named no tree and gave no counts in a checkout: it judged no tracked file`).

Some things rest on the machine and are outside these rules:

- A filter driver that needs a setting in git's own configuration rests on the
  machine, not on the tracked text.
- A built file planted between the source pass's judgment of the modules and a
  worker's load of them runs its initializer before the worker checks what it
  loaded.
- The launcher names its tree before the build and does not look at the index or
  the files again after it.
- The conditional leg (`--lean-if-changed`) skips on a receipt without running
  the launcher. It does not skip beside a file under `lean/` that Git does not
  track, ignored ones included, which the launcher would count. It does not see
  tracked bytes that changed on disk under an attribute set at the repository's
  root, a state the launcher refuses when it runs.
- Outside a checkout there is no tracked text to compare with, and the
  launcher's bare last line says so.
- An override that elan holds for the folder (`elan override set`) also selects
  the toolchain, and the launcher cannot see one; the source pass refuses
  another version of Lean, not another origin's binary of the same version.

## Deriving the List of Refused Forms

The list in `Audit/Sources.lean` holds every syntax through which a proof or a
term runs code written in the file. It was read from the sources of the pinned
toolchain and of every package in the manifest, and a move of any pin repeats
the reading:

1. Find the evaluators. Search every source for the functions that run code at
   compile time: `evalExpr`, `evalExpr'`, `evalTerm`, `evalConst`,
   `evalConstCheck`, `evalDecl`, `evalSyntaxConstant` and each wrapper a package
   defines around them, found by searching for their callers.
2. Sort each call. One that evaluates a constant the package itself fixes is no
   finding. One that evaluates an expression or a block built from the file's
   syntax, or a declaration the file names, is.
3. Trace each finding to the syntax that reaches it, and take that syntax's
   kind. For a configuration elaborator, say whether it runs the term or reads
   its shape; the ones that run it are findings.
4. Search for each finding's keyword in the macros and elaborators of every
   package, to find the outer syntax that expands to it with the file's text.
5. Read the parser for what it evaluates while it parses and for the options it
   reads.
6. Parse a probe for each form and take the kind's name from the parse, not from
   the declaration: several are generated.

Then set `derivedForToolchain` and `derivedForPackages` to the new pins, add a
declaration for each new form to `scripts/selftest/source_form.lean`, and run
the self-test.

Nothing forces this reading when a pin and its record move together in one
change: the pass checks only that the two agree. A reviewer of such a change
asks for the reading.
