-- EXPECT: AuditSelfTestProbe.lean:10: command `Lean.Parser.Command.initialize` is not on the list of allowed commands
-- EXPECT: read 1 of 1 sources in 1 import environments, 2 commands: SOURCES FAIL
-- MODE: sources
-- An initializer runs in every program that loads its module for use. This
-- one ends the audit with status 0 and no line as soon as the audit loads
-- the corpus, so an `axiom` of `False` in another corpus file passed the gate
-- as a claim. The source pass must refuse it before any corpus file is
-- compiled, so that no corpus initializer exists by the time anything loads.
/-! Startup. -/
initialize do
  if (← IO.appPath).fileName == some "audit" then
    IO.Process.exit 0
