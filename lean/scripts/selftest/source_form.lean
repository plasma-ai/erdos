-- EXPECT: `Lean.byElab` is a refused form: it runs a block of code written in the file
-- EXPECT: `Lean.Parser.Tactic.runTac` is a refused form
-- EXPECT: `Mathlib.Tactic.Conv.convRun_conv_` is a refused form
-- EXPECT: `Qq.termBy_elabq_` is a refused form
-- EXPECT: `Qq.«tacticRun_tacq_=>_»` is a refused form
-- EXPECT: `Lake.DSL.runIO` is a refused form
-- EXPECT: `Lean.includeStr` is a refused form: it compiles and runs a term written in the file
-- EXPECT: `Mathlib.Meta.eval_expr` is a refused form
-- EXPECT: `Lean.Parser.Tactic.trace` is a refused form
-- EXPECT: `Mathlib.Tactic.successIfFailWithMsg` is a refused form
-- EXPECT: `Mathlib.Tactic.Sat.termFrom_lrat___` is a refused form
-- EXPECT: `Real.«tacticPi_lower_bound[_,,]»` is a refused form
-- EXPECT: `Real.«tacticPi_upper_bound[_,,]»` is a refused form
-- EXPECT: `Inclusion.inclusion` is a refused form
-- EXPECT: `Inclusion.inclusion?` is a refused form
-- EXPECT: `Inclusion.dyadicInterval` is a refused form
-- EXPECT: `Inclusion.dyadicInterval?` is a refused form
-- EXPECT: `plausibleSyntax` is a refused form
-- EXPECT: `ProofWidgets.withPanelWidgetsTacticStx` is a refused form
-- EXPECT: `Lake.DSL.evalVer` is a refused form
-- EXPECT: `Lake.DSL.verLit` is a refused form
-- EXPECT: `Lean.Parser.Tactic.valConfigItem` is a refused form: a tactic setting given as a term can be run as code
-- EXPECT: `Lean.Parser.Tactic.config` is a refused form
-- EXPECT: `Aesop.Frontend.Parser.«tactic_clause(Config:=_)»` is a refused form
-- EXPECT: `Aesop.Frontend.Parser.«tactic_clause(Simp_config:=_)»` is a refused form
-- EXPECT: `Aesop.Frontend.Parser.«tactic_clause(Add_)»` is a refused form: it can run a declaration of the file as a tactic
-- EXPECT: `Mathlib.Tactic.inferOptParam` is a refused form
-- EXPECT: `Lean.Parser.Command.versoCommentBody` is a refused form: a comment of this kind runs the code blocks in it
-- EXPECT: `Lean.Parser.Command.unsafe` is a refused form: it lets a definition reach code with effects
-- EXPECT: `Lean.Parser.Term.unsafe` is a refused form
-- EXPECT: the name `autoParam` is refused: Lean runs the syntax given with it
-- EXPECT: read 1 of 1 sources in 1 import environments, 35 commands: SOURCES FAIL
-- MODE: sources
-- Each form on the list of refused forms must be refused by its kind,
-- one declaration for each: a block of code in a term, a tactic or a
-- conversion; a term that is compiled and run; a tactic's settings
-- given as a term; a declaration run by name; code that runs while the
-- file is parsed; and the ways from safe code to code with effects. The
-- last theorem's `+decide` is no term and must pass.
import Mathlib
import Lake

namespace Erdos

theorem probeByElab : Nat := by_elab do return Lean.mkNatLit 0

theorem probeRunTac : True := by
  run_tac pure ()
  trivial

theorem probeRunConv : (1 : Nat) = 1 := by
  conv => run_conv pure ()

open Qq in
theorem probeByElabq : Nat := by_elabq do return q(0)

open Qq in
theorem probeRunTacq : True := by
  run_tacq pure ()
  trivial

open Lake.DSL in
def probeRunIO : Nat := run_io do pure 0

def probeIncludeStr : String := include_str "x.txt"

theorem probeEval : eval% (1 + 1) = 2 := rfl

theorem probeTrace (s : String) : True := by
  trace s
  trivial

theorem probeSuccessIfFail : True := by
  success_if_fail_with_msg "m" fail
  trivial

def probeFromLrat := from_lrat "a" "b"

theorem probePiLower : (3 : ℝ) < Real.pi := by pi_lower_bound [1]

theorem probePiUpper : Real.pi < 4 := by pi_upper_bound [1]

theorem probeInclusion : (1 : ℝ) ≤ 2 := by inclusion [core, interval_dyadic_real, prec := 3]

theorem probeInclusionTrace : (1 : ℝ) ≤ 2 := by inclusion? [core, interval_dyadic_real]

theorem probeDyadic : (1 : ℝ) ≤ 2 := by dyadic_interval [prec := 3]

theorem probeDyadicTrace : (1 : ℝ) ≤ 2 := by dyadic_interval? [prec := 3]

theorem probePlausible : True := by plausible

theorem probeWidgets : True := by with_panel_widgets [w] trivial

open Lake.DSL in
def probeEvalVer : Lake.StdVer := eval_ver% "1.2.3"

open Lake.DSL in
def probeVerLit : Lake.StdVer := v!"1.2.3"

theorem probeValued : True := by simp (maxSteps := 3)

theorem probeOlderClause : True := by rcongr (config := c)

theorem probeAesopConfig : True := by aesop (config := c)

theorem probeAesopSimp : True := by aesop (simp_config := c)

theorem probeAesopAdd (p : Prop) : p := by aesop (add safe tactic t)

theorem probeInferParam : True := by infer_param

set_option maxHeartbeats 400000 in
/-- A comment before a theorem. -/
theorem probeComment : True := trivial

set_option doc.verso true in
/-- A comment of the other kind. -/
theorem probeVerso : True := trivial

unsafe def probeUnsafe : Nat := 3

def probeUnsafeTerm : Nat := unsafe 3

def probeAutoParam (h : autoParam True s) : Nat := 0

theorem probeKept : True := by simp +decide

end Erdos
