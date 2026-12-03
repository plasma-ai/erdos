-- EXPECT: attribute `tactic` is not on the list of allowed attributes
-- EXPECT: attribute `implemented_by` is not on the list of allowed attributes
-- EXPECT: attribute `Lean.Parser.Attr.extern` is not on the list of allowed attributes
-- EXPECT: attribute `csimp` is not on the list of allowed attributes
-- EXPECT: attribute `init` is not on the list of allowed attributes
-- EXPECT: an attribute is erased; only the listed attributes may be given
-- EXPECT: read 1 of 1 sources in 1 import environments, 11 commands: SOURCES FAIL
-- MODE: sources
-- An attribute that is not on the list of allowed attributes must be
-- refused, given by a command or on a declaration: one that makes a
-- tactic run other code, the ones that put other code behind a
-- definition, one that runs code when the module is imported, and the
-- erasure of one. The three listed attributes at the end must pass.
import Mathlib.Tactic.Common

namespace Erdos

attribute [tactic Lean.Parser.Tactic.decide] Lean.Elab.Tactic.evalNativeDecide

@[implemented_by Nat.succ] def probeImplemented (n : Nat) : Nat := n

@[extern "probe"] def probeExtern (n : Nat) : Nat := n

@[csimp] theorem probeCsimp : @Nat.succ = @Nat.succ := rfl

@[init] def probeInit : IO Unit := pure ()

attribute [-simp] Nat.add_zero

@[simp] theorem probeAllowed : (1 : Nat) = 1 := rfl

attribute [local instance] Classical.propDecidable

@[irreducible] def probeIrreducible : Nat := 0

end Erdos
