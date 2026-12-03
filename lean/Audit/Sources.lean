/-
Audit/Sources.lean -- the audit's source pass (`lake exe audit --sources`).

Run from `lean/` before the corpus is built. Code that a source runs
while it is compiled could change that source, the audit or a built
file before any later check looks, so what a source may hold is checked
first, on the text, and nothing here compiles or imports a corpus
module. The pass reads every file under `Erdos/` with Lean's own
parser and refuses:

- a command that is not on the list of allowed commands (`example`
  among them: it leaves no declaration for the audit or the kernel
  replay to check);
- an option or an attribute that is not on its list, at any depth;
- the `unsafe` modifier, and each form on the list of refused forms,
  through which a proof or a term runs code written in the file;
- a file the parser cannot read to its end.

The first three lists say what is allowed, so a new kind of command is
refused until it is added. The last says what is refused, so it is
complete only for the versions it was read from: it is bound to the
toolchain and to every dependency commit, and the pass refuses to run
on any other pin.

How a file is read. A parse depends on the syntax its environment
declares, and an author controls every file's imports, so each file is
parsed in the environment its own compile has: exactly the modules
outside the corpus that it reaches, through corpus imports too. Corpus
modules are left out. They add no syntax, since every one of them
passes this pass, which allows no command that declares any; and a
namespace that only the corpus declares carries no scoped syntax, so
not knowing it changes no parse. Files that reach the same modules
share one environment, and each environment is loaded in a process of
its own, as the compiler loads it: a second import of the same built
files in one process leaves the fast path and keeps what the first
registered. A load for use runs initializers, so before any worker
loads, the modules outside the corpus and all they import are judged
as plain data by the audit's import rule; each worker then holds what
it loaded against that judgment.

Within a file the pass follows the compiler's own loop: the header,
then one command at a time, each parsed with the namespace, the open
declarations and the options in force. Between commands it applies
only what changes how later text parses: `namespace`, `section`, `end`
and `set_option` by Lean's own elaborators, alone or after `… in`, and
`open` by the function the parser itself uses for `open … in`, which
takes a namespace it does not know as opening nothing. Nothing else is
elaborated.
-/
import Lean

namespace Audit.Sources

open Lean Elab

/-! ## What a corpus source may hold -/

/-- The commands a corpus source may hold, by syntax kind. A
declaration counts by its kind of declaration, and each part of
`… in …` counts. -/
def allowedCommands : List Name :=
  [``Parser.Command.theorem, `lemma, ``Parser.Command.definition, ``Parser.Command.abbrev,
   ``Parser.Command.instance, ``Parser.Command.structure, ``Parser.Command.inductive,
   ``Parser.Command.namespace, ``Parser.Command.section, ``Parser.Command.end,
   ``Parser.Command.open, ``Parser.Command.variable, ``Parser.Command.universe,
   ``Parser.Command.omit, ``Parser.Command.include, ``Parser.Command.set_option,
   ``Parser.Command.attribute, ``Parser.Command.guardCmd, ``Parser.Command.printAxioms,
   ``Parser.Command.moduleDoc]

/-- The options a corpus source may set, at command, term or tactic
level. -/
def allowedOptions : List Name :=
  [`maxHeartbeats, `maxRecDepth, `exponentiation.threshold, `synthInstance.maxSize,
   `linter.unusedVariables, `linter.unusedSimpArgs, `linter.unusedSectionVars,
   `linter.unnecessarySeqFocus]

/-- The attributes a corpus source may give, by syntax kind. -/
def allowedAttributes : List Name :=
  [`Lean.Parser.Attr.simp, `Lean.Parser.Attr.ext, `Lean.Parser.Attr.instance]

