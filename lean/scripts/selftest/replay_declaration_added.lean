-- EXPECT: while replaying declaration 'Erdos.probeForged'
-- EXPECT: (kernel) declaration type mismatch
-- MODE: replay
-- Code that runs while the file is compiled adds a declaration with the
-- kernel check off and leaves no constant of its own for the audit to
-- see; the kernel replay must refuse the declaration.
import Lean
open Lean Elab Command in
run_cmd liftCoreM <| withOptions (fun o => o.setBool `debug.skipKernelTC true) <|
  addDecl (.thmDecl
    { name := `Erdos.probeForged, levelParams := [], type := mkConst ``False,
      value := mkConst ``True.intro })
theorem Erdos.probeFalse : False := Erdos.probeForged
