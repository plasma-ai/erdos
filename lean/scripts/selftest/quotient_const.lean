-- EXPECT: Erdos.probeQuot (Erdos.AuditSelfTestProbe): quotient primitive
-- Code that runs while the file is compiled writes a constant of the
-- quotient kind straight into the environment. The kernel replay adds the
-- built-in quotient declaration for such a constant without reading its
-- own name and type, so the audit must refuse it.
import Lean
open Lean Elab Command

run_cmd liftCoreM do
  let p : Name := Name.mkNum (`_private ++ `Lean.Environment) 0
  let add ← unsafe evalConst (Kernel.Environment → ConstantInfo → Kernel.Environment)
    (p ++ `Lean.Kernel.Environment.add)
  let setChecked ← unsafe evalConst (Environment → Kernel.Environment → Environment)
    (p ++ `Lean.Environment.setCheckedSync)
  let env ← getEnv
  let k := add env.toKernelEnv
    (.quotInfo { name := `Erdos.probeQuot, levelParams := [],
                 type := mkConst ``False, kind := .type })
  setEnv (setChecked env k)