/-- The attributes written as a bare name that a corpus source may
give. -/
def allowedSimpleAttributes : List Name := [`irreducible]

/-- The commands whose elaboration changes how later text parses, and
which the pass therefore applies between commands. -/
def scopeCommands : List Name :=
  [``Parser.Command.namespace, ``Parser.Command.section, ``Parser.Command.end,
   ``Parser.Command.set_option, ``Parser.Command.open]

/-! ## What a corpus source may not hold

The forms through which a proof or a term runs code written in the
file, by syntax kind, each with what it runs. The list is read from
the sources of the toolchain and of every dependency at the pins
below; `lean/README.md` says how. -/

/-- The toolchain the list of refused forms was read from. -/
def derivedForToolchain : String := "leanprover/lean4:v4.34.1"

/-- The dependency commits the list of refused forms was read from, by
package. -/
def derivedForPackages : List (String × String) :=
  [("mathlib", "d13f23b723b8a846827a245b89c10fc7d3f11612"),
   ("plausible", "118aa17ee84656b8bd727fef7c458ee8c833385c"),
   ("LeanSearchClient", "ddf04cf3949fa556442341e87d47f9f6e6074707"),
   ("importGraph", "e928b72544873815af278d38681b31c0293588e3"),
   ("proofwidgets", "106ff4fafc74ef4ac99d81dbf3ab399118f497a5"),
   ("aesop", "355695d523e41d0554926416cba2a2b3544fbbc9"),
   ("Qq", "6a489d9af5d0c47e5b259e2e8bcdfc1811b5a259"),
   ("batteries", "f2effa3d803fda822b1f97b806c47cf2adfbcbc2"),
   ("Cli", "e92c9f15fdfacc8536f31cfb3b7ad26c3c8cd204")]

/-- The refused forms: the syntax kind, and what it runs. Three forms
that compile and run a term stay allowed, since the proof standard
admits compiled evaluation: `#guard`, `native_decide` and
`decide +native`. They compile the term as safe code, which reaches no
effect without one of the refusals below (`unsafe`, or an attribute
off the list such as `implemented_by`, `extern` or `init`). -/
def refusedForms : List (Name × String) :=
  let block := "it runs a block of code written in the file"
  let term := "it compiles and runs a term written in the file"
  let config := "a tactic setting given as a term can be run as code; write `+name` or `-name`"
  let named := "it can run a declaration of the file as a tactic"
  let effects := "it lets a definition reach code with effects"
  [-- a block of code, in a term, a tactic or a conversion
   (`Lean.byElab, block), (`Lean.Parser.Tactic.runTac, block),
   (`Mathlib.Tactic.Conv.convRun_conv_, block), (`Qq.termBy_elabq_, block),
   (`Qq.«tacticRun_tacq_=>_», block), (`Lake.DSL.runIO, block),
   -- a term that is compiled and run
   (`Lean.includeStr, term), (`Mathlib.Meta.eval_expr, term), (`Lean.Parser.Tactic.trace, term),
   (`Mathlib.Tactic.successIfFailWithMsg, term), (`Mathlib.Tactic.Sat.termFrom_lrat___, term),
   (`Real.«tacticPi_lower_bound[_,,]», term), (`Real.«tacticPi_upper_bound[_,,]», term),
   (`Inclusion.inclusion, term), (`Inclusion.«inclusion?», term),
   (`Inclusion.dyadicInterval, term), (`Inclusion.«dyadicInterval?», term),
   (`plausibleSyntax, term), (`ProofWidgets.withPanelWidgetsTacticStx, term),
   (`Lake.DSL.evalVer, term), (`Lake.DSL.verLit, term),
   -- a tactic's settings given as a term
   (`Lean.Parser.Tactic.valConfigItem, config), (`Lean.Parser.Tactic.config, config),
   (`Aesop.Frontend.Parser.«tactic_clause(Config:=_)», config),
   (`Aesop.Frontend.Parser.«tactic_clause(Simp_config:=_)», config),
   -- a declaration run by name
   (`Aesop.Frontend.Parser.«tactic_clause(Add_)», named), (`Mathlib.Tactic.inferOptParam, named),
   -- code that runs while the file is parsed (a quotation is refused below)
   (`Lean.Parser.Command.versoCommentBody, "a comment of this kind runs the code blocks in it"),
   -- the way from safe code to code with effects
   (`Lean.Parser.Command.unsafe, effects), (`Lean.Parser.Term.unsafe, effects)]

/-- The refused names: an identifier that ends in one is refused
wherever it stands. `autoParam`, written out with a syntax the file
defines, has Lean run that syntax as a tactic, and no syntax kind shows
it; the binder form `(h : p := by tac)` does not write the name. -/
def refusedIdentifiers : List String := ["autoParam"]

/-- Whether a node is a syntax quotation, of any kind: it opens with a
token that begins `` `( ``. Every quotation is refused, and not only the
one that names a parser, `` `(p| …) ``. That one has the compiler run
the parser `p` on the text that follows, as the file is parsed, and `p`
may be a definition of the corpus, which the pass does not have: there
the pass reads the same text as an ordinary quotation of a term, while
the compiler's `p` may stop anywhere, even inside what the pass took
for a comment, and go on to commands the pass never saw. So the pass
cannot tell the two apart by kind. The corpus holds no metaprogramming
and needs no quotation. -/
def isQuotation (stx : Syntax) : Bool :=
  match stx with
  | .node _ _ args =>
    match args.getD 0 Syntax.missing with
    | .atom _ opening => opening.startsWith "`("
    | _ => false
  | _ => false

/-- Why the pins in force are not the ones the list of refused forms
was read from; empty when they are. `pins` is the manifest's commit
for each package. -/
def pinFailures (pins : Std.HashMap String String) : IO (Array String) := do
  let mut failures := #[]
  let toolchain := (← IO.FS.readFile "lean-toolchain").trimAscii.toString
  unless toolchain == derivedForToolchain do
    failures := failures.push
      s!"lean-toolchain pins {toolchain}; the list of refused forms was read from \
        {derivedForToolchain}"
  unless derivedForToolchain.endsWith s!":v{Lean.versionString}" do
    failures := failures.push
      s!"the audit runs Lean {Lean.versionString}; the list of refused forms was read from \
        {derivedForToolchain}"
  for (package, commit) in derivedForPackages do
    unless pins[package]? == some commit do
      failures := failures.push
        s!"package {package}: the manifest pins {(pins[package]?).getD "nothing"}; the list of \
          refused forms was read from {commit}"
  for (package, _) in pins.toList do
    unless derivedForPackages.any (·.1 == package) do
      failures := failures.push
        s!"package {package}: in the manifest, but the list of refused forms was not read \
          from it"
  return failures

/-! ## Reading one command -/

/-- The kinds a command is made of: each part of `a in b`, and for a
declaration its kind of declaration. -/
partial def commandKinds (cmd : Syntax) : List Name :=
  if cmd.getKind == ``Parser.Command.in then
    commandKinds cmd[0] ++ commandKinds cmd[2]
  else if cmd.getKind == ``Parser.Command.declaration then
    [cmd[1].getKind]
  else
    [cmd.getKind]

/-- Where a refusal by list sends an author for what to write instead. -/
def remedy : String :=
  "; `docs/lean_authoring.md` \"What a source may hold\" says what to write instead"

/-- The command an `a in b in c` chain ends with. -/
partial def lastCommand (cmd : Syntax) : Syntax :=
  if cmd.getKind == ``Parser.Command.in then lastCommand cmd[2] else cmd

/-- The nodes of a syntax tree that are refused whatever command holds
them, each with the reason: an option or an attribute off its list, an
erased attribute, a refused form, a refused name, a syntax quotation.
Every alternative of an ambiguous parse is walked. -/
partial def nodeRefusals (stx : Syntax) (found : Array (Syntax × String)) :
    Array (Syntax × String) := Id.run do
  if let .ident _ _ name _ := stx then
    if let .str _ last := name.eraseMacroScopes then
      if refusedIdentifiers.contains last then
        return found.push (stx, s!"the name `{last}` is refused: Lean runs the syntax given with it")
    return found
  let .node _ kind args := stx | return found
  let mut found := found
  if isQuotation stx then
    found := found.push
      (stx, "a syntax quotation is refused: one that names a parser has the compiler run it"
        ++ remedy)
  if kind matches .str _ "set_option" then
    let option := args[1]!.getId.eraseMacroScopes
    unless allowedOptions.contains option do
      found := found.push
        (stx, s!"option `{option}` is not on the list of allowed options{remedy}")
  if kind == ``Parser.Term.attrInstance then
    let attr := args[1]!
    let named := attr.getKind == ``Parser.Attr.simple
    let name := if named then attr[0].getId.eraseMacroScopes else attr.getKind
    unless (if named then allowedSimpleAttributes else allowedAttributes).contains name do
      found := found.push
        (stx, s!"attribute `{name}` is not on the list of allowed attributes{remedy}")
  if kind == ``Parser.Command.eraseAttr then
    found := found.push
      (stx, s!"an attribute is erased; only the listed attributes may be given{remedy}")
  if let some what := refusedForms.lookup kind then
    found := found.push (stx, s!"`{kind}` is a refused form: {what}")
  for arg in args do
    found := nodeRefusals arg found
  return found

/-- Every reason one command is refused, each with the node it is
about. -/
def commandRefusals (cmd : Syntax) : Array (Syntax × String) := Id.run do
  let mut found := #[]
  for kind in commandKinds cmd do
    unless allowedCommands.contains kind do
      let why := if kind == ``Parser.Command.example then
          ": it leaves no declaration to check; state it as a named theorem"
        else remedy
      found := found.push (cmd, s!"command `{kind}` is not on the list of allowed commands{why}")
  if cmd.getKind == ``Parser.Command.in && scopeCommands.contains (lastCommand cmd).getKind
      && (commandKinds cmd).contains ``Parser.Command.open then
    found := found.push
      (cmd, s!"`open` in an `… in` that ends in `{(lastCommand cmd).getKind}`, which changes \
        how later text parses")
  return nodeRefusals cmd found

/-! ## Namespaces the corpus declares

Inside `namespace A`, `open B` means `A.B` when that namespace exists
and the outer `B` only when it does not. The pass does not know the
namespaces that corpus declarations make, so where it takes `open B`
as a library's `B`, the compiler may take it as the corpus's `A.B`
and leave the library's scoped syntax off. Each source therefore
reports the names it declares and, for each such `open`, the nearer
namespaces it passed over; the pass refuses the `open` when the corpus
may declare one of them. `open _root_.B` is never in doubt. -/

/-- A name written in a declaration or after `namespace`, in full:
under `current`, the namespace in force, unless it starts at the root. -/
def fullName (current written : Name) : Name :=
  if written.getRoot == `_root_ then written.replacePrefix `_root_ .anonymous
  else current ++ written

/-- The names a command declares, in full. -/
partial def declaredNames (current : Name) (stx : Syntax) (found : Array Name) :
    Array Name := Id.run do
  let .node _ kind args := stx | return found
  let mut found := found
  if kind == ``Parser.Command.declId then
    found := found.push (fullName current args[0]!.getId.eraseMacroScopes)
  for arg in args do
    found := declaredNames current arg found
  return found

/-- The namespaces named by the `open`s of a syntax tree whose effect
on parsing depends on which namespace is meant: the plain, the `scoped`
and the `hiding` forms. -/
partial def openedNames (stx : Syntax) (found : Array Syntax) : Array Syntax := Id.run do
  let .node _ kind args := stx | return found
  let mut found := found
  if kind == ``Parser.Command.openSimple then
    found := found ++ args[0]!.getArgs
  if kind == ``Parser.Command.openScoped then
    found := found ++ args[1]!.getArgs
  if kind == ``Parser.Command.openHiding then
    found := found.push args[0]!
  for arg in args do
    found := openedNames arg found
  return found

/-- The namespaces `current ++ id`, for `current` and each namespace
around it, that the environment does not know and that are nearer than
the first one it knows: the ones `ResolveName.resolveNamespace` passes
over. Empty when it knows none, since then nothing is opened. -/
partial def passedOver (env : Environment) (current id : Name) : Array Name :=
  if id.getRoot == `_root_ then #[] else go current #[]
where
  go (around : Name) (passed : Array Name) : Array Name :=
    if env.isNamespace (around ++ id) then passed
    else match around with
      | .anonymous => #[]
      | around => go around.getPrefix (passed.push (around ++ id))

/-- Whether the corpus may make `candidate` a namespace. `prefixes`
holds every prefix of a name the corpus declares or of a namespace it
enters: each is a namespace. `declared` holds the names it declares:
Lean may leave further names under one, such as a constructor's, so a
candidate under a declared name counts. An instance without a name
gets one that starts with `inst`, which no source shows. -/
def mayDeclare (declared prefixes : NameSet) (id candidate : Name) : Bool :=
  prefixes.contains candidate || under candidate
    || (id.components.head?.map (·.toString.startsWith "inst")).getD false
where
  under : Name → Bool
    | .anonymous => false
    | name@(.str around _) | name@(.num around _) => declared.contains name || under around

/-- Whether a name can be written as one field of a line and read back:
a name between `«` and `»` may hold a tab or a line break, which would
break the line it is reported on. -/
def passable (name : Name) : Bool :=
  let text := toString name
  !text.any (fun c => c == '\t' || c == '\n' || c == '\r') && text.toName == name

/-! ## Reading one file -/

/-- What the pass reads from one source. -/
structure Reading where
  /-- The number of commands. -/
  commands : Nat := 0
  /-- Each refusal: its line and its reason. -/
  refusals : Array (Nat × String) := #[]
  /-- The names the source declares. -/
  names : Array Name := #[]
  /-- The namespaces the source enters. -/
  entered : Array Name := #[]
  /-- Each `open` the pass took as a known namespace after passing over
  nearer ones: its line, the name written, and the ones passed over. -/
  opens : Array (Nat × Name × Array Name) := #[]

/-- A standalone `open`, applied as `Lean.Elab.OpenDecl.elabOpenDecl`
applies it, with one difference: a namespace the environment does not
know opens nothing, where the elaborator would stop. Namespaces are
resolved by `ResolveName.resolveNamespace`, the function the parser
itself uses for `open … in`. The forms that name single declarations
(`open A (x)`, `open A renaming x → y`) activate no scoped syntax and
add nothing that a later namespace is resolved through, so they change
no parse. -/
def applyOpen (decl : Syntax) : Command.CommandElabM Unit := do
  let kind := decl.getKind
  let hides := kind == ``Parser.Command.openHiding
  let names :=
    if kind == ``Parser.Command.openSimple then decl[0].getArgs
    else if kind == ``Parser.Command.openScoped then decl[1].getArgs
    else if hides then #[decl[0]]
    else #[]
  let hidden := if hides then decl[2].getArgs.toList.map (·.getId) else []
  for name in names do
    let scope ← Command.getScope
    let resolved :=
      ResolveName.resolveNamespace (← getEnv) scope.currNamespace scope.openDecls name.getId
    if hides && resolved.length > 1 then
      throwError "ambiguous namespace `{name.getId}`"
    for ns in resolved do
      unless kind == ``Parser.Command.openScoped do
        Command.modifyScope fun scope =>
          { scope with openDecls := OpenDecl.simple ns hidden :: scope.openDecls }
      activateScoped ns

/-- Read one source in `env`, the environment of the modules outside
the corpus that it reaches. -/
def readSource (env : Environment) (path : System.FilePath) (module : Name) : IO Reading := do
  let inputCtx := Parser.mkInputContext (← IO.FS.readFile path) path.toString
  let line (stx : Syntax) : Nat :=
    (stx.getPos?.map fun pos => (inputCtx.fileMap.toPosition pos).line).getD 0
  let (_, parserState, messages) ← Parser.parseHeader inputCtx
  let commandCtx : Command.Context :=
    { fileName := path.toString, fileMap := inputCtx.fileMap, snap? := none, cancelTk? := none }
  let mut commandState := Command.mkState (env.setMainModule module) messages {}
  let mut parserState := parserState
  let mut commands := 0
  let mut refusals := #[]
  let mut names := #[]
  let mut entered := #[]
  let mut opens := #[]
  repeat
    let scope := commandState.scopes.head!
    let pmctx : Parser.ParserModuleContext :=
      { env := commandState.env, options := scope.opts,
        currNamespace := scope.currNamespace, openDecls := scope.openDecls }
    let (cmd, parserState', messages) :=
      Parser.parseCommand inputCtx pmctx parserState commandState.messages
    parserState := parserState'
    commandState := { commandState with messages }
    if cmd.isOfKind ``Parser.Command.eoi then
      break
    commands := commands + 1
    refusals := refusals ++ (commandRefusals cmd).map fun (stx, why) => (line stx, why)
    names := declaredNames scope.currNamespace cmd names
    if cmd.getKind == ``Parser.Command.namespace then
      entered := entered.push (scope.currNamespace ++ cmd[1].getId.eraseMacroScopes)
    for opened in openedNames cmd #[] do
      let passed := passedOver commandState.env scope.currNamespace opened.getId
      unless passed.isEmpty do
        opens := opens.push (line opened, opened.getId, passed)
    if Parser.isTerminalCommand cmd then
      break
    -- apply what changes how later text parses, and nothing else: an
    -- `… in` that ends in such a command is Lean's to expand, and holds
    -- no `open`, which is refused there
    if scopeCommands.contains (lastCommand cmd).getKind
        && !(cmd.getKind == ``Parser.Command.in
          && (commandKinds cmd).contains ``Parser.Command.open) then
      let apply : Command.CommandElabM Unit :=
        if cmd.getKind == ``Parser.Command.open then applyOpen cmd[1]
        else Command.elabCommand cmd
      match (← liftM <| EIO.toIO' <| (apply commandCtx).run commandState) with
      | .ok (_, state) => commandState := state
      | .error exception =>
        refusals := refusals.push (line cmd, s!"cannot be applied: {← exception.toMessageData.toString}")
  for message in commandState.messages.toList do
    if message.severity == .error then
      refusals := refusals.push
        (message.pos.line, s!"Lean reports: {((← message.data.toString).take 200).toString}")
  -- the names go to the parent on lines of fields set apart by tabs
  let passed := opens.flatMap fun (_, id, passed) => #[id] ++ passed
  unless (names ++ entered ++ passed).all passable do
    refusals := refusals.push
      (0, "a name it declares or opens holds a tab or a line break, or does not read back \
        as it is written")
  return { commands, refusals, names, entered, opens }

/-! ## The worker: one environment, its files -/

/-- The mark between a worker's modules and its files on its command
line. -/
def workerSeparator : String := "--"

/-- Read `files` in the environment of `roots`. Prints one `FAIL` line
for each refusal; for each file one `NAMES` line with the names it
declares, one `ENTERED` line with the namespaces it enters, and one
`OPEN` line for each `open` that passed over nearer namespaces, with
its place, the name and those namespaces, all set apart by tabs; and
last the number of files and commands read: the parent takes a worker
that does not print that line as failed.

The first argument names the file of modules that the parent judged
before any worker loaded one. This load runs initializers, so after it
the worker checks the two readings against each other: a module it
loaded that the parent did not judge is refused, and `importFailures`,
the audit's import rule, runs again on what was loaded. -/
unsafe def worker (arguments : List String)
    (importFailures : Array Name → IO (Array String)) : IO UInt32 := do
  let judgedPath :: arguments := arguments
    | do IO.eprintln "audit: the source pass's worker needs the file of judged modules"
         return 2
  let roots := (arguments.takeWhile (· != workerSeparator)).toArray.map String.toName
  let files : Array System.FilePath :=
    (arguments.dropWhile (· != workerSeparator)).toArray.extract 1 arguments.length
      |>.map System.FilePath.mk
  let judged : Std.HashSet String :=
    ((← IO.FS.readFile judgedPath).splitOn "\n").foldl (·.insert ·) {}
  Lean.initSearchPath (← Lean.findSysroot)
  Lean.enableInitializersExecution
  let env ← importModules (roots.map ({ module := · })) {} (loadExts := true)
  for modName in env.header.moduleNames do
    unless judged.contains modName.toString do
      IO.println s!"FAIL module {modName}: loaded, but not judged before the load"
  for failure in (← importFailures env.header.moduleNames) do
    IO.println s!"FAIL {failure}"
  let mut commands := 0
  for file in files do
    let module := (file.withExtension "").components.foldl Name.mkStr Name.anonymous
    let reading ← readSource env file module
    commands := commands + reading.commands
    for (line, why) in reading.refusals do
      IO.println s!"FAIL {file}:{line}: {why}"
    IO.println ("\t".intercalate ("NAMES" :: reading.names.toList.map toString))
    IO.println ("\t".intercalate ("ENTERED" :: reading.entered.toList.map toString))
    for (line, id, passed) in reading.opens do
      IO.println ("\t".intercalate
        ("OPEN" :: s!"{file}:{line}" :: toString id :: passed.toList.map toString))
  IO.println s!"read {files.size} {commands}"
  return 0

/-! ## The pass -/

/-- One corpus source: its module, its file, and the modules its
header imports. -/
structure Source where
  module : Name
  path : System.FilePath
  imports : Array Name

/-- The modules outside the corpus that each source reaches, through
corpus imports too, and the corpus modules that import one another in
a circle. -/
partial def reachedRoots (sources : Std.HashMap Name Source) :
    Std.HashMap Name (Array Name) × Array Name := Id.run do
  let mut roots : Std.HashMap Name NameSet := {}
  let mut circular := #[]
  for (module, _) in sources.toList do
    (roots, circular) := visit module {} roots circular
  return (roots.map fun _ reached => reached.toArray.qsort Name.lt, circular)
where
  visit (module : Name) (above : NameSet) (roots : Std.HashMap Name NameSet)
      (circular : Array Name) : Std.HashMap Name NameSet × Array Name := Id.run do
    if roots.contains module then
      return (roots, circular)
    if above.contains module then
      return (roots, circular.push module)
    let mut roots := roots
    let mut circular := circular
    let mut reached : NameSet := {}
    for imported in (sources[module]?.map (·.imports)).getD #[] do
      if sources.contains imported then
        (roots, circular) := visit imported (above.insert module) roots circular
        reached := (roots.getD imported {}).foldl (·.insert ·) reached
      else
        reached := reached.insert imported
    return (roots.insert module reached, circular)

/-- The result of one worker: the lines it printed, and the files and
commands it read, or why it did not finish. -/
def runWorker (judgedPath : System.FilePath) (roots : Array Name)
    (files : Array System.FilePath) : IO (Array String × Except String (Nat × Nat)) := do
  let arguments := #["--sources-worker", judgedPath.toString] ++ roots.map toString
    ++ #[workerSeparator] ++ files.map toString
  let out ← IO.Process.output { cmd := (← IO.appPath).toString, args := arguments }
  let lines := (out.stdout.splitOn "\n").toArray
  let last := lines.filter (·.startsWith "read ") |>.back?.getD ""
  match out.exitCode, (last.splitOn " ").map String.toNat? with
  | 0, [_, some read, some commands] => return (lines, .ok (read, commands))
  | code, _ =>
    return (lines, .error
      s!"exit {code}: {((out.stderr.trimAscii.toString.splitOn "\n").getLast?.getD "").take 300}")

/-- Run the source pass over `files`, the corpus sources with their
module names. `judge` is the first step of the audit's check 0: it
loads some modules and all they import as plain data, with no
initializer run, and returns why any of them may not be imported and
the names of all it reached. `pins` is the manifest's commit for each
package. Prints one `FAIL` line for each refusal, then the verdict. -/
def run (files : Array (Name × System.FilePath)) (pins : Std.HashMap String String)
    (judge : Array Name → IO (Array String × Array String)) : IO UInt32 := do
  let mut failures ← pinFailures pins
  -- each source's header: no corpus module is imported to read it
  let mut sources : Std.HashMap Name Source := {}
  for (module, path) in files do
    let inputCtx := Parser.mkInputContext (← IO.FS.readFile path) path.toString
    let (header, _, messages) ← Parser.parseHeader inputCtx
    if messages.hasErrors then
      failures := failures.push s!"{path}: the header is not read by the parser"
    if path.toString.any (fun c : Char => decide (c.toNat < 32)) then
      failures := failures.push
        s!"module {module}: its path holds a tab, a line break or another control character"
    if HeaderSyntax.isModule header then
      failures := failures.push s!"{path}: a `module` header is not on the list of allowed commands"
    sources := sources.insert module
      { module, path, imports := (HeaderSyntax.imports header).map (·.module) }
  let (roots, circular) := reachedRoots sources
  for module in circular do
    failures := failures.push s!"module {module}: imports itself through other corpus modules"
  -- the modules outside the corpus and all they import, judged as plain
  -- data before any worker loads one and runs its initializers
  let outside : NameSet := roots.fold (fun all _ reached => reached.foldl (·.insert ·) all) {}
  let (early, judged) ← judge (outside.toArray.qsort Name.lt)
  failures := failures ++ early
  unless failures.isEmpty do
    for failure in failures do
      IO.println s!"FAIL {failure}"
    IO.println s!"read no source: SOURCES FAIL"
    return 1
  -- the judged names, for each worker to hold its own load against
  let (handle, judgedPath) ← IO.FS.createTempFile
  handle.putStr ("\n".intercalate judged.toList)
  handle.flush
  -- one environment for each set of modules reached
  let mut groups : Std.HashMap String (Array Name × Array System.FilePath) := {}
  for (module, path) in files.qsort (fun a b => a.2.toString < b.2.toString) do
    let reached := roots.getD module #[]
    let key := " ".intercalate (reached.toList.map toString)
    groups := groups.insert key (reached, (groups.getD key (reached, #[])).2.push path)
  let jobs := groups.toArray.map (·.2) |>.qsort fun a b => a.2[0]!.toString < b.2[0]!.toString
  -- one process for each environment, a few at a time
  let threads := max 1 (((← IO.getEnv "LEAN_NUM_THREADS").bind String.toNat?).getD 4)
  let next ← IO.mkRef 0
  let results ← IO.mkRef (#[] : Array (Array System.FilePath × Array String × Except String (Nat × Nat)))
  let runner : IO Unit := do
    repeat
      let index ← next.modifyGet fun index => (index, index + 1)
      let some (reached, paths) := jobs[index]? | break
      let (found, outcome) ← runWorker judgedPath reached paths
      results.modify (·.push (paths, found, outcome))
  let tasks ← (List.range threads).mapM fun _ => IO.asTask (prio := .dedicated) runner
  for task in tasks do
    IO.ofExcept (← IO.wait task)
  IO.FS.removeFile judgedPath
  -- what the workers found
  let mut read := 0
  let mut commands := 0
  let mut declared : NameSet := {}
  let mut entered : NameSet := {}
  let mut opens : Array (List String) := #[]
  for (paths, lines, outcome) in (← results.get) do
    for line in lines do
      if line.startsWith "FAIL " then
        failures := failures.push (line.drop 5).toString
      else if let "NAMES" :: names := line.splitOn "\t" then
        declared := names.foldl (·.insert ·.toName) declared
      else if let "ENTERED" :: names := line.splitOn "\t" then
        entered := names.foldl (·.insert ·.toName) entered
      else if let "OPEN" :: opened := line.splitOn "\t" then
        opens := opens.push opened
    match outcome with
    | .ok (count, total) =>
      read := read + count
      commands := commands + total
      unless count == paths.size do
        failures := failures.push
          s!"{paths[0]!}: the pass read {count} of the {paths.size} sources that share its imports"
    | .error why =>
      failures := failures.push
        s!"{paths[0]!}: the pass did not finish for the {paths.size} sources that share its \
          imports ({why})"
  -- an `open` that the corpus's own namespaces may turn elsewhere
  let prefixes : NameSet := (declared.toList ++ entered.toList).foldl (init := {}) fun all name => Id.run do
    let mut all := all
    let mut name := name
    while !name.isAnonymous do
      all := all.insert name
      name := name.getPrefix
    return all
  for opened in opens do
    let place :: id :: passed := opened | continue
    if let some nearer := passed.find? (mayDeclare declared prefixes id.toName ·.toName) then
      failures := failures.push
        s!"{place}: `open {id}` may mean `{nearer}`, which the corpus may declare, and not the \
          namespace the pass took it for; write `open _root_.` and the full name"
  -- the verdict; workers that share a module report the same refusal of it
  let mut printed : Std.HashSet String := {}
  for failure in failures.qsort (· < ·) do
    unless printed.contains failure do
      IO.println s!"FAIL {failure}"
      printed := printed.insert failure
  let failed := !failures.isEmpty || read != files.size
  IO.println s!"read {read} of {files.size} sources in {jobs.size} import environments, \
    {commands} commands: {if failed then "SOURCES FAIL" else "SOURCES PASS"}"
  return if failed then 1 else 0

end Audit.Sources
