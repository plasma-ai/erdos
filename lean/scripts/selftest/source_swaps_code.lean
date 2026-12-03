-- EXPECT: option `compiler.postponeCompile` is not on the list of allowed options
-- EXPECT: option `Elab.async` is not on the list of allowed options
-- EXPECT: attribute `noinline` is not on the list of allowed attributes
-- EXPECT: command `Lean.runCmd` is not on the list of allowed commands
-- EXPECT: SOURCES FAIL
-- MODE: sources
-- Code that runs while the file is compiled swaps the compiled code of
-- one function for another's and leaves its kernel definition alone. A
-- proof by `native_decide` of a false equation then passes, and the
-- audit's own evaluation of its axiom reads the swapped code and agrees.
-- The source pass must refuse it, on four grounds, before any build.
import Lean
set_option compiler.postponeCompile false
set_option Elab.async false

namespace Erdos
@[noinline] def probeSeven (n : Nat) : Bool := n == 7
@[noinline] def probeZero (n : Nat) : Bool := n == 0
end Erdos

open Lean Elab Command in
run_cmd liftCoreM do
  let env ← getEnv
  let some (.fdecl _ xs ty body info) := IR.findEnvDecl env ``Erdos.probeZero
    | throwError "no compiled code for Erdos.probeZero"
  let swapped := IR.Decl.fdecl ``Erdos.probeSeven xs ty body info
  modifyEnv fun env => PersistentEnvExtension.modifyState IR.declMapExt env fun (entries, map) =>
    (entries.map fun decl => if decl.name == ``Erdos.probeSeven then swapped else decl,
      map.insert ``Erdos.probeSeven swapped)

theorem Erdos.probeFalse : Erdos.probeSeven 0 = true := by native_decide
