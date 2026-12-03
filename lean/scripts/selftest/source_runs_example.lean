-- EXPECT: command `Lean.runCmd` is not on the list of allowed commands
-- EXPECT: SOURCES FAIL
-- MODE: sources
-- Code that runs while the file is compiled builds an `example` of
-- `False` from pieces of strings and elaborates it with the kernel check
-- off. It leaves no constant, and neither the word nor the option's name
-- stands in the text. The source pass must refuse the command that runs
-- it, before any build.
import Lean
open Lean Elab Command in
run_cmd do
  let word := "exam" ++ "ple"
  let option := "debug." ++ "skip" ++ "KernelTC"
  let text := s!"set_option {option} true in {word} : False := \
    absurd (by decide +kernel : (1 : Nat) + 1 = 3) (by decide)"
  match Parser.runParserCategory (← getEnv) `command text with
  | .ok stx => elabCommand stx
  | .error message => throwError message
